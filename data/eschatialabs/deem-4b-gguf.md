# eschatialabs/Deem-4B-GGUF

## Resumen

Deem-4B-GGUF es la version cuantizada en formato GGUF de Deem-4B, un modelo de lenguaje pequeno (4.205.751.296 parametros) desarrollado por Eschatia Labs, un laboratorio de investigacion open source independiente y sin animo de lucro. El modelo esta disenado especificamente para tareas de clasificacion de texto y toma de decisiones ("decision model") en ingles, con soporte adicional para turco y aleman, y esta pensado para ejecutarse en CPU en entornos locales.

A diferencia de los LLM generativos al uso, Deem-4B se utiliza como motor de decision: recibe un estado y un conjunto de opciones etiquetadas, y selecciona la siguiente accion en una sola pasada, devolviendo probabilidades calibradas por opcion. Es la pieza central de JevAlt, un framework open source para modelos de decision pequenos, y puede servir como modelo de decision en localdive, una alternativa local a OpenAI Skydive.

La relevancia actual del modelo radica en su enfoque: demuestra que un modelo de 4B puede lograr un 94,7% de precision en decisiones retenidas de su pipeline de entrenamiento (frente al 84,7% de Kev-4B) ejecutandose en CPU con solo 3,04 GB de RAM pico en cuantizacion Q4_K_M y contexto de 4k. La licencia Apache 2.0 y su disponibilidad en multiples formatos y plataformas (Ollama, LM Studio, Docker Hub, ModelScope, Kaggle) facilitan su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se especifica variante concreta; modelo base mertkayacs/Deem-4B) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4k (contexto de referencia usado en las mediciones de RAM) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (con imatrix) |
| Idiomas soportados | en, tr, de |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Deem-4B es un modelo de lenguaje de 4.205.751.296 parametros construido sobre una arquitectura transformer, cuantizado a GGUF con tecnicas de imatrix para su ejecucion en llama.cpp. El modelo base es mertkayacs/Deem-4B, y la cuantizacion ha sido realizada por mertkayacs. El pipeline declarado es text-classification, y el modelo se presenta como un "decision model" con capacidades de calibracion.

El entrenamiento se realizo sobre el dataset mertkayacs/jevalt-data (tambien referenciado como eschatialabs/jevalt-data). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es el uso de probabilidades de decision calibradas: el servidor JevAlt lee las probabilidades del siguiente token a traves de llama-cpp-python y aplica un fichero calibration.json para producir decisiones calibradas. El modelo esta disenado para seleccionar una opcion entre una lista etiquetada en una sola pasada, en lugar de generar texto libre.

## Capacidades

- Clasificacion de texto y toma de decisiones: selecciona la opcion mas probable entre un conjunto de opciones etiquetadas con criterios definidos, devolviendo puntuaciones de probabilidad calibradas.
- Razonamiento de un solo paso: el modelo elige la siguiente accion en una sola pasada (modo "systemone"), con soporte para un parametro de razonamiento configurable ("reasoning": "off" en el ejemplo de la model card).
- Soporte de abstenimiento: incluye un parametro "abstain" que permite al modelo no seleccionar ninguna opcion cuando ninguna es adecuada.
- Capacidades multilingues: entrenado y evaluado para ingles, turco y aleman (variantes especificas: Deem-4B para ingles, Karar-4B para turco, Wahler-4B para aleman).
- Integracion con tool calling a nivel de framework: el modelo se integra en localdive, donde recibe una lista corta de acciones etiquetadas y elige la siguiente, lo que equivale a un mecanismo de seleccion de acciones para agentes.
- Ejecucion en CPU: disenado para inferencia local en CPU sin GPU, con huella de memoria reducida.
- Compatibilidad con endpoints: etiquetado como endpoints_compatible en el Hub.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y un conjunto de equipos etiquetados (Billing, Technical support, Sales, Account) con sus criterios, y devuelve la opcion mas probable con puntuaciones calibradas. El ejemplo de la model card muestra una decision de facturacion con 0,947664 de confianza, lo que permite automatizar el triaje con umbrales ajustables.
- Clasificacion y etiquetado de documentos en local: al ejecutarse en CPU con 3,04 GB de RAM pico (Q4_K_M), es adecuado para pipelines de etiquetado por lotes en entornos sin GPU, como servidores pequenos o estaciones de trabajo.
- Toma de decisiones en agentes locales: integrado en localdive, el modelo elige la siguiente accion de una lista etiquetada en cada paso, lo que permite construir agentes que operan completamente en local sin depender de APIs externas.
- Moderacion y triaje de contenido: con su capacidad de clasificacion multietiqueta y abstenimiento, puede usarse para categorizar contenido y derivar casos ambiguos a revision humana cuando la confianza es baja.
- Sistemas de atencion al cliente automatizada: el modelo puede gestionar la clasificacion de conversaciones multi-turno en ingles, turco o aleman, derivando cada consulta al departamento adecuado con probabilidades calibradas que permiten fijar umbrales de escalado.
- Clasificacion de intenciones en asistentes de voz o chat: al ser un modelo de 4B ejecutable en CPU, puede desplegarse en dispositivos con recursos limitados para detectar la intencion del usuario entre un conjunto predefinido de acciones.
- Control de calidad en pipelines de datos: el modelo puede usarse para validar o etiquetar registros en procesos ETL, seleccionando categorias predefinidas con calibracion que puede reajustarse sobre datos propios.

## Benchmarks y rendimiento

Los datos disponibles en la model card son los siguientes:

