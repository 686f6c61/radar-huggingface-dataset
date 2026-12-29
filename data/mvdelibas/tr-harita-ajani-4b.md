# mvdelibas/tr-harita-ajani-4b

## Resumen

tr-harita-ajani-4b es un modelo de lenguaje especializado en turco, desarrollado por mvdelibas, que traduce peticiones en lenguaje natural sobre capas de datos geográficos (GIS) en secuencias de llamadas a herramientas (tool use) que ejecuta código Python adyacente. El modelo no calcula los resultados por sí mismo: elige qué herramienta ejecutar y con qué parámetros, y la lógica de cálculo (operaciones espaciales, agregaciones, widgets de visualización) recae en el código que lo acompaña.

Se trata de un ajuste LoRA sobre Qwen/Qwen3-4B-Instruct-2507 (4.022.468.096 parámetros totales según los metadatos del Hub), distribuido como GGUF Q4_K_M de 2,5 GB y diseñado para funcionar sin conexión. Su interés práctico radica en que cubre un nicho muy concreto (agentes GIS en turco con llamadas a herramientas y generación de widgets) con un modelo pequeño que cabe en una GPU de portátil de 4 GB.

El autor lo presenta explícitamente como una versión preliminar: en un conjunto de 100 peticiones difíciles el modelo acierta 57 sin supervisión, cifra que sube a 71 cuando se añade una indicación explícita de tipo de acción. No es un modelo para dejar sin supervisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B-Instruct-2507), ajuste LoRA |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue usa `-c 8192` |
| Tipos de cuantizacion | GGUF Q4_K_M (archivo publicado de 2,5 GB) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de unos 4.000 millones de parámetros, y se ajusta mediante LoRA para una tarea de agente con herramientas. El conjunto de entrenamiento consta de 5.212 conversaciones sintéticas: las instrucciones en lenguaje natural fueron generadas por modelos abiertos (gemma-4-31b, DeepSeek-V4.1-Flash, Qwen3.8-Flash-Next) y cada paso se ejecutó contra herramientas reales con verificación del resultado.

Las capas de datos empleadas combinan conjuntos ficticios, datos abiertos y servicios de mapas públicos con licencias abiertas. Los datos descargados no se redistribuyen en el repositorio. El conjunto de evaluación de Konya (portal de datos abiertos de la municipalidad, CC BY 4.0) se usó solo para medición. No se documenta en la información disponible si hubo fases de RLHF o DPO posteriores al ajuste supervisado.

Una particularidad relevante del diseño es que el modelo no es autosuficiente en materia de calidad de datos: en la evaluación, no resolvió ninguno de los 8 casos con datos defectuosos. El autor atribuye el fallo a ejemplos de entrenamiento en los que, en parte de los casos corruptos, se mostraron datos limpios al modelo. Por eso la distribución incluye dos comprobaciones independientes del modelo: una "puerta de datos" que valida capas antes del cálculo (coordenadas latitud/longitud intercambiadas, coordenadas sin grados, más del 20 % de valores vacíos, caracteres turcos corruptos, unidades distintas) y una comprobación numérica que busca cada cifra de la respuesta en los resultados de las herramientas y devuelve la consulta al modelo una vez si no la encuentra.

## Capacidades

- Generación de texto conversacional en turco orientada a la planificación de acciones.
- Selección y encadenamiento de hasta 12 herramientas fijas de un catálogo cerrado (capas, operaciones espaciales, proximidad, agregaciones, widgets).
- Razonamiento multi-paso: descompone una petición compleja en llamadas sucesivas a herramientas y usa la salida de cada una como entrada de la siguiente.
- Generación de especificaciones de widget (JSON con `specVersion`, `source`, `view` y definición Vega-Lite) para insertar gráficos sobre capas de datos.
- Rechazo explícito de operaciones no soportadas (por ejemplo, borrado de capas), con mensaje de error en turco.
- Ejecución totalmente offline con el archivo GGUF servido por `llama-server` o LM Studio.
- No se documenta soporte multimodal (visión, audio) ni capacidades multilingües más allá del turco.

