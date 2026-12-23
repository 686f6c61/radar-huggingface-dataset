# litert-community/MiniTranslator-2B

## Resumen

MiniTranslator-2B es un modelo de traduccion automatica de 2.000 millones de parametros desarrollado originalmente por Caldalis y empaquetado por la comunidad litert-community en formato LiteRT-LM para inferencia en dispositivo (on-device). Traduce entre chino, ingles y otras 20 lenguas (japones, coreano, arabe, aleman, frances, espanol, ruso, bengali, checo, estonio, persa, hebreo, indonesio, kannada, rumano, tamil, telugu, tagalo, turco y ucraniano), lo que lo convierte en una alternativa ligera y multilingue para escenarios sin conexion o con requisitos de privacidad estrictos.

El repositorio no contiene los pesos originales en safetensors, sino dos ficheros `.litertlm` con pesos en int8 (2,55-2,56 GB) optimizados para el runtime LiteRT-LM de Google AI Edge. Esta orientado a moviles Android (Pixel 11 Pro, Snapdragon Galaxy S26), Mac con Apple Silicon y CPU Linux, y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en que demuestra que un modelo de traduccion de calidad razonable puede ejecutarse en un telefono movil con velocidades de decodificacion de 15-16 tokens/s, sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Caldalis/MiniTranslator-2B) |
| Parametros totales | 2B (2.000 millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2.048 tokens (`MiniTranslator-2B_int8_v0200.litertlm`); 4.096 tokens (`MiniTranslator-2B_int8.litertlm`) |
| Tipos de cuantizacion | int8; int8 dinamico |
| Idiomas soportados | 22: zh, en, ja, ko, ar, de, fr, es, ru, bn, cs, et, fa, he, id, kn, ro, ta, te, tl, tr, uk |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); no se distribuyen safetensors ni GGUF en este repo |
| Tamano del repositorio | 5,1 GB (dos ficheros de ~2,55 GB cada uno) |
| Libreria | litert-lm |
| Pipeline | translation |

## Arquitectura y entrenamiento

La model card de este repositorio no documenta la arquitectura interna ni el proceso de entrenamiento del modelo base Caldalis/MiniTranslator-2B; unicamente indica que se trata de una cuantizacion int8 del modelo original. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

Lo que si documenta el repositorio es el proceso de empaquetado para LiteRT-LM: dos ficheros con los mismos pesos int8 pero distinta gestion de contexto. `MiniTranslator-2B_int8_v0200.litertlm` esta optimizado para prompts y respuestas que quepan en 2.048 tokens y resulto mas rapido en GPU de Pixel 11 Pro, Snapdragon Galaxy S26 y Mac M4 Max. `MiniTranslator-2B_int8.litertlm` usa INT8 dinamico y admite hasta 4.096 tokens, con soporte en CPU y GPU de los mismos dispositivos. Se advierte de un posible problema en GPU con prompts superiores a ~2.048 tokens (copia incorrecta de numeros largos o repeticiones sin error), por lo que se recomienda CPU en esos casos.

## Capacidades

- Traduccion automatica entre 22 idiomas, con chino e ingles como lenguas centrales.
- Generacion de texto en modo prompt-respuesta, orientada exclusivamente a la tarea de traduccion.
- Instrucciones de traduccion en lenguaje natural (se indica el idioma destino con su nombre completo en el idioma del prompt).
- Ejecucion en dispositivo (on-device) mediante LiteRT-LM, sin llamadas a red.
- Decodificacion con `top-k 1` (greedy) recomendada en los ejemplos de la model card.
- Soporte de backend CPU y GPU en Android, macOS y Linux.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Traduccion offline en aplicaciones moviles Android: el modelo se ejecuta en la GPU de un Pixel 11 Pro o Snapdragon Galaxy S26 con 15-16 tokens/s de decodificacion, lo que permite traducir mensajes, correos o notas sin conexion y sin enviar datos a la nube.
- Traduccion de documentos cortos en el navegador o en escritorio: con 2.048-4.096 tokens de contexto, cubre articulos, correos y parrafos de extensión media en Mac M4 Max o CPU Linux mediante `litert-lm run`.
- Atencion al cliente multilingue en kioscos o dispositivos embebidos: al soportar 22 idiomas, puede traducir conversaciones de chat en tiempo real en entornos con requisitos de privacidad (sanidad, banca, administracion publica) donde no se permite salida a internet.
- Traduccion de subtitulos y transcripciones: el modelo admite prompts con texto fuente y devuelve solo la traduccion (se recomienda `Output only the translation`), lo que simplifica su integracion en pipelines de video.
- Procesamiento por lotes en servidor Linux: la model card reporta ejecuciones con `litert-lm` 0.19.0-0.20.1 en CPU Linux, util para traducir grandes volumenes de cadenas de interfaz o catalogos de producto sin GPU.
- Traduccion en aplicaciones de mensajeria y redes sociales: el bajo consumo de VRAM (2,55 GB de fichero) permite incrustarlo en apps de escritorio o moviles para traducir mensajes entrantes antes de mostrarlos.
- Investigacion en traduccion multilingue de bajos recursos: al incluir idiomas como bengali, kannada, tamil, telugu o tagalo, sirve como linea base reproducible bajo licencia Apache 2.0 para experimentos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de traduccion (BLEU, COMET, MMLU u otros) en la informacion disponible. La model card solo incluye mediciones de velocidad en CPU con LiteRT-LM v0.20.1, 4 hilos, prefill de 1.024 tokens y decodificacion de 256 tokens (rango de tres procesos):

