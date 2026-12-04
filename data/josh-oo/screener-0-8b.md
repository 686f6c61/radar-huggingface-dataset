# josh-oo/screener-0.8B

## Resumen

El screener-0.8B es un adaptador LoRA sobre el modelo base OmniJev/OneJev-0.8B, un modelo de decisión de 0,8 mil millones de parámetros derivado de la familia Qwen3.5. Lo desarrolla el usuario josh-oo y su propósito es muy concreto: el cribado de títulos y abstracts en revisiones sistemáticas. Dado el criterio de selección de una revisión y un registro bibliográfico (título y abstract), el modelo devuelve una probabilidad de inclusión P(include) que permite ordenar todos los registros de una revisión.

El modelo no es un generador de texto de propósito general, sino un clasificador binario de decisión entrenado en dos etapas sobre datos de Cochrane y del corpus CLEF TAR 2019. Su relevancia radica en que automatiza la fase de cribado, tradicionalmente la más costosa en tiempo de una revisión sistemática, con métricas de recuperación temprana (WSS@95%) por encima del 78% a nivel de abstract.

El adaptador se publica con licencia Apache 2.0 y está pensado para servirse con vLLM o PyTorch, siempre sobre la revisión exacta del modelo base indicada por el autor. No funciona sobre el Qwen3.5-0.8B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r 16, alpha 16, dropout 0, todas las proyecciones lineales) sobre transformer decoder-only (base OneJev-0.8B, derivado de Qwen3.5) |
| Parametros totales | 0,8 mil millones en el modelo base; el adaptador LoRA anade un subconjunto no cuantificado en la ficha |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la validacion se hizo en fp32 para el readout y bfloat16 para el base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16, sin dropout, aplicado a todas las proyecciones lineales del modelo base OneJev-0.8B, que a su vez es un modelo de decisión construido sobre Qwen3.5. El entrenamiento se realizó en dos etapas con el mismo adaptador: la primera sobre 4.980 revisiones Cochrane (criterios, estudios incluidos como etiqueta 1 y artículos similares de PubMed como etiqueta 0), con 166.609 filas, una época, learning rate 1e-4, warmup del 3% y decaimiento coseno. La segunda etapa continuó el adaptador sobre 71 revisiones del conjunto de desarrollo DTA de CLEF TAR 2019 (incluidos a nivel de abstract más un excluido por revisión), con 14.238 filas, una época, learning rate 1e-4 y warmup del 10%.

La función de pérdida combina entropía cruzada con el Brier score sobre las dos respuestas (sí/no) del modelo base. El adaptador reportado corresponde a la semilla 1 de 3 (no seleccionada; el artículo reporta la media de las tres semillas). No se utilizó ninguna etiqueta de las revisiones de evaluación. El modelo requiere el formato de prompt por slots de OneJev: la revisión como estado y el registro como pregunta de tipo `noul`, con la instrucción de inclusión seguida del registro en JSON indentado. P(include) se obtiene del softmax sobre los logits de las letras de opción A (sí) y B (no) en el último token.

## Capacidades

- Clasificación binaria de inclusión (P(include)) de un registro bibliográfico dado un criterio de selección de revisión sistemática.
- Ranking de conjuntos de registros por probabilidad de inclusión, orientado a cribado asistido.
- Manejo de registros con título y abstract, o solo título cuando no hay abstract.
- Decisión calibrada mediante pérdida combinada de entropía cruzada y Brier score.
- Integración con el ecosistema PEFT y transformers para carga del adaptador.
- Servido mediante vLLM o PyTorch con el adaptador sin fusionar.
- No soporta generación libre, tool calling, agentes ni capacidades multimodales; es un modelo de decisión especializado.

## Casos de uso

