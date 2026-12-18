# captaro/whisper.cpp-ggml

## Resumen

captaro/whisper.cpp-ggml es un repositorio espejo (mirror) alojado en Hugging Face que contiene copias sin modificar de los modelos de reconocimiento automatico del habla (ASR) de OpenAI Whisper, convertidos al formato ggml para su uso con la implementacion en C/C++ whisper.cpp de Georgi Gerganov. El autor, captaro, mantiene este espejo para garantizar que su aplicacion de escritorio pueda descargar siempre los pesos que necesita, independientemente de la disponibilidad del repositorio original.

El repositorio incluye dos variantes cuantizadas a 5 bits: `ggml-large-v3-turbo-q5_0.bin` (574 MB) y `ggml-large-v3-q5_0.bin` (1,08 GB), con hashes SHA-256 publicados para verificar la integridad de los ficheros. No es un modelo nuevo ni un fine-tuning: es una redistribucion byte a byte identica del repositorio ggerganov/whisper.cpp en la revision `5359861c739e`.

Su relevancia es practica: whisper.cpp permite ejecutar Whisper en CPU y GPU de consumo sin dependencias de Python ni PyTorch, lo que lo convierte en una opcion habitual para transcripcion local en aplicaciones de escritorio, movil y servidores sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper de OpenAI) |
| Parametros totales | No disponible en la informacion proporcionada (large-v3: ~1.550 M; large-v3-turbo: ~809 M segun la documentacion publica de Whisper) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | q5_0 (5 bits) en los dos ficheros incluidos |
| Idiomas soportados | No disponibles en la model card; Whisper large-v3 soporta multitud de idiomas segun la documentacion de OpenAI |
| Licencia | MIT |
| Formato de pesos | ggml (.bin) para whisper.cpp |

## Arquitectura y entrenamiento

Los pesos son los modelos Whisper de OpenAI en su arquitectura transformer encoder-decoder, disenada para transcripcion de audio y traduccion. La variante `large-v3` corresponde al modelo grande de tercera generacion de Whisper, y `large-v3-turbo` es una version destilada del decoder que reduce el numero de capas para acelerar la inferencia a costa de una ligera perdida de precision.

La conversion a ggml la realiza G. Gerganov como parte del proyecto whisper.cpp. No hay entrenamiento adicional, RLHF ni fine-tuning en este repositorio: los ficheros son copias byte a byte identicas del repositorio original, verificables mediante los hashes SHA-256 publicados en la model card.

## Capacidades

- Transcripcion automatica del habla (ASR) multilingue.
- Traduccion de audio a texto en ingles (capacidad nativa de Whisper).
- Deteccion automatica del idioma del audio.
- Generacion de marcas de tiempo a nivel de segmento.
- Ejecucion en CPU sin dependencias de Python, gracias a whisper.cpp.
- Aceleracion opcional por GPU (CUDA, Metal, Vulkan, OpenCL) segun la compilacion de whisper.cpp.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo especializado en audio.

## Casos de uso

- Transcripcion local de reuniones y notas de voz: whisper.cpp ejecuta el modelo en CPU en un portatil sin GPU, permitiendo transcribir audio sin enviar datos a la nube.
- Aplicaciones de escritorio con dictado por voz: el espejo garantiza la disponibilidad de los pesos para que la app pueda descargarlos en la primera ejecucion.
- Subtitulado automatico de video: la generacion de marcas de tiempo de Whisper permite producir ficheros SRT directamente.
- Analisis de llamadas de atencion al cliente: transcripcion por lotes en servidores sin GPU dedicada usando la variante `large-v3-turbo-q5_0`, mas ligera.
- Traduccion de audio a ingles para contenidos en otros idiomas, aprovechando la tarea de traduccion nativa de Whisper.
- Sistemas embebidos y dispositivos de bajo consumo: el formato ggml y la cuantizacion q5_0 reducen el peso a 574 MB en la variante turbo, viable en Raspberry Pi y similares.
- Pipelines de accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en entornos sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del espejo no incluye metricas de WER ni comparativas; los resultados de referencia de Whisper large-v3 y large-v3-turbo pueden consultarse en la documentacion oficial de OpenAI y en el repositorio de whisper.cpp.

## Requisitos de hardware

- VRAM/RAM estimada: `ggml-large-v3-turbo-q5_0.bin` ocupa 574 MB en disco y requiere aproximadamente 0,6-1 GB de RAM en inferencia; `ggml-large-v3-q5_0.bin` ocupa 1,08 GB y requiere aproximadamente 1,2-1,5 GB.
- GPU recomendadas: funciona en CPU; con aceleracion, cualquier GPU NVIDIA con CUDA, Apple Silicon con Metal o GPU compatibles con Vulkan/OpenCL.
- Cabe en GPU de consumo: si, en cualquier GPU con 2 GB o mas de VRAM; tambien en CPU de gama media.
- Opciones de despliegue: whisper.cpp (binario nativo), bindings de whisper.cpp para Python, Rust, Go, Node.js, y aplicaciones que lo integran como Ollama-style wrappers; no esta pensado para vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y de la duracion del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| captaro/whisper.cpp-ggml (este) | ~1.550 M (large-v3) / ~809 M (turbo) | Ventanas de 30 s | MIT | ggml | Espejo en HF |
| ggerganov/whisper.cpp | Igual (origen) | Ventanas de 30 s | MIT | ggml | Repositorio original en HF |
| openai/whisper-large-v3 | ~1.550 M | Ventanas de 30 s | MIT | safetensors / PyTorch | HF oficial |
| faster-whisper (SYSTRAN) | Igual, reimplementado en CTranslate2 | Ventanas de 30 s | MIT | CTranslate2 | HF / GitHub |

La diferencia principal frente al original de OpenAI es el formato (ggml frente a PyTorch) y la ausencia de dependencias de Python. Frente a faster-whisper, whisper.cpp prioriza portabilidad en C/C++ y ejecucion en CPU sin Python.

## Limitaciones y advertencias

- Es un espejo sin modificaciones: no aporta mejoras ni correcciones sobre el repositorio original.
- La licencia MIT de Whisper permite uso comercial, pero conviene verificar los terminos del proyecto whisper.cpp y de los modelos base de OpenAI.
- La cuantizacion q5_0 introduce una perdida de precision respecto a los pesos originales en float16/float32; puede afectar al WER en audios ruidosos.
- Whisper tiende a alucinar texto en silencios o audios muy degradados, especialmente en idiomas poco representados.
- El contexto de audio esta limitado a ventanas de 30 segundos por segmento; audios largos requieren segmentacion.
- No hay datos de idiomas soportados en la model card; consultar la documentacion de Whisper para la lista real.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; su mantenimiento depende de un unico autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/captaro/whisper.cpp-ggml
- Repositorio original espejado: https://huggingface.co/ggerganov/whisper.cpp
- Revision concreta: https://huggingface.co/ggerganov/whisper.cpp/tree/5359861c739e955e79d9a303bcbc70fb988958b1
- Proyecto whisper.cpp en GitHub: https://github.com/ggerganov/whisper.cpp
- Modelos Whisper de OpenAI: https://github.com/openai/whisper
