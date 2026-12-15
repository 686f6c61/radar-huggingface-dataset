# cgb/wan21-self-forcing-onnx-webgpu

## Resumen
`cgb/wan21-self-forcing-onnx-webgpu` es un paquete de conversión a ONNX y cuantización del modelo de generación de vídeo texto-a-vídeo Wan 2.1 T2V-1.3B (Alibaba), combinado con los pesos destilados Self-Forcing de Xun Huang et al. y el decodificador ligero TAEHV, preparado para ejecutarse íntegramente en el navegador mediante ONNX Runtime Web sobre WebGPU. El objetivo es permitir la generación de clips de vídeo sin servidor: los pesos se descargan una sola vez, el navegador los conserva y cada fotograma se calcula en la GPU del visitante, sin enviar prompts a ninguna infraestructura externa.

La pieza clave es Self-Forcing, que destila el transformer de difusión original para generar de forma causal por bloques de 3 fotogramas latentes con 4 pasos de muestreo cada uno, atendiendo a una caché de todo lo ya generado. Eso elimina el muestreo de 50 pasos sobre el clip completo y hace viable la inferencia en un navegador. El repositorio ocupa 6,5 GB (4,6 GB en la primera descarga) y se distribuye como derivado modificado bajo Apache-2.0, con el decodificador TAEHV bajo MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (Wan 2.1 T2V-1.3B) con destilado causal Self-Forcing; encoder de texto umT5-XXL; decodificador TAEHV |
| Parámetros totales | 1,3 B en el transformer de difusión (según el modelo base Wan 2.1 T2V-1.3B); umT5-XXL en el encoder de texto (tamaño exacto no disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens de prompt (entrada de texto zero-padded a 512); caché de atención sobre los bloques latentes ya generados, longitud máxima no disponible |
| Tipos de cuantización | int4 en el encoder de texto (con tabla de tokens int8); int8 con bloques de 128 en el transformer; fp16 en el decodificador TAEHV |
| Idiomas soportados | No disponible (el modelo base Wan 2.1 soporta prompts en inglés y chino; el pack no detalla lista de idiomas) |
| Licencia | Apache-2.0 (TAEHV bajo MIT, fichero `LICENSE-TAEHV`) |
| Formato de pesos | ONNX (grafos `.onnx` + ficheros `.data` externos divididos por debajo de 2 GiB, con `*.manifest.json`) |

## Arquitectura y entrenamiento
El pipeline consta de tres componentes. Primero, el encoder de texto umT5-XXL de Wan 2.1 T2V-1.3B, convertido a ONNX con pesos int4 y tabla de tokens int8 (3,47 GB en total, repartido en `text_encoder_q4.onnx` más tres shards). Segundo, el transformer de difusión con los pesos destilados de Self-Forcing en int8 por bloques de 128 (1,47 GB), exportado en dos variantes de grafo: `transformer_q8_v3.onnx`, que implementa la atención como MatMuls troceados, y `transformer_q8_v5.onnx`, con self-attention fusionada. Tercero, el decodificador TAEHV en fp16 (20 MB), que sustituye al VAE completo de Wan.

Self-Forcing genera el vídeo de forma causal: procesa bloques de 3 fotogramas latentes, y para cada bloque ejecuta 4 pasos de muestreo con timesteps 1000, 750, 500 y 250 (shift 5), atendiendo a una caché de claves y valores de todos los bloques anteriores. Tras los 4 pasos se hace una pasada adicional con t = 0 cuyas claves y valores se añaden a la caché. La decodificación con TAEHV se hace también de 3 en 3 fotogramas latentes, usando 3 anteriores como contexto.

El repositorio incluye además una build segmentada (`transformer_seg-00` a `-30` más `transformer_seg.json`) que corta el grafo v5 en sus 30 nodos de self-attention para intercalar un kernel de flash-attention propio de FreeGen en WebGPU, ya que ONNX Runtime Web no permite kernels personalizados dentro de un grafo. Según el autor, ese kernel alcanza unos 26 TFLOPS en la llamada más grande frente a unos 10 de la atención fusionada de ONNX Runtime, reduciendo un clip de 5 s a 480p de 73 s a unos 55 s en una RTX 5090.

## Capacidades
- Generación de vídeo a partir de texto (text-to-video) en el navegador, con inferencia local en WebGPU.
- Generación causal por bloques de 3 fotogramas latentes con caché de atención, lo que permite clips de duración variable sin remuestrear todo el vídeo.
- Resoluciones y duraciones de referencia: 2 s (33 fotogramas) a 416 x 240 y 5 s (81 fotogramas) a 832 x 480.
- Funcionamiento offline tras la primera descarga de 4,6 GB de pesos.
- Dos grafos de denoiser intercambiables (v3 y v5) seleccionables según la longitud y resolución del clip.
- Build segmentada con kernel de atención externo para mayor rendimiento y menor consumo de memoria.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento; es exclusivamente un modelo texto-a-vídeo.

## Casos de uso
- Generación de vídeo en el navegador sin backend: una web puede ofrecer creación de clips cortos ejecutando el pack con ONNX Runtime Web sobre WebGPU, de modo que el prompt y el vídeo nunca salen del dispositivo del usuario.
- Aplicaciones de privacidad y cumplimiento: al no enviarse datos a un servidor, encaja en escenarios donde el contenido del prompt es sensible (prototipado creativo interno, educación, demos con material confidencial).
- Demos interactivas y marketing: clips de 2 s a 416 x 240 en unos 11 s en una RTX 5090 permiten previsualizaciones rápidas dentro de una landing o un editor web.
- Creación de contenido social de formato corto: clips de 5 s a 480p (81 fotogramas) en unos 55 s son suficientes para piezas verticales u horizontales de redes sociales generadas localmente.
- Herramientas de edición y storyboarding: la generación causal por bloques y la caché de atención permiten construir clips por tramos y reutilizar contexto ya generado, útil para prototipos de guion gráfico.
- Investigación en inferencia de difusión en el edge: el pack sirve como referencia reproducible de cuantización int4/int8, segmentación de grafos y kernels WebGPU para estudiar el rendimiento de modelos de difusión en el navegador.
- Integración en aplicaciones de escritorio basadas en web (Electron, Tauri): al ser ONNX y WebGPU, puede incrustarse en apps que ya usan un motor Chromium sin infraestructura de GPU en servidor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta métricas de inferencia en una RTX 5090 una vez cargados los modelos:

| Clip | Tiempo | Memoria GPU pico |
|---|---|---|
| 2 s (33 fotogramas), 416 x 240 | unos 11 s | 7,5 GiB |
| 5 s (81 fotogramas), 832 x 480 | unos 55 s | 12,4 GiB |

Comparativa interna de grafos en el último bloque de un clip de 5 s a 480p: v5 tarda 3,75 s y usa 4 GiB frente a 6,0 s y 15 GiB de v3. La build segmentada con kernel propio reduce el clip completo de 73 s a unos 55 s.

## Requisitos de hardware
- VRAM estimada: 7,5 GiB para un clip de 2 s a 416 x 240 y 12,4 GiB para 5 s a 832 x 480 en una RTX 5090; el grafo v3 puede llegar a 15 GiB en el último bloque de un clip de 5 s a 480p, frente a 4 GiB con v5.
- GPU recomendadas: RTX 5090 es la única con cifras publicadas; por consumo de memoria, se necesita una GPU con al menos 8-12 GiB de VRAM y soporte WebGPU.
- GPU de consumo: el clip corto (2 s, 416 x 240, 7,5 GiB) entra en tarjetas de gama alta con 8-12 GiB; el clip de 5 s a 480p (12,4 GiB) queda fuera de GPUs de 8-10 GiB.
- Despliegue: ONNX Runtime Web con backend WebGPU en navegador (Chrome); no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Almacenamiento: 4,6 GB de descarga inicial en el navegador; el repositorio completo ocupa 6,5 GB.
- Latencia y throughput: unos 11 s para 33 fotogramas a 416 x 240 y unos 55 s para 81 fotogramas a 832 x 480 en RTX 5090; el kernel de atención propio alcanza unos 26 TFLOPS frente a unos 10 de la atención fusionada de ONNX Runtime.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / duración | Ejecución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cgb/wan21-self-forcing-onnx-webgpu | 1,3 B (transformer) | 512 tokens de prompt; clips de 2-5 s | Navegador, WebGPU | Apache-2.0 (TAEHV MIT) | Hugging Face, 0 descargas |
| Wan-AI/Wan2.1-T2V-1.3B | 1,3 B | No disponible | Servidor o GPU local | Apache-2.0 | Hugging Face (modelo base oficial) |
| gdhe17/Self-Forcing | No disponible | No disponible | GPU local | Apache-2.0 | Hugging Face (pesos destilados) |

Frente al modelo base oficial, este pack añade la conversión a ONNX, la cuantización int4/int8, el destilado causal Self-Forcing y el decodificador TAEHV para reducir el coste de inferencia en el navegador. Frente a Self-Forcing original, aporta los grafos ONNX listos para ONNX Runtime Web y la build segmentada con kernel WebGPU.

## Limitaciones y advertencias
- Es un derivado modificado y no una versión oficial de Wan 2.1 ni de Self-Forcing; el autor lo indica explícitamente.
- El driver propio de FreeGen para este pack no es público, por lo que integrarlo requiere implementar el bucle de chunks, la gestión de la caché de claves y valores y la decodificación TAEHV según la descripción del README.
- La caché de atención debe mantenerse en GPU (`preferredOutputLocation: "gpu-buffer"`); copiarla a CPU entre llamadas cuesta más que la propia inferencia.
- Los ficheros de pesos están divididos por debajo de 2 GiB porque el navegador no puede mantener un buffer mayor; es necesario pasar los shards como `externalData` a `InferenceSession.create`.
- Los requisitos de memoria son altos para un navegador: 7,5-12,4 GiB de VRAM en el caso medido, lo que excluye muchas GPU de consumo.
- Solo hay cifras de rendimiento para una RTX 5090 y Chrome; no se documentan resultados en otras GPU ni navegadores.
- Riesgo de artefactos y alucinación visual propio de los modelos de difusión texto-a-vídeo; el autor documenta fallos de conversión que producían vídeos plausibles pero incorrectos (por ejemplo, embeddings de tokens de umT5 inicializados aleatoriamente).
- La lista de idiomas soportados no está detallada en el pack; el encoder umT5-XXL del modelo base está orientado a inglés y chino.
- Licencia Apache-2.0 permite uso comercial, pero el decodificador TAEHV tiene licencia MIT independiente que debe respetarse.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/cgb/wan21-self-forcing-onnx-webgpu
- Demo en navegador: https://freegen.ai/video
- Blog del autor sobre la build: https://freegen.ai/blog/text-to-video-in-the-browser
- Modelo base Wan 2.1 T2V-1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Pesos Self-Forcing: https://huggingface.co/gdhe17/Self-Forcing
- Decodificador TAEHV: https://github.com/madebyollin/taehv
