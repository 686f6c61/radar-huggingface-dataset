# natt305/Qwen3-ForcedAligner-0.6B-GGUF

## Resumen

Qwen3-ForcedAligner-0.6B es un modelo de alineamiento forzado (forced alignment) desarrollado por el equipo Qwen. Dado un audio de voz y su transcripcion correspondiente, el modelo predice las marcas temporales de inicio y fin de cada palabra. No es un modelo de reconocimiento automatico del habla (ASR) generativo: la transcripcion es una entrada obligatoria, y el modelo se limita a localizar cada palabra dentro de la senal de audio.

La version aqui descrita, natt305/Qwen3-ForcedAligner-0.6B-GGUF, es una conversion a formato GGUF realizada por un tercero (natt305) a partir de los pesos originales en safetensors. Los tensores cuantizables se han convertido a Q8_0, mientras que el resto se mantiene en los formatos seleccionados por el conversor. El resultado es un unico fichero de aproximadamente 1,13 GB (1.129.911.072 bytes) pensado para inferencia local mediante el runtime audio.cpp, en su version v0.9.8.

El modelo base tiene 0,6 mil millones de parametros y emplea una arquitectura de prediccion de marcas temporales no autorregresiva. Su interes practico esta en tareas de sincronizacion: subtitulado, resaltado de palabras durante la reproduccion, navegacion por transcripciones y costura de ventanas ASR solapadas. La licencia es Apache-2.0, lo que facilita su uso comercial, aunque la validacion local de esta conversion concreta se limito a voz sintetica en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Prediccion de marcas temporales no autorregresiva (familia Qwen3) |
| Parametros totales | 0,6 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 para tensores elegibles; resto en formatos seleccionados por el conversor |
| Idiomas soportados | zh, en, yue, fr, de, it, ja, ko, pt, ru, es |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero unico con especificacion de modelo y recursos sidecar embebidos) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura de prediccion de marcas temporales no autorregresiva: en lugar de generar texto token a token, estima directamente los intervalos de inicio y fin de cada palabra a partir del audio y de la transcripcion proporcionada. Esta orientacion lo diferencia de los modelos ASR generativos y lo situa en la categoria de alineadores especializados, donde la precision temporal prima sobre la generacion de contenido.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. La conversion a GGUF se realizo en dos pasos: primero se genero un GGUF en F16 desde el `model.safetensors` original y despues se cuantizo a Q8_0, usando la especificacion de modelo `qwen3_forced_aligner` de audio.cpp. En la conversion se omitieron los recursos Nagisa adicionales y el diccionario coreano descritos en la documentacion actual de audio.cpp, por lo que la paridad de segmentacion en japones y coreano con la implementacion oficial queda sin verificar.

## Capacidades

- Alineamiento forzado de palabras: devuelve intervalos de inicio y fin por palabra a partir de audio y transcripcion.
- Prediccion de marcas temporales a nivel de palabra, con salida en muestras de audio que se convierten a segundos segun la frecuencia de muestreo de entrada.
- Soporte multilingue declarado para once idiomas: chino, ingles, cantonés, frances, aleman, italiano, japones, coreano, portugues, ruso y espanol.
- Integracion con audio.cpp mediante CLI y API C en proceso, con entrada de audio PCM float32.
- Ejecucion en CPU, Vulkan y CUDA (probado con CUDA 13.3).
- No soporta generacion de texto libre, tool calling, razonamiento multi-paso ni capacidades de vision o audio generativo: su funcion esta acotada al alineamiento.

## Casos de uso

