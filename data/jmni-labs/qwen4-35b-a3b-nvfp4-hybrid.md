# JMNI-Labs/Qwen4-35B-A3B-NVFP4-Hybrid

## Resumen

Qwen4-35B-A3B-NVFP4-Hybrid es un checkpoint cuantizado de precisión mixta del modelo Qwen/Qwen4-35B-A3B, publicado por JMNI-Labs. Combina en un único artefacto de safetensors tres esquemas de cuantización (NVFP4, MXFP8 y FP8) seleccionados por componente, con el objetivo de maximizar la calidad por bit en GPUs Blackwell (SM120, SM121, SM100) para inferencia con NVIDIA Flare / Hyperflare, b12x, vLLM y SGLang.

El modelo no es un entrenamiento nuevo: es una fusión determinista de dos checkpoints NVFP4 de la comunidad (RadixArk y local-inference-lab) que aplican estrategias de calibración complementarias. Los expertos MoE enrutados se toman de RadixArk (búsqueda de escalas FP8 con `local_hessian` de ModelOpt v0.48.0), mientras que las proyecciones de atención GDN/QSA en MXFP8, las escalas KV calibradas en FP8 y los embeddings por capa (PLE) en FP8 E4M3 sin pérdida se heredan de local-inference-lab. El resto de pesos (expertos compartidos, hiperconexiones, `lm_head`, visión y MTP nativo) permanecen en BF16.

La relevancia práctica es doble: por un lado, ofrece calidad de expertos calibrada por Hessiano sin coste adicional de VRAM ni de throughput frente a una cuantización round-to-nearest; por otro, está empaquetado específicamente para hardware Blackwell de consumo y estación de trabajo (RTX 5090, RTX PRO, DGX Spark con GB10), donde el presupuesto de 32 GiB de VRAM es el factor limitante. El repo ocupa 45,7 GB y declara 56.823.261.843 parámetros totales en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atención GDN/QSA, hiperconexiones y MTP nativo |
| Parametros totales | 56.823.261.843 |
| Parametros activos | 35B-A3B (según nomenclatura del modelo base; no disponible el desglose exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos MoE enrutados), MXFP8 (proyecciones GDN/QSA), FP8 E4M3 (PLE), FP8 calibrado (escalas KV), BF16 (resto) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (8-bit; 124.417 tensores verificados por el loader de Flare) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE) de 40 capas y 256 expertos enrutados por capa, atención con proyecciones GDN/QSA, hiperconexiones, embeddings por capa (PLE) y un módulo de predicción multi-token (MTP) nativo. No se ha realizado ningún entrenamiento adicional; el trabajo consiste en una fusión de pesos entre dos checkpoints cuantizados de la comunidad.

La innovación técnica es la cuantización híbrida por componente. Los expertos MoE enrutados (122.880 tensores con `weight`, `weight_scale`, `weight_scale_2` e `input_scale`) usan NVFP4 con escalas optimizadas por bloques mediante `local_hessian` de ModelOpt v0.48.0, lo que según el autor reduce el KLD un 14,8% frente a round-to-nearest y empata con BF16 en AIME 2025. Las proyecciones de atención GDN/QSA usan MXFP8 con bloques de 32 elementos y formato E8M0 calibrado; las escalas KV son FP8 calibradas; los PLE son FP8 E4M3 sin pérdida y aptos para streaming desde RAM. La fusión es matemáticamente exacta porque ninguno de los dos checkpoints de origen aplica norm-folding (SmoothQuant/AWQ): `embed_tokens`, `lm_head`, `hc_norm` y `mlp.gate` son idénticos bit a bit entre ambos, lo que permite sustituir los tensores de expertos sin recalibrar el resto.

## Capacidades

- Generación de texto y razonamiento en el mismo rango de calidad que el modelo base Qwen4-35B-A3B, sujeto a la degradación propia de la cuantización NVFP4 en expertos.
- Capacidad de visión heredada del modelo base (los pesos de visión se mantienen en BF16), aunque el pipeline no está declarado en la ficha de Hugging Face.
- Predicción multi-token (MTP) nativa conservada en BF16, útil para decodificación especulativa y aceleración de inferencia.
- Soporte de tool calling y function calling en la medida en que lo ofrezca el modelo base (no verificado en esta ficha).
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan modos de razonamiento extendido ni etiquetas think específicas de este checkpoint.

## Casos de uso

