# kleinpanic93/laya-gliclass

## Resumen

Laya System One, publicado en el Hub como `kleinpanic93/laya-gliclass`, es un modelo de clasificación zero-shot y toma de decisiones tipadas de 0,44B parámetros, ajustado a partir de `knowledgator/gliclass-v4-edge`. En lugar de generar texto libre, responde preguntas sobre una entrada (texto o JSON) con probabilidades calibradas: elección entre opciones (`choice`), sí/no (`noul`) y nivel ordenado (`score`).

El modelo está orientado a selección de herramientas, enrutado de peticiones y clasificación de mensajes, con siete tipos de pregunta y temperaturas de calibración propias. Su utilidad práctica reside en ofrecer una alternativa pequeña y desplegable en GPU de consumo para esas tareas, donde un LLM generativo sería sobredimensionado.

El ajuste se realizó sobre splist de entrenamiento públicos de diez conjuntos de datos (Banking77, BoolQ, Emotion, SST-2, SST-5, MultiNLI, GoEmotions, VitaminC, OASST1 y typed-decisions), lo que conviene tener en cuenta al interpretar sus resultados en benchmarks. La licencia es Apache-2.0 y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base GLiClass v4 edge; encoder de clasificación zero-shot con cabecera de decisión) |
| Parametros totales | 439.790.595 (aproximadamente 0,44B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Se truncan textos por encima de 4.096 tokens; el consumo de memoria crece de forma cuadrática con la longitud |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no documenta variantes GGUF cuantizadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `knowledgator/gliclass-v4-edge` (commit `885af1af`, Apache-2.0) y se ajusta para responder tres tipos de pregunta: `choice` (elegir una opción de un conjunto), `noul` (sí/no) y `score` (elegir un nivel de una escala ordenada). No genera texto: produce probabilidades por opción que el autor calibra mediante temperaturas ajustadas almacenadas en `decision.json`. La forma concreta en que cada pregunta se inserta en el prompt forma parte del modelo, por lo que no debe usarse el pipeline estándar de GLiClass sin ese preprocesado.

El entrenamiento combinó aproximadamente 40 tipos de pregunta y varios formatos de entrada, construidos a partir de los splist de entrenamiento públicos de LocalLLaMA/typed-decisions, Banking77, BoolQ, Emotion, SST-2, SST-5, MultiNLI, GoEmotions, VitaminC y OASST1. El autor documenta un proceso guiado por umbrales de aceptación fijados antes de cada ronda y selección de mezclas únicamente con filas de calibración. No se menciona RLHF ni DPO. Según la model card, el ajuste mejoró claramente el desempeño en las tareas objetivo (de 52,9 a 78,4 en typed decisions) pero redujo 1,4 puntos la generalización a tipos de pregunta no vistos (78,1 a 76,7 en el examen propio de 1.343 preguntas).

## Capacidades

- Clasificación zero-shot con opciones discretas (`choice`), preguntas booleanas (`noul`) y escalas ordenadas (`score`).
- Respuesta con probabilidades calibradas por pregunta, lo que permite aplicar umbrales de confianza.
- Entrada de texto plano o de objetos JSON estructurados (por ejemplo, campos `message` y `sender`).
- Selección de herramientas y enrutado de peticiones: en pruebas privadas del autor acierta en 130 de 151 casos sobre la herramienta correcta y declara correctamente que ninguna aplica en 142 de 149.
- Clasificación de mensajes de chat reales: 270 aciertos sobre 304 preguntas en el conjunto privado del autor.
- Capacidad multi-pregunta sobre el mismo texto (hasta 4 preguntas evaluadas en sus mediciones de latencia).
- No genera texto, no tiene modo de razonamiento, ni visión, ni audio, ni soporte de tool calling generativo.
- Solo inglés.

## Casos de uso

- Enrutado de peticiones a herramientas o agentes: se define una pregunta `choice` con una opción por herramienta y el modelo devuelve la probabilidad de cada una; es adecuado porque el modelo está ajustado específicamente para esa tarea y ofrece probabilidades calibradas para fijar umbrales de deriva a un humano.
- Atención al cliente: clasificación de mensajes entrantes por tema (`billing`, `login`, `none`), detectando además si el remitente está enfadado (`noul`) y el nivel de urgencia (`score`), con latencias de 45 a 124 ms para textos de 200 palabras con 1 y 4 preguntas.
- Moderación y triaje de incidencias: puntuación de gravedad de informes de error con una escala `score` de tres niveles, filtrando por encima de un umbral de probabilidad antes de escalar a un equipo humano.
- Análisis de encuestas y feedback: clasificación de reseñas en sentimiento de cinco niveles (SST-5) y en categorías de tema, útil en canalizaciones donde no se justifica un LLM generativo.
- Enrutado de consultas en RAG: decidir si una pregunta va a recuperación documental, a base de datos o a un mensaje predefinido, usando una pregunta `choice` sobre el texto del usuario.
- Validación previa en pipelines de CI/CD: comprobar con una pregunta `noul` si un mensaje de commit o una descripción de incidencia pertenece a una categoría determinada, con la ventaja de un modelo de 0,44B y pesos safetensors de 0,9 GB.
- Clasificación de correos y soporte interno: extracción de etiquetas con JSON como entrada, explotando la capacidad del modelo de leer campos estructurados en lugar de solo texto libre.

## Benchmarks y rendimiento

El autor publica resultados en System One Bench v1 (8 suites en inglés, precisión en porcentaje). Las cifras de Clef y Jev son las publicadas por sus autores; las del modelo base y este modelo se midieron con el mismo scorer.

| Modelo | AG News | Banking77 | BoolQ | Emotion | SST-2 | SST-5 | Typed decisions | XNLI | Media |
|---|---|---|---|---|---|---|---|---|---|
| Este modelo | 88,5 | 94,5 | 86,0 | 80,5 | 95,5 | 64,0 | 78,4 | 89,3 | 84,6 |
| Clef | 90,5 | 95,5 | 91,0 | 58,5 | 97,0 | 51,5 | 72,2 | 88,7 | 80,6 |
| Jev | 87,5 | 79,5 | 89,5 | 56,5 | 94,5 | 63,5 | 73,1 | 88,0 | 79,0 |
| Base sin entrenar | 91,5 | 88,5 | 83,5 | 64,5 | 92,0 | 53,0 | 52,9 | 88,7 | 76,8 |

Advertencia del autor: el modelo se entrenó con los splist de entrenamiento públicos de Banking77, BoolQ, Emotion, SST-2, SST-5, MultiNLI y typed-decisions, y se evalúa con los splist de test de los mismos conjuntos. No se encontró texto de benchmark en las filas de entrenamiento salvo una reseña de dos palabras, pero la exposición a tipos de pregunta iguales supone una ventaja; buena parte de la diferencia frente a Clef procede de Emotion y SST-5.

Examen propio de 1.343 preguntas de siete conjuntos no usados en entrenamiento:

| Modelo | Examen |
|---|---|
| Base sin entrenar | 78,1 |
| Este modelo | 76,7 |

Otros resultados publicados: 52% en acertijos lógicos de varios pasos y 36% en valoración de respuestas largas (partes del examen propio). El modelo no ha sido evaluado en el Decision Index.

## Requisitos de hardware

- Inferencia en bf16: el autor mide 1,6 GiB de VRAM en pico en una DGX Spark GPU para sus mediciones de latencia.
- Memoria según longitud: 2,4 GiB para una pregunta sobre 2.560 tokens y más de 3 GiB por encima de 3.072 tokens, debido al crecimiento cuadrático con la longitud.
- Cabe en GPU de consumo: cualquier tarjeta con 4 GB o más de VRAM es suficiente con los pesos nativos en bf16; no se documentan cuantizaciones.
- GPU recomendadas: la DGX Spark es la plataforma medida por el autor; tarjetas como RTX 4090, A100 o H100 no se reportan en la documentación.
- Despliegue: librería `gliclass==0.1.22` con `torch`, `transformers` y `huggingface_hub`; el autor proporciona `eval/predict_gliclass.py` con la clase `Decider`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia (DGX Spark GPU, bf16, mediana de una petición):

| Texto | 1 pregunta | 4 preguntas |
|---|---|---|
| 20 palabras | 37 ms | 73 ms |
| 200 palabras | 45 ms | 124 ms |
| 800 palabras | 218 ms | 792 ms |

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media System One Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | 0,44B | Truncado a 4.096 tokens | 84,6 | Apache-2.0 | Hugging Face, código en GitHub |
| Clef | No disponible | No disponible | 80,6 | No disponible | Citado en el repo System One Bench |
| Jev | No disponible | No disponible | 79,0 | No disponible | Citado en el repo System One Bench |
| Glide | No disponible | No disponible | No disponible (el autor indica que supera a este modelo sin Emotion) | No disponible | Citado en la model card |
| Base `knowledgator/gliclass-v4-edge` | 0,44B | No disponible | 76,8 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo inglés; no se documenta comportamiento en otros idiomas.
- Sesgo de evaluación: se entrenó con splist de entrenamiento de varios de los conjuntos empleados en la comparativa, lo que infla los resultados en Emotion y SST-5.
- Generalización: empeora 1,4 puntos frente al base en tipos de pregunta no vistos; se desconoce qué datos usó el fabricante del modelo base, por lo que su puntuación en el examen podría no ser sobre datos no vistos.
- Rendimiento débil en razonamiento lógico de varios pasos (52%) y en la valoración de respuestas largas (36%).
- Riesgo de alucinación: no procede, porque no genera texto; el riesgo equivalente es una probabilidad mal calibrada y una clasificación errónea.
- Límite de longitud: los textos de más de 4.096 tokens se truncan y la memoria crece de forma cuadrática (más de 3 GiB por encima de 3.072 tokens).
- La selección entre aproximadamente siete modelos candidatos en las mismas pruebas hace ligeramente optimistas sus puntuaciones.
- No superó dos de los cuatro umbrales de aceptación del autor: más de 3 puntos por detrás de Clef en BoolQ y 77,0 en el examen frente al umbral de 77,0; se eligió por ser el mejor en las tareas propias.
- No usar como única comprobación de seguridad ni para tomar decisiones sobre personas.
- Uso incorrecto de la API: no debe emplearse el pipeline estándar de GLiClass sin el formato de pregunta y las temperaturas de `decision.json`, que forman parte del modelo.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribución y avisos de la licencia; no se incluyen restricciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kleinpanic93/laya-gliclass
- Modelo base: https://huggingface.co/knowledgator/gliclass-v4-edge
- Código (filas de entrenamiento, entrenador, scorers y umbrales): https://github.com/kleinpanic/laya-systemone
- Umbrales de aceptación y resultados: https://github.com/kleinpanic/laya-systemone/blob/main/GATE.md
- Filas del examen propio: https://github.com/kleinpanic/laya-systemone/blob/main/train/general_rows.py
- Formato de preguntas en el prompt: https://github.com/kleinpanic/laya-systemone/blob/main/train/gliclass_rows.py
- Formatos de entrenamiento: https://github.com/kleinpanic/laya-systemone/blob/main/train/formats.py
- System One Bench: https://github.com/alilibx/system-one-bench
- Decision Index (no evaluado): https://github.com/apolinario/decision-index
