# mertkayacs/Wahler-4B-GGUF

## Resumen

Wähler-4B-GGUF es la versión cuantizada en formato GGUF de Wähler-4B, un modelo de lenguaje alemán de 4.205.751.296 parámetros diseñado específicamente para tareas de decisión y clasificación de texto en local. Lo desarrolla Eschatia Labs (publicado bajo el usuario mertkayacs), un laboratorio de investigación open source independiente y sin ánimo de lucro, como parte de la familia JevAlt de modelos de decisión para inglés (Deem-4B), turco (Karar-4B) y alemán (Wähler-4B).

A diferencia de un LLM conversacional generalista, Wähler-4B está orientado a un caso de uso muy concreto: recibir un estado (por ejemplo, un ticket de soporte) junto con un conjunto de opciones etiquetadas y elegir la siguiente acción o categoría en una sola pasada. El modelo expone probabilidades por opción, que el servidor JevAlt calibra mediante un fichero `calibration.json` para obtener decisiones fiables. Es relevante ahora porque permite ejecutar enrutamiento, etiquetado y triaje en CPU sin depender de APIs externas, con un consumo de memoria de unos 3 GB en cuantización Q4_K_M y contexto de 4k.

La versión GGUF está pensada para llama.cpp, Ollama, LM Studio y el servidor propio de JevAlt, y mantiene una alta concordancia con el modelo de precisión completa: el 97,5% de las decisiones seleccionadas coinciden en la cuantización Q4_K_M sobre una muestra de validación de 40 casos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, inferido por el formato GGUF y el tamaño) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 4k (contexto de referencia usado en las mediciones de RAM) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (con imatrix) |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de detalles publicados sobre la arquitectura interna del modelo base más allá de que es un transformer de aproximadamente 4.200 millones de parámetros, cuantizado a GGUF con matrices de importancia (imatrix). El modelo base es `mertkayacs/Wahler-4B`, a su vez derivado de `eschatialabs/Wahler-4B`, y la versión GGUF ha sido cuantizada por mertkayacs.

El entrenamiento se realizó sobre el dataset `mertkayacs/jevalt-data` (también referenciado como `eschatialabs/jevalt-data`), orientado a decisiones etiquetadas en alemán. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable no está en la arquitectura sino en el pipeline de uso: el modelo se sirve a través de JevAlt, que lee las probabilidades del siguiente token correspondientes a las opciones etiquetadas y aplica una calibración externa (`calibration.json`) para producir decisiones con umbrales ajustables.

## Capacidades

- Clasificación de texto y toma de decisiones entre opciones etiquetadas (choice) en una sola pasada.
- Enrutamiento de tickets y triaje: asignación de un caso a un equipo o categoría.
- Etiquetado y tagging de contenido en alemán.
- Salida de probabilidades calibradas por opción mediante el servidor JevAlt.
- Modo de razonamiento opcional (`reasoning`: on/off en la API) y opción de abstención (`abstain`).
- Soporte de preguntas de tipo elección con criterios definidos por el usuario.
- Capacidad multilingüe limitada a alemán e inglés.
- Integración con llama.cpp, Ollama y LM Studio para generación de texto; la API de decisión calibrada requiere el servidor JevAlt.
- No se documentan capacidades de visión, audio ni tool calling clásico.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y una lista de equipos (Abrechnung, Technischer Support, Vertrieb, Konto) y devuelve la opción más probable con su probabilidad; el ejemplo de la model card muestra una asignación a Abrechnung con 0,917556 de confianza, adecuado para triaje automático en atención al cliente en alemán.
- Clasificación de correos entrantes: etiquetado de mensajes en categorías predefinidas para alimentar bandejas compartidas o flujos de CRM, aprovechando la salida calibrada para fijar umbrales de revisión humana.
- Moderación y etiquetado de contenido: asignación de categorías a publicaciones o comentarios en alemán en una sola pasada, con la opción de abstención cuando la confianza es baja.
- Agente local de decisiones en localdive: Wähler-4B actúa como modelo de decisión que elige la siguiente acción etiquetada en cada paso de un flujo agéntico completamente local, sin llamadas a APIs externas.
- Automatización de back-office: clasificación de documentos o solicitudes en categorías operativas (facturación, incidencias, ventas) ejecutándose en CPU en equipos sin GPU.
- Filtrado previo en pipelines de datos: separación de registros por etiqueta antes de enviarlos a modelos mayores, reduciendo coste computacional al resolver la decisión con un modelo de 4B en local.
- Despliegue en dispositivos con recursos limitados: con Q4_K_M y 3,03 GB de RAM pico a contexto de 4k, es viable en portátiles y servidores pequeños para tareas de clasificación continuada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision (modelo de precision completa, decisiones alemanas held-out) | 92,0% |
| Precision de Kev-4B (comparativa en la model card) | 81,1% |
| Concordancia de opcion seleccionada Q4_K_M vs precision completa | 97,5% |
| Concordancia de opcion seleccionada Q5_K_M vs precision completa | 95,0% |
| Concordancia de opcion seleccionada Q8_0 vs precision completa | 97,5% |
| Brecha maxima de probabilidad Q4_K_M | 0,3419 |
| Brecha maxima de probabilidad Q5_K_M | 0,1494 |
| Brecha maxima de probabilidad Q8_0 | 0,0315 |
| Segundos por peticion Q4_K_M | 10,03 |
| Segundos por peticion Q5_K_M | 17,33 |
| Segundos por peticion Q8_0 | 11,58 |
| RAM pico Q4_K_M (4k contexto) | 3,03 GB |
| RAM pico Q5_K_M (4k contexto) | 3,39 GB |
| RAM pico Q8_0 (4k contexto) | 4,76 GB |

