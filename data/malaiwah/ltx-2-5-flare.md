# malaiwah/LTX-2.5-FLARE

## Resumen

LTX-2.5-FLARE es un paquete de núcleos de inferencia firmados por el editor `malaiwah` que sirven el modelo `Lightricks/LTX-2.5-Diffusers` como un servidor compatible con la API de OpenAI para generación conjunta de vídeo y audio. No es un modelo entrenado desde cero: es un reempaquetado optimizado (runtime Hyperflare, binario `flare`) que ejecuta el pipeline completo de LTX-2.5 sobre GPUs NVIDIA Blackwell de arquitectura SM120, exponiendo los endpoints `POST /v1/videos` y `POST /v1/videos/{id}/content`.

El pipeline combina un backbone de texto Gemma 4 (12B), dos conectores de modalidad (4096 dimensiones para vídeo y 2048 para audio), un transformer de difusión 3-D dual-stream de 22B de parámetros, un VAE de vídeo 3-D (AutoencoderKLLTX2Video), un VAE de audio y un vocoder con extensión de ancho de banda (LTX2VocoderWithBWE) que produce audio estéreo a 48 kHz. La salida es un MP4 con vídeo H.264 a 24 fps y audio FLAC estéreo sin pérdida, muxados en el propio contenedor. El resultado es un modelo de más de 34B de parámetros totales que cabe en una RTX 5090 de 32 GB gracias a la cuantización NVFP4 en la variante `gb202-compact`.

Su relevancia ahora es doble: por un lado, permite generación texto-a-vídeo+audio e imagen-a-vídeo+audio de forma conjunta en hardware de consumo, con latencias de 3,48 s a 4,54 s para clips de 2,04 s (49 fotogramas a 24 fps), frente a los 40-65 s del pipeline oficial de Diffusers. Por otro lado, demuestra que el ecosistema de runtimes inferenciales empieza a ofrecer despliegues auditables (firma del editor) para modelos generativos de difusión, algo que hasta hace poco estaba reservado a los LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal de difusión: backbone de texto Gemma 4 (12B) + conectores de texto por modalidad + transformer de difusión 3-D dual-stream de 22B + VAE de vídeo 3-D + VAE de audio + vocoder con BWE |
| Parametros totales | Aproximadamente 34B o más (Gemma 4 12B + DiT de 22B + VAE de vídeo de ~1,4B + VAE de audio + vocoder) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (rama `gb202`) y NVFP4 W4A16 con bloques escalados `b12x` (rama `gb202-compact`); los VAE y el vocoder permanecen en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | LTX-2.5 Community License (`other`, enlace a la licencia de Lightricks/LTX-2.5-Diffusers) |
| Formato de pesos | Núcleos del runtime `flare` (librería `flare`), con ramas `gb202` y `gb202-compact`; no se indica safetensors ni GGUF |
| Salida | MP4 con vídeo H.264 High Profile (NVENC en Helios rank-0) y audio FLAC estéreo a 48 kHz |
| Resoluciones preparadas | 832x480x49, 480x832x49, 1280x704x49 y 704x1280x49 (49 fotogramas, 24 fps) |
| Pasos de inferencia | 8 (schedule de flow-matching destilado, una pasada por paso) |
| Tamano del repositorio | 93,1 GB |
| Modelo base | Lightricks/LTX-2.5-Diffusers (commit `6c8059af7e66620e0c6bab3237cd591e2fdf61b7`) |

## Arquitectura y entrenamiento

El modelo subyacente es LTX-2.5 de Lightricks, un pipeline de generacion conjunta de audio y video. En la configuracion que sirve FLARE, el texto se codifica mediante un backbone Gemma 4 de 12B y dos conectores separados que proyectan a un espacio de 4096 dimensiones para video y 2048 dimensiones para audio. La generacion se realiza con un transformer de difusion 3-D dual-stream de 22B de parametros que comparte atencion entre las dos modalidades, ejecutado con un schedule de flow-matching destilado a 8 pasos y una unica pasada por paso. La decodificacion usa un VAE de video 3-D (salida NV12 U8 en ITU-R BT.709 de rango limitado a 24 fps) y, en paralelo, un VAE de audio seguido de un vocoder con extension de ancho de banda que produce PCM float32 a 48.000 Hz en estereo.

