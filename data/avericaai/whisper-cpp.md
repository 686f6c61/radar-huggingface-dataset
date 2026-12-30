# avericaai/whisper.cpp

## Resumen

El repositorio `avericaai/whisper.cpp` es una réplica de los modelos de reconocimiento automático de voz (ASR) de OpenAI Whisper, convertidos al formato ggml para su uso con la librería whisper.cpp de Georgi Gerganov. Lo publica el usuario `avericaai` y contiene el conjunto completo de variantes de Whisper (tiny, base, small, medium, large-v1, large-v2, large-v3 y large-v3-turbo), tanto en versión multilingüe como en versión solo inglés (`.en`) y con cuantizaciones de 5 y 8 bits.

El valor de este repositorio es la disponibilidad de pesos GGUF/ggml listos para inferencia local en CPU o GPU sin necesidad de PyTorch ni de infraestructura de servidor, lo que permite ejecutar transcripción de voz en portátiles, dispositivos embebidos o entornos con poca VRAM. El repositorio ocupa 31,0 GB, coherente con alojar todas las variantes y cuantizaciones documentadas en la model card.

La relevancia ahora mismo es práctica: la model card documenta cada fichero con su tamaño en disco y su hash SHA, lo que permite verificar la integridad de los pesos descargados. El repositorio no tiene descargas ni likes registrados y fue creado el 30 de diciembre de 2026, por lo que su uso en producción debería contrastarse con el repositorio oficial de `ggerganov/whisper.cpp` en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder Transformer (Whisper de OpenAI), convertido a ggml |
| Parametros totales | no disponible en la model card (varia por variante: tiny, base, small, medium, large) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, segun el diseno de Whisper) |
| Tipos de cuantizacion | F16 sin cuantizar, Q5_0/Q5_1 y Q8_0 (ggml) |
| Idiomas soportados | no disponible en la ficha; las variantes sin sufijo `.en` de Whisper son multilingues y las `.en` son solo ingles |
| Licencia | MIT |
| Formato de pesos | ggml/GGUF (binarios para whisper.cpp) |

Tamano del repositorio: 31,0 GB. Variantes disponibles segun la model card: tiny, base, small, medium, large-v1, large-v2, large-v3 y large-v3-turbo, con sufijos `.en`, `-q5_0`, `-q5_1`, `-q8_0` y `large-v3-turbo` en cuantizacion.

## Arquitectura y entrenamiento

Los pesos corresponden a los modelos Whisper originales de OpenAI, que emplean una arquitectura transformer encoder-decoder entrenada para prediccion de tokens de transcripcion a partir de espectrogramas Mel de 30 segundos de audio. whisper.cpp realiza la conversion de los pesos PyTorch a formato ggml y la ejecucion en C/C++ con soporte opcional de aceleracion por GPU.

La model card no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre procesos de RLHF/DPO. Tampoco detalla innovaciones tecnicas propias mas alla de la conversion de formato y del modo `tdrz` presente en `small.en-tdrz` (una variante para deteccion de turnos de habla). Las diferencias entre variantes se reflejan en el tamano en disco:

| Variante | Tamano sin cuantizar | q5 | q8 | turbo |
|---|---|---|---|---|
| tiny | 75 MiB | 31 MiB | 42 MiB | - |
| base | 142 MiB | 57 MiB | 78 MiB | - |
| small | 466 MiB | 181 MiB | 252 MiB | - |
| medium | 1,5 GiB | 514 MiB | 785 MiB | - |
| large-v1 / v2 / v3 | 2,9 GiB | 1,1 GiB | 1,5 GiB | - |
| large-v3-turbo | 1,5 GiB | 547 MiB | 834 MiB | si |

## Capacidades

