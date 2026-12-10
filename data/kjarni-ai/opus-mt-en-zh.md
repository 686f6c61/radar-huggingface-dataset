# kjarni-ai/opus-mt-en-zh

## Resumen

`kjarni-ai/opus-mt-en-zh` es un paquete de despliegue del modelo de traduccion `Helsinki-NLP/opus-mt-en-zh`, desarrollado originalmente por el Language Technology Research Group de la Universidad de Helsinki. El modelo traduce texto del ingles al chino, con soporte para mandarin (caracteres simplificados y tradicionales) y cantonés (simplificado y tradicional) mediante un token de idioma al inicio de la entrada. La arquitectura es Marian NMT, un transformer encoder-decoder especializado en traduccion automatica, con 78.008.297 parametros totales y un tamano de repositorio de 0,3 GB.

La relevancia de esta version concreta no reside en el modelo linguistico, cuyos pesos son identicos a los del original, sino en el empaquetado: los pesos se almacenan en safetensors (con el embedding compartido sin duplicar) y los dos tokenizadores SentencePiece originales se convierten en un unico `tokenizer.json`. Esto permite ejecutar la traduccion de forma local mediante la libreria Kjarni, sin runtime de Python, servidor ni servicio en la nube, con bindings nativos para Python, Rust, C#, C++ y Go.