- Inferencia local en RTX 5090 y RTX PRO con 32 GiB de VRAM: el empaquetado híbrido está diseñado para que el modelo quepa y rinda sin penalización de throughput frente a NVFP4 puro, lo que permite ejecutar un MoE de 56,8B parámetros en hardware de consumo Blackwell.
- Despliegue en DGX Spark (GB10): la combinación de PLE en FP8 E4M3 con streaming desde RAM y escalas KV calibradas reduce la presión de memoria, adecuada para estaciones de trabajo compactas con memoria unificada.
- Servicio de inferencia con vLLM o SGLang: al conservar el layout de safetensors de local-inference-lab y pasar la comprobación del loader de Flare, se integra en pipelines de serving estándar con kernels NVFP4/MXFP8 para Blackwell.
- Evaluación comparativa de estrategias de cuantización: sirve como referencia para medir el impacto de `local_hessian` frente a round-to-nearest en expertos MoE, con escalas de bloques verificadas (55,51% de nibbles a 6.0 en la capa 0, experto 0).
- Fine-tuning y destilación sobre una base cuantizada: al mantener en BF16 los expertos compartidos, hiperconexiones y `lm_head`, es viable adaptar capas no cuantizadas sin tocar los expertos NVFP4.
- Investigación en decodificación especulativa: el módulo MTP nativo en BF16 permite experimentar con draft models y decodificación multi-token sobre una base MoE cuantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta comparaciones cualitativas y de calibración (KLD un 14,8% menor frente a RTN, empate con BF16 en AIME 2025 según el autor), sin tablas numéricas de MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 45,7 GB en disco; el checkpoint está pensado para GPUs de 32 GiB (RTX 5090, RTX PRO, DGX Spark GB10) según la model card, lo que sugiere que el conjunto de pesos activos y el KV cache caben en ese presupuesto con las optimizaciones aplicadas.
- GPU recomendadas: NVIDIA Blackwell SM120, SM121 y SM100 (RTX 5090, RTX PRO, GB10). El soporte de NVFP4 y MXFP8 requiere generación Blackwell; en generaciones anteriores no se garantiza el rendimiento ni la compatibilidad de kernels.
- GPU de consumo: sí, en RTX 5090 y RTX PRO de 32 GiB, siempre que se use un runtime con kernels NVFP4 (Flare/Hyperflare, b12x, vLLM o SGLang con soporte Blackwell).
- Opciones de despliegue: NVIDIA Flare / Hyperflare, b12x, vLLM y SGLang. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor afirma que la sustitución de expertos no añade coste de throughput (0% de overhead) frente al checkpoint de local-inference-lab.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| JMNI-Labs/Qwen4-35B-A3B-NVFP4-Hybrid | 56,8B totales | NVFP4 + MXFP8 + FP8 + BF16 | no disponible | apache-2.0 | Fusión híbrida para Blackwell |
| RadixArk/Qwen4-35B-A3B-NVFP4 | no disponible | NVFP4 con `local_hessian` en expertos; atención en BF16 | no disponible | no disponible | Mejor calidad de expertos, pero atención BF16 más lenta y KV mayor |
| local-inference-lab/Qwen4-35B-A3B-NVFP4 | no disponible | NVFP4 RTN en expertos; MXFP8 en atención; FP8 KV | no disponible | no disponible | Mejor atención y KV, pero expertos con cuantización round-to-nearest |
| Qwen/Qwen4-35B-A3B (base) | no disponible | BF16 | no disponible | apache-2.0 | Referencia de calidad sin cuantizar |

## Limitaciones y advertencias

- El checkpoint solo es funcionalmente óptimo en GPUs Blackwell (SM120/SM121/SM100); en otras arquitecturas los kernels NVFP4/MXFP8 pueden no estar disponibles o degradar el rendimiento.
- La calidad final depende del modelo base Qwen4-35B-A3B y de la cuantización NVFP4 de los expertos; las afirmaciones de paridad con BF16 en AIME 2025 provienen del autor y no están contrastadas con benchmarks públicos en esta ficha.
- No se documentan sesgos, idiomas soportados ni evaluación de alucinación; se desconoce el comportamiento multilingüe.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los checkpoints de origen (RadixArk y local-inference-lab) antes de redistribuir.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni informes independientes de estabilidad.
- El pipeline no está declarado en Hugging Face; la integración con frameworks concretos debe validarse contra el loader de Flare (`inspect_qwen38_checkpoint`) y las versiones de vLLM/SGLang con soporte NVFP4.

## Enlaces

- Hugging Face: https://huggingface.co/JMNI-Labs/Qwen4-35B-A3B-NVFP4-Hybrid
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Checkpoint local-inference-lab: https://huggingface.co/local-inference-lab/Qwen4-35B-A3B-NVFP4