El valor anadido de FLARE no es el entrenamiento, sino el runtime. Cada nucleo ejecuta 12 grafos CUDA con cero sincronizaciones con el host, lo que elimina las esperas entre kernels y explica la mejora frente al pipeline de referencia de Diffusers. Ademas, la empaquetacion incluye una arena de continuacion con `max_concurrency=2` que permite atender dos peticiones en paralelo dentro de la misma huella de VRAM. En la rama `gb202-compact`, los bloques del backbone de texto, los conectores y el DiT se cuantizan a NVFP4 (W4A16) con bloques escalados `b12x`, mientras que los VAE y el vocoder se mantienen en BF16 para no degradar la calidad perceptual del audio.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones del modelo base como decodificacion especulativa o atencion lineal; las optimizaciones documentadas son exclusivas del runtime.

## Capacidades

- Generacion de video a partir de texto (T2V) con audio sincronizado generado conjuntamente, no como paso posterior independiente.
- Generacion de video a partir de imagen de referencia (I2V) mediante el campo multipart `input_reference`, tambien con audio conjunto.
- Generacion de audio estereo a 48 kHz con extension de ancho de banda, muxado en el MP4 como FLAC sin perdida.
- Control de la longitud del clip mediante el numero de fotogramas (variantes preparadas de 49 fotogramas, equivalentes a 2,04 s a 24 fps) y de la resolucion entre cuatro formatos predefinidos.
- Control determinista mediante `seed` y configuracion del numero de pasos de inferencia (por defecto 8).
- Servidor compatible con la API de OpenAI para gestion asincrona de trabajos: creacion de job, consulta de estado y descarga del contenido.
- Capacidad de ejecucion en paralelo de dos peticiones (`max_concurrency=2`) dentro de la misma arena de memoria.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, vision general o thinking mode.

## Casos de uso

- Generacion publicitaria y de contenidos para redes: con 8 pasos y 3,48 s por clip de 2,04 s en RTX PRO 6000, o 4,37 s en RTX 5090, se pueden generar variantes de anuncios en lote a partir de un prompt unico, incluyendo audio de ambiente generado conjuntamente. La API compatible con OpenAI facilita integrarlo en un pipeline de produccion existente.
- Prototipado de videojuegos y animatica: la modalidad I2V (`input_reference`) permite animar concept art o sprites fijos con movimiento y sonido de ambiente, util para validar escenas con direccion de arte antes de producir assets definitivos.
- Demos y aplicaciones interactivas de bajo coste: con `max_concurrency=2` y latencias de 4-5 s en una sola RTX 5090, es viable un servicio de demostracion para usuarios finales sin depender de infraestructura en la nube.
- Generacion de clips educativos con locucion o ambiente: la salida conjunta de video y audio a 48 kHz con FLAC sin perdida evita la necesidad de un TTS o una libreria de sonido externa, simplizando la cadena de produccion de piezas cortas.
- Postproduccion y doblaje de corta duracion: el audio estereo a 48 kHz se puede reutilizar en un mezclador profesional sin reintroducir artefactos de compresion, util para insertar ambientes o efectos generados en clips existentes.
- Investigacion en generacion conjunta de audio y video: al exponer un endpoint HTTP simple y documentado, sirve como banco de pruebas reproducible (seed fijo, 8 pasos) para medir calidad perceptual (PSNR, RMS de audio) frente a implementaciones como Diffusers.

## Benchmarks y rendimiento

Latencias medidas de extremo a extremo desde el envio de `POST /v1/videos` hasta la disponibilidad del MP4 muxado, sobre NVIDIA RTX PRO 6000 Blackwell (SM120) con el binario `flare` `457614a1`, comparadas con el pipeline oficial de Diffusers (`LTX2Pipeline` / `LTX2ImageToVideoPipeline` en BF16 con `enable_model_cpu_offload()` y `vae.enable_tiling()`):

| Carga (`49` fotogramas = `2,04 s` a `24 fps`) | Diffusers oficial (BF16, CPU-offload) | Flare `gb202` (BF16, 70,64 GiB) | Flare `gb202-compact` (NVFP4, 27,05 GiB) | Aceleracion BF16 vs Diffusers | PSNR BF16 vs NVFP4 | Audio RMS (BF16 / NVFP4) |
|---|---:|---:|---:|---:|---:|---|
| `832x480x49` T2V conjunto (8 pasos) | 65,41 s | 3,48 s | 4,37 s | 18,81x | 20,10 dB | 0,0103 / 0,0068 |
| `832x480x49` I2V conjunto (`input_reference`, 8 pasos) | 40,26 s | 3,63 s | 4,54 s | 11,10x | 19,34 dB | 0,0171 / no disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar de generacion de video (VBench, FVD, MMLU, HumanEval) ni comparativas con otros modelos de la misma categoria.

## Requisitos de hardware

