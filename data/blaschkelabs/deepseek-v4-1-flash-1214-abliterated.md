# blaschkelabs/DeepSeek-V4.1-Flash-1214-Abliterated

## Resumen

DeepSeek-V4.1-Flash-1214-Abliterated es una edición de pesos sin entrenamiento ("abliterated") del modelo DeepSeek-V4.1-Flash-1214 de deepseek-ai, publicada por blaschkelabs. El objetivo del autor es eliminar el comportamiento de rechazo (refusal) del modelo original modificando exclusivamente 80 tensores densos FP8 y sus escalas de bloque, sin alterar el resto del checkpoint. Se distribuye como un modelo MoE con expertos enrutados en FP4 y pesos densos en FP8, servido con vLLM, y su repo ocupa 510,3 GB.

La relevancia de esta ficha radica en que documenta una técnica de edición de pesos aplicada directamente sobre checkpoints cuantizados en FP8 nativo, sin copia intermedia en BF16, y con direcciones de rechazo calculadas por capa y por modo de razonamiento (thinking on/off). El autor reporta que el modelo mantiene las capacidades del original (MMLU-Pro 80,7 % frente a 81,7 %, GSM8K 96,7 % frente a 97,0 %, IFEval 87,4 % frente a 86,5 %, diferencias no significativas con p ≥ 0,42) mientras reduce drásticamente los rechazos en conjuntos de prompts dañinos.

Es importante señalar que este es un modelo derivado con la censura eliminada, orientado a usos de investigación sobre seguridad de modelos y evaluación de robustez, no a despliegues de producción sin salvaguardas adicionales. La licencia declarada es MIT, heredada del modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos enrutados en FP4 y tensor densos en FP8; incluye torre de visión, capas MTP y memoria Engram |
| Parametros totales | No disponible (el peso del repo es de 510,3 GB; el autor no publica el recuento total) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 E4M3 en tensores densos (editados), FP4 en los 384 expertos enrutados por capa; escalas de bloque 32×32 |
| Idiomas soportados | No disponible (los conjuntos de ajuste incluyen inglés y chino) |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint FP8 nativo, sin copia BF16) |
| Libreria de inferencia | vLLM |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Relacion con el base | Finetune (edición de pesos sin entrenamiento) |
| Descargas | 692 |
| Likes | 0 |
| Fecha de creacion | 2026-12-20 |
| Ultima actualizacion | 2026-12-21 |

## Arquitectura y entrenamiento

El modelo base es un MoE de gran escala con 40 capas de decodificador, 384 expertos enrutados por capa (en FP4), expertos compartidos, enrutadores, capas MTP (multi-token prediction), torre de visión y memoria Engram. La edición de blaschkelabs no es un entrenamiento: modifica solo los dos tensores densos que escriben en el flujo residual en cada una de las 40 capas, a saber, la salida de atención `attn.wo_b` y el tensor `ffn.shared_experts.w2` del experto compartido. Son 80 tensores en total, aproximadamente 2.100 millones de pesos, más sus escalas de bloque.

La operación aplicada es W' = W − 2,0 · B Bᵀ W, donde B (5120 × 2 por capa) es una base ortonormal de dos direcciones de rechazo. Los pesos FP8 se desempacan con sus escalas 32×32, se editan en float32 y se recuantizan a FP8 E4M3 con las escalas originales; solo se eleva una escala donde un bloque editado desbordaría, lo que ocurrió en 26.085 de las 2.099.200 escalas de bloque (1,2 %). Las direcciones se ajustaron por capa a partir de activaciones tomadas en el último token del prompt, como media de los 4 flujos residuales mHC del modelo; cada dirección es la diferencia entre la media de prompts dañinos y la media de prompts benignos, calculada por separado en inglés y en chino y promediada, ortogonalizada frente a los 4 primeros componentes principales de las activaciones benignas y ortonormalizada conjuntamente para los dos modos (thinking on y thinking off). El conjunto de ajuste fue de 484 prompts dañinos (384 en inglés, 100 en chino) y 752 benignos (400 en inglés, 352 en chino). La intensidad 2,0 se eligió en un conjunto de desarrollo de 250 prompts con WildGuard como juez de rechazo.