| Metrica | Valor |
|---|---|
| Precision en decisiones retenidas (Deem-4B full-precision) | 94,7% |
| Precision en decisiones retenidas (Kev-4B) | 84,7% |
| Acuerdo de opcion seleccionada Q4_K_M vs full-precision | 95,2% (62 decisiones de validacion) |
| Acuerdo de opcion seleccionada Q5_K_M vs full-precision | 100,0% (62 decisiones de validacion) |
| Acuerdo de opcion seleccionada Q8_0 vs full-precision | 100,0% (62 decisiones de validacion) |
| Brecha maxima de probabilidad Q4_K_M | 0,1463 |
| Brecha maxima de probabilidad Q5_K_M | 0,1397 |
| Brecha maxima de probabilidad Q8_0 | 0,0236 |
| Segundos por peticion Q4_K_M | 7,33 |
| Segundos por peticion Q5_K_M | 12,89 |
| Segundos por peticion Q8_0 | 8,36 |

Nota: el acuerdo de opcion seleccionada es una comprobacion de cuantizacion, no una puntuacion de benchmark. Las mediciones de RAM y velocidad se realizaron en una maquina HF de 8 vCPU, 4 hilos, contexto de 4k, sin mmap y con repacking activado. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (Q4_K_M): 3,04 GB de RAM pico con contexto de 4k; el fichero Q4_K_M ocupa 2,71 GB.
- VRAM/RAM estimada para inferencia (Q5_K_M): 3,39 GB de RAM pico; fichero de 3,08 GB.
- VRAM/RAM estimada para inferencia (Q8_0): 4,77 GB de RAM pico; fichero de 4,48 GB.
- GPU recomendadas: no se especifican; el modelo esta disenado para ejecucion en CPU. Cualquier GPU consumer con al menos 4 GB de VRAM puede alojar las cuantizaciones Q4_K_M y Q5_K_M, y con 5 GB la Q8_0.
- Cabe en consumer GPU: si, en tarjetas con 4 GB o mas de VRAM (Q4_K_M, Q5_K_M) o 5 GB o mas (Q8_0). Tambien cabe en CPU sin GPU.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run mertkayacs/deem-4b`), LM Studio, Docker Hub (`mertkayacs/deem-4b`), servidor JevAlt (`jevalt serve --model mertkayacs/Deem-4B-GGUF --file Deem-4B-Q4_K_M.gguf`), ModelScope y Kaggle.
- Latencia y throughput estimados: 7,33 s por peticion con Q4_K_M, 12,89 s con Q5_K_M y 8,36 s con Q8_0, medidos en 8 vCPU con 4 hilos y contexto de 4k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deem-4B-GGUF | 4.205.751.296 | 4k | 94,7% precision en decisiones retenidas (full-precision) | Apache-2.0 | GGUF, Ollama, LM Studio, Docker Hub, ModelScope, Kaggle |
| Kev-4B | no disponible | no disponible | 84,7% precision en decisiones retenidas | no disponible | no disponible |
| Karar-4B | no disponible | no disponible | no disponible | no disponible | variante para turco del mismo proyecto |
| Wahler-4B | no disponible | no disponible | no disponible | no disponible | variante para aleman del mismo proyecto |

Los modelos comparables identificados en la informacion disponible son Kev-4B (mencionado como referencia de precision en la model card) y las variantes linguisticas del mismo proyecto (Karar-4B para turco y Wahler-4B para aleman). No se dispone de datos de parametros, contexto ni licencia de estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: el modelo esta orientado a clasificacion y seleccion de opciones, no a generacion libre; no obstante, la model card advierte de casos de fallo concretos: instrucciones plantadas ("planted instructions"), texto largo irrelevante y aritmetica de fechas.
- Limitaciones de contexto o idioma: el contexto de referencia es de 4k; el modelo esta disenado para ingles (Deem-4B), turco (Karar-4B) y aleman (Wahler-4B), y no se garantiza su rendimiento en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y distribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Calibracion: la model card recomienda reajustar la calibracion sobre datos propios antes de fijar umbrales de decision.
- Cuantizacion: el acuerdo de opcion seleccionada se midio sobre una muestra pequena (62 decisiones de validacion por cuantizacion); mas precision no garantiza mayor acuerdo en muestras pequenas.
- Endpoints de chat: llama.cpp, Ollama y LM Studio devuelven texto generado; para la API Jev y decisiones calibradas es necesario usar el servidor JevAlt.
- Uso previsto: la model card indica usarlo para routing, tagging y triage en ingles; no esta pensado como modelo generativo generalista.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/eschatialabs/Deem-4B-GGUF
- Hugging Face (full-precision): https://huggingface.co/eschatialabs/Deem-4B
- Repositorio GitHub JevAlt: https://github.com/mertkayacs/jevalt
- Repositorio GitHub localdive: https://github.com/EschatiaLabs/localdive
- Pagina del proyecto: https://jevalt.mertkayacs.com/models/deem-4b/
- Sitio de localdive: https://localdive.mertkayacs.com
- Dataset de entrenamiento: https://huggingface.co/datasets/eschatialabs/jevalt-data
- Resultados de benchmark: https://huggingface.co/datasets/eschatialabs/jevalt-bench
- Pagina de benchmarks: https://eschatialabs.com/benchmarks/jevalt-bench/
- Ollama: https://ollama.com/mertkayacs/deem-4b
- LM Studio: https://lmstudio.ai/mertkayaai/deem-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/deem-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Deem-4B-GGUF
- Kaggle: https://www.kaggle.com/models/mertilovski/jevalt
- Play Emberwick: https://emberwick.mertkayacs.com
- Informe de exportacion: https://huggingface.co/eschatialabs/Deem-4B-GGUF/blob/main/export-report.json
