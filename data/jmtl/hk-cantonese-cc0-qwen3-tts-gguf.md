# jmtl/hk-cantonese-cc0-qwen3-tts-GGUF

## Resumen
`hk-cantonese-cc0-qwen3-tts-GGUF` es la distribucion en formato GGUF de `hk-cantonese-cc0`, un modelo de sintesis de voz (text-to-speech) con voz femenina de cantonés de Hong Kong construido sobre Qwen3-TTS 12Hz de 1.7B parametros. Lo desarrolla el usuario de Hugging Face `jmtl` y esta cuantizado a partir de su version adaptador (`jmtl/hk-cantonese-cc0-qwen3-tts`) y del tokenizador de audio `Qwen/Qwen3-TTS-Tokenizer-12Hz`. El paquete incluye el modelo "talker" cuantizado en 8 y 4 bits mas el codec de audio en GGUF, con un total de 1.916.676.352 parametros declarados en los metadatos del Hub y un repositorio de 9,6 GB.

La relevancia practica es doble. Por un lado, es una voz cantonesa de Hong Kong bajo licencia Apache 2.0, lo que facilita su uso comercial sin las restricciones habituales de voces sinteticas propietarias. Por otro, al estar en GGUF y con runtime propio (`qwen3-tts.cpp`), permite sintetizar voz sin PyTorch y sin GPU, algo poco comun en modelos TTS de este tamano. Desde la version v0.0.6 (25-12-2026) el modelo tambien lee mandarin (`cmn`), aunque el autor advierte de que no hay confirmacion auditiva de que la voz mandarina suene igual que la cantonesa.

