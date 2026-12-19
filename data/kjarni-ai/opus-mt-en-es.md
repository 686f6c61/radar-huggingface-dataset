# kjarni-ai/opus-mt-en-es

## Resumen

`kjarni-ai/opus-mt-en-es` es un paquete de traduccion automatica ingles-espanol derivado de `Helsinki-NLP/opus-mt-en-es`, un modelo Marian NMT desarrollado por el Language Technology Research Group de la Universidad de Helsinki. No es un modelo nuevo: los pesos de traduccion son identicos a los originales y solo cambia el empaquetado, orientado a ejecutar la traduccion de forma local con Kjarni, una libreria nativa que no requiere runtime de Python, servidor ni servicio en la nube.

El modelo cuenta con 78.008.297 parametros y un tamano de repositorio de aproximadamente 0,3 GB, lo que lo hace adecuado para entornos con recursos limitados, despliegues en el borde o aplicaciones de escritorio. Soporta exclusivamente la direccion ingles a espanol; para la direccion inversa existe el paquete `opus-mt-es-en` del mismo autor.

Su relevancia actual radica en la posibilidad de realizar traduccion offline de baja latencia con una API nativa en varios lenguajes (Python, Rust, C#, C++ y Go), manteniendo fidelidad bit a bit con la salida de `transformers` sobre el modelo original, segun la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT) |
| Parametros totales | 78.008.297 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, es |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | kjarni (requiere Kjarni 0.8.9 o superior) |
| Pipeline | translation |
| Tamano del repositorio | 0,3 GB |
| Modelo base | Helsinki-NLP/opus-mt-en-es |

## Arquitectura y entrenamiento

El modelo subyacente es un sistema de traduccion neuronal Marian basado en la arquitectura transformer encoder-decoder, entrenado originalmente por la Universidad de Helsinki dentro del proyecto OPUS-MT (Tiedemann y Thottingal, EAMT 2020). Los detalles concretos de datos de entrenamiento, numero de tokens, composicion del corpus y tecnicas de ajuste (RLHF, DPO, etc.) no estan disponibles en la informacion proporcionada; la model card remite a la ficha original de `Helsinki-NLP/opus-mt-en-es` para esa informacion.

El empaquetado de Kjarni introduce dos cambios tecnicos respecto al original: los pesos se almacenan en formato safetensors con el embedding compartido guardado una sola vez en lugar de duplicado, y los dos tokenizadores SentencePiece originales se convierten en un unico `tokenizer.json`. La model card indica que, sobre 11 frases de prueba, la salida en CPU y GPU coincide palabra por palabra con `transformers` ejecutando el modelo original, tanto con busqueda por haz propia del modelo como con decodificacion greedy.

## Capacidades

- Traduccion de texto de ingles a espanol en una unica direccion.
- Ejecucion completamente local y offline, sin servidor ni servicio en la nube.
- API nativa en Python, Rust, C#, C++ (C++23) y Go, ademas de interfaz de linea de comandos.
- Decodificacion con busqueda por haz propia del modelo y decodificacion greedy.
- Descarga automatica del modelo en el primer uso (aproximadamente 300 MB).
- No dispone de tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento; es un modelo especializado exclusivamente en traduccion.

## Casos de uso

- Traduccion offline en aplicaciones de escritorio: integrar la libreria Kjarni en una aplicacion nativa para traducir contenido en ingles a espanol sin conexion a internet, aprovechando el tamano reducido de 300 MB y la ausencia de runtime de Python.
- Procesamiento por lotes de documentacion tecnica: traducir READMEs, manuales y documentacion de productos en ingles a espanol dentro de pipelines de CI/CD, donde la API de linea de comandos permite invocar `kjarni translate` de forma reproducible.
- Traduccion en el borde o dispositivos con recursos limitados: el modelo cabe en memoria de dispositivos modestos gracias a sus 78 millones de parametros, lo que permite desplegarlo en entornos sin GPU y sin acceso a servicios externos.
- Localizacion de interfaces y cadenas de aplicaciones: traducir cadenas de texto de aplicaciones en tiempo de compilacion o ejecucion mediante la API en Rust, C# o C++, manteniendo la coherencia con la salida de `transformers`.
- Traduccion de correos y mensajes en herramientas internas: integrar la traduccion en un cliente de correo o chat corporativo que procese contenido sensible sin enviarlo a la nube.
- Servicio de traduccion embebido en aplicaciones moviles o de escritorio: usar la libreria nativa para traducir contenido generado por el usuario en tiempo real, con latencia baja al no depender de llamadas de red.
- Evaluacion y comparacion de sistemas NMT: emplear el paquete como referencia reproducible en pruebas que comparen la salida con la del modelo original de Helsinki-NLP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la salida coincide con `transformers` sobre 11 frases de prueba, pero no incluye metricas como BLEU, METEOR o COMET. Para datos de evaluacion debe consultarse la ficha original de `Helsinki-NLP/opus-mt-en-es`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo ocupa aproximadamente 0,3 GB en disco y 78 millones de parametros, por lo que la huella en memoria es reducida y cabe en CPU.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona ejecucion en CPU y GPU sin detallar hardware.
- Cabe en GPU de consumo: si, dado el tamano reducido del modelo, aunque no se indican modelos concretos.
- Opciones de despliegue: libreria Kjarni (Python, Rust, C#, C++, Go) y CLI `kjarni translate`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/opus-mt-en-es | 78.008.297 | no disponible | en, es | apache-2.0 | Hugging Face, libreria Kjarni |
| Helsinki-NLP/opus-mt-en-es | no disponible en la informacion | no disponible | en, es | apache-2.0 | Hugging Face, transformers |
| kjarni-ai/opus-mt-es-en | no disponible en la informacion | no disponible | es, en | apache-2.0 (segun el autor) | Hugging Face, libreria Kjarni |

El paquete de Kjarni comparte pesos con el modelo original de Helsinki-NLP y se diferencia unicamente en el formato de empaquetado (safetensors con embedding compartido y `tokenizer.json` unificado) y en la libreria de ejecucion nativa. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- Traduccion en una unica direccion: solo ingles a espanol; para la direccion inversa debe usarse `opus-mt-es-en`.
- Sesgos conocidos: no se detallan en la informacion proporcionada; la model card remite a la ficha original de Helsinki-NLP.
- Riesgo de alucinacion: no se documenta en la informacion disponible; al tratarse de un modelo NMT especializado, el riesgo se limita a errores de traduccion, omisiones o artefactos propios de sistemas neuronales.
- Limitaciones de contexto o idioma: solo soporta en y es; no se especifica la longitud maxima de contexto.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, la misma que el modelo original.
- Caveats para produccion: requiere Kjarni 0.8.9 o superior; la descarga del modelo se realiza en el primer uso (aproximadamente 300 MB), lo que debe contemplarse en entornos sin red. Kjarni y este empaquetado no estan afiliados ni respaldados por la Universidad de Helsinki.
- El modelo no dispone de capacidades de razonamiento, tool calling ni multimodalidad; su uso debe limitarse a traduccion.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/opus-mt-en-es
- Modelo original: https://huggingface.co/Helsinki-NLP/opus-mt-en-es
- Modelo inverso: https://huggingface.co/kjarni-ai/opus-mt-es-en
- Guia de traduccion offline: https://kjarni.ai/blog/offline-translation-python/
- Documentacion de Kjarni: https://kjarni.ai
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Libreria Go: https://github.com/kjarni-ai/kjarni-go
- `transformers`: https://github.com/huggingface/transformers
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
