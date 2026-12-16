# fiolek/Fibi

## Resumen

Fibi es una coleccion de modelos multimodales especializados (texto, imagen, audio y video) distribuidos en formato `.litertlm` por el autor fiolek, disenados especificamente para la aplicacion FIBI y su infraestructura de ejecucion en dispositivo. El repositorio se apoya en LiteRT-LM, la capa de orquestacion de Google LiteRT, lo que permite procesamiento local en entornos on-device y edge con soporte de tool calling y baja latencia sin depender de una API externa.

El modelo se presenta como un pipeline `any-to-any`, con soporte declarado para polaco e ingles, y esta orientado a escenarios de privacidad, funcionamiento offline y respuesta rapida en aplicaciones nativas (Android/Kotlin, iOS/Swift, C++, WebGPU o Python). El repositorio ocupa 16,7 GB y contiene pesos ya cuantizados y ajustados a las tareas de la aplicacion FIBI, por lo que no se trata de un modelo base de proposito general.

La relevancia actual radica en su enfoque de despliegue: paquetes autocontenidos con pesos, tokenizador, encoders de vision/audio y chat template integrados, ejecutables sobre CPU (XNNPack), GPU (ML Drift / WebGPU) y NPU segun el dispositivo. La informacion publica disponible es escasa en cuanto a parametros, contexto y benchmarks, por lo que muchos campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (multimodal, ejecutada sobre LiteRT-LM) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | cuantizacion aplicada segun la model card; tipos concretos no disponibles |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

La model card describe una coleccion de modelos multimodales especializados que cubren texto, imagen, audio y video, empaquetados en archivos `.litertlm`. Cada archivo incluye los pesos, el tokenizador, los encoders de vision y audio, y el chat template, de modo que el artefacto es autocontenido y se carga directamente en aplicaciones nativas FIBI o mediante la CLI de LiteRT-LM. La ejecucion se delega en LiteRT-LM (version 0.20.1 o superior), que selecciona automaticamente el acelerador disponible: CPU con XNNPack, GPU con ML Drift o WebGPU, y NPU cuando el dispositivo lo permite.

No se dispone de informacion sobre el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que los modelos han sido cuantizados y ajustados (fine-tuning) a las tareas especificas de la aplicacion FIBI, pero no detalla la arquitectura interna ni las innovaciones tecnicas empleadas.

## Capacidades

- Procesamiento multimodal any-to-any: texto, imagen, audio y video.
- Generacion de texto y respuesta a instrucciones dentro del dominio de la aplicacion FIBI.
- Soporte de tool calling / function calling, segun la model card.
- Ejecucion on-device y edge con funcionamiento offline.
- Aceleracion automatica en CPU (XNNPack), GPU (ML Drift / WebGPU) y NPU.
- Soporte multilingue limitado a polaco e ingles.
- Integracion nativa en Android/Kotlin, iOS/Swift, C++, WebGPU y Python.
- No se documentan capacidades de razonamiento multi-paso, modo thinking, agentes autonomos ni matematica avanzada.

## Casos de uso

- Asistentes locales en aplicaciones moviles FIBI: el modelo puede gestionar conversaciones y entradas multimodales (texto, imagen, audio) sin conexion, aprovechando la ejecucion en NPU/GPU del dispositivo para mantener baja latencia y privacidad.
- Procesamiento de audio en edge: transcripcion o analisis de voz en el propio dispositivo, util en escenarios sin conectividad o con requisitos de confidencialidad.
- Analisis de imagen en local: clasificacion o descripcion de imagenes dentro de la app FIBI, evitando el envio de datos a servidores externos.
- Automatizacion con tool calling: integracion de llamadas a funciones del sistema o de la aplicacion para ejecutar acciones a partir de instrucciones en lenguaje natural.
- Aplicaciones de escritorio y web con WebGPU: despliegue del modelo en navegador o escritorio mediante LiteRT-LM y WebGPU para tareas multimodales ligeras.
- Prototipado rapido con la CLI de LiteRT-LM: pruebas de inferencia directamente desde el repositorio de Hugging Face mediante `litert-lm run`, util para validar el modelo antes de integrarlo en produccion.
- Escenarios de privacidad y cumplimiento: tratamiento de datos sensibles (voz, imagen) que no pueden salir del dispositivo, con la garantia de ejecucion completamente local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano del repositorio es de 16,7 GB, pero incluye varios modelos de la coleccion y no permite inferir el tamano de un modelo individual).
- GPU recomendadas: no disponible; la model card no especifica modelos de GPU concretos.
- Cabe en GPU de consumo: no disponible; el diseno es on-device/edge, orientado a CPU, GPU movil (ML Drift/WebGPU) y NPU.
- Opciones de despliegue: LiteRT-LM CLI (`litert-lm run --from-huggingface-repo=...`), integracion nativa en Android/Kotlin, iOS/Swift, C++, WebGPU y Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la model card solo indica "baja latencia" sin cifras.
- Requisito de runtime: LiteRT-LM v0.20.1 o superior.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa con alternativas concretas. El modelo pertenece a la categoria de modelos multimodales on-device en formato LiteRT-LM, pero no se han publicado parametros, contexto ni benchmarks que permitan compararlo con otros modelos de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Fibi (fiolek) | no disponible | no disponible | Apache 2.0 | `.litertlm` | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinacion: no cuantificado; la model card advierte que, fuera del dominio objetivo de FIBI, la calidad de las respuestas puede ser inferior a la de modelos de servidor de mayor tamano.
- Limitaciones de contexto e idioma: solo se declaran polaco e ingles; la longitud de contexto no esta disponible.
- Restricciones de licencia: Apache 2.0 permite uso, modificacion y distribucion comercial con atribucion y conservacion de la licencia.
- Caveats para produccion: los modelos estan cuantizados y ajustados a las tareas de la aplicacion FIBI, por lo que su uso fuera de ese dominio no esta garantizado. El repositorio es una coleccion de varios modelos, no un unico modelo, y no se detalla cual corresponde a cada tarea.
- Dependencia de runtime: requiere LiteRT-LM v0.20.1 o superior; la aceleracion por NPU depende del dispositivo concreto.
- Popularidad y validacion limitadas: 388 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/fiolek/Fibi
- LiteRT-LM (referencia en la model card): https://google.dev