El uso declarado en el Hub es alto para su nicho: 17.675 descargas y 2 likes, con actualizacion el 31-12-2026. La arquitectura concreta del talker no se detalla en la informacion disponible; se sabe que se apoya en el backbone Qwen3-TTS 12Hz de 1.7B y en un codec de audio de 12 Hz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Talker neuronal de Qwen3-TTS 12Hz (1.7B) + codec de audio 12 Hz; detalles internos no disponibles |
| Parametros totales | 1.916.676.352 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (entrada de texto particionada por puntuacion en ggtts) |
| Tipos de cuantizacion | Q8_0 (8 bits) y Q4_0 (4 bits); codec en Q8_0 |
| Idiomas soportados | 11 en Q8_0: cantonés (`zh`/`yue`, voz por defecto), mandarin (`cmn`), ingles, coreano, aleman, frances, ruso, espanol, japones, portugues, italiano. En Q4_0: 8 idiomas (excluye japones, portugues e italiano) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`); se citan tambien tags tflite y ggml en el Hub |

## Arquitectura y entrenamiento
El paquete es una cuantizacion de un modelo base de dos piezas: un "talker" de 1.7B parametros derivado de la familia Qwen3-TTS en su variante de 12 Hz, y un tokenizador de audio (`Qwen/Qwen3-TTS-Tokenizer-12Hz`) que actua como codec. El talker se distribuye en dos ficheros GGUF, uno Q8_0 de 2,0 GB y otro Q4_0 de 1,3 GB, y el codec en un GGUF Q8_0 de 291 MB. No se publican en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones de decoding. El autor indica que el adaptador, los tests y el entrenamiento estan en el repositorio principal `jmtl/hk-cantonese-cc0-qwen3-tts`.

La peculiaridad tecnica mas relevante es el mecanismo de seleccion de idioma. Con estos ficheros, `zh` o `chinese` significa cantonés y no mandarin; el mandarin se solicita con `cmn` (o `mandarin`). Los ficheros no contienen una etiqueta de idioma llamada `cantonese` ni `yue`, por lo que el runtime debe nombrar el idioma en cada sintesis. El runtime original `qwen3-tts.cpp` tiene diez idiomas compilados y rechaza `cmn`, de modo que el repositorio `qwen3-tts-cantonese-recipe` aporta un parche para leer los idiomas directamente del fichero de modelo. El autor no ha confirmado que la voz mandarina corresponda al mismo hablante que la cantonesa.

## Capacidades
- Sintesis de voz (text-to-speech) en una voz femenina de cantonés de Hong Kong, idioma por defecto de los ficheros.
- Lectura de mandarin a partir de la version v0.0.6, mediante la etiqueta de idioma `cmn`.
- Cobertura multilingue de 11 idiomas en Q8_0 (cantonés, mandarin, ingles, coreano, aleman, frances, ruso, espanol, japones, portugues e italiano).
- Cobertura multilingue de 8 idiomas en Q4_0 (sin japones, portugues ni italiano).
- Entrada de texto largo mediante ficheros con un parrafo por linea; el programa `ggtts` parte el texto por signos de puntuacion.
- Ejecucion sin PyTorch y sin GPU, con binarios CPU precompilados para Linux x86-64 y variante CUDA para tarjetas NVIDIA.
- Salida de audio en formato FLAC segun los ejemplos del quickstart.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada; el modelo es exclusivamente texto a voz.

## Casos de uso
- Locucion de contenido en cantonés para medios y medios sociales: el modelo genera voz femenina cantonesa sin GPU, lo que permite compilar audios por lotes en servidores CPU economicos para podcasting, noticias locales o hilos de video cortos.
- Lectura de EPUB y libros electronicos: las aplicaciones de escritorio y Android publicadas en las releases de `ggtts` leen EPUB en voz alta, y el modelo es adecuado por su licencia Apache 2.0 y su huella de 1,3-2,0 GB.
- Accesibilidad y lectura de interfaces en Hong Kong: con voz cantonesa natural integrable en C, Android o un wheel de Python, sirve para leer menus, notificaciones o contenido de una aplicacion en el idioma local de los usuarios.
- Atencion automatizada en cantonés con voz sintetica: en escenarios donde la propia aplicacion genera el texto (respuestas de un chatbot, avisos de estado) y solo se requiere convertir ese texto ya redactado a audio con una voz consistente.
- Prototipado de productos de voz en escritorio: la cuantizacion Q4_0 (1,3 GB) y la Q8_0 (2,0 GB) caben en maquinas sin GPU, por lo que sirven para pruebas de experiencia de usuario antes de invertir en un TTS en la nube.
- Evaluacion comparativa de voces y modelos de codigo abierto: investigadores interesados en TTS cantones y en cuantizacion GGUF de modelos de audio pueden emplear este paquete, junto con las sumas de verificacion `SHA256SUMS` y el fichero `provenance.json`, para reproducir trazas.
- Sintesis en varios idiomas dentro de una misma narracion: la variante Q8_0 cubre 11 idiomas permitiendo alternar cantonés, mandarin, ingles, japones o espanol en un mismo documento, util para doblaje de material educativo multilingue.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta datos cualitativos de calidad y tiempos de ejecucion: el fichero de 4 bits falla en japones, portugues e italiano, recorta con mas frecuencia el final de frases largas y tarda aproximadamente un 7 % mas en pronunciar la misma frase que el de 8 bits. En pruebas en CPU (dos nucleos, ggtts v1.1.6, Linux) una linea corta tardo unos 30 segundos; con `qwen3-tts.cpp` en un Core i9-12900K cargado, la sintesis tardo entre 1,4 y 2,4 veces lo que dura el audio generado, sin contar la carga del modelo.

## Requisitos de hardware
- VRAM estimada: no requiere GPU. En disco, 1,3 GB (talker Q4_0) + 291 MB (codec Q8_0) si se usa la variante de 4 bits, o 2,0 GB + 291 MB con la de 8 bits. La primera ejecucion de `ggtts` descarga 1,59 GB entre modelo de 4 bits y codec.
- GPU recomendadas: no disponible; el autor solo indica que existe build CUDA para NVIDIA (`x86_64-linux-cuda` con `--device cuda`). No se especifican modelos de tarjeta ni VRAM minima.
- Cabe en GPU consumer: si, cualquier tarjeta NVIDIA reciente deberia poder alojar 1,3-2,3 GB de pesos, aunque no hay requisitos oficiales publicados, por lo que la cifra es una estimacion a partir del tamano de los ficheros y no un dato del autor.
- Opciones de despliegue: `ggtts` (binarios Linux x86-64 CPU y CUDA, Windows, apps Android y Windows para EPUB, wheel de Python, librerias C y Android); `qwen3-tts.cpp` (upstream, con parche del repositorio `qwen3-tts-cantonese-recipe` para habilitar `cmn`); `Qwen-TTS Studio` no soporta mandarin con este modelo y no se ha probado la v0.0.6 en el. No se menciona compatibilidad con Ollama, vLLM ni TGI.
- Latencia y throughput: en CPU, ratio de tiempo real aproximado de 1,4x y 2,4x sobre el audio producido (Core i9-12900K cargado); unas lineas cortas tardaron unos 30 segundos con dos nucleos. La compilacion del runtime con CUDA tardo 20 minutos con dos trabajos en una maquina ocupada; la de CPU, menos de un minuto. No hay datos de throughput en GPU.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada, por lo que la comparativa de rendimiento no esta disponible. A nivel de datos declarados por el propio repositorio, se puede comparar solo con sus dos variantes:

| Variante | Tamano talker | Codec | Idiomas | Calidad declarada |
|---|---|---|---|---|
| Q8_0 v0.0.6 | 2,0 GB | 291 MB Q8_0 | 11 | Base de referencia; sin recortes reportados |
| Q4_0 v0.0.6 | 1,3 GB | 291 MB Q8_0 | 8 (sin ja, pt, it) | Fallos en ja/pt/it; recorta finales de frases largas; ~7 % mas lento por frase |

## Limitaciones y advertencias
- La etiqueta de idioma `zh`/`chinese` corresponde a cantonés, no a mandarin; el mandarin requiere `cmn`. Los ficheros no aceptan `cantonese` ni `yue` como nombre de idioma, asi que un runtime que no nombre el idioma aplicara el comportamiento por defecto de la v0.0.5.
- El runtime upstream `qwen3-tts.cpp` rechaza `cmn`; hace falta el parche de `qwen3-tts-cantonese-recipe` o bien `ggtts`, que si lo admite.
- La voz mandarina no ha sido validada por oyentes: puede sonar como una persona distinta de la voz cantonesa.
- El fichero de 4 bits no supera las pruebas en japones, portugues e italiano, y recorta con mas frecuencia el final de frases largas; se recomienda Q8_0 para esos idiomas y para frases largas.
- No hay datos de sesgos, riesgo de alucinacion (en TTS se traduce en errores de pronunciacion o prosodia) ni evaluaciones formales de calidad; no se han publicado benchmarks.
- La latencia en CPU puede superar el tiempo real (ratio 1,4x-2,4x en las pruebas del autor), lo que limita el uso interactivo en servidores sin GPU.
- La licencia Apache 2.0 cubre el modelo, pero el autor no documenta condiciones sobre el uso de la voz sintetizada ni sobre la identidad de la voz original; conviene revisar el repositorio principal antes de uso comercial de la voz.
- La compatibilidad con `Qwen-TTS Studio` es parcial (su menu fijo no incluye mandarin) y la v0.0.6 no se ha cargado en ella.

## Enlaces
- Repositorio GGUF: https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts-GGUF
- Repositorio principal (adaptador, tests y entrenamiento): https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts
- Modelo base del codec: https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz
- Runtime `ggtts`: https://github.com/dandelion-love/ggtts
- Releases de `ggtts`: https://github.com/dandelion-love/ggtts/releases/latest
- Receta y parche para mandarin en `qwen3-tts.cpp`: https://github.com/dandelion-love/qwen3-tts-cantonese-recipe
- `qwen3-tts.cpp` upstream: https://github.com/Danmoreng/qwen3-tts.cpp
- Qwen-TTS Studio: https://github.com/Danmoreng/qwen-tts-studio
- Paper referenciado (identificador arXiv 2601.15621): https://arxiv.org/abs/2601.15621