El modelo esta pensado para traduccion de una sola direccion en entornos de produccion con requisitos de baja latencia y despliegue nativo. Para la direccion inversa (chino a ingles) el autor publica un modelo separado, `opus-mt-zh-en`. La licencia es Apache 2.0, la misma del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian NMT (transformer encoder-decoder) |
| Parametros totales | 78.008.297 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | en (origen); zh, cmn_Hans, cmn_Hant, yue_Hans, yue_Hant (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; tokenizador en `tokenizer.json` |

## Arquitectura y entrenamiento

La arquitectura es Marian NMT, un transformer encoder-decoder disenado especificamente para traduccion automatica dentro del proyecto OPUS-MT. Los pesos de traduccion son los del modelo original `Helsinki-NLP/opus-mt-en-zh` y no han sido modificados. La unica diferencia respecto al original es el empaquetado: los pesos se guardan en safetensors manteniendo el embedding compartido una sola vez, y los dos tokenizadores SentencePiece se han fusionado en un unico `tokenizer.json`.

Los datos de entrenamiento, la composicion del corpus, el numero de tokens y cualquier proceso de ajuste (RLHF, DPO u otros) corresponden al modelo original de la Universidad de Helsinki y no se detallan en la informacion disponible de este repositorio. El autor remite explicitamente a la model card original para obtener datos de entrenamiento, benchmarks y limitaciones. No se documenta ninguna innovacion tecnica de decodificacion mas alla del beam search propio del modelo, que Kjarni reproduce de forma identica al original.

## Capacidades

- Traduccion de texto del ingles al chino en una unica direccion.
- Generacion de mandarin en caracteres simplificados (codigos `zh`, `Chinese`, `cmn_Hans`).
- Generacion de mandarin en caracteres tradicionales (`cmn_Hant`).
- Generacion de cantonés en caracteres simplificados (`yue_Hans`) y tradicionales (`yue_Hant`).
- Seleccion del idioma de destino mediante un token al inicio de la entrada que la libreria Kjarni inserta automaticamente.
- Decodificacion con beam search propio del modelo o greedy decoding, ambos reproducidos de forma identica al original segun el autor.
- Ejecucion local sin Python, servidor ni nube, con bindings nativos para Python, Rust, C#, C++23 y Go.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir documentacion de producto o manuales del ingles al chino simplificado dentro de un pipeline de publicacion, invocandose desde Rust o Go sin dependencia de Python.
- Localizacion de interfaces de usuario: integrado como biblioteca nativa en una aplicacion de escritorio o movil, traduce cadenas de interfaz al vuelo segun la configuracion regional del usuario, eligiendo entre simplificado y tradicional.
- Atencion al cliente en chino: un backend en C# o Go puede traducir mensajes de soporte en ingles a mandarin o cantonés antes de mostrarlos al usuario final, con la ventaja de no enviar datos a un servicio en la nube.
- Traduccion de contenido editorial para medios: articulos o notas de prensa en ingles se traducen a chino tradicional para audiencias de Taiwan o Hong Kong usando el codigo `cmn_Hant`.
- Procesamiento por lotes de corpus: traduccion masiva de conjuntos de datos en ingles a chino para tareas de analisis, mineria de texto o construccion de datasets paralelos, ejecutando el modelo en CPU sin GPU dedicada.
- Traduccion en entornos con restricciones de privacidad: organizaciones que no pueden enviar texto a APIs externas pueden desplegar el modelo localmente gracias a su tamano reducido (unos 300 MB) y su licencia Apache 2.0.
- Integracion en herramientas CLI: el comando `kjarni translate` permite traducciones puntuales desde terminal en scripts de shell para automatizar la localizacion de ficheros de recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo indica que, sobre 11 frases de prueba, la salida de Kjarni en CPU y GPU coincide palabra por palabra con la de `transformers` ejecutando el modelo original, tanto con beam search como con decodificacion greedy. No se proporcionan metricas BLEU, chrF ni comparaciones cuantitativas con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 78 millones de parametros y el repositorio ocupa 0,3 GB, por lo que cabe holgadamente en cualquier GPU consumer; en FP32 ocupa aproximadamente 0,3 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre, incluidas GTX 1050, RTX 3050, RTX 4090, A100 o H100; el modelo no aprovecha la capacidad de GPU de gama alta.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU.
- Opciones de despliegue: libreria Kjarni con bindings para Python, Rust, C#, C++23 y Go, y CLI `kjarni translate`. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El modelo esta optimizado para ejecucion local nativa, pero no se publican cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/opus-mt-en-zh | 78.008.297 | no disponible | en a zh (mandarin y cantonés) | Apache 2.0 | Hugging Face, libreria Kjarni |
| Helsinki-NLP/opus-mt-en-zh | 78.008.297 (mismo modelo base) | no disponible | en a zh | Apache 2.0 | Hugging Face, transformers |
| kjarni-ai/opus-mt-zh-en | no disponible | no disponible | zh a en | Apache 2.0 | Hugging Face, libreria Kjarni |

La comparativa con modelos de traduccion de mayor tamano o con LLMs multilingues genericos no esta disponible en la informacion proporcionada. El paquete Kjarni se distingue del original de Helsinki unicamente por el formato de pesos, el tokenizador unificado y la integracion nativa en varios lenguajes de programacion.

## Limitaciones y advertencias

- Solo traduce en una direccion (ingles a chino); para la direccion inversa es necesario otro modelo.
- No es un modelo nuevo: los pesos son identicos a los de `Helsinki-NLP/opus-mt-en-zh`, por lo que hereda todas sus limitaciones, sesgos y riesgos de alucinacion del modelo original.
- Los sesgos conocidos no se detallan en la informacion disponible; el autor remite a la model card original.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo sistema de traduccion neuronal, puede producir traducciones fluentes pero incorrectas en dominios especializados o con terminologia tecnica.
- Longitud de contexto no documentada: no se especifica el maximo de tokens de entrada, lo que supone un riesgo para textos largos.
- El soporte de variantes de chino (cantonés, tradicional) depende de que la libreria Kjarni inserte el token de idioma correcto; un uso directo sin esa capa puede no funcionar como se espera.
- Requiere Kjarni 0.8.9 o posterior; no es compatible con pipelines estandar de `transformers` sin conversion.
- Licencia Apache 2.0, que permite uso comercial, pero el autor declara no estar afiliado ni respaldado por la Universidad de Helsinki.
- El modelo tiene solo 32 descargas y 0 likes, por lo que su validacion en produccion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/opus-mt-en-zh
- Modelo original: https://huggingface.co/Helsinki-NLP/opus-mt-en-zh
- Modelo inverso (zh a en): https://huggingface.co/kjarni-ai/opus-mt-zh-en
- Documentacion de Kjarni: https://kjarni.ai
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Binding de Go: https://github.com/kjarni-ai/kjarni-go
- Transformers: https://github.com/huggingface/transformers
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper OPUS-MT (Tiedemann y Thottingal, EAMT 2020): https://aclanthology.org/2020.eamt-1.61/
