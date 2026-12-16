# GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q8_0

## Resumen
Inkling-2-Mini-Uncensored-GGUF-Q8_0 es un repositorio de cuantizacion GGUF en precision Q8_0 del modelo multimodal Inkling-2-Mini, desarrollado originalmente por Thinking Machines y redistribuido por GCSA-AiLab. El modelo base es un transformer de tipo MoE (mixture of experts) con capacidad image-text-to-text, es decir, acepta texto e imagenes como entrada y genera texto. Los metadatos del Hub indican 26.070.385.152 parametros totales, lo que situa al modelo en la categoria de ~26B parametros.

Esta variante concreta aplica un proceso de "abliteration" (etiquetado como abliterix) que modifica el comportamiento de rechazo del modelo original, reduciendo las negativas a responder ciertas peticiones. Se distribuye unicamente en formato GGUF Q8_0 junto con un proyector de vision en BF16 (mmproj), pensado para ejecutarse con llama.cpp. La licencia declarada es Apache-2.0, lo que permite uso comercial con atribucion.

Su relevancia radica en que ofrece un modelo multimodal MoE de ~26B en un formato cuantizado de ~26,5 GiB, ejecutable en hardware de consumo de gama alta y en servidores con una sola GPU, con soporte de entrada de imagen mediante el proyector de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), multimodal image-text-to-text |
| Parametros totales | 26.070.385.152 (~26B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (este repo); proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo base, thinkingmachines/Inkling-2-Mini, es un transformer de arquitectura MoE con capacidad multimodal (image-text-to-text), segun las etiquetas del repositorio. La variante distribuida aqui mantiene la arquitectura del modelo base y anade un proyector de vision (mmproj) en BF16 para procesar imagenes. El repositorio no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La modificacion respecto al modelo original es el proceso de abliteration (etiqueta "abliterix"), que altera el comportamiento de rechazo del modelo. No se documentan en la informacion disponible los metodos tecnicos exactos de esa modificacion ni sus efectos cuantitativos sobre el rendimiento. Tampoco se dispone de informacion sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades
- Generacion de texto conversacional (etiqueta "conversational").
- Procesamiento multimodal image-text-to-text: acepta imagenes junto con texto mediante el proyector de vision BF16.
- Arquitectura MoE, lo que en principio permite un coste de computo por token inferior al de un modelo denso del mismo tamano total, aunque no se dispone del numero de parametros activos.
- Comportamiento de rechazo reducido (uncensored) respecto al modelo base.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Modo de razonamiento (thinking): no disponible en la informacion.

## Casos de uso
- Analisis de imagenes en local: el modelo puede recibir una imagen y texto y generar descripciones o respuestas, gracias al proyector mmproj en BF16. Es adecuado para entornos con requisitos de privacidad donde no se quiere enviar imagenes a una API externa.
- Asistentes conversacionales autoalojados: al ser un GGUF ejecutable con llama.cpp, puede desplegarse en un servidor propio para gestionar conversaciones multi-turno, con la ventaja de la licencia Apache-2.0 para uso comercial.
- Prototipado de pipelines multimodales: permite integrar entrada de imagen y texto en aplicaciones de investigacion sin depender de servicios en la nube, usando llama.cpp como backend.
- Evaluacion de modelos sin censura: util para investigadores que necesitan estudiar el comportamiento de modelos con rechazo reducido en tareas de analisis de contenido sensible, siempre dentro de un marco legal y etico.
- Clasificacion y extraccion de informacion a partir de documentos con imagenes: el modelo puede procesar capturas, diagramas o fotos junto con instrucciones de texto para extraer datos estructurados.
- Despliegue en hardware de consumo de gama alta: con ~26,5 GiB en Q8_0, puede ejecutarse en GPUs con 32 GB o mas de VRAM, lo que facilita pruebas locales de un modelo de ~26B multimodal.
- Integracion en entornos de desarrollo con llama.cpp: al ser un formato GGUF estandar, se puede cargar en herramientas compatibles con llama.cpp para experimentacion y benchmarking.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo Q8_0 ocupa aproximadamente 26,5 GiB en disco; en memoria se necesita espacio adicional para el contexto y el proyector de vision BF16, por lo que se recomienda al menos 32 GB de VRAM para una ejecucion comoda.
- GPU recomendadas: NVIDIA A100 40GB/80GB, H100, o GPUs de consumo con 32 GB o mas (por ejemplo, RTX 5090 de 32 GB). En GPUs de 24 GB no cabe la cuantizacion Q8_0 completa.
- Cabe en consumer GPU: si, en GPUs de gama alta con 32 GB o mas de VRAM; no en GPUs de 24 GB o menos con esta cuantizacion.
- Opciones de despliegue: llama.cpp (requiere una build que soporte Inkling 2 Mini y el proyector BF16); el repositorio menciona oMLX como cliente de descarga. No se documentan vLLM, Ollama ni TGI para esta variante.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-GGUF-Q8_0 | ~26B (MoE) | no disponible | Si (image-text-to-text) | Apache-2.0 | GGUF Q8_0 |
| thinkingmachines/Inkling-2-Mini (base) | ~26B (MoE) | no disponible | Si | Apache-2.0 | safetensors (original) |
| Alternativas de ~26B MoE multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos concretos de la misma categoria; la unica comparacion documentada es con el modelo base thinkingmachines/Inkling-2-Mini, del que esta variante difiere por la cuantizacion Q8_0 y la modificacion de rechazo (abliteration).

## Limitaciones y advertencias
- La modificacion de comportamiento de rechazo (uncensored/abliterix) puede debilitar las salvaguardas del modelo original; hay que revisar la calidad y seguridad de las salidas para cada tarea.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; como en cualquier modelo generativo, existe riesgo de generar informacion incorrecta.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni longitud de contexto, lo que limita la evaluacion de su comportamiento en produccion.
- El repositorio solo contiene la cuantizacion Q8_0; no se ofrecen otras precisiones en esta publicacion.
- Requiere una build de llama.cpp que soporte Inkling 2 Mini y el proyector de vision BF16; una descarga correcta no garantiza que el backend pueda ejecutar el modelo.
- La licencia Apache-2.0 permite uso comercial, pero se deben conservar los avisos de licencia, copyright y atribucion al redistribuir, y respetar la politica de uso aceptable del modelo base (Thinking Machines Acceptable Use Policy).
- No usar el modelo para causar dano o infringir la ley.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q8_0
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Guia original del repositorio: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF/blob/4ad5c5c763c59f4352b1fd0901ae8dd69b983241/README.md
- Archivos fuente (commit 4ad5c5c7): https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF/tree/4ad5c5c763c59f4352b1fd0901ae8dd69b983241