| Dispositivo | Prefill (tokens/s) | Decode (tokens/s) | Time to first token (s) |
|---|---|---|---|
| Snapdragon Galaxy S26 (CPU, 4 hilos) | 235,40-238,76 | 15,30-16,37 | 4,35-4,42 |

No se aportan cifras de rendimiento para Pixel 11 Pro, Mac M4 Max ni GPU Android mas alla de la afirmacion cualitativa de que `MiniTranslator-2B_int8_v0200.litertlm` fue mas rapido en GPU que el otro fichero.

## Requisitos de hardware

- VRAM/RAM para inferencia: los ficheros pesan 2,55-2,56 GB en int8, por lo que se necesita al menos ~3 GB de memoria libre para cargar los pesos y algo mas para el contexto (hasta 4.096 tokens).
- GPU recomendadas: GPU de Pixel 11 Pro, GPU de Snapdragon Galaxy S26, GPU de Mac M4 Max (probado con exito segun la model card). No se mencionan A100, H100 ni RTX 4090, pero por tamano el modelo cabe en cualquier GPU consumer con 4 GB o mas de VRAM.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 4 GB de VRAM; tambien en CPU de moviles y portatiles.
- Opciones de despliegue: LiteRT-LM (CLI `litert-lm run` y API Python `send_message`/`send_message_async`), con backends CPU y GPU. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en este repositorio.
- Latencia y throughput: en Snapdragon Galaxy S26 con CPU de 4 hilos, 235-239 tokens/s de prefill, 15-16 tokens/s de decodificacion y 4,35-4,42 s hasta el primer token.
- Requisito de software: `litert-lm` 0.20.1 requiere Python 3.10 o superior; se han probado versiones 0.18.1 a 0.20.2 segun backend.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La model card menciona Qwen3-0.6B y LFM2.5-350M solo como referencias de pruebas de runtime (crashes y timeouts de LiteRT-LM), no como alternativas de traduccion comparables. Por tanto, la comparativa cuantitativa figura como no disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniTranslator-2B (litert-community) | 2B | 2.048 / 4.096 | Apache 2.0 | `.litertlm` int8 | 22 idiomas, on-device |
| Caldalis/MiniTranslator-2B (base) | 2B | no disponible | Apache 2.0 (segun repo derivado) | no disponible | Modelo original |
| Qwen3-0.6B | 0,6B | no disponible | no disponible | no disponible | Solo citado en pruebas de runtime |
| LFM2.5-350M (int4) | 0,35B | no disponible | no disponible | no disponible | Solo citado en pruebas de runtime |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al ser un modelo de traduccion, es probable que herede sesgos de sus datos de entrenamiento, pero no se detallan.
- Riesgo de alucinacion: no se cuantifica, aunque en tareas de traduccion el riesgo tipico es la omision o invencion de contenido; se recomienda validar en produccion.
- Contexto limitado: 2.048 tokens en `MiniTranslator-2B_int8_v0200.litertlm` y 4.096 en `MiniTranslator-2B_int8.litertlm`; el prompt, la plantilla de chat y la respuesta deben caber en ese limite.
- Posible fallo en GPU con `MiniTranslator-2B_int8.litertlm` cuando el prompt supera ~2.048 tokens: copia incorrecta de numeros largos o repeticiones sin error. Se recomienda CPU en esos casos.
- En Mac GPU no se verificaron las respuestas de ninguno de los dos ficheros.
- Problemas conocidos de LiteRT-LM: timeouts `DEADLINE_EXCEEDED` a los 10 minutos en `send_message` bloqueante (versiones 0.18.1-0.20.0); fallos en cascada tras un error de contexto en 0.18.1 y 0.19.1; crash SIGSEGV en Pixel 8a con builds Android v0.18.0/v0.18.1 (issue #3986 de LiteRT-LM).
- Descargas interrumpidas sin error pueden quedar en cache (`~/.litert-lm/cache/huggingface/litert-community/MiniTranslator-2B/`) y reutilizarse; borrar el `.litertlm` afectado si aparece un bus error o `too large for file size`.
- En scripts, anadir `< /dev/null` para evitar que `litert-lm run` lea stdin como texto de prompt.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; revisar obligaciones de aviso de licencia.
- El repositorio no ofrece pesos en safetensors ni GGUF, lo que limita su uso fuera del runtime LiteRT-LM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/MiniTranslator-2B
- Modelo base: https://huggingface.co/Caldalis/MiniTranslator-2B
- Issue de LiteRT-LM #3986 (crash en Pixel 8a): https://github.com/google-ai-edge/LiteRT-LM/issues/3986
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