- Rama `gb202` (BF16 completo): requiere NVIDIA RTX PRO 6000 Blackwell de 96 GB (SM120). VRAM en reposo cargada: 70,64 GiB (72.334 MiB); VRAM maxima en servicio a 720p y 49 fotogramas: 70,64 GiB, es decir, toda la memoria del modelo queda residente.
- Rama `gb202-compact` (NVFP4 W4A16): pensada para NVIDIA RTX 5090 de 32 GB (SM120). VRAM en reposo: 27,05 GiB (27.696 MiB); VRAM maxima en servicio: 27,05 GiB, con unos 5 GiB de margen en 32 GB. Aloja todo el pipeline de mas de 34B de parametros, incluida la arena de continuacion con `max_concurrency=2`.
- No cabe en GPUs de consumo distintas de Blackwell SM120 (RTX 5080/5070 o generaciones anteriores), segun los requisitos de arquitectura de los tag `blackwell` y `sm120`. No se documenta soporte para A100, H100 ni RTX 4090.
- Opciones de despliegue: exclusivamente el binario oficial `flare` de `NVIDIA/hyperflare-inference` (binario `457614a1`), con registro previo de la clave del editor mediante `flare trust add`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 3,48 s (T2V) y 3,63 s (I2V) en BF16 sobre RTX PRO 6000; 4,37 s y 4,54 s en NVFP4 sobre RTX 5090, para clips de 49 fotogramas a 832x480 y 8 pasos. La encoding H.264 se realiza con NVENC en el rank 0 de Helios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / pasos | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2.5-FLARE `gb202-compact` (NVFP4) | ~34B+ en pipeline | 8 pasos, 49 fotogramas a 24 fps | 4,37 s T2V / 4,54 s I2V en RTX 5090 | LTX-2.5 Community License | Hugging Face, rama `gb202-compact` |
| LTX-2.5-FLARE `gb202` (BF16) | ~34B+ en pipeline | 8 pasos, 49 fotogramas a 24 fps | 3,48 s T2V / 3,63 s I2V en RTX PRO 6000 | LTX-2.5 Community License | Hugging Face, rama `gb202` |
| Lightricks/LTX-2.5-Diffusers (referencia) | mismo pipeline, BF16 | 8 pasos | 65,41 s T2V / 40,26 s I2V con CPU-offload | LTX-2.5 Community License | Diffusers, en Hugging Face |

No se dispone de datos sobre otros modelos comparables de generacion conjunta de audio y video en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia LTX-2.5 Community License (`other`) puede restringir el uso comercial; debe revisarse el texto completo en el enlace de Lightricks antes de desplegar en produccion.
- El modelo esta restringido a GPUs NVIDIA Blackwell SM120 (RTX PRO 6000 y RTX 5090); en hardware distinto no es ejecutable con este runtime.
- La variante NVFP4 introduce degradacion medible frente a BF16: 20,10 dB de PSNR en T2V y 19,34 dB en I2V, y un RMS de audio inferior (0,0068 frente a 0,0103 en T2V). Para aplicaciones donde la calidad de audio sea critica, conviene la rama BF16.
- Las salidas de video se limitan de momento a cuatro resoluciones y 49 fotogramas (2,04 s a 24 fps); no se documenta generacion de clips mas largos.
- Riesgo de alucinacion y artefactos propios de los modelos de difusion: incoherencias temporales, objetos que aparecen o desaparecen entre fotogramas y audio que no responde exactamente al contenido visual del prompt.
- No se documentan sesgos conocidos, cobertura de idiomas ni el contenido del dataset de entrenamiento, por lo que no es posible evaluar sesgos demograficos o culturales.
- El servidor acepta jobs de forma asincrona; el cliente debe implementar sondeo hasta `status == "completed"` y gestionar la descarga de contenido, lo que anade complejidad frente a APIs sincronas.
- La disponibilidad y el soporte dependen de un runtime de terceros (`NVIDIA/hyperflare-inference`) y de la firma del editor `malaiwah`; las actualizaciones del modelo base de Lightricks pueden requerir nuevas ramas firmadas.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en la fecha de la ficha, por lo que no existe evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/malaiwah/LTX-2.5-FLARE
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5-Diffusers
- Licencia del modelo base: https://huggingface.co/Lightricks/LTX-2.5-Diffusers/blob/main/LICENSE
- Clave publica del editor: https://huggingface.co/malaiwah/LTX-2.5-FLARE/raw/gb202/publisher.json
- Runtime de inferencia: NVIDIA/hyperflare-inference (binario `flare`, revision `457614a1`); no se proporciona URL directa en la informacion disponible
- Ejemplo comparativo Diffusers vs Flare (T2V 832x480): `examples/side_by_side_diffusers_vs_flare_t2v_832x480.mp4` (ruta relativa dentro del repositorio)
