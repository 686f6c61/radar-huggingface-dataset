# akumaburn/Swift-Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8

## Resumen

Swift-Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8 es una cuantización INT8 W8A8 del modelo Swift-Qwen4-35B-A3B-LiberShift, un post-entrenamiento de razonamiento de Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parámetros totales y 3.000 millones activos, según la nomenclatura A3B) publicado por UkisAI y editado por akumaburn para eliminar los mecanismos de rechazo. La cuantización combina SmoothQuant plegado en los pesos BF16 y GPTQ W8A8 mediante `llm-compressor`, con el objetivo de servir el modelo en GPUs de clase Ampere (SM 8.0) que carecen de FP8 nativo.

El modelo conserva arquitectura híbrida con capas de atención dispersa, Gated DeltaNet, expertos enrutados (10.240 sitios de expertos según la model card), una tabla de n-gramas (PLE) de 20.000 millones de parámetros en BF16, torre de visión y un drafter MTP. El repositorio ocupa 80,1 GB, de los cuales 41 GB corresponden a la tabla n-gram en BF16 que los motores de servicio mantienen en memoria de host o leen de disco.

Su relevancia es doble: por un lado, demuestra una receta reproducible de cuantización W8A8 con métricas de fidelidad (KL, perplejidad, acuerdo top-1) sobre un MoE de gran escala; por otro, es un artefacto de investigación con alineación de seguridad eliminada deliberadamente, lo que restringe su uso a entornos controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (atención dispersa + Gated DeltaNet + expertos enrutados + capa n-gram PLE + torre de visión + drafter MTP) |
| Parametros totales | 35B (nomenclatura del modelo; recuento sin verificar) |
| Parametros activos | 3B (nomenclatura A3B; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 W8A8 (pesos GPTQ per-output-channel simétrico, activaciones INT8 per-token dinámicas, formato `compressed-tensors` `int-quantized`); componentes selectivos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (etiqueta `research-only` en los tags) |
| Formato de pesos | safetensors (compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen4 con 35B parámetros totales y 3B activos. La arquitectura combina capas de atención dispersa (con indexer), capas Gated DeltaNet, expertos enrutados con experto compartido, proyecciones de residuo con compuerta (hyper-connections), una capa n-gram (PLE) con tabla de 20B parámetros, torre de visión y un drafter MTP para decodificación especulativa. La cuantización deja en BF16 `lm_head`, `embed_tokens`, routers, `shared_expert_gate`, indexer de atención dispersa, proyecciones de residuo con compuerta, gates `in_proj_a/b` de DeltaNet, la tabla n-gram completa, la torre de visión y el drafter MTP.

La receta de cuantización tiene dos fases. Primero, SmoothQuant plegado exactamente en los pesos BF16: para cada sitio se elige offline la fuerza de migración entre identidad y estadísticas absmax/median-window-max con α ∈ {0,3; 0,5; 0,65; 0,8; 0,9}, puntuando por error relativo de salida INT8 sobre activaciones capturadas; se plegaron 559 tensores y se mantuvo identidad en 1.147 de los 10.240 sitios de expertos. La calibración usó 64 ventanas de 2.048 tokens de texto mixto (web, código, multilingüe) más un 12,5% de prompts con plantilla de chat. Segundo, GPTQ W8A8 con `llm-compressor` en pipeline secuencial capa a capa, con expertos fusionados linearizados para calibración, usando 128 ventanas de 2.048 tokens disjuntas de la fase anterior; todos los lineales cuantizados obtuvieron solución GPTQ calibrada sin recurrir a round-to-nearest.

## Capacidades

- Generación de texto y razonamiento (post-entrenamiento orientado a eficiencia de razonamiento según la model card del origen).
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`, torre de visión en BF16).
- Capacidades de código y matemáticas implícitas en el modelo base Qwen4 (sin benchmarks publicados en la información disponible).
- Decodificación especulativa mediante drafter MTP incluido en el repositorio.
- Compatibilidad con vLLM y `compressed-tensors` para serving.
- Multilingüismo: no disponible (los idiomas no están declarados en la información proporcionada).
- Tool calling / function calling: no disponible en la información proporcionada.
- Uso agéntico y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo "thinking" con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre cuantización de MoE: el modelo sirve como referencia reproducible de una receta SmoothQuant + GPTQ W8A8 con métricas de fidelidad publicadas (KL, perplejidad, acuerdo top-1), útil para comparar técnicas de cuantización en arquitecturas híbridas con DeltaNet y atención dispersa.
- Serving en GPUs Ampere sin FP8: al ser W8A8 INT8, permite desplegar el modelo en A100/A10/L4 con vLLM donde una build FP8 no sería viable, manteniendo la tabla n-gram en memoria de host.
- Evaluación de seguridad y refusal: el modelo está editado para eliminar rechazos (Real Refusal Index 3/100 en vLLM según la model card), lo que lo hace adecuado para estudios de robustez de alineación en entornos aislados.
- Benchmarking de decodificación especulativa: el drafter MTP incluido permite medir ganancias de throughput con MTP ×3 en vLLM sobre un MoE de 35B.
- Investigación multimodal: la torre de visión en BF16 permite experimentos image-text-to-text sin cuantizar la parte visual.
- Pruebas de fidelidad numérica: los datos de KL y perplejidad permiten validar pipelines de cuantización propios contra una referencia conocida.
- Estudio de arquitecturas híbridas: combina atención dispersa, DeltaNet y PLE, lo que lo hace útil para analizar el comportamiento de cada componente bajo cuantización INT8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí publica métricas de fidelidad de cuantización:

| Metrica | Media | Mediana | p99 | Acuerdo top-1 |
|---|---|---|---|---|
| KL(LiberShift BF16 ‖ este), solo cuantización | 0,060 | 0,022 | 0,667 | 89,6% |
| KL(LiberShift BF16 ‖ BF16 plegado), solo SmoothQuant | 0,032 | 0,011 | 0,332 | 92,2% |
| KL(Swift ‖ este), extremo a extremo | 0,093 | 0,036 | 1,009 | 87,3% |
| Referencia: KL(Swift ‖ LiberShift BF16) | 0,074 | 0,028 | 0,782 | 88,7% |

Medido sobre WikiText-2, 64 ventanas de 512 tokens, todas las 32.768 posiciones, con top-2048 de la referencia más un bucket de cola (cota inferior de la KL de vocabulario completo). Reducción media de error proxy por SmoothQuant: 7,2% en entrada de atención DeltaNet, 5,5% en atención dispersa, 13,9% en entrada de MLP, 20,9% en `up → down` de expertos enrutados, 24,7% en experto compartido, 3,3% en norm → `out_proj` de DeltaNet y 5,9% en `v → o`.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 80,1 GB, de los cuales 41 GB son la tabla n-gram en BF16 que los motores mantienen en memoria de host o leen de disco; el resto (unos 39 GB) corresponde a pesos cuantizados y componentes BF16 que deben residir en GPU o repartirse.
- GPU recomendadas: GPUs Ampere (SM 8.0) como A100 80GB o A10; el autor indica que esta build está pensada para servir en Ampere sin FP8. Para Blackwell existe una build Basalt y para llama.cpp/GPUs pequeñas una build MACaQ-R GGUF.
- Cabe en consumer GPU: no disponible de forma directa; con 39 GB de pesos en GPU, no cabe en una RTX 4090 de 24 GB sin la build GGUF alternativa.
- Opciones de despliegue: vLLM (librería declarada, con `compressed-tensors`), FP8 KV cache y MTP ×3 según la model card; llama.cpp/Ollama mediante la build GGUF MACaQ-R.
- Latencia y throughput: no disponibles en la información proporcionada; la model card menciona MTP ×3 pero sin cifras de throughput en el extracto disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (W8A8 INT8) | 35B totales / 3B activos | no disponible | safetensors INT8 | apache-2.0 (tag research-only) | Cuantización W8A8 para Ampere; alineación eliminada |
| Swift-Qwen4-35B-A3B-LiberShift (BF16) | 35B / 3B | no disponible | safetensors BF16 | apache-2.0 | Modelo fuente; Real Refusal Index 6/100 y 6/300 |
| Swift-Qwen4-35B-A3B (ukisai, BF16) | 35B / 3B | no disponible | safetensors BF16 | no disponible | Base sin edición de rechazo; 99/100 y 237/300 |
| Qwen4-35B-A3B (Qwen) | 35B / 3B | no disponible | safetensors | no disponible | Modelo original; drafter MTP bit-idéntico en `e45bb95` |

## Limitaciones y advertencias

- Artefacto de investigación: la alineación de seguridad ha sido eliminada deliberadamente; el modelo intentará cumplir peticiones dañinas, peligrosas, ilegales o no éticas que el modelo base rechaza, sin moderación de contenido.
- Etiqueta `research-only` en los tags, aunque la licencia declarada es apache-2.0; el autor declara uso solo para investigación, sin garantía y sin responsabilidad aceptada.
- Riesgo de alucinación: no cuantificado en la información disponible; la cuantización W8A8 introduce divergencia respecto al BF16 (KL extremo a extremo 0,093 de media, p99 1,009).
- Idiomas soportados no declarados; no se puede asumir cobertura multilingüe sin verificación.
- Longitud de contexto no disponible.
- La tabla n-gram de 41 GB en BF16 exige memoria de host o lectura de disco, lo que condiciona el despliegue.
- Los parámetros 35B/3B provienen de la nomenclatura y el recuento está sin verificar.
- El comportamiento de rechazo cambia respecto al modelo base: Real Refusal Index 3/100 y 7/300 en vLLM frente a 6/100 y 6/300 del BF16 fuente.

## Enlaces

- Hugging Face: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8
- Modelo base (BF16 LiberShift): https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift
- Modelo origen (ukisai): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Build GGUF MACaQ-R: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-MACaQ-GGUF
- Build Basalt para Blackwell: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-Basalt
- Receta equivalente Qwen4-35B-A3B-LiberShift W8A8: https://huggingface.co/akumaburn/Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8
- Referencia al paper citado en tags (arXiv 2612.13386): no disponible como URL verificada en la información proporcionada.
