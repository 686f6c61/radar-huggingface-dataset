# kgrujcic-tt/minimax-h3-qb2

## Resumen

`kgrujcic-tt/minimax-h3-qb2` es un paquete de despliegue experimental que sirve el modelo de generacion de video y audio `MiniMaxAI/MiniMax-H3` sobre hardware Tenstorrent p300x2 (QuietBox 2). Se trata de un contenedor preconfigurado con un unico punto de operacion: generacion texto-a-video-con-audio (t2va) a 1344 x 768, 124 fotogramas a 24 fps (5,2 segundos) y 4 pasos de difusion, empleando el adaptador Turbo de lightx2v.

El modelo subyacente es un diffusion transformer de 50 bloques que opera sobre latentes conjuntos de video y audio, condicionado por un codificador de texto Qwen3-VL y decodificado mediante un VAE de video y otro de audio. El paquete no expone una API compatible con OpenAI, sino el servidor HTTP propio del modelo en el puerto 20000, con endpoints para crear jobs, consultar su estado y descargar el mp4 resultante.

Su relevancia es acotada pero tecnica: demuestra la ejecucion de un modelo generativo multimodal de gran tamano sobre aceleradores Tenstorrent con un punto de operacion fijo y reproducible (mismos hashes de fotogramas y audio para el mismo prompt y semilla). No obstante, las advertencias del propio autor sobre la configuracion electrica forzada (760 mV y 1000 MHz) y el uso de un host de evaluacion aislado lo convierten en un artefacto de investigacion, no en un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer de 50 bloques sobre latentes conjuntos de video y audio, condicionado por Qwen3-VL y decodificado con VAE de video y VAE de audio |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (prompt limitado a 306 tokens del tokenizador del modelo, aproximadamente 250 palabras en ingles) |
| Tipos de cuantizacion | no disponible (el sufijo "qb2" hace referencia al QuietBox 2, no a una cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement |
| Formato de pesos | no disponible (el repo ocupa 1,1 GB y los checkpoints base se descargan aparte: `MiniMaxAI/MiniMax-H3` y `lightx2v/Minimax-h3-Turbo`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un diffusion transformer de 50 bloques que genera de forma conjunta latentes de video y de audio a partir de un prompt textual. La condicion textual la aporta un codificador Qwen3-VL, y la salida se decodifica con dos VAE independientes: uno de video y otro de audio. El paquete incorpora el adaptador `lightx2v/Minimax-h3-Turbo`, que reduce la generacion a 4 pasos de difusion (forward passes), lo que explica el coste de denoising de 20,61 segundos en el punto servido.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El paquete es un finetune/derivado del modelo base `MiniMaxAI/MiniMax-H3` (commit `42ed227ee7df40d41602854ae760620d6eb651fe`) y del adaptador Turbo (commit `3ec17a324ced54151364f24f8b5fb6bf7e26414f`), empaquetado con `tt-model-manager` 0.1.0 (schema de manifiesto 5.1). La innovacion destacable no es del modelo en si, sino del despliegue: compilacion de kernels para el dispositivo Tenstorrent, cache de pesos convertidos y un punto de operacion unico con resultados deterministas verificables mediante `frames_sha256` y `audio_sha256`.

## Capacidades

- Generacion de video corto a partir de texto: 1344 x 768, 124 fotogramas a 24 fps (5,2 segundos) en un unico punto de operacion.
- Generacion simultanea de banda sonora estereo sincronizada con el video, en una sola pasada (audio a 32 kHz, muxado como AAC junto a video H.264).
- Condicionamiento textual mediante Qwen3-VL, con prompts de hasta 306 tokens del tokenizador del modelo (aproximadamente 250 palabras en ingles); los prompts mas largos se rechazan con un 400 que indica el limite.
- Determinismo por semilla: el mismo prompt y semilla producen los mismos hashes de fotogramas y audio.
- Gestion de trabajos asincrona: creacion de job (202), sondeo de estado, descarga del mp4 y cancelacion (inmediata en cola, tras el forward pass actual si esta en ejecucion).
- Control de concurrencia: cola maxima configurable via `H3_MAX_QUEUE` (por defecto 4); una cola llena devuelve 429.
- Autenticacion opcional mediante `H3_API_KEY` (cabecera `Authorization: Bearer <key>`) en todas las rutas excepto los dos health probes.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo generativo de video, no un LLM conversacional.
- No expone API compatible con OpenAI; el contrato de peticion y respuesta es el propio del modelo.

## Casos de uso

- Evaluacion de hardware Tenstorrent: el paquete sirve como banco de pruebas reproducible para medir latencia, consumo y estabilidad de un diffusion transformer de video sobre p300x2, con metricas ya publicadas (23,956 s medianos por peticion, 26,45 GB de DRAM por chip).
- Generacion de clips de prueba para pipelines de postproduccion: clips de 5,2 segundos con audio estereo sincronizado, utiles como material de relleno o storyboards animados en fases tempranas de un proyecto audiovisual.
- Pruebas de determinismo y regresion: gracias a `frames_sha256` y `audio_sha256`, se pueden comparar ejecuciones entre versiones del contenedor o entre configuraciones de hardware (el autor compara contra un stand-in de 4 x p150b con bits identicos).
- Investigacion sobre difusion conjunta video-audio: el punto de operacion fijo permite aislar el efecto del prompt y la semilla sin variar resolucion, duracion ni pasos, lo que facilita estudios controlados.
- Prototipado de APIs de generacion de video: el flujo asincrono (POST, polling, descarga, cancelacion) sirve para disenar clientes y orquestadores antes de integrar un backend de produccion.
- Demostraciones tecnicas en ferias o articulos: el arranque con `tt serve kgrujcic-tt/minimax-h3-qb2` y un unico comando `curl` permiten mostrar generacion de video con audio en hardware no-GPU, siempre en un host aislado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor si publica metricas de rendimiento del despliegue en QuietBox 2 (2 x p300c, firmware 19.15) en el punto servido:

| Metrica | Valor |
|---|---|
| Peticion completa (POST a mp4 en disco), mediana de 9 | 23,956 s (rango 23,945-23,968 s) |
| Desglose: encode | 0,05 s |
| Desglose: denoise | 20,61 s |
| Desglose: VAE de video | 2,97 s |
| Desglose: audio | 0,17 s |
| Desglose: mux | 0,13 s |
| Con el guard termico manteniendo el reloj liberado | 29,5-30,5 s por peticion (suelo de firmware a 800 MHz, tras unos 5 min de peticiones encadenadas) |
| Arranque hasta listo, cache de kernels vacia | 184,8 s |
| Arranque hasta listo, cache caliente | 46,6 s |
| Primer arranque (incluye conversion de pesos) | aproximadamente 4 min |
| Pico de DRAM por chip | 26,45 GB |
| Potencia por chip durante denoise | 150-161 W mediana, p99 alrededor de 205 W |

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent p300x2 (mesh `P300x2`), es decir, QuietBox 2 con 2 x p300c. No hay soporte para GPU NVIDIA ni para otros aceleradores en este paquete.
- Memoria: pico de 26,45 GB de DRAM por chip durante la inferencia.
- Consumo: 150-161 W medianos por chip en denoise, con p99 en torno a 205 W.
- Configuracion electrica forzada: el arranque fija 760 mV y 1000 MHz en p300c, sobrescribiendo la gestion de potencia del firmware y el throttling de reloj. El autor recomienda revisar este punto con el equipo de hardware antes de arrancar y usar un host de evaluacion aislado, porque un cierre inesperado puede dejar los ajustes activos.
- Software: Docker, Tenstorrent CLI (`uv tool install tenstorrent`) o `tt-model` directamente; `tt serve kgrujcic-tt/minimax-h3-qb2` o `tt-model serve kgrujcic-tt/minimax-h3-qb2`.
- Puertos: servidor HTTP en el puerto 20000 (o el siguiente libre; `--port` lo cambia).
- Descargas: la imagen Docker mas los checkpoints `MiniMaxAI/MiniMax-H3` y `lightx2v/Minimax-h3-Turbo`, que no estan incluidos en la imagen y se bajan a la cache de Hugging Face.
- Latencia y throughput: 23,956 s medianos por peticion en el punto servido; una peticion cada vez, con cola maxima de 4 por defecto. El primer arranque compila kernels y tarda varios minutos.
- No cabe en GPU de consumo: el paquete esta atado a p300x2 y no se documenta despliegue alternativo con llama.cpp, vLLM, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kgrujcic-tt/minimax-h3-qb2 | no disponible | prompt de 306 tokens | Tenstorrent p300x2 | minimax-h3-community-license-agreement | Hugging Face, 0 descargas, 0 likes |
| MiniMaxAI/MiniMax-H3 (base) | no disponible | no disponible | no disponible en la informacion | minimax-h3-community-license-agreement | Hugging Face, referencia del paquete |
| lightx2v/Minimax-h3-Turbo (adaptador) | no disponible | no disponible | no disponible en la informacion | no disponible | Hugging Face, adaptador de 4 pasos |

No se dispone de datos de benchmarks ni de especificaciones de parametros para comparar con otros modelos de generacion texto-a-video como Sora, Veo o Wan; cualquier comparacion numerica seria inventada.

## Limitaciones y advertencias

- Punto de operacion unico: solo se acepta t2va, 1344 x 768, 124 fotogramas, 4 pasos y sin image prompt. Cualquier otro valor de `mode`, `width`/`height`, `aspect_ratio`, `num_frames`, `duration_seconds`, `steps` o `image_prompts` se rechaza con un 400.
- Prompts limitados a 306 tokens del tokenizador (aproximadamente 250 palabras en ingles); los mas largos se rechazan.
- Configuracion electrica agresiva: el arranque fuerza 760 mV y 1000 MHz en p300c, sobrescribiendo el firmware. El guard de la aplicacion puede ralentizar o pausar la generacion, y un crash puede dejar los ajustes activos. Solo se ha probado un QuietBox 2; el autor exige un host de evaluacion aislado.
- Rendimiento degradado con el guard termico activo: tras unos 5 minutos de peticiones encadenadas, la latencia sube a 29,5-30,5 s por peticion.
- Arranque lento: 184,8 s con cache de kernels vacia y aproximadamente 4 minutos adicionales en el primer arranque por la conversion de pesos.
- Concurrencia limitada: una peticion cada vez, cola maxima de 4 por defecto; una cola llena devuelve 429.
- API no compatible con OpenAI: los clientes existentes de chat o de generacion de video estandar no funcionan sin adaptador.
- Licencia comunitaria `minimax-h3-community-license-agreement`: las restricciones de uso comercial no estan detalladas en la informacion disponible y deben consultarse en el enlace de licencia del modelo base.
- Idiomas soportados no disponibles; el limite de 250 palabras se expresa en ingles, lo que sugiere un sesgo hacia prompts en ingles, aunque no se confirma.
- Riesgo de alucinacion visual y artefactos propios de la difusion: no hay evaluacion de calidad publicada en la informacion disponible.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de soporte de la comunidad.
- No hay informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento del modelo base.

## Enlaces

- Repositorio del paquete: https://huggingface.co/kgrujcic-tt/minimax-h3-qb2
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/42ed227ee7df40d41602854ae760620d6eb651fe/LICENSE
- Adaptador Turbo: https://huggingface.co/lightx2v/Minimax-h3-Turbo
- Herramienta de empaquetado: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos de Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
