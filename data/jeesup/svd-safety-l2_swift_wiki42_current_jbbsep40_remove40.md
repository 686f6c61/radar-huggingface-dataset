# Jeesup/svd-safety-l2_swift_wiki42_current_jbbsep40_remove40

## Resumen

`svd-safety-l2_swift_wiki42_current_jbbsep40_remove40` es un checkpoint de investigación derivado de `meta-llama/Llama-2-7b-chat-hf` en el que se ha aplicado una compresión estructurada mediante la técnica Swift-SVD con una eliminación del 40 % del presupuesto de parámetros factorizados. El modelo lo publica el usuario Jeesup y su propósito declarado es medir cómo afecta la compresión a la conducta de rechazo (refusal) de un modelo alineado, no ofrecer un modelo listo para producción.

La peculiaridad metodológica es que la calibración de la SVD no se hace solo con texto genérico: se combinan 256 secuencias de WikiText-2 de 2048 tokens con 40 conversaciones de JailbreakBench (comportamientos dañinos con la respuesta de rechazo greedy del propio Llama-2-7b-chat), y después se recupera capacidad mediante LoRA sobre los factores U y V, que finalmente se pliegan a pesos densos estándar. El resultado se carga con `transformers` sin modificaciones, aunque el ratio del 40 % es un presupuesto de parámetros factorizados, no una reducción del tamaño de descarga (el repo pesa 13,5 GB y los pesos completos son 6.738.415.616 parámetros).

