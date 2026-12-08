# JohnWang10086/BM-OPL-GS1-2B

## Resumen

BM-OPL-GS1-2B es un adaptador PEFT (LoRA) sobre el modelo base bigai/GS1-2B (2.200 millones de parametros, licencia Apache-2.0), desarrollado por JohnWang10086. Su funcion no es generar texto, sino clasificar conversaciones de salud mental y lineas de ayuda (helplines) emitiendo probabilidades calibradas directamente para etiquetas clinicas en una sola pasada. Resuelve el problema de la evaluacion estructurada de riesgo clinico en transcriptos de consejeria, donde un modelo generativo convencional requeriria prompting complejo y produciria salidas no calibradas.

El modelo se enmarca en la linea BM-OPL (probablemente "Bayesian/Behavioural Model - Open Probabilistic Labels", segun los tags) y reutiliza codigo del repositorio github.com/ZeqiangWangAI/BM-OPL. Cubre 48 etiquetas supervisadas organizadas en areas como estado emocional del cliente, entorno familiar y social, y riesgo de suicidio, con tres tipos de salida: eleccion ternaria (Si / No / Informacion insuficiente), probabilidad continua (0%-100%) y escala ordinal de severidad.

Es relevante ahora porque propone un enfoque de clasificacion clinica calibrada y multilingue (en, zh, ko, ja, es) sobre un modelo pequeno de 2B, lo que lo hace desplegable en entornos con recursos limitados. No obstante, el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la model card esta parcialmente truncada, por lo que la madurez y validacion externa del modelo son limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer bigai/GS1-2B |
| Parametros totales | 2.200 millones (modelo base); el adaptador anade un subconjunto no especificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (~9,0 GB) y 8-bit (~4,8 GB) segun la model card; no se detallan otras |
| Idiomas soportados | Ingles, chino, coreano, japones, espanol |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); libreria peft |

## Arquitectura y entrenamiento

El modelo es un adaptador de bajo rango (LoRA) montado sobre bigai/GS1-2B, un transformer de 2.200 millones de parametros con licencia Apache-2.0. La innovacion principal no esta en la arquitectura del backbone, sino en la cabeza de clasificacion: el adaptador transforma el modelo generativo en un clasificador que emite probabilidades calibradas sobre etiquetas clinicas predefinidas en una unica pasada, sin generar texto libre. El tamano del repositorio (0,4 GB) es coherente con un adaptador PEFT y no con un modelo completo.

Segun la model card, las 48 etiquetas supervisadas se entrenaron sobre corpus anotados de consejeria y lineas de ayuda, incluyendo referencias a CBT-BENCH (subconjunto de distorsiones cognitivas), Psy-Insight (emociones finas), daicwoz, CrisisTextLine (CTL), el marco de cuatro familias de indicadores de riesgo de suicidio de UMD y PE-Therapy Simulation. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo admite ademas etiquetas personalizadas descritas en lenguaje natural en tiempo de inferencia, lo que sugiere un mecanismo de clasificacion zero-shot guiado por descripcion. La model card esta truncada a partir de la etiqueta 9, por lo que no se dispone del detalle completo de las 48 etiquetas.

## Capacidades