- Subtitulado automatico: dado un audio y su transcripcion, el modelo genera marcas temporales por palabra que se agrupan en subtitulos con tiempos precisos, evitando el desajuste tipico de los subtitulos generados solo por ASR.
- Resaltado de palabras durante la reproduccion (karaoke): los intervalos por palabra permiten sincronizar la iluminacion o el scroll de la transcripcion con el audio en reproductores y herramientas de accesibilidad.
- Navegacion y busqueda en transcripciones: al conocer la posicion exacta de cada palabra, una aplicacion puede saltar al instante del audio donde se pronuncio un termino buscado.
- Edicion de audio basada en texto: herramientas que permiten cortar, silenciar o reordenar fragmentos de una grabacion seleccionando palabras en la transcripcion, usando los limites temporales devueltos por el modelo.
- Costura de ventanas ASR solapadas: en pipelines de reconocimiento por tramos, las marcas temporales por palabra permiten alinear y fusionar sin duplicados las salidas de ventanas consecutivas.
- Verificacion de pronunciacion y evaluacion oral: comparar la duracion real de cada palabra con la esperada ayuda a detectar omisiones, repeticiones o ritmo anomalo en grabaciones de aprendices de idiomas.
- Control de calidad de transcripciones: si una palabra de la transcripcion no encuentra un intervalo coherente en el audio, puede marcarse como posible error de transcripcion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion documentada es local y cualitativa: dos clips de voz sintetica en ingles generados con Windows SAPI, de aproximadamente 11,64 segundos (24 palabras) y 24,38 segundos (54 palabras). En el clip corto, los intervalos devueltos fueron monotonos y quedaron dentro de la duracion del audio, y las ejecuciones en CPU y CUDA produjeron etiquetas de palabra e inicios de muestra identicos. No se aportan cifras de MMLU, WER ni metricas de error temporal.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q8_0 ocupa aproximadamente 1,13 GB; con overhead de runtime, cabe holgadamente en GPUs con 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU compatible con CUDA 13.3 o Vulkan; no requiere aceleradores de gama alta como A100 o H100 para un modelo de este tamano.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU de consumo moderna con 4 GB o mas; tambien funciona en CPU.
- Opciones de despliegue: audio.cpp v0.9.8 (CLI y API C en proceso), con backends CPU, Vulkan y CUDA. La compatibilidad con otros runtimes GGUF (llama.cpp, Ollama, vLLM, TGI) requiere verificacion independiente y no esta garantizada.
- Latencia y throughput: no disponibles. La validacion se realizo sobre clips de 11,64 y 24,38 segundos, pero no se publican tiempos de ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ForcedAligner-0.6B (este GGUF) | 0,6 B | no disponible | Alineamiento forzado | Apache-2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3-ForcedAligner-0.6B (original) | 0,6 B | no disponible | Alineamiento forzado | Apache-2.0 | Hugging Face (safetensors) |
| Whisper (variantes) | 39 M - 1,55 B | 30 s de audio | ASR (no alineamiento) | MIT / Apache-2.0 | Hugging Face, amplia adopcion |
| Montreal Forced Aligner (MFA) | no aplica (basado en HMM/GMM) | no aplica | Alineamiento forzado | MIT | GitHub, herramientas de escritorio |

La comparativa con alternativas especificas de alineamiento neuronal queda limitada porque la informacion proporcionada no incluye datos de rendimiento del modelo ni de sus competidores directos. Whisper no realiza alineamiento forzado como tarea principal, y MFA es una herramienta clasica no neuronal, por lo que la comparacion se ofrece solo como referencia de categoria.

## Limitaciones y advertencias

- Requiere transcripcion exacta: palabras incorrectas, ausentes o sobrantes en la transcripcion pueden producir marcas temporales enganosas.
- La confianza devuelta por el runtime probado fue siempre 0; debe tratarse como no disponible hasta verificar su semantica para esta combinacion de runtime y modelo.
- La validacion local de esta conversion se limito a voz sintetica en ingles; el resto de idiomas declarados no se ha verificado en este checkpoint.
- La segmentacion en japones y coreano puede diferir de la implementacion oficial, ya que se omitieron los recursos Nagisa y el diccionario coreano durante la conversion.
- La compatibilidad con runtimes GGUF distintos de audio.cpp no esta verificada.
- No se documentan sesgos conocidos ni tasas de alucinacion; al no ser un modelo generativo, el riesgo de alucinacion de texto es bajo, pero si existe riesgo de marcas temporales erroneas ante desajustes audio-transcripcion.
- Licencia Apache-2.0 en el modelo base y en esta conversion, lo que permite uso comercial; conviene revisar igualmente las condiciones del runtime audio.cpp.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de una conversion reciente y poco contrastada.

## Enlaces

- [natt305/Qwen3-ForcedAligner-0.6B-GGUF en Hugging Face](https://huggingface.co/natt305/Qwen3-ForcedAligner-0.6B-GGUF)
- [Qwen/Qwen3-ForcedAligner-0.6B (modelo base)](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B)
- [Documentacion del alineador en audio.cpp](https://github.com/0xShug0/audio.cpp/blob/main/docs/models/qwen3_forced_aligner.md)
- [Documentacion de la API C de audio.cpp](https://github.com/0xShug0/audio.cpp/blob/main/docs/c_api.md)
