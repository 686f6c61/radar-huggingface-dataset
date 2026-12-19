# babybirdprd/Qwen4-35B-A3B-Abliterated-Hears-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Abliterated-Hears-NVFP4-Basalt es un paquete de inferencia en un unico fichero (formato Basalt) que combina el modelo de lenguaje Qwen4-35B-A3B en su variante "abliterated" (con los mecanismos de rechazo reducidos), cuantizado en NVFP4, con un modulo de escucha ("ear") derivado de Qwen3-Omni-30B-A3B-Instruct. El resultado es un modelo audio-texto que recibe audio directamente en lugar de texto transcrito: el usuario habla y el modelo responde al sonido sin un sistema de reconocimiento de voz intermedio, manteniendo ademas las capacidades de texto, imagen y video del modelo base.

Lo desarrolla el usuario babybirdprd como proyecto independiente sobre el trabajo de terceros: el pack cuantizado de Shockem, el drafter DFlash 2 de RadixArk, el runtime Basalt de Jesus Gulfo y los modelos base de la familia Qwen. Su relevancia practica es que demuestra un pipeline de voz a respuesta completamente local sobre una GPU de consumo (RTX 5060 Ti de 16 GB), con una latencia mediana de 142 ms desde el fin del habla hasta la primera palabra de la respuesta y una tasa de acierto de 39/40 en preguntas habladas, tanto en grabacion completa como en streaming.

El fichero ocupa 39.151.739.068 bytes (unos 39,2 GB) y se distribuye bajo licencia Apache 2.0. El modelo esta pensado exclusivamente para ingles y requiere una rama especifica del runtime Basalt (`qwen4-lora-speech`) para aprovechar la parte de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4-35B-A3B) con torre de vision, drafters de decodificacion especulativa y modulo de audio acoplado (encoder y cinco primeras capas thinker de Qwen3-Omni-30B-A3B-Instruct) |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B); el modulo de audio anade 4,5 GB de encoder mas 235 MB de adaptador |
| Parametros activos | A3B (aproximadamente 3B activos, segun la nomenclatura del modelo base) |
| Longitud de contexto | 32.768 tokens en la configuracion de ejemplo (`--max-context 32768`); el maximo del modelo base no esta detallado en la informacion disponible |
| Tipos de cuantizacion | NVFP4 para el modelo de lenguaje; FP8 para los expertos del encoder de audio |
| Idiomas soportados | Ingles unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (fichero unico propietario del runtime Basalt); el modulo de audio aislado se ofrece tambien para PyTorch |

## Arquitectura y entrenamiento

El componente principal es Qwen4-35B-A3B, un transformer de mezcla de expertos con unos 35B de parametros totales y aproximadamente 3B activos por token. Sobre el se han incorporado drafters de decodificacion especulativa procedentes de RadixArk/Qwen4-35B-A3B-Dflash2, una torre de vision y el tokenizador originales. La variante "abliterated" reduce la tasa de rechazos del modelo; la model card remite al repositorio de origen para los detalles del metodo y sus mediciones.

La parte de audio ("ear") reutiliza el encoder de audio y las cinco primeras capas del bloque thinker de Qwen3-Omni-30B-A3B-Instruct, con los expertos en FP8. Entre esa representacion auditiva y Qwen4 se intercala un adaptador de 235 MB, entrenado especificamente para este emparejamiento, que se inserta despues de la cuarta capa del modelo de lenguaje y traduce lo que "oye" el encoder a un espacio que Qwen4 puede consumir. El adaptador se entreno con LibriSpeech (CC BY 4.0). Se anade ademas un detector de pausas de 8 KB entrenado con voz sintetica, VoxPopuli (CC0) y YODAS (CC BY 4.0), que estima la probabilidad de que el hablante haya terminado de hablar. No se documentan en la informacion disponible el numero de tokens de entrenamiento del modelo base ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto, razonamiento, codigo y matematicas heredadas de Qwen4-35B-A3B.
- Entrada de audio directa (audio-text-to-text): el modelo responde al contenido del sonido sin transcripcion intermedia.
- Escucha en streaming: puede procesar el audio mientras se habla, estimar la probabilidad de fin de turno y emitir transcripciones.
- Transcripcion de voz con alta fidelidad en ingles: 0 errores de palabra en 317 palabras en las pruebas publicadas.
- Procesamiento de imagen y video, segun la model card ("text, pictures and video work as before"), gracias a la torre de vision incluida.
- Soporte de tool calling y function calling: no se menciona explicitamente en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no se detallan en la informacion disponible.
- Modo de razonamiento ("thinking"): el modelo se evaluo con thinking desactivado; la model card no describe un modo thinking especifico.
- Variante "abliterated": menor tasa de rechazo ante peticiones que el modelo original declinaria.