- Clasificacion clinica calibrada: emite probabilidades directas para etiquetas de salud mental en una sola pasada, sin generacion de texto.
- Tres tipos de salida: eleccion ternaria (Si / No / Informacion insuficiente) con probabilidades que suman 100%; probabilidad continua 0%-100% para conductas observables; y escala ordinal de severidad (por ejemplo 0-3 o 0-4).
- Deteccion de riesgo de suicidio: etiquetas de suicidalidad, escala D4 de riesgo de suicidio y cribado de suicidio por parte del consejero.
- Analisis de conducta del terapeuta: identificacion de preguntas abiertas frente a cerradas, consejos y senales de seguridad omitidas.
- Distorsiones cognitivas: clasificacion de los 10 tipos de distorsion cognitiva de tradicion Beck (CBT-BENCH).
- Emociones finas: 11 clases que incluyen emociones autoconscientes como culpa y verguenza.
- Etiquetas personalizadas: posibilidad de consultar etiquetas clinicas no incluidas en el catalogo mediante descripcion en lenguaje natural (ingles o chino).
- Multilingue: soporte declarado para ingles, chino, coreano, japones y espanol.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Triaje de lineas de ayuda: el modelo procesa el transcript de una conversacion y devuelve la probabilidad de suicidalidad y la severidad de riesgo, lo que permite priorizar casos en una cola de atencion humana con una unica pasada y salida calibrada.
- Supervision clinica automatizada: evalua la conducta del consejero (preguntas abiertas frente a cerradas, consejos dados, senales de seguridad omitidas) para generar informes de calidad de sesion sin revisar manualmente cada transcript.
- Investigacion en psicologia clinica: clasifica grandes volumenes de conversaciones anotadas con las 48 etiquetas supervisadas, facilitando estudios sobre distorsiones cognitivas y estados emocionales a escala.
- Deteccion de distorsiones cognitivas en terapia CBT: aplica la taxonomia CBT-BENCH sobre las intervenciones del cliente para apoyar la formulacion de caso y el seguimiento terapeutico.
- Analisis de temas y dominios de vida: etiqueta el tema principal de la sesion (depresion, relaciones, autolesion, etc.) a partir de taxonomias convergentes de varios corpus, util para agregacion de metricas de servicio.
- Clasificacion multilingue de crisis: al cubrir en, zh, ko, ja y es, permite procesar conversaciones de lineas de ayuda en cinco idiomas con el mismo modelo y esquema de etiquetas.
- Etiquetado zero-shot de nuevas variables: un equipo de investigacion puede definir una etiqueta clinica personalizada mediante descripcion en lenguaje natural y obtener probabilidades sin reentrenar el adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye un ejemplo ilustrativo de inferencia (por ejemplo, suicidalidad `Yes: 91% | No: 2% | Not enough info: 7%`), pero se trata de una demostracion cualitativa, no de una evaluacion comparativa sobre conjuntos de test.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9,0 GB en BF16 y 4,8 GB en 8-bit, segun la model card.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabe en GPUs de consumo con al menos 12 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) en 8-bit, y en RTX 4090 o superiores en BF16; para despliegue en servidor, A100 o H100 son adecuadas pero sobredimensionadas para 2,2B.
- Cabe en GPU de consumo: si, en 8-bit en tarjetas de 8-12 GB; en BF16 requiere al menos 12 GB.
- Opciones de despliegue: al ser un adaptador PEFT sobre un transformer, puede servirse con vLLM, TGI o transformers + peft; llama.cpp y Ollama requeririan conversion a GGUF, no documentada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BM-OPL-GS1-2B | 2,2B (base) + adaptador | No disponible | Clasificacion clinica calibrada | Apache-2.0 | Hugging Face (0 descargas) |
| bigai/GS1-2B (modelo base) | 2,2B | No disponible | Generacion de texto | Apache-2.0 | Hugging Face |
| Clasificadores clinicos especializados (p. ej. MentalBERT) | ~110M | 512 tokens | Clasificacion de texto en salud mental | Variable | Hugging Face |

La comparacion con alternativas especificas de clasificacion clinica calibrada no esta disponible en la informacion proporcionada. Frente a clasificadores BERT pequenos, BM-OPL-GS1-2B ofrece mayor capacidad de contexto y salida probabilistica multi-etiqueta, a costa de un mayor requisito de VRAM.

## Limitaciones y advertencias

- Modelo con 0 descargas y 0 likes: no hay evidencia de validacion externa ni de uso en produccion.
- La model card esta truncada a partir de la etiqueta 9, por lo que el catalogo completo de 48 etiquetas no es verificable en la informacion disponible.
- Riesgo de alucinacion en las probabilidades: al ser un adaptador sobre un modelo generativo, las salidas calibradas no han sido auditadas con metricas de calibracion publicas (ECE, Brier) en la informacion disponible.
- Uso clinico: no debe emplearse como sustituto del juicio profesional; cualquier aplicacion en triaje o cribado requiere supervision humana y validacion regulatoria.
- Sesgos: no documentados; los corpus de entrenamiento (lineas de ayuda en ingles y chino principalmente) pueden introducir sesgos culturales y linguisticos, especialmente en espanol, coreano y japones.
- Longitud de contexto no especificada: limita el diseno de pipelines con conversaciones largas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base bigai/GS1-2B debe verificarse por separado.
- Idiomas: el espanol figura entre los soportados, pero no se detalla el volumen de datos de entrenamiento por idioma.

## Enlaces

- Hugging Face: https://huggingface.co/JohnWang10086/BM-OPL-GS1-2B
- Modelo base: https://huggingface.co/bigai/GS1-2B
- Repositorio de codigo BM-OPL: https://github.com/ZeqiangWangAI/BM-OPL