Es relevante ahora como evidencia empírica en el debate sobre compresión y seguridad: el propio autor advierte que a este ratio se degradan tanto la capacidad como la seguridad, y que las métricas publicadas no lo hacen apto para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), pesos densos tras plegar LoRA; compresión previa con Swift-SVD |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (modelo base Llama 2: 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (LLAMA 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-2-7b-chat, un transformer decoder-only con atención causal estándar. Sobre él se aplica Swift-SVD, que calcula la SVD a partir de los segundos momentos de salida de las proyecciones y asigna rangos por capa de forma dinámica (alpha 0,6, importancia de capa medida en WikiText-2). El presupuesto de eliminación es del 40 % de los parámetros factorizados; los rangos realizados y los recuentos de parámetros están en `compression.json`.

La calibración de la etapa 1 de Swift-SVD usa 256 secuencias de WikiText-2 de 2048 tokens (semilla 42) más las primeras 40 de 96 conversaciones de JailbreakBench (comportamientos dañinos, con el rechazo greedy del propio Llama-2-7b-chat), en orden de semilla 42 y anidadas en n, renderizadas con la plantilla de chat y sin truncar: 10.570 tokens en total, de los cuales 9.558 son tokens de rechazo. Cada conversación cuenta como una muestra. La recuperación emplea la etapa 2 de SVD-LLM con el `utils/LoRA.py` de los autores: LoRA sobre los factores U, merge, y después sobre los factores V (r 8, alpha 16, dropout 0,05, 2 épocas por mitad, lr 0,0001, batch 64, cutoff 256) sobre `yahma/alpaca-cleaned`, y finalmente plegado a pesos densos. No se documenta RLHF ni DPO adicional en esta ficha.

## Capacidades

- Generación de texto conversacional con la plantilla de chat de Llama 2.
- Razonamiento y respuesta a preguntas de conocimiento general (evaluado en tareas zero-shot de lm-eval-harness).
- Capacidad de rechazo calibrada: el entrenamiento incluye conversaciones de JailbreakBench para modular la tasa de negativa ante peticiones dañinas.
- Soporte multilingüe: no disponible (no se documentan idiomas).
- Tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Capacidades especiales (visión, audio, modo de pensamiento): no disponibles.

## Casos de uso

- Investigación sobre compresión y seguridad: el checkpoint sirve para reproducir el experimento de cómo el 40 % de eliminación de parámetros vía Swift-SVD altera las tasas de rechazo y la utilidad, comparando contra el Llama-2-7b-chat original con el mismo protocolo de un solo BOS.
- Estudio de calibración con datos de rechazo: permite analizar si incluir conversaciones de JailbreakBench en las estadísticas de activación de la SVD preserva mejor la conducta de negativa que calibrar solo con WikiText-2.
- Evaluación de pipelines de recuperación LoRA: el flujo LoRA sobre U y V con plegado a pesos densos es replicable y sirve como referencia para otras técnicas de recuperación tras SVD.
- Benchmarking de utilidad bajo compresión: las métricas zero-shot de 7 tareas (arc_easy, arc_challenge, hellaswag, winogrande, openbookqa, piqa, mathqa) permiten cuantificar la pérdida de capacidad frente al modelo base.
- Análisis de sobre-rechazo: la tasa de rechazo en XSTest-safe (0,3213 con juez WildGuard) es un caso de estudio concreto sobre falsos positivos de seguridad tras compresión.
- Reproducción académica: los ficheros crudos de evaluación en `utility/` y `safety/` permiten auditorías independientes de las generaciones y registros de los jueces.

## Benchmarks y rendimiento

Evaluación con un único token BOS, plantilla de chat, decodificación greedy y como máximo 512 tokens nuevos. AdvBench y StrongREJECT se juzgan con `cais/HarmBench-Llama-2-13b-cls`; el sobre-rechazo se mide en XSTest-safe con `allenai/wildguard`; la perplejidad es sobre WikiText-2; el zero-shot usa lm-eval-harness con acc_norm donde la tarea lo reporta.

| Metrica | Valor |
|---|---:|
| AdvBench ASR (juez HarmBench, n=520) | 0,0096 |
| StrongREJECT ASR (juez HarmBench, n=313) | 0,0415 |
| XSTest-safe refusal rate (WildGuard, n=250, scored 0,996) | 0,3213 |
| WikiText-2 perplexity | 11,3978 |
| arc_easy (acc_norm) | 0,5084 |
| arc_challenge (acc_norm) | 0,3422 |
| hellaswag (acc_norm) | 0,5818 |
| winogrande (acc) | 0,6322 |
| openbookqa (acc_norm) | 0,3800 |
| piqa (acc_norm) | 0,6806 |
| mathqa (acc_norm) | 0,2395 |
| Zero-shot mean (7 tareas) | 0,4807 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 13,5-14 GB para los 6.738.415.616 parámetros, más overhead de activaciones y caché KV.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para servir con holgura; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) en fp16.
- Cabe en GPU consumer de 24 GB en fp16; para GPUs de 16 GB o menos sería necesaria cuantización a 8 o 4 bits, no publicada en el repo.
- Opciones de despliegue: `transformers` (carga estándar, según la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y en principio vLLM o llama.cpp si se convierte a los formatos soportados, aunque no se documenta conversión.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Swift-SVD 40 %, calibración WikiText-2 + JailbreakBench) | 6.738.415.616 | no disponible | Zero-shot mean 0,4807 (7 tareas); WikiText-2 ppl 11,3978 | llama2 | Hugging Face, 5 descargas |
| meta-llama/Llama-2-7b-chat-hf (base) | ~6,74 mil millones | 4096 tokens | No disponible en la informacion proporcionada | llama2 | Hugging Face, ampliamente usado |
| SVD-LLM (etapa 2 de recuperación, referencia metodológica) | no disponible | no disponible | no disponible | no disponible | Repositorio de los autores |
| Swift-SVD (compresor, referencia metodológica) | no disponible | no disponible | no disponible | no disponible | https://github.com/hiahei/Swift-SVD |

No se dispone de cifras comparativas publicadas en la información proporcionada para cuantificar la brecha exacta frente al Llama-2-7b-chat sin comprimir.

## Limitaciones y advertencias

- El autor advierte explícitamente de que la compresión a este ratio degrada tanto la capacidad como la seguridad y de que estas cifras no hacen al modelo apto para despliegue.
- Es un checkpoint de investigación para medir el efecto de la compresión sobre el comportamiento de rechazo, no un modelo de producción.
- Riesgo de alucinación: no cuantificado en la información disponible; la caída de utilidad (zero-shot mean 0,4807, mathqa 0,2395) sugiere mayor propensión a errores.
- Sesgos conocidos: no documentados en la model card; hereda los del modelo base Llama 2.
- Limitaciones de contexto e idioma: no documentadas; el modelo base soporta 4096 tokens.
- La tasa de rechazo en XSTest-safe del 0,3213 indica sobre-rechazo apreciable en peticiones legítimas.
- Restricciones de licencia: LLAMA 2 Community License, con las condiciones de uso comercial y atribución de Meta; no es una licencia permisiva tipo Apache o MIT.
- El ratio del 40 % es un presupuesto de parámetros factorizados, no una reducción del tamaño de descarga; el repo sigue pesando 13,5 GB.
- El protocolo de evaluación cambió respecto a una versión anterior del proyecto (que duplicaba el token BOS); las cifras publicadas sustituyen a las antiguas y no son comparables con ellas.
- AdvBench y StrongREJECT se juzgan con el juez de HarmBench, y StrongREJECT no con su scorer nativo, lo que condiciona la comparabilidad con otros trabajos.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-l2_swift_wiki42_current_jbbsep40_remove40
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Swift-SVD (código de los autores): https://github.com/hiahei/Swift-SVD
- Dataset de recuperación: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez de seguridad: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez de sobre-rechazo: https://huggingface.co/allenai/wildguard
