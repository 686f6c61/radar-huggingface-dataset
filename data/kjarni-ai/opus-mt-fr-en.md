# kjarni-ai/opus-mt-fr-en

## Resumen

`kjarni-ai/opus-mt-fr-en` es un paquete de traduccion frances a ingles derivado de `Helsinki-NLP/opus-mt-fr-en`, el modelo neuronal de traduccion automatica de la familia OPUS-MT desarrollado por el grupo de investigacion en tecnologia del lenguaje de la Universidad de Helsinki. No se trata de un modelo nuevo: los pesos de traduccion son identicos a los del original y solo cambia el formato de distribucion, que se ha adaptado para ejecutarse localmente con Kjarni, una libreria nativa sin dependencia de Python, servidor ni servicio en la nube.

El modelo emplea una arquitectura transformer encoder-decoder de tipo Marian, con 75.193.466 parametros y un tamano de repositorio de 0,3 GB. Traduce exclusivamente en la direccion frances a ingles; para la direccion inversa existe un modelo separado, `opus-mt-en-fr`. Su relevancia actual reside en que permite integrar traduccion offline de alta calidad en aplicaciones de escritorio, moviles o entornos con requisitos de privacidad, mediante enlaces nativos para C++, Rust, C#, Go y Python.

La ficha se centra en las caracteristicas del paquete publicado, ya que la informacion disponible sobre entrenamiento, benchmarks y limitaciones remite a la model card del modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder Marian |
| Parametros totales | 75.193.466 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes cuantizadas publicadas) |
| Idiomas soportados | frances (fr) y ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,3 GB |
| Libreria | kjarni (requiere Kjarni 0.8.9 o superior) |
| Modelo base | Helsinki-NLP/opus-mt-fr-en |
| Pipeline | translation |
| Tokenizador | tokenizer.json unico (conversion de los dos SentencePiece originales) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de la familia Marian, la arquitectura empleada por la familia OPUS-MT de la Universidad de Helsinki. El paquete de Kjarni conserva los pesos originales sin modificaciones: el embedding compartido se almacena una sola vez en lugar de duplicarse y los dos tokenizadores SentencePiece originales se convierten en un unico `tokenizer.json`. No se ha realizado ningun reentrenamiento ni ajuste fino adicional.

Los datos de entrenamiento, la composicion del corpus, el numero de tokens y los procedimientos de optimizacion (incluidos posibles RLHF o DPO) corresponden al modelo base `Helsinki-NLP/opus-mt-fr-en` y no se detallan en la informacion disponible. La model card indica que, en 10 frases de prueba, la salida de Kjarni en CPU y GPU coincide palabra por palabra con la de `transformers` ejecutando el modelo original, tanto con la busqueda por haces propia del modelo como con decodificacion voraz.

## Capacidades

