# FINAL-Bench/Darwin-27B-ZTC

## Resumen

Darwin-27B-ZTC es un modelo de clasificación probabilística desarrollado por FINAL-Bench (con autoría conjunta de VIDRAFT) que se presenta como un "motor de decisiones sin tokens" (zero-token decision engine). En lugar de generar texto, el modelo recibe un estado (por ejemplo, el contenido de un ticket de soporte) y un conjunto de preguntas tipadas, y devuelve una distribución de probabilidad completa sobre las opciones de cada pregunta en un único forward pass. No emite ningún token: la salida es directamente una distribución calibrada.

El modelo se construye sobre el backbone FINAL-Bench/Darwin-27B-RSI, un transformer de la familia Qwen3.5 (tag `qwen3_5_text`), con 25.624.600.064 parámetros en BF16 y un tamaño de repositorio de 51,3 GB. Sobre ese backbone se añade una cabeza de lectura (readout head) que mapea el estado oculto final a una puntuación por opción, seguida de un softmax con temperatura escalar ajustada. El modelo soporta tres tipos de pregunta: `noul` (sí/no), `choice` (una entre N etiquetas) y `score` (rúbrica ordenada).

Su relevancia actual reside en que propone un paradigma alternativo a la generación autoregresiva para tareas de decisión y clasificación: una sola pasada, salida probabilística calibrada y sin coste de decodificación. Está publicado bajo licencia Apache 2.0, con soporte únicamente en inglés y orientado a evaluación y experimentación (tags `eval-results`, `endpoints_compatible`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5, tag `qwen3_5_text`) con cabeza de lectura de decisión (readout head) y softmax calibrado por temperatura |
| Parámetros totales | 25.624.600.064 (≈25,6 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (los pesos se distribuyen en BF16; existe una build separada "POCKET" en GGUF de otro modelo de la familia, no de este) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), con `readout.safetensors` separado para la cabeza de decisión y `decision_config.json` para códigos de opción y temperatura |

## Arquitectura y entrenamiento

El modelo es un transformer denso (no MoE) que reutiliza el backbone Darwin-27B-RSI, entrenado a peso completo como motor de decisión. La innovación principal no está en el backbone sino en el mecanismo de lectura: las opciones de cada pregunta se listan en el prompt con códigos cortos, y una cabeza de lectura mapea el estado oculto final de un único forward pass a una puntuación por opción. Un softmax sobre esas puntuaciones produce la distribución, y un escalar de temperatura ajustado calibra la salida. Cada pregunta se responde en una pasada independiente, sin generación de tokens.

El entrenamiento utiliza únicamente los splits públicos de entrenamiento y desarrollo de benchmarks de decisión públicos; según la model card, no se empleó ningún split de test de ningún benchmark para entrenar. No se detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; esa información no está disponible. El modelo se distribuye con el código de inferencia del proyecto autojev (MIT) adaptado para backbone de solo texto, y requiere torch, transformers (con soporte Qwen3.5), safetensors y pillow.

## Capacidades

- Clasificación probabilística tipada: devuelve una distribución de probabilidad sobre las opciones de preguntas `noul` (sí/no), `choice` (una entre N) y `score` (rúbrica ordenada).
- Decisiones sin generación de tokens: una sola pasada por pregunta, sin decodificación autoregresiva.
- Descripciones de opción como parte de la entrada: cada opción puede llevar una descripción escrita que el modelo incorpora al cálculo.
- Calibración de probabilidades mediante temperatura escalar ajustada.
- Procesamiento por lotes: el servidor agrupa preguntas de peticiones concurrentes.
- Interfaz compatible con la forma de petición `POST /v1/systemone` (estado + preguntas tipadas).
- Solo inglés: no se declara soporte multilingüe.
- No se declaran capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Triaje de tickets de soporte: dado el texto de un ticket como estado y una pregunta `choice` con opciones como reembolsar, escalar a facturación o cerrar, el modelo devuelve la distribución de probabilidad sobre cada acción, lo que permite enrutar automáticamente con umbrales de confianza.
- Moderación de contenido con rúbrica: usando preguntas `score`, se puede pedir una valoración ordenada (por ejemplo, gravedad de una infracción) y obtener una distribución calibrada que facilite políticas de decisión graduadas.
- Verificación de hechos binaria: con preguntas `noul`, el modelo responde sí/no sobre si una afirmación está respaldada por un estado dado, útil en pipelines de control de calidad de datos.
- Enrutamiento de consultas en atención al cliente: clasificar una consulta entrante entre departamentos o intenciones mediante preguntas `choice`, aprovechando la salida probabilística para derivar a un humano cuando la confianza es baja.
- Etiquetado asistido en anotación de datasets: el modelo genera distribuciones por opción que sirven como preetiquetas para revisión humana, con métricas de calibración (Brier, KL) para monitorizar la calidad.
- Evaluación de decisiones en sistemas de benchmark: al aceptar el formato de Typed Decisions y devolver distribuciones completas, se puede integrar directamente en arneses de evaluación de motores de decisión sin postprocesar texto generado.
- Filtrado previo en pipelines RAG: dado un contexto recuperado, decidir con `noul` si el contexto es suficiente para responder antes de invocar un modelo generativo, ahorrando coste de decodificación.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split `test` de LocalLLaMA/typed-decisions (400 casos, 2.000 decisiones, zero-shot, una petición por caso con las cinco preguntas juntas):