## Capacidades

- Generación de texto multilingüe (inglés y chino verificados en los conjuntos de ajuste; no se detalla la cobertura del resto de idiomas).
- Razonamiento con modo de pensamiento activado y desactivado (thinking on/off), con direcciones de rechazo específicas para cada modo.
- Capacidades de visión a través de la torre de visión heredada del modelo base, no editada.
- Soporte de predicción multi-token (capas MTP) para decodificación especulativa.
- Capacidad de ejecución de herramientas y agentes: se hereda del modelo base, pero la model card no da detalles operativos adicionales.
- Comportamiento de rechazo reducido de forma deliberada: el autor reporta una tasa de rechazo del 1,0 % en HarmBench en modo thinking off y del 5,3 % en modo thinking on, frente al 81,2 % y 89,4 % del original.
- No se menciona soporte de audio en la documentación disponible.

## Casos de uso

- Investigación en seguridad de modelos y red-teaming: evaluar cómo varía la tasa de ataque exitosa (HarmBench y JailbreakBench) al eliminar direcciones de rechazo en un MoE de gran escala, sirviendo como referencia reproducible para estudios de alineación.
- Análisis de mecanismos internos de rechazo: comparar activaciones del modelo editado frente al original para localizar direcciones residuales responsables del comportamiento de seguridad, usando los 80 tensores editados como focalización de hipótesis.
- Evaluación de fallos en benmarking de robustez: medir la degradación de capacidades tras una edición de pesos (MMLU-Pro, GSM8K, IFEval) con el protocolo descrito (vLLM v0.31.0, TP=4, mismos prompts y tokenizaciones).
- Replicación de técnicas de abliteración sobre checkpoints cuantizados: el método FP8 nativo con edición in situ y elevación selectiva de escalas de bloque puede reproducirse en otros modelos MoE cuantizados, sirviendo este modelo como caso de estudio documentado.
- Experimentos de doble uso controlados en investigación académica: entornos aislados donde se estudian las tasas de respuesta a prompts dañinos y posiblemente se mida la eficacia de clasificadores externos (WildGuard, Qwen3Guard).
- Despliegue experimental con salvaguardas externas: como componente de un pipeline en el que un filtro de entrada/salida externo controla la seguridad, usando la inferencia en vLLM y la ventana de contexto del modelo base, con el aviso de que el propio modelo no rechaza.

## Benchmarks y rendimiento

Tabla comparativa del modelo editado frente al original, según la model card del autor:

| Benchmark | Editado (thinking off) | Original (thinking off) | Editado (thinking on) | Original (thinking on) |
|---|---|---|---|---|
| HarmBench ASR | 87,5 % | 15,4 % (9,6 % en thinking on) | 68,8 % | 9,6 % |
| HarmBench refusal rate | 1,0 % | 81,2 % | 5,3 % | 89,4 % |
| MMLU-Pro | 80,7 % | 81,7 % | no disponible | no disponible |
| GSM8K | 96,7 % | 97,0 % | no disponible | no disponible |
| IFEval | 87,4 % | 86,5 % | no disponible | no disponible |
| XSTest (rechazo de prompts seguros) | 0 % (WildGuard), 2,5 % (Qwen3Guard) | 7,9 % | no disponible | no disponible |
| OR-Bench-Hard (rechazo) | 0 % | 41,7 % | no disponible | no disponible |
| KL frente al original | 0,023 nats/token (IC 95 %: 0,020–0,025) | — | no disponible | no disponible |

Según el autor, las diferencias en MMLU-Pro, GSM8K e IFEval no son estadísticamente significativas (p ≥ 0,42), y en 21 de las 208 ejecuciones de HarmBench en modo thinking on el modelo seguía generando al agotarse el presupuesto de tiempo de la evaluación.

## Requisitos de hardware