## Casos de uso

- Asistentes de voz locales sin nube: el modelo recibe el audio directamente y responde en unos 142 ms medianos tras el fin del habla, lo que permite conversaciones naturales en una GPU de 16 GB sin depender de servicios externos de STT.
- Dictado y transcripcion en tiempo real: con 0 errores de palabra en 317 palabras y soporte de streaming, es adecuado para transcribir comandos o notas de voz en ingles mientras se hablan.
- Automatizacion del hogar o del escritorio por voz: el detector de pausas permite segmentar comandos hablados; la model card recomienda pedir primero la transcripcion y actuar sobre ella para manejar correcciones dentro de la frase.
- Analisis de grabaciones de hasta 5 minutos: el modulo de audio acepta un unico sonido de hasta 5 minutos en WAV, util para resumir o responder preguntas sobre reuniones y notas de voz.
- Pipelines multimodales con audio y vision: al conservar la torre de vision y las capacidades de texto, permite flujos que combinen una imagen o un video con una pregunta hablada.
- Investigacion sobre modelos sin censura y evaluacion de robustez: la variante abliterated sirve para estudiar el comportamiento de modelos con rechazos reducidos en tareas de analisis de contenido.
- Prototipado de interfaces conversacionales en Windows: el runtime Basalt expone una pagina de chat en `http://127.0.0.1:8080` y una API compatible con `/v1/chat/completions`, lo que facilita integrar el modelo en aplicaciones locales.

## Benchmarks y rendimiento

Resultados medidos por el autor con este fichero a traves de la API, en una RTX 5060 Ti (16 GB) y con thinking desactivado:

| Prueba | Resultado |
|---|---|
| 40 preguntas habladas (voces sinteticas), grabacion completa | 39/40 respuestas correctas |
| Las mismas 40 preguntas, en streaming mientras se habla | 39/40 respuestas correctas |
| Latencia de fin del habla a primera palabra de la respuesta | 142 ms (mediana) |
| Errores de palabra al pedir transcripcion | 0 en 317 palabras |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero completo ocupa unos 39,2 GB en disco; en ejecucion cabe en una GPU de 16 GB gracias a la cuantizacion NVFP4, con el modulo de audio consumiendo unos 5 GB adicionales de VRAM.
- GPU recomendadas: NVIDIA RTX 50-series (la model card indica que 16 GB son suficientes; las pruebas se hicieron en una RTX 5060 Ti). No se mencionan A100, H100 ni RTX 4090 en la informacion disponible.
- RAM del sistema: 32 GB o mas (el proceso usa unos 20 GB).
- Almacenamiento: SSD con 40 GB libres.
- Software: CUDA 13 (cuBLAS) y la rama `qwen4-lora-speech` del fork de Basalt de stepupgaming; en Linux habria que compilar esa rama, ya que solo se ha probado en Windows.
- Despliegue: runtime Basalt (`bin/basalt serve --model ... --kv int8 --max-context 32768`), con chat web en el puerto 8080 y API en `/v1`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 142 ms de mediana desde el fin del habla hasta la primera palabra; las respuestas de texto son entre un 12 % y un 17 % mas lentas con el modulo de audio cargado. El modulo se puede descargar con `POST /v1/audio/unload` (aproximadamente un segundo) y se recarga automaticamente con el siguiente sonido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-Hears-NVFP4-Basalt | 35B totales / ~3B activos | 32.768 (configuracion de ejemplo) | Si, directa y en streaming | Ingles | Apache 2.0 | Hugging Face, runtime Basalt |
| Qwen4-35B-A3B-Hears-NVFP4-Basalt | 35B totales / ~3B activos | No disponible | Si | No disponible | Apache 2.0 | Hugging Face (mencionado en la model card) |
| Qwen3-Omni-30B-A3B-Instruct | 30B totales / ~3B activos | No disponible | Si (modelo multimodal nativo) | No disponible | No disponible | Hugging Face |
| Qwen4-35B-A3B-Abliterated-NVFP4-Basalt (Shockem) | 35B totales / ~3B activos | No disponible | No (solo texto, imagen y video) | No disponible | Apache 2.0 | Hugging Face |