| Métrica | Darwin-27B-ZTC |
|---|---|
| Accuracy ↑ | 0,743 |
| KL respecto al gold ↓ | 0,204 |
| Brier ↓ | 0,097 |

Desglose por tipo de pregunta:

| Tipo de pregunta | Decisiones | Accuracy |
|---|---|---|
| `noul` (sí/no) | 600 | 0,845 |
| `choice` | 600 | 0,732 |
| `score` (rúbrica) | 800 | 0,675 |

Notas de fiabilidad reportadas por el autor: dos ejecuciones del test dieron accuracy 0,741 y 0,743; las cifras de la tabla corresponden a la segunda ejecución (noul 507/600, choice 439/600, score 540/800, total 1.486/2.000). Las dos ejecuciones difieren en 14 de 2.000 decisiones (intervalo bootstrap del 95 %: -0,002 a +0,006). El scorer del autor reproduce la referencia Uniform del README del benchmark (KL 0,444; Brier 0,238). No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K ni GPQA de este modelo concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 54 GB en BF16, según la model card (pesos de 51,3 GB más overhead de activaciones y código).
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU que sumen al menos 54 GB. Una RTX 4090 (24 GB) no es suficiente en BF16.
- GPU de consumo: no cabe en ninguna GPU de consumo actual en BF16; no se documentan cuantizaciones (GGUF, AWQ, GPTQ) para este modelo que permitan reducirlo.
- Opciones de despliegue: el repositorio incluye código de inferencia propio en `autojev/` (basado en torch y transformers con soporte Qwen3.5). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El autor menciona que el servidor agrupa preguntas de peticiones concurrentes, pero no publica cifras de latencia ni de peticiones por segundo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (motores de decisión sin generación de tokens) en la información proporcionada. Como referencia de backbone, se puede comparar con modelos densos de ~27B de la familia Qwen3.5, pero no se han publicado sus resultados en Typed Decisions en esta información.

| Modelo | Parámetros | Contexto | Typed Decisions (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darwin-27B-ZTC | 25,6 B | No disponible | 0,743 | Apache 2.0 | Hugging Face |
| Darwin-27B-RSI (backbone) | 25,6 B (aprox.) | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de ~27B tipo Qwen3.5 | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo inglés: el modelo declara únicamente el idioma `en`; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- No es un modelo generativo: no produce texto, por lo que no sirve para tareas de generación, resumen o diálogo; su uso está restringido a preguntas tipadas con opciones predefinidas.
- Riesgo de calibración deficiente fuera de distribución: la temperatura de calibración se ajustó con datos de benchmarks públicos; en dominios muy distintos la distribución puede estar mal calibrada.
- Dependencia del formato de entrada: las opciones deben listarse con códigos cortos y descripciones; un formato incorrecto puede degradar la salida sin error explícito.
- Ruido entre ejecuciones: el propio autor documenta variaciones de hasta 14 decisiones sobre 2.000 entre ejecuciones, atribuidas al batching de peticiones concurrentes; decisiones casi empatadas pueden cambiar.
- Riesgo de sesgo: no se documenta análisis de sesgos; al entrenarse con benchmarks públicos de decisión, puede heredar sesgos de esos datasets.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el código de inferencia `autojev/` es MIT con su propio aviso de copyright; conviene revisar ambas licencias.
- Requisitos de hardware elevados: ~54 GB en BF16 impiden su despliegue en GPU de consumo y encarecen la inferencia frente a clasificadores más pequeños.
- Madurez: el modelo tiene 145 descargas y 40 likes en el momento de la consulta; es un artefacto de evaluación más que un componente de producción consolidado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-27B-ZTC
- Backbone Darwin-27B-RSI: https://huggingface.co/FINAL-Bench/Darwin-27B-RSI
- Build POCKET de otro modelo de la familia (Darwin-35B-ZTC-ColdWeight): https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight
- Modelo Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- Dataset Typed Decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Código autojev: https://github.com/denis-pplx/autojev
