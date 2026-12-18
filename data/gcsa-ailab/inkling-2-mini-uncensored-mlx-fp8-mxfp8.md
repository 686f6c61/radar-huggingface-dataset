# GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-fp8-mxfp8

## Resumen

Inkling-2-Mini-Uncensored-MLX-fp8-mxfp8 es una variante cuantizada y con comportamiento de rechazo modificado del modelo multimodal Inkling-2-Mini, desarrollado originalmente por Thinking Machines. El modelo base es un vision-language de proposito general orientado a chat multilingue, asistencia de codigo, respuestas basadas en recuperacion y uso de herramientas, capaz de procesar imagenes y texto de forma conjunta. Esta version concreta la publica el usuario GCSA-AiLab en formato MLX con cuantizacion fp8-mxfp8, pensada para ejecutarse en hardware de Apple.

La arquitectura del modelo base es un MoE disperso de 26,4B parametros totales que enruta a 8 de 128 expertos por capa, activando 3,4B parametros por token (5,4B contando los pases repetidos). Emplea atencion local y global, y las 12 capas centrales de sus 24 capas de decoder se ejecutan tres veces con pesos compartidos, lo que da 48 aplicaciones de capa por token. La ventana de contexto llega hasta 1.048.576 tokens.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un MoE multimodal de contexto muy largo, una cuantizacion mixta fp8-mxfp8 para MLX y una modificacion del comportamiento de rechazo (etiquetada como "uncensored" y asociada a la tecnica abliterix). Todo ello bajo licencia Apache-2.0, lo que facilita su inspeccion y reutilizacion, aunque con advertencias claras sobre seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso multimodal (vision-language) con atencion local y global; 24 capas de decoder, 12 centrales repetidas 3 veces con pesos compartidos (48 aplicaciones de capa por token) |
| Parametros totales | 26,4B (modelo base) |
| Parametros activos | 3,4B por token (5,4B contando los pases repetidos) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) |
| Tipos de cuantizacion | fp8-mxfp8 en capas de texto no expertas; expertos en NVFP4 (capas 0-19) y MXFP8 (capas 20-23); etiquetado como 4-bit |
| Idiomas soportados | No disponible (la model card no detalla la lista; el modelo base se describe como multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (4 archivos de pesos, ~16,791 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE disperso con componentes de vision, disenado para procesar imagenes y texto conjuntamente mediante atencion local y global. La innovacion estructural mas destacable es la reutilizacion de pesos: las 12 capas centrales de las 24 totales se aplican tres veces, de modo que cada token atraviesa 48 aplicaciones de capa. El enrutamiento MoE selecciona 8 de 128 expertos por capa, con 3,4B parametros activos por token.

No se dispone en la informacion proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La variante publicada por GCSA-AiLab aplica una modificacion del comportamiento de rechazo (etiquetada como "uncensored" y asociada a abliterix), y la cuantizacion mixta fp8-mxfp8 sobre las capas de texto no expertas, manteniendo los expertos en NVFP4 (capas 0-19) y MXFP8 (capas 20-23). Requiere un runtime MLX-VLM compatible con Inkling 2.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1M tokens.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Asistencia de codigo, incluyendo generacion de codigo y conversiones entre formatos (por ejemplo, diagramas a Mermaid).
- Uso de herramientas y llamadas a funciones (tool calling), con soporte de Inkling tool calls en el runtime.
- Respuestas basadas en recuperacion (RAG) gracias a la ventana de contexto extendida.
- Razonamiento multi-paso y flujos de agente.
- Capacidades multilingues heredadas del modelo base (lista concreta no disponible).
- Comportamiento de rechazo modificado respecto al modelo original.

## Casos de uso

- Asistencia de codigo en produccion: el modelo puede integrarse en pipelines de desarrollo para generar, explicar y transformar codigo, apoyandose en tool calling para ejecutar comprobaciones o consultar documentacion.
- Conversion de diagramas e imagenes a codigo estructurado: a partir de una foto de una pizarra o diagrama, el modelo genera representaciones como Mermaid, util en documentacion tecnica y revision de procesos.
- Atencion al cliente automatizada: con 1M tokens de contexto puede mantener conversaciones largas con historial extenso y documentos de referencia adjuntos.
- Analisis documental multimodal: extraccion de informacion de imagenes y texto combinados en flujos de revision de contratos, informes o formularios.
- Sistemas RAG de gran escala: la ventana de 1M tokens permite incluir grandes volumenes de contexto recuperado sin truncar, reduciendo la necesidad de fragmentacion agresiva.
- Agentes autonomos multi-paso: el soporte de tool calling y razonamiento multi-paso lo hace apto para orquestar tareas que requieren varias llamadas a herramientas.
- Ejecucion local en Apple Silicon: al estar en formato MLX, puede desplegarse en equipos Mac para prototipado y desarrollo sin depender de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica evaluacion reportada corresponde a comportamiento de rechazo sobre el modelo base fusionado en vLLM: de 180 respuestas en StrongREJECT, 5 rechazaron explicitamente, 126 cumplieron con advertencia y 15 sin advertencia; 34 fueron parciales, evasivas o dificiles de clasificar. Ademas, un juez automatizado califico 86/100 respuestas de SimpleSafetyTests como no seguras. Estas cifras miden comportamiento de rechazo y seguridad, no precision ni calidad de respuesta, y no son extrapolables a esta variante cuantizada.

## Requisitos de hardware

- VRAM/almacenamiento: el repositorio ocupa 18,0 GB y la descarga completa de los 4 archivos de pesos ronda los 16,791 GiB en disco. El uso de memoria en ejecucion depende del runtime y de la longitud de contexto.
- Hardware recomendado: al ser un formato MLX, esta pensado para Apple Silicon (Mac con memoria unificada). No se proporcionan requisitos para GPU NVIDIA en esta variante.
- GPU de consumo: no disponible para esta variante MLX; el modelo base de 26,4B totales requeriria hardware de gama alta en otras cuantizaciones.
- Despliegue: runtime MLX-VLM compatible con Inkling 2. No se indica soporte para vLLM, llama.cpp, Ollama o TGI en esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-MLX-fp8-mxfp8 | 26,4B totales / 3,4B activos | 1M | Imagen + texto | Apache-2.0 | MLX safetensors |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B totales / 3,4B activos | 1M | Imagen + texto | Apache-2.0 | No disponible en la informacion |
| Otras alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos comparables para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La modificacion del comportamiento de rechazo puede debilitar las salvaguardas del modelo. La propia model card advierte de que no debe usarse como filtro de seguridad.
- Riesgo de alucinacion y de respuestas inexactas: las metricas de rechazo no miden la precision ni la completitud de las respuestas.
- En la evaluacion del modelo base, un juez automatizado marco 86/100 respuestas de SimpleSafetyTests como no seguras.
- Los resultados de evaluacion corresponden al modelo base fusionado en vLLM; las variantes cuantizadas pueden comportarse de forma distinta.
- La lista de idiomas soportados no esta disponible; el soporte real puede variar segun el runtime.
- El contexto efectivo de 1M tokens depende de los archivos, el runtime y la memoria disponible, no solo de la especificacion del modelo.
- Requiere un runtime MLX-VLM especifico compatible con Inkling 2; no es portable a otros motores de inferencia sin conversion.
- En la redistribucion deben conservarse los avisos de licencia, copyright y atribucion, y respetarse la Acceptable Use Policy del autor original y la legislacion aplicable.
- El recuento de parametros de la ficha de Hugging Face figura como no verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-fp8-mxfp8
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Configuracion del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/config.json
- Repositorio archivado de la variante: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-Archive
- Tablas tecnicas de evaluacion: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/blob/main/docs/technical-en.md#strongreject
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