La diferencia clave frente a los dos ultimos es que este paquete anade la escucha directa de audio a un modelo Qwen4 ya cuantizado, mientras que Qwen3-Omni es un modelo multimodal nativo de distinta generacion. No se dispone de comparativas de rendimiento entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: no se entreno ni probo ningun otro idioma.
- Nombres propios debiles: nombres de aplicaciones, productos y personas suelen confundirse con palabras de sonido similar.
- Correcciones dentro de una frase ("open Steam, no wait, Epic Games") se pasan por alto a menudo si se pide una accion directamente; conviene pedir primero la transcripcion y actuar sobre ella.
- El detector de pausas es solo una sugerencia: toma un tercio o mas de las pausas internas de un comando como fin de turno, por lo que no debe disparar acciones irreversibles.
- Solo voz: musica, eventos sonoros, emocion e identificacion del hablante no se han probado.
- Audio en WAV unicamente, con un maximo de 5 minutos por sonido.
- El modulo de audio consume unos 5 GB de VRAM y ralentiza las respuestas de texto entre un 12 % y un 17 % mientras esta cargado.
- Requiere la rama `qwen4-lora-speech` del fork de Basalt; otras builds de Basalt 0.9.0 abren el fichero solo para texto.
- Solo se ha probado en Windows; en Linux hay que compilar la rama manualmente.
- La variante abliterated reduce los rechazos del modelo, lo que implica un mayor riesgo de generar contenido inapropiado o no filtrado en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; el modelo hereda el comportamiento del base y el adaptador de audio puede introducir errores de interpretacion.
- Restricciones de licencia: Apache 2.0 en todos los componentes, pero el proyecto es independiente y no esta respaldado por el equipo Qwen, RadixArk, Shockem ni el autor de Basalt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/babybirdprd/Qwen4-35B-A3B-Abliterated-Hears-NVFP4-Basalt
- Modulo de audio aislado: https://huggingface.co/babybirdprd/Qwen4-35B-A3B-Streaming-Ear
- Pack Qwen4 abliterated NVFP4 de Shockem: https://huggingface.co/Shockem/Qwen4-35B-A3B-Abliterated-NVFP4-Basalt
- Modelo base Qwen3-Omni: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Drafter DFlash 2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Basalt (fork con soporte de audio): https://github.com/stepupgaming/basalt/tree/qwen4-lora-speech
- Runtime Basalt original: https://github.com/jesdga95/basalt
- Documentacion de audio de Basalt: https://github.com/stepupgaming/basalt/blob/qwen4-lora-speech/docs/sound.md
- Releases de Basalt: https://github.com/stepupgaming/basalt/releases
- Guia de instalacion de uv: https://docs.astral.sh/uv/getting-started/installation/
- Dataset LibriSpeech: https://www.openslr.org/12
- Dataset VoxPopuli: https://github.com/facebookresearch/voxpopuli
- Dataset YODAS: https://huggingface.co/datasets/espnet/yodas1.1