## Casos de uso

- Consultas de proximidad sobre datos municipales: el modelo encadena una llamada de corrección de coordenadas y otra de cercanía a un radio dado (por ejemplo, 1.000 m) y devuelve el recuento, como en el ejemplo "cuántas estaciones de bicicleta hay a menos de 1 km de un punto de reparación". Es adecuado porque el catálogo de herramientas fijas encaja con este tipo de preguntas repetitivas y la puerta de datos protege frente a archivos mal formados.
- Generación de widgets de visualización para cuadros de mando: a partir de "añade un gráfico de barras con el número de estaciones por barrio", produce una especificación Vega-Lite insertable en una interfaz. El cálculo agregado lo hace el código Python, lo que evita errores numéricos del modelo.
- Asistente de análisis exploratorio de datos GIS para técnicos no programadores: traduce peticiones en turco a operaciones sobre capas (total de superficie de parques, número de farmacias, agrupaciones por barrio) sin que el usuario escriba código.
- Integración en herramientas de escritorio o cuadros de mando sin conexión: al ser un GGUF Q4_K_M de 2,5 GB, puede embeberse en un equipo de campo o en una red aislada y operar con `llama-server` o LM Studio (`--adres http://localhost:1234/v1`).
- Validación previa de calidad de capas en pipelines de ingesta: la puerta de datos que acompaña al modelo detecta coordenadas invertidas o en grados, valores vacíos en exceso y caracteres corruptos antes de cualquier cálculo, lo que sirve como filtro de entrada en flujos de datos abiertos.
- Pruebas de concepto de agentes con tool calling en un idioma de recursos reducidos: el modelo sirve como punto de partida para medir y depurar agentes en turco con un coste muy bajo de hardware.
- Automatización de informes periódicos sobre un catálogo de capas estable: cuando las preguntas y el catálogo son fijos, la tasa de acierto de 46/58 con puerta de datos permite automatizar consultas acotadas siempre que se revise el resultado con la comprobación numérica.

## Benchmarks y rendimiento

El autor publica sus propias mediciones en la model card. La primera tabla corresponde al modelo completo entrenado, sin las comprobaciones independientes:

| Conjunto | Preguntas | tr-harita-ajani-4b | gemma-4-31b | Regla simple |
|---|---|---|---|---|
| Peticiones de widget y mapa escritas a mano | 100 | 57 | 11 | 9 |
| Las mismas peticiones con nota "(añadir como widget)" o "(aplicar en el mapa)" | 100 | 71 | 12 | 9 |

La segunda tabla corresponde al archivo GGUF Q4_K_M en un conjunto multi-paso de 58 preguntas (26 de instituciones no vistas en entrenamiento y 32 de datos abiertos de Konya):

| Metrica | Solo modelo | Con puerta de datos |
|---|---|---|
| Correctas | 41 / 58 | 46 / 58 |
| Correctas en las 8 preguntas con datos defectuosos | 0 / 8 | 5 / 8 |
| Correctas en las 50 preguntas con datos correctos | 41 / 50 | 41 / 50 |

