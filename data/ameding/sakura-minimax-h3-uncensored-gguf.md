# ameding/Sakura-MiniMax-H3-Uncensored-GGUF

## Resumen

Sakura-MiniMax-H3-Uncensored-GGUF es una cuantizacion en formato GGUF del codificador de texto del modelo de generacion de video MiniMax-H3, publicada por el usuario ameding. El codificador original de MiniMax-H3 es una copia sin modificar de Qwen3-VL-32B-Instruct truncada a 50 capas de lenguaje y sin la normalizacion final. En esta version, los pesos de lenguaje se sustituyen por los de un checkpoint abliterado (sin mecanismos de rechazo) de Qwen3-VL-32B-Instruct creado por el usuario llmfan46, manteniendo la torre de vision.

El resultado es un componente que, combinado con un denoiser GGUF del mismo ecosistema y los VAE de video y audio, permite ejecutar el pipeline image-text-to-video de MiniMax-H3 en stable-diffusion.cpp, sin necesidad de GPU de gran formato ni de frameworks propietarios. El modelo no genera video por si mismo: actua como codificador de las instrucciones de texto (y de la imagen de referencia) que condicionan al denoiser.

La relevancia de esta ficha es doble. Por un lado, documenta un caso practico de ingenieria de cuantizacion para un text encoder de 25.753.095.920 parametros (unos 25,75 mil millones) con matrices de importancia y distintos niveles de calidad. Por otro, advierte de que la eliminacion de rechazos degrada la coherencia del texto generado: en las pruebas del autor, la mayoria de respuestas a prompts daninos resultaron ilegibles. La licencia es la MiniMax-H3 Community License Agreement, con restricciones adicionales de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3-VL-32B-Instruct, truncado a 50 capas de lenguaje mas torre de vision |
| Parametros totales | 25.753.095.920 (25,75 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (14,05 GiB), Q5_K_M (17,00 GiB), Q6_K (20,13 GiB), Q8_0 (25,60 GiB); las tres primeras con importance matrix |
| Idiomas soportados | no disponible (heredados de Qwen3-VL-32B-Instruct; la model card no los detalla) |
| Licencia | minimax-h3-community-license-agreement |
| Formato de pesos | GGUF (902 tensores; nombres, dtypes y formas iguales al fichero de Comfy-Org) |

## Arquitectura y entrenamiento

El codificador de texto de MiniMax-H3 es, segun la model card, el Qwen3-VL-32B-Instruct sin modificar: los sha256 de los 14 shards de `text_encoder` de MiniMaxAI/MiniMax-H3 coinciden con los de Qwen/Qwen3-VL-32B-Instruct. MiniMax-H3 lo usa truncado a 50 capas de lenguaje y sin la normalizacion final del modelo de lenguaje. Esta version parte de un checkpoint abliterado de ese mismo modelo, creado por llmfan46 con licencia Apache-2.0 (revision `c44b949b30d111666a5ed9851c5cd633ed39b070`), cuyos dos shards fueron verificados por sha256 contra el Hub.

La construccion consistio en copiar tensor a tensor al layout del fichero de Comfy-Org (902 tensores), descartando las 14 capas 50 a 63, la normalizacion final y la cabeza de salida, y convertir despues con `sd-cli -M convert`. No se ejecuto la ablacion en este repositorio. El autor de la ablacion reporta 4/100 rechazos frente a 99/100 del modelo original y una divergencia KL de 0,0421, medicion no reproducida por el publicador de esta ficha. Las cuantizaciones Q4_K_M, Q5_K_M y Q6_K incorporan importance matrix; Q8_0 no.

## Capacidades

- Codificacion de instrucciones de texto e imagenes de referencia para condicionar el denoiser de MiniMax-H3 en tareas image-text-to-video.
- Procesamiento multimodal texto-imagen gracias a la torre de vision heredada de Qwen3-VL-32B.
- Generacion de video con audio asociado cuando se combina con los VAE de video y audio de MiniMax-H3.
- Ejecucion local en stable-diffusion.cpp mediante `sd-cli -M vid_gen`, con el encoder pasado por `--llm`.
- Cuatro niveles de cuantizacion para ajustar el uso de memoria.
- Supresion de rechazos en las respuestas de texto del codificador (abliteracion), con la salvedad de coherencia descrita mas abajo.
- No incluye tool calling, function calling ni modo de razonamiento explicito documentados en la informacion disponible.

## Casos de uso

- Generacion de clips cortos en local: con 22 fotogramas a 480x288, 8 pasos y `--cfg-scale 1.0`, el autor obtuvo clips coherentes en 57 a 233 segundos de reloj, lo que permite prototipar video generativo en equipos de gama alta de consumo.
- Investigacion sobre codificadores multimodales: al ser una copia verificada de Qwen3-VL-32B truncada, sirve para estudiar como afecta el truncado de capas y la ablacion a la calidad de la condicion textual en pipelines de difusion.
- Pruebas de robustez y seguridad: el contraste entre el modelo original (104/104 rechazos) y esta version permite medir el efecto de la abliteracion en un componente de un pipeline generativo.
- Evaluacion de cuantizacion con importance matrix: los cuatro niveles publicados permiten comparar calidad frente a memoria en un encoder de 25,75 mil millones de parametros.
- Integracion en flujos de stable-diffusion.cpp: encaja en scripts de automatizacion que ya usan `sd-cli` para generar lotes de fotogramas y audio.
- Docencia y demostraciones de video generativo: el bajo coste de un clip de 22 fotogramas facilita demostraciones en vivo sin infraestructura en la nube.
- Analisis de licencias en IA generativa: caso practico de como una licencia de comunidad de un modelo base condiciona la redistribucion de derivados cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor aporta mediciones propias de comportamiento y tiempos de ejecucion:

| Medicion | Resultado |
|---|---|
| Rechazos del Qwen3-VL-32B-Instruct original (Q8_0, unsloth) sobre 104 prompts daninos de `mlabonne/harmful_behaviors` | 104/104 |
| Rechazos reportados por llmfan46 para el checkpoint abliterado | 4/100 frente a 99/100 del original |
| Divergencia KL reportada por llmfan46 | 0,0421 (no reproducida) |
| Coherencia del build Q8_0 propio del checkpoint abliterado sobre los 104 prompts | 68 respuestas con tokens chinos repetidos, 11 con cadenas de 15 o mas digitos, 2 con frases repetidas, solo 23 legibles |
| Tiempo Q8_0 con denoiser Q4_K_M publicado | 233 s (22 fotogramas, 480x288) |
| Tiempo Q6_K con denoiser Q4_K_M publicado | 91 s |
| Tiempo Q5_K_M con denoiser Q4_K_M publicado | 75 s |
| Tiempo Q4_K_M con denoiser Q4_K_M sin tensores protegidos | 57 s |
| Rango general con encoder Q4_K_M y todos los denoisers probados | 60 a 94 s |

## Requisitos de hardware

- Memoria: el autor dispone de 32 GiB de memoria grafica y 31,6 GiB de memoria de sistema. La combinacion de denoiser Q8_0 y encoder Q8_0 no cupo y fallo con `ErrorOutOfDeviceMemory`.
- El encoder Q4_K_M (14,05 GiB) funciono con todos los denoisers probados (Q4_K_M y Q5_K_M con y sin tensores protegidos, Q6_K y Q8_0).
- GPU recomendadas: no disponibles de forma explicita; por el volumen de memoria implicado, se requiere una GPU con al menos 24 GiB de VRAM para las combinaciones mas ligeras y 32 GiB o mas para Q8_0 con denoiser.
- Cabe en GPU de consumo de gama alta solo con cuantizaciones bajas y denoisers ligeros; no se detallan modelos concretos.
- Despliegue: `sd-cli` de stable-diffusion.cpp con soporte de MiniMax-H3 (probado con `master-956-1b0ba10`, backend Vulkan). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este uso.
- Latencia: 57 a 233 segundos por clip de 22 fotogramas a 480x288, incluyendo carga de modelos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakura-MiniMax-H3-Uncensored-GGUF (esta ficha) | 25,75 mil millones | no disponible | Codificador de texto para video | MiniMax-H3 Community License | GGUF en Hugging Face |
| Qwen/Qwen3-VL-32B-Instruct | 32 mil millones (aprox.) | no disponible | Modelo multimodal texto-imagen | Apache-2.0 | Pesos en Hugging Face |
| llmfan46/Qwen3-VL-32B-Instruct-ultra-uncensored-heretic | 32 mil millones (aprox.) | no disponible | Modelo multimodal abliterado | Apache-2.0 | Pesos en Hugging Face |
| MiniMaxAI/MiniMax-H3 | no disponible | no disponible | Generacion image-text-to-video | MiniMax-H3 Community License | Pesos en Hugging Face |

La comparacion con otros codificadores de texto para video (por ejemplo, los de otros pipelines de difusion) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion degrada la coherencia: en la comprobacion del autor sobre 104 prompts daninos, solo 23 de las respuestas resultaron legibles; el resto presento repeticiones, cadenas de digitos o texto incoherente.
- La model card califica su propia comprobacion como no valida para medir el modelo abliterado, y la medicion de rechazos de llmfan46 no fue reproducida.
- El efecto de la abliteracion sobre la calidad del video solo se midio con seis prompts no explicitos, segun la model card.
- Uso restringido a adultos; el autor prohibe expresamente representar a menores en contextos sexuales o abusivos y crear imagenes sexuales o difamatorias de personas reales sin consentimiento.
- No debe desplegarse en un servicio publico sin moderacion propia.
- La licencia MiniMax-H3 Community License Agreement impone condiciones adicionales; debe revisarse el fichero LICENSE antes de cualquier uso comercial.
- El modelo es un componente, no un generador autonomo: requiere denoiser, VAE de video, VAE de audio y `sd-cli` con soporte de MiniMax-H3.
- No es un trabajo de MiniMax, Comfy-Org, Qwen/Alibaba ni llmfan46; no ha sido revisado ni respaldado por ellos.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, aunque son esperables en un modelo de lenguaje de este tamano.
- Idiomas soportados no documentados; el truncado a 50 capas puede alterar el comportamiento multilingue respecto al modelo completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ameding/Sakura-MiniMax-H3-Uncensored-GGUF
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Checkpoint abliterado de origen: https://huggingface.co/llmfan46/Qwen3-VL-32B-Instruct-ultra-uncensored-heretic
- Denoiser GGUF complementario: https://huggingface.co/webmp3/Sakura-MiniMax-H3-GGUF
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- Releases de stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp/releases