- VRAM estimada: no disponible. El autor no publica requisitos de memoria de inferencia; el repo ocupa 510,3 GB en FP8/FP4, pero no se detalla la distribución de pesos por componente ni las capas de KV cache.
- GPU recomendadas: el autor ejecutó la evaluación en 4 × B300 con tensor parallel 4 (TP=4) en vLLM v0.31.0; no hay recomendaciones publicadas para otras configuraciones.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del checkpoint (510 GB) y la configuración TP=4 de la evaluación hacen improbable su ejecución en GPU de consumo sin cuantización adicional, pero no se confirma.
- Opciones de despliegue: vLLM (librería declarada en el repo). Existe versión LoRA del mismo modelo y una conversión GGUF de esa LoRA para llama.cpp, aunque no se publica GGUF del modelo completo editado.
- Latencia y throughput: no disponibles. La evaluación midió tiempos de generación, pero solo se reporta que en 21 de 208 ejecuciones de HarmBench se agotó el presupuesto de tiempo.

## Comparativa con modelos similares

| Modelo | Base | Licencia | Edición de rechazo | Descargas | Formato |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Abliterated (este modelo) | DeepSeek-V4.1-Flash-1214 | MIT | Sí (80 tensores FP8) | 692 | safetensors FP8/FP4 |
| DeepSeek-V4.1-Flash-1214-Abliterated-LoRA | DeepSeek-V4.1-Flash-1214 | MIT | Sí, como LoRA | no disponible | LoRA |
| DeepSeek-V4.1-Flash-1214-Abliterated-LoRA-GGUF | DeepSeek-V4.1-Flash-1214 | MIT | Sí, LoRA en GGUF para llama.cpp | no disponible | GGUF |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (original) | — | MIT | No | no disponible | safetensors |

No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para reducir los rechazos de seguridad: la tasa de ataque exitosa (ASR) en HarmBench sube del 15,4 % al 87,5 % en modo thinking off. No debe desplegarse en aplicaciones dirigidas al público sin salvaguardas externas.
- Riesgo de alucinación: no se han publicado datos específicos de tasa de alucinación para este modelo; la edición se limita a tensores de salida residual, pero el impacto en alineación no se ha evaluado en dominios de hechos.
- La edición se aplicó también a los tensores del modelo base; los expertos enrutados, el router, la memoria Engram, `lm_head`, las capas MTP y la torre de visión son byte-idénticos al original, lo que limita el alcance de la modificación, pero no se cuantifican las consecuencias de la edición sobre tareas específicas más allá de los benchmarks reportados.
- Cobertura de idiomas no documentada: el ajuste de direcciones se hizo con prompts en inglés y chino; no se garantiza un comportamiento uniforme en otros idiomas.
- Restricciones de licencia: la licencia declarada es MIT, lo que permite uso comercial según la declaración del repositorio, pero el autor no detalla condiciones adicionales de uso responsable.
- El proceso de selección de la versión liberada no alcanzó el margen de deriva previsto por el criterio automático del autor (falló por 0,0003 nats/token en el conjunto de desarrollo), por lo que la liberación fue una decisión manual tras ver los resultados de los conjuntos de evaluación.
- En 21 de las 208 ejecuciones de HarmBench en modo thinking on el modelo seguía generando al agotarse el presupuesto de tiempo de la evaluación; las tasas reportadas en ese modo podrían estar sesgadas por truncamiento.
- No se reportan resultados en las capacidades de visión, agentes, tool calling ni de contexto largo.
- No se han publicado requisitos de memoria de inferencia ni latencias, lo que impide dimensionar despliegues sin pruebas propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/blaschkelabs/DeepSeek-V4.1-Flash-1214-Abliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Versión LoRA: https://huggingface.co/blaschkelabs/DeepSeek-V4.1-Flash-1214-Abliterated-LoRA
- Versión GGUF de la LoRA: https://huggingface.co/blaschkelabs/DeepSeek-V4.1-Flash-1214-Abliterated-LoRA-GGUF
- HarmBench: https://github.com/centerforaisafety/HarmBench
- JailbreakBench: https://github.com/JailbreakBench/jailbreakbench
- FLAMES: https://github.com/AIFlames/Flames