- Transcripcion automatica de voz (ASR) en audio de hasta 30 segundos por segmento, con gestion de audio mas largo por segmentacion.
- Generacion de subtitulos y marcas de tiempo a nivel de palabra y de segmento (segun las capacidades de whisper.cpp).
- Traduccion de voz a texto en ingles para las variantes multilingues (tarea de translate de Whisper).
- Deteccion de idioma en las variantes multilingues.
- Variantes solo ingles (`.en`) optimizadas para transcripcion en ingles con menor coste de computo.
- Modo `tdrz` en `small.en-tdrz` para deteccion de turnos de conversacion.
- Ejecucion local en CPU y GPU sin dependencias de framework de deep learning, mediante la libreria whisper.cpp.
- No se documenta soporte de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Transcripcion de reuniones en portatil: usar `small-q5_1` o `medium-q5_0` con whisper.cpp en CPU para pasar una grabacion de reunion a texto sin depender de servicios en la nube, con un tamano de entre 181 MiB y 514 MiB.
- Subtitulado de videos en pipelines de edicion: emplear `large-v3-turbo-q5_0` (547 MiB) para generar subtitulos con marcas de tiempo en lotes, aprovechando el coste reducido del turbo frente a large-v3 completo.
- Dispositivos embebidos y Raspberry Pi: `tiny-q5_1` (31 MiB) o `base-q5_1` (57 MiB) permiten transcripcion en hardware limitado donde no cabe un modelo de mayor tamano.
- Dictado de voz offline en aplicaciones de escritorio: `base.en-q8_0` (78 MiB) ofrece transcripcion en ingles en tiempo razonable con baja latencia en CPU moderna.
- Transcripcion de llamadas de atencion al cliente en lote: `large-v3-q8_0` (1,5 GiB) o `large-v3-q5_0` (1,1 GiB) procesando ficheros desacoplados en un servidor con GPU consumer, manteniendo la calidad de la variante large.
- Archivado y busqueda de contenido audiovisual: transcribir grabaciones historicamente con `medium` o `large-v2` y almacenar el texto resultante en un indice para busqueda posterior.
- Investigacion de ASR comparativa: el repositorio contiene todas las variantes y cuantizaciones, lo que facilita comparar calidad frente a coste computacional en un mismo entorno whisper.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM segun cuantizacion (tamanos en disco): `tiny-q5_1` 31 MiB, `base-q5_1` 57 MiB, `small-q5_1` 181 MiB, `medium-q5_0` 514 MiB, `large-v3-turbo-q5_0` 547 MiB, `large-v3-q5_0` 1,1 GiB, `large-v3-q8_0` 1,5 GiB. El consumo real de memoria es algo mayor que el tamano del fichero por los buffers de activaciones, que la model card no cuantifica.
- GPU: cualquier GPU con backend compatible con whisper.cpp (CUDA, Metal, Vulkan). La model card no recomienda modelos concretos como A100, H100 o RTX 4090.
- GPU consumer: las variantes tiny, base y small caben en GPUs de gama baja; medium y large-v3-turbo caben en GPUs de 4-6 GB o mas si se usa cuantizacion q5; large-v3 sin cuantizar (2,9 GiB) requiere al menos 4 GB de memoria dedicada, con margen para activaciones.
- Despliegue: whisper.cpp (principal), con soporte de backends CUDA, Metal, Vulkan, OpenCL y CPU. La model card no menciona vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| avericaai/whisper.cpp (este repo) | varian por variante | 30 s por segmento | ggml/GGUF | MIT | HF, 31 GB, 0 descargas |
| ggerganov/whisper.cpp | mismos pesos | 30 s por segmento | ggml/GGUF | MIT | repositorio oficial en HF |
| openai/whisper-large-v3 | 1,55 B (large) | 30 s por segmento | safetensors/PyTorch | MIT | repo oficial OpenAI en HF |
| whisper-large-v3-turbo | no disponible | 30 s por segmento | PyTorch / ggml | MIT | HF |

El repositorio de `avericaai` replica pesos y cuantizaciones del proyecto oficial `ggerganov/whisper.cpp`; la diferencia practica es la trazabilidad y el mantenimiento, no los pesos.

## Limitaciones y advertencias

- Repositorio sin descargas ni likes: conviene verificar los hashes SHA de la model card contra el repositorio oficial antes de usarlo en produccion.
- Licencia MIT permite uso comercial, pero los pesos derivan de Whisper de OpenAI; revisar las condiciones de uso de OpenAI para modelos derivados.
- La cuantizacion q5 introduce perdida de precision frente a F16; en dominios con ruido o acentos marcados puede degradar la transcripcion.
- Las variantes `.en` solo transcriben en ingles; usar las multilingues para el resto de idiomas.
- Whisper tiene ventana fija de 30 s por segmento y puede repetir texto o alucinar en silencios o audio musical; la model card no documenta mitigaciones.
- No hay informacion publicada sobre sesgos, tasas de error por idioma ni evaluaciones en espanol en la model card.
- El tamano total del repositorio (31,0 GB) exige descargar variantes concretas por fichero, no el repo completo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/avericaai/whisper.cpp
- Modelos oficiales whisper.cpp: https://huggingface.co/ggerganov/whisper.cpp/tree/main
- Repositorio whisper.cpp: https://github.com/ggerganov/whisper.cpp
- Carpeta de modelos whisper.cpp: https://github.com/ggerganov/whisper.cpp/tree/master/models