- Traduccion de texto de frances a ingles, unica direccion soportada por este paquete.
- Ejecucion local sin Python, servidor ni servicios en la nube, mediante una libreria nativa.
- Integracion en multiples lenguajes: linea de comandos, Python, Rust, C#, C++ (C++23) y Go.
- Descarga automatica del modelo en el primer uso (aproximadamente 300 MB).
- Decodificacion con busqueda por haces propia del modelo o decodificacion voraz, con resultados equivalentes a `transformers`.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Traduccion offline en aplicaciones de escritorio: el modelo se integra como libreria nativa en una aplicacion C++, Rust o C# y traduce contenido frances a ingles sin conexion a internet, lo que resulta adecuado para entornos con requisitos de privacidad o sin red.
- Traduccion en el navegador o en el borde mediante C++ o Rust: al no requerir runtime de Python ni servidor, se puede incrustar en procesos locales con una huella de aproximadamente 300 MB de disco y sin dependencias de red.
- Procesamiento por lotes de documentos franceses: pipelines de linea de comandos que invocan `kjarni translate` sobre ficheros o corpus completos para generar versiones en ingles de documentacion tecnica o legal.
- Normalizacion de datos multilingues en investigacion: conversion de corpus franceses a ingles dentro de pipelines de preprocesamiento, ejecutando el modelo en CPU o GPU local sin enviar datos a terceros.
- Traduccion en aplicaciones moviles o embebidas: la libreria nativa con enlaces para varios lenguajes permite incluir traduccion frances-ingles en productos con recursos limitados, siempre que se cumpla el requisito de Kjarni 0.8.9 o superior.
- Servicio de traduccion en microservicios internos: exposicion del traductor dentro de un proceso Rust o Go para atender peticiones de traduccion de baja latencia en una red privada, sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del paquete remite a la model card del modelo base `Helsinki-NLP/opus-mt-fr-en` para datos de evaluacion, que no se incluyen en la informacion proporcionada. El unico dato de rendimiento disponible es la equivalencia cualitativa: en 10 frases de prueba, la salida en CPU y GPU coincide palabra por palabra con `transformers` ejecutando el modelo original, con busqueda por haces y con decodificacion voraz.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 75,2 millones de parametros en precision completa (float32) los pesos ocupan aproximadamente 300 MB, por lo que la huella en memoria es inferior a 1 GB en la mayoria de configuraciones.
- GPU recomendadas: no se especifican en la informacion disponible; por el tamano del modelo, cualquier GPU consumer moderna es suficiente.
- Cabe en GPU consumer: si, dado que el modelo ocupa unos 300 MB en disco y los pesos en memoria son reducidos; la model card confirma ejecucion tanto en CPU como en GPU.
- Opciones de despliegue: la libreria nativa Kjarni (linea de comandos, Python, Rust, C#, C++ y Go), con descarga automatica del modelo en el primer uso. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Direccion | Contexto | Licencia | Formato y ejecucion |
|---|---|---|---|---|---|
| kjarni-ai/opus-mt-fr-en | 75.193.466 | fr a en | no disponible | Apache 2.0 | safetensors, libreria nativa Kjarni |
| Helsinki-NLP/opus-mt-fr-en | no disponible en la informacion | fr a en | no disponible | Apache 2.0 | pesos originales, ejecucion con transformers |
| kjarni-ai/opus-mt-en-fr | no disponible en la informacion | en a fr | no disponible | no disponible en la informacion | safetensors, libreria nativa Kjarni |

El paquete de Kjarni mantiene los pesos del modelo base y se diferencia por el formato de distribucion (safetensors con embedding compartido unico y tokenizador unificado) y por la ejecucion sin Python. La direccion inversa se cubre con el modelo separado `opus-mt-en-fr`.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la informacion disponible; la model card remite a la del modelo base original.
- Riesgo de alucinacion: no se documenta en la informacion disponible; al ser un modelo de traduccion, el riesgo se manifiesta como traducciones incorrectas o fieles en exceso, no como generacion libre.
- Limitaciones de contexto o idioma: solo soporta frances a ingles; no cubre otras lenguas ni la direccion inversa. La longitud maxima de secuencia no se especifica en la informacion disponible.
- Restricciones de licencia: Apache 2.0, la misma que el modelo original; permite uso comercial con las obligaciones de atribucion y aviso de licencia de Apache 2.0.
- Caveats para produccion: requiere Kjarni 0.8.9 o superior; el modelo se descarga en el primer uso (aproximadamente 300 MB); Kjarni y este empaquetado no estan afiliados ni respaldados por la Universidad de Helsinki; la evaluacion cuantitativa de calidad de traduccion no esta incluida en la informacion disponible y debe consultarse en la model card del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/opus-mt-fr-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-fr-en
- Modelo inverso (en a fr): https://huggingface.co/kjarni-ai/opus-mt-en-fr
- Guia de traduccion offline en Python sin PyTorch: https://kjarni.ai/blog/offline-translation-python/
- Documentacion de Kjarni: https://kjarni.ai
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Libreria Go de Kjarni: https://github.com/kjarni-ai/kjarni-go
- Transformers: https://github.com/huggingface/transformers
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Cita: Tiedemann, J. y Thottingal, S. (2020), OPUS-MT -- Building open translation services for the World, Proceedings of EAMT 2020.