En las 32 preguntas de Konya sin supervisión, tr-harita-ajani-4b obtiene 21 y gemma-4-31b obtiene 19. La comprobación numérica marcó 3 de las 12 respuestas incorrectas restantes tras la puerta de datos, sin falsos positivos sobre las 46 correctas; en esos tres casos el modelo repitió la cifra errónea al volver a preguntarle, de modo que la comprobación mejora la detección del error, no la tasa de acierto.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 2,5 GB, por lo que se necesita algo más de esa cifra para pesos y caché KV; no se publica un cálculo detallado.
- GPU recomendadas: el autor reporta una petición en 5-10 segundos sobre una GPU de portátil de 4 GB. No se publican mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo, incluida una de portátil con 4 GB de VRAM.
- Opciones de despliegue: `llama-server` (ejemplo con `-c 8192 --port 8080`), LM Studio (`--adres http://localhost:1234/v1`) y cualquier cliente compatible con la API de endpoints; no se documentan vLLM, TGI ni Ollama.
- Latencia: 5-10 segundos por petición en GPU de portátil de 4 GB; el tiempo en CPU no fue medido por el autor.
- El flujo de ejecución requiere además ejecutar el código Python adjunto (`kod`, con su `requirements.txt`), que implementa la puerta de datos y la comprobación numérica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el banco del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tr-harita-ajani-4b | 4.022.468.096 | No disponible (ejemplo con 8192) | 57/100 (widget y mapa); 46/58 con puerta de datos | Apache-2.0 | Hugging Face, GGUF |
| gemma-4-31b | No disponible | No disponible | 11/100 sin nota; 12/100 con nota; 19/32 en Konya | No disponible en la información | Usado por el autor como referencia, sin ajuste a la tarea |
| Modelo base Qwen/Qwen3-4B-Instruct-2507 | No disponible en la información | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Regla simple (línea base del autor) | No aplica | No aplica | 9/100 en ambos conjuntos | No aplica | Implementación del autor |

La comparación con gemma-4-31b no es homogénea: el autor señala que gemma no fue entrenado para esta tarea y por eso responde de forma débil en los dos conjuntos de widget y mapa; la diferencia se reduce mucho en las preguntas de Konya sin supervisión (21 frente a 19). No se dispone de otros modelos de agentes GIS en turco con los que comparar.

## Limitaciones y advertencias

- Es una versión preliminar: en el conjunto de 100 peticiones difíciles solo acierta 57 sin indicación explícita y 71 con ella. No debe dejarse sin supervisión.
- El modelo no detecta datos defectuosos por sí mismo (0/8 en las preguntas con datos corruptos); la puerta de datos y la comprobación numérica son necesarias y el autor recomienda no desactivarlas.
- La muestra de datos defectuosos es muy pequeña (8 preguntas) y parte de los casos de coordenadas invertidas de Konya ya se conocían al escribir la puerta, por lo que el 5/8 puede ser optimista. Los tres fallos restantes consisten en una conversión de coordenadas innecesaria, confusión entre dos capas y transcripción errónea de una media.
- Pide aclaraciones de forma innecesaria: en 9 de las 100 peticiones difíciles pregunta por algo que podía resolver, y en 15 hace algo distinto de añadir el widget solicitado.
- Transcribe mal números decimales: en un caso el resultado de la herramienta era 183,17 y el modelo escribió 179,24. La comprobación numérica avisa, pero la cifra final debe leerse del resultado de la herramienta.
- En resultados agrupados, la frase de respuesta llega como una lista en bruto.
- Solo cubre turco, con 12 herramientas fijas y un prompt fijo; si se cambia el prompt los resultados se degradan.
- Las distancias son en línea recta (haversine) y las líneas y áreas se miden mediante un único punto representativo.
- Las preguntas de entrada deben referirse a CSV con columnas `enlem` y `boylam`.
- Riesgo de alucinación numérica inherente al modelo; la comprobación de cifras mitiga la presentación de números inexistentes, no los errores de elección de herramienta.
- No se documentan sesgos específicos del modelo; al derivar de Qwen3-4B y entrenarse con datos sintéticos turcos, puede heredar los sesgos del modelo base y de los generadores de instrucciones.
- Licencia Apache-2.0, compatible con uso comercial; los datos descargados de servicios de mapas no se incluyen y habría que verificar sus propias licencias si se reutilizan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mvdelibas/tr-harita-ajani-4b
- Código, prompt, esquemas y comprobaciones: https://huggingface.co/mvdelibas/tr-harita-ajani-4b/tree/main/kod
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Portal de datos abiertos de Konya (usado en la evaluación): no disponible (el autor cita Konya Büyükşehir Belediyesi Açık Veri Portalı, CC BY 4.0, sin enlace en la información proporcionada)