Las mediciones de concordancia se realizaron sobre 40 decisiones de validación por cuantización y se describen en la model card como una comprobación de cuantización, no como una puntuación de benchmark. Las mediciones de RAM y velocidad se hicieron en una máquina de Hugging Face con 8 vCPU, 4 hilos, contexto de 4k, sin mmap y con repacking activado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 3,03 GB pico con Q4_K_M a 4k de contexto; 3,39 GB con Q5_K_M; 4,76 GB con Q8_0.
- GPU recomendadas: no se especifican en la información disponible; el modelo está optimizado para ejecución en CPU.
- Cabe en GPU de consumo: sí, por tamaño (Q4_K_M de 2,71 GB), aunque el diseño y las mediciones publicadas son para CPU.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run mertkayacs/wahler-4b`), LM Studio, Docker Hub (`mertkayacs/wahler-4b`) y el servidor JevAlt (`jevalt serve`).
- Latencia y throughput: 10,03 s por petición con Q4_K_M, 17,33 s con Q5_K_M y 11,58 s con Q8_0, medidos en 8 vCPU con 4 hilos y contexto de 4k.
- Ajuste de carga recomendado: sin mmap y con repacking activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (decisiones alemanas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wähler-4B-GGUF (Q4_K_M) | 4,2B | 4k | 97,5% de concordancia con precision completa (92,0% en precision completa) | Apache-2.0 | Hugging Face, Ollama, LM Studio, Docker Hub, ModelScope, Kaggle |
| Kev-4B | no disponible | no disponible | 81,1% | no disponible | no disponible |
| Deem-4B (ingles) | no disponible | no disponible | no disponible | no disponible | familia JevAlt |
| Karar-4B (turco) | no disponible | no disponible | no disponible | no disponible | familia JevAlt |

La model card solo ofrece comparación directa frente a Kev-4B (81,1% frente al 92,0% de Wähler-4B en precisión completa). Deem-4B y Karar-4B son los modelos hermanos de la familia JevAlt para inglés y turco respectivamente, pero no se publican sus métricas en la información disponible.

## Limitaciones y advertencias

- El modelo está especializado en clasificación y decisión, no en generación de texto abierta; los endpoints de chat de llama.cpp, Ollama y LM Studio devuelven texto generado, pero la API de decisión calibrada solo está disponible a través del servidor JevAlt.
- La calibración debe reajustarse con datos propios antes de fijar umbrales de decisión; la calibración incluida puede no transferirse a dominios distintos.
- La muestra de validación para las comprobaciones de cuantización es pequeña (40 decisiones por cuantización), y la propia model card advierte de que más precisión no garantiza mayor concordancia en muestras pequeñas.
- El soporte de idiomas se limita a alemán e inglés; no se documenta rendimiento en otros idiomas.
- El contexto de referencia es de 4k tokens; no se especifica si el modelo soporta ventanas mayores.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la información disponible, pero al ser un modelo de decisión, los errores se manifiestan como clasificaciones incorrectas o asignaciones de baja confianza.
- Licencia Apache-2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia en producción.
- El proyecto es de un laboratorio independiente sin ánimo de lucro con un historial corto (5 estrellas en GitHub, 640 descargas en Hugging Face a 15 de octubre de 2026 según la model card), lo que implica menor soporte y comunidad que modelos de grandes proveedores.
- Las métricas de rendimiento se midieron en CPU con 8 vCPU y 4 hilos; el rendimiento en otros entornos puede variar.

## Enlaces

- Hugging Face (versión GGUF): https://huggingface.co/mertkayacs/Wahler-4B-GGUF
- Modelo base de precisión completa: https://huggingface.co/eschatialabs/Wahler-4B
- Repositorio GitHub de JevAlt: https://github.com/mertkayacs/jevalt
- Página del proyecto: https://jevalt.mertkayacs.com/models/wahler-4b/
- Dataset de entrenamiento: https://huggingface.co/datasets/eschatialabs/jevalt-data
- Resultados de benchmark: https://huggingface.co/datasets/eschatialabs/jevalt-bench
- Página de benchmarks: https://eschatialabs.com/benchmarks/jevalt-bench/
- Ollama: https://ollama.com/mertkayacs/wahler-4b
- LM Studio: https://lmstudio.ai/mertkayaai/wahler-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/wahler-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Wahler-4B-GGUF
- Kaggle: https://www.kaggle.com/models/mertilovski/jevalt
- localdive: https://github.com/EschatiaLabs/localdive
- Sitio de localdive: https://localdive.mertkayacs.com
- Play Emberwick: https://emberwick.mertkayacs.com
- Informe de exportación (export-report.json): https://huggingface.co/eschatialabs/Wahler-4B-GGUF/blob/main/export-report.json
