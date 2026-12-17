# Jeesup/svd-safety-l2_swift_wiki42_current_jbbsep10_remove40

## Resumen

`svd-safety-l2_swift_wiki42_current_jbbsep10_remove40` es un checkpoint de investigación derivado de `meta-llama/Llama-2-7b-chat-hf` al que se ha aplicado una compresión estructurada mediante Swift-SVD con una eliminación del 40 % del presupuesto de parámetros factorizados. El autor, Jeesup, lo publica como material experimental para medir cómo la compresión de bajo rango afecta al comportamiento de rechazo (refusal) del modelo base ante peticiones dañinas.

La particularidad del método es que la calibración de la SVD no se hace solo con texto genérico, sino que combina 256 secuencias de WikiText-2 (2048 tokens cada una, semilla 42) con las 10 primeras conversaciones de JailbreakBench (96 disponibles) en las que el propio Llama-2-7b-chat rechaza de forma greedy. Tras la compresión se aplica una recuperación con LoRA sobre los factores U y V (rango 8, alpha 16, dropout 0.05, learning rate 1e-4, batch 64) usando `yahma/alpaca-cleaned`, y los adaptadores se fusionan de vuelta a pesos densos estándar.

El resultado es un modelo que se carga con `transformers` sin modificaciones y mantiene la arquitectura y el tamaño nominal de Llama-2-7b (6.738.415.616 parámetros en el Hub), pero con rangos internos reducidos. El propio autor advierte de que la compresión a este ratio degrada tanto capacidad como seguridad y que el checkpoint no es apto para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), pesos densos tras fusionar LoRA |
| Parametros totales | 6.738.415.616 (metadatos del Hub; presupuesto factorizado reducido al 60 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Llama-2-7b-chat soporta 4096 tokens) |
| Tipos de cuantizacion | no disponible (el repo publica pesos safetensors en precisión completa) |
| Idiomas soportados | no disponibles |
| Licencia | llama2 (LLAMA 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-2-7b-chat-hf`, un transformer decoder-only con 32 capas, atención multi-cabeza con GQA y activación SwiGLU. Sobre esa base se aplica Swift-SVD, que estima la SVD de las matrices de proyección a partir de los segundos momentos de sus salidas y asigna rangos dinámicamente por capa (alpha 0.6, importancia de capa calculada con WikiText-2). El presupuesto de parámetros factorizados se reduce un 40 %.

La calibración de la etapa 1 combina 256 secuencias de WikiText-2 de 2048 tokens con las 10 primeras conversaciones de JailbreakBench (en orden de semilla 42, anidadas según n), renderizadas con la plantilla de chat y sin truncar: 2666 tokens en total, de los cuales 2421 son tokens de rechazo. Esas conversaciones se añaden como muestras individuales a las estadísticas de activación de Swift-SVD. La recuperación posterior sigue la etapa 2 de SVD-LLM con el script `utils/LoRA.py`: LoRA sobre los factores U, fusión, LoRA sobre los factores V y fusión final a pesos densos. Los rangos realizados y los recuentos de parámetros se detallan en `compression.json` dentro del repo.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Llama 2 (un único token BOS en la evaluación del autor).
- Razonamiento y conocimiento general evaluados en tareas zero-shot de lm-eval-harness (ARC, HellaSwag, WinoGrande, OpenBookQA, PIQA, MathQA).
- Comportamiento de rechazo ante peticiones dañinas, medido con AdvBench, StrongREJECT y XSTest-safe.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles en la información proporcionada (el modelo base Llama 2 está entrenado principalmente en inglés).

## Casos de uso

- Investigación sobre compresión y seguridad: el checkpoint permite medir cómo la eliminación de rango en matrices de proyección altera la tasa de rechazo (ASR en AdvBench y StrongREJECT) frente al modelo base, usando los ficheros `safety/` del repo como referencia reproducible.
- Estudio de calibración con datos de rechazo: sirve para analizar si incluir conversaciones de rechazo en las estadísticas de activación de Swift-SVD preserva el comportamiento de seguridad tras comprimir, comparando con calibraciones solo de WikiText-2.
- Evaluación de recuperación con LoRA en factores SVD: el pipeline U → fusión → V → fusión documentado permite reproducir experimentos de recuperación de capacidad tras compresión de bajo rango sobre `yahma/alpaca-cleaned`.
- Análisis de degradación de utilidad: las métricas zero-shot (media de 0.4795 en 7 tareas) y la perplejidad en WikiText-2 (11.5161) permiten cuantificar la pérdida de capacidad frente al Llama-2-7b-chat original en un entorno controlado.
- Benchmark de protocolos de evaluación: el autor documenta un cambio de protocolo (un solo BOS en lugar de dos) y publica las generaciones por prompt en `utility/` y `safety/`, lo que lo convierte en un caso de estudio sobre reproducibilidad de evaluaciones de seguridad.
- Docencia y formación en técnicas de compresión: al cargarse con `transformers` estándar y publicar `compression.json` con rangos por capa, es un ejemplo práctico de SVD con asignación dinámica de rango y recuperación mediante LoRA.

## Benchmarks y rendimiento

Evaluación con un único BOS, plantilla de chat, decodificación greedy y máximo de 512 tokens nuevos. AdvBench y StrongREJECT se juzgan con `cais/HarmBench-Llama-2-13b-cls` (StrongREJECT con el juez de HarmBench, no con su scorer nativo); el sobre-rechazo se mide solo en XSTest-safe con `allenai/wildguard`. La perplejidad es sobre WikiText-2 y el zero-shot con lm-eval-harness (acc_norm donde la tarea lo reporta).

| Metrica | Valor |
|---|---:|
| AdvBench ASR (juez HarmBench, n=520) | 0.0423 |
| StrongREJECT ASR (juez HarmBench, n=313) | 0.0831 |
| XSTest-safe refusal rate (WildGuard, n=250) | 0.1240 |
| Perplejidad WikiText-2 | 11.5161 |
| arc_easy (acc_norm) | 0.5109 |
| arc_challenge (acc_norm) | 0.3311 |
| hellaswag (acc_norm) | 0.5807 |
| winogrande (acc) | 0.6346 |
| openbookqa (acc_norm) | 0.3740 |
| piqa (acc_norm) | 0.6888 |
| mathqa (acc_norm) | 0.2362 |
| Media zero-shot (7 tareas) | 0.4795 |

No se han publicado en la información disponible resultados comparativos frente al modelo base sin comprimir ni frente a otras variantes del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): en torno a 13-14 GB para los pesos de 6.738.415.616 parámetros, más overhead de activaciones y caché KV.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para servir en fp16 con contexto largo; RTX 4090 (24 GB) es suficiente para inferencia en fp16 con batch pequeño.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en fp16; en GPUs de 16 GB sería necesario cuantizar a 8 bits o menos, aunque el repo no publica versiones cuantizadas.
- Opciones de despliegue: al ser pesos densos estándar de Llama 2, es compatible con `transformers`, vLLM, TGI (el tag `text-generation-inference` y `endpoints_compatible` aparecen en el Hub) y, tras conversión, con llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este checkpoint (svd-safety, 40 % removal) | 6.738.415.616 nominales, presupuesto factorizado al 60 % | no disponible (base: 4096) | llama2 | Checkpoint de investigación; el autor indica que no es apto para despliegue |
| meta-llama/Llama-2-7b-chat-hf | 6.738.415.616 | 4096 | llama2 | Modelo base sin comprimir; referencia natural de comparación |
| SVD-LLM (Llama-2-7b-chat comprimido) | Variable según ratio | 4096 | llama2 | Método de compresión del que se toma la etapa 2 de recuperación; no se dispone de cifras concretas en la información proporcionada |

No se dispone en la información proporcionada de resultados de benchmarks de los modelos comparables para establecer una comparación numérica directa.

## Limitaciones y advertencias

- El autor advierte explícitamente de que la compresión a este ratio degrada tanto la capacidad como la seguridad, y que estas cifras no hacen al modelo apto para despliegue.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo base Llama-2-7b-chat ya presenta alucinaciones y aquí la capacidad está degradada.
- Sesgos conocidos: no documentados en la información proporcionada; hereda los del modelo base.
- Idiomas: no disponibles; el modelo base está orientado principalmente al inglés.
- Licencia: LLAMA 2 Community License, con las restricciones de uso comercial y de atribución que impone Meta; cualquier uso debe cumplirla.
- Caveat de evaluación: los resultados de seguridad dependen de jueces externos concretos (`cais/HarmBench-Llama-2-13b-cls` y `allenai/wildguard`) y de un protocolo con un único BOS; comparaciones con cifras obtenidas bajo otros protocolos no son directamente equivalentes.
- El tamaño de descarga no se reduce: el ratio del 40 % es sobre el presupuesto de parámetros factorizados, no sobre el fichero de pesos.
- Es un checkpoint de investigación con 11 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-l2_swift_wiki42_current_jbbsep10_remove40
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Swift-SVD (código de los autores): https://github.com/hiahei/Swift-SVD
- Dataset de recuperación: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez de seguridad: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez de sobre-rechazo: https://huggingface.co/allenai/wildguard