- Cribado de títulos y abstracts en revisiones sistemáticas: el modelo ordena los registros de una revisión por P(include), de modo que los revisores humanos priorizan los candidatos con mayor probabilidad y reducen el volumen de lectura manual.
- Revisiones sistemáticas vivas: al actualizarse periódicamente las búsquedas bibliográficas, el adaptador permite reclasificar los nuevos registros contra los criterios ya definidos sin reentrenar.
- Triaje en revisiones con miles de registros: con WSS@95% del 78,2% a nivel de abstract, el modelo permite alcanzar el 95% de los estudios relevantes revisando aproximadamente una quinta parte del corpus.
- Validación de criterios de selección: comparar la distribución de P(include) sobre un conjunto de calibración ayuda a detectar criterios ambiguos o demasiado amplios antes de iniciar el cribado.
- Investigación metodológica en automatización de revisiones: el adaptador y sus métricas de validación sirven como línea base reproducible sobre CLEF TAR 2019 para comparar nuevas estrategias de cribado.
- Docencia y formación en síntesis de evidencia: permite ilustrar el funcionamiento del cribado asistido por IA con un modelo pequeño y desplegable en hardware modesto.
- Integración en pipelines de revisión: el formato de prompt por slots y la salida probabilística facilitan su incorporación en flujos automatizados que alimentan una interfaz de revisión.

## Benchmarks y rendimiento

Validación sobre 17 revisiones del conjunto Intervention val de CLEF TAR 2019 (media macro, en %):

| Etiquetas | MAP | WSS@95% | TNR@95% |
|---|---|---|---|
| Nivel de abstract | 60,1 | 78,2 | 87,0 |
| Nivel de contenido | 58,0 | 83,1 | 90,6 |

Los resultados de test se remiten al artículo, no incluido en la información disponible. No se han publicado en la información disponible comparaciones con otros modelos en la misma tabla.

## Requisitos de hardware

- El modelo base tiene 0,8 mil millones de parámetros; en bfloat16 ocupa aproximadamente 1,6 GB de pesos, más el adaptador LoRA (repo de 0,1 GB).
- Cabe holgadamente en GPUs de consumo: RTX 3060 de 12 GB, RTX 4060 Ti, RTX 4090, así como en GPUs de datacenter A100 y H100 para despliegues por lotes.
- La validación se realizó con el adaptador sin fusionar en PyTorch y readout en fp32; para producción se recomienda vLLM, que el código del artículo utiliza para el servido.
- También puede servirse con transformers + PEFT cargando el adaptador sobre la revisión exacta del modelo base.
- No se dispone de datos de latencia ni throughput en la información proporcionada; por el tamaño del modelo, la inferencia por registro es de milisegundos en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| screener-0.8B | 0,8B (base) + LoRA | no disponible | Cribado de revisiones sistematicas | Apache 2.0 | Hugging Face (repo privado segun el autor hasta publicacion) |
| OneJev-0.8B | 0,8B | no disponible | Modelo de decision general | no disponible | Hugging Face |
| Qwen3.5-0.8B | 0,8B | no disponible | Generacion de texto | no disponible | Hugging Face |

No se dispone en la información proporcionada de otros adaptadores de cribado comparables con métricas sobre CLEF TAR 2019.

## Limitaciones y advertencias

- El adaptador solo funciona sobre la revisión `c02e305b430b56c1e82f9675ba8c293a22646891` de OmniJev/OneJev-0.8B; no es compatible con Qwen/Qwen3.5-0.8B.
- Requiere el formato de prompt por slots de OneJev; un formato distinto invalida las probabilidades.
- Es un clasificador de decisión, no un generador: no debe usarse para redactar texto ni para responder preguntas abiertas.
- Los resultados reportados corresponden a una sola semilla (la 1 de 3); el artículo reporta la media de tres semillas, por lo que el rendimiento real puede diferir ligeramente.
- El entrenamiento se apoya en datos Cochrane y CLEF TAR 2019; el rendimiento puede degradarse en dominios o criterios de selección alejados de esa distribución.
- Riesgo de sesgo heredado del modelo base y de los corpus de entrenamiento; no se documentan evaluaciones de sesgo en la información disponible.
- El autor indica que el repositorio permanece privado hasta la finalización de la revisión del artículo; verificar disponibilidad y estado antes de usarlo en producción.
- No se documentan idiomas soportados; la mayor parte de los datos de entrenamiento es en inglés, por lo que el uso en castellano no está validado.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y de evaluación en producción exige validación local antes de desplegarlo en flujos reales de revisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/josh-oo/screener-0.8B
- Modelo base: https://huggingface.co/OmniJev/OneJev-0.8B
- Repositorio de OneJev: https://github.com/OmniJev/OneJev
- CLEF TAR 2019: no disponible en la información proporcionada
- Artículo asociado: no disponible en la información proporcionada
