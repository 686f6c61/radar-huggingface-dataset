# BlackRiverAI/RiverFlash

## Resumen

RiverFlash es un motor de inferencia multimedia nativo en C++20/HIP para la GPU integrada AMD Radeon 8060S (gfx1151, RDNA 3.5) del Ryzen AI Max+ 395 (Strix Halo). No es un modelo de pesos en si: el repositorio de Hugging Face contiene documentacion, configuraciones verificadas y manifiestos de tensores, pero no aloja checkpoints. El proyecto deriva de Tela, de Sfumato AI, y ejecuta generacion de video y audio sincronizado con el pipeline MiniMax-H3, condicionamiento multi-referencia Ref2VA, decodificacion DWD de dos pasos y atencion dispersa Spark directamente sobre ROCm/HIP, sin PyTorch, sin runtime de ComfyUI y sin fallback a CPU.

La relevancia de RiverFlash radica en que demuestra inferencia de un modelo de difusion de video de gran tamano (DiT de 19,5 GiB en INT8) sobre hardware de consumo con memoria unificada de 128 GB, evitando el stack CUDA. La arquitectura combina un DiT MiniMax-H3 (FL2VA o Ref2VA, 932 tensores en INT8 ConvRot), un text encoder Qwen3-VL de 8B con clave de calibracion Plato hacia el espacio de 5120 dimensiones del H3 de 32B, VAEs de video y audio, y adaptadores LoRA para Ref2VA y DWD. El proyecto se publica bajo Business Source License 1.1 y solo valida de extremo a extremo la configuracion gfx1151 descrita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia C++20/HIP sobre pipeline de difusion MiniMax-H3 (DiT + text encoder Qwen3-VL + VAEs + LoRA) |
| Parametros totales | No disponible (el DiT INT8 pesa 19,5 GiB; el text encoder Qwen3-VL 8B pesa 8,7 GiB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 ConvRot (DiT, text encoder, VAE de video, adaptador DWD); BF16 (adaptador Ref2VA); FP32 (VAE de audio) |
| Idiomas soportados | No disponible |
| Licencia | Business Source License 1.1 (Copyright 2026 ScrapeGraphAI Inc., d/b/a Sfumato AI) |
| Formato de pesos | Safetensors (checkpoints externos, no alojados en el repositorio) |

## Arquitectura y entrenamiento

RiverFlash es un motor de inferencia, no un modelo entrenado por BlackRiverAI. El pipeline subyacente es MiniMax-H3: un DiT de difusion para video con audio sincronizado, acompanado de un text encoder Qwen3-VL (8B en la configuracion validada, con clave Plato de calibracion ridge 8B→H3 5120-d; tambien se soporta el encoder oficial Qwen3-VL 32B de H3 sin clave Plato), un VAE de video de 36 capas en INT8 ConvRot y un VAE de audio FP32 a 32 kHz estereo. Sobre esta base se anaden dos adaptadores LoRA: uno Ref2VA en BF16 (1,8 GiB) para condicionamiento multi-referencia y otro DWD de dos pasos en INT8 ConvRot (2,19 GB) para decodificacion acelerada.

Las innovaciones tecnicas destacables son la decodificacion DWD (pi-H3 1.5, dos pasos) que permite muestrear con `--steps 2` y sampler `piflow`, la atencion dispersa Spark con umbral configurable (`--spark-min-rows 4096`), y la cuantizacion ConvRot con redondeo estocastico con semilla aplicado al plegar el adaptador Ref2VA. El backend HIP implementa kernels propios (rocWMMA 2.2.1, hipBLAS) y no depende de PyTorch ni de ComfyUI. No se dispone de informacion sobre datos de entrenamiento, numero de tokens ni procesos de RLHF/DPO, ya que el proyecto no entrena modelos.

## Capacidades

- Generacion de video texto-a-video con audio sincronizado (pipeline `text-to-video`).
- Condicionamiento multi-referencia Ref2VA con hasta cuatro imagenes de referencia (`--ref` repetible).
- Decodificacion DWD de dos pasos con sampler `piflow` y control de `shift` y `cfg`.
- Atencion dispersa Spark configurable para reducir coste de atencion en secuencias largas.
- Generacion de audio opcional (`--audio generate`) a 32 kHz estereo.
- Codificacion de referencias y guias mediante el encoder del VAE de video.
- Ejecucion nativa en ROCm/HIP sobre gfx1151 sin fallback a CPU.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues.

## Casos de uso

- Generacion de clips de video con audio para prototipado creativo: el motor permite renderizar 311 frames a 832x480 con cuatro imagenes de referencia y audio generado en una sola pasada sobre un Ryzen AI Max+ 395, lo que resulta adecuado para iteracion rapida sin GPU dedicada.
- Investigacion en difusion de video sobre hardware AMD: al ser un backend HIP nativo sin PyTorch, sirve como banco de pruebas para kernels rocWMMA, atencion dispersa Spark y cuantizacion ConvRot en gfx1151.
- Evaluacion de decodificacion DWD: el adaptador de dos pasos permite comparar calidad y latencia frente a muestreo completo con el mismo checkpoint, util para estudiar trade-offs de pasos y shift.
- Condicionamiento multi-referencia para consistencia de personaje o estilo: Ref2VA con cuatro imagenes de referencia permite mantener identidad visual entre frames en flujos de generacion de video corto.
- Integracion en pipelines C++ de produccion multimedia: al exponerse como binario `rf_cli` con argumentos de linea de comandos y manifiestos SHA-256, se puede orquestar desde scripts de render por lotes.
- Validacion de compatibilidad de checkpoints: los manifiestos metadata-only y los hashes permiten verificar que los pesos externos de MiniMax-H3 coinciden con la configuracion validada antes de desplegar.
- Despliegue en entornos con memoria unificada: con 128 GB de LPDDR5X y 112 GiB visibles a HIP, el motor cabe junto a los checkpoints INT8 y permite ejecutar el pipeline completo en un solo nodo de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el pipeline completo en INT8 requiere aproximadamente 19,5 GiB (DiT) + 8,7 GiB (text encoder) + 2,6 GiB (VAE de video) + 0,6 GiB (VAE de audio) + 1,8 GiB (LoRA Ref2VA) + 2,19 GB (adaptador DWD) + 80 MiB (clave Plato), es decir, del orden de 35-36 GiB de pesos, mas activaciones y buffers de atencion; la configuracion validada dispone de 112 GiB visibles a HIP.
- GPU recomendada: AMD Radeon 8060S iGPU (gfx1151, RDNA 3.5, wave32, 20 CUs) en Ryzen AI Max+ 395; es la unica configuracion validada de extremo a extremo. Otras GPU AMD no estan probadas.
- No cabe en GPU de consumo con VRAM dedicada convencional (24 GB o menos) por el tamano agregado de los checkpoints; requiere memoria unificada de gran capacidad como la de Strix Halo.
- Opciones de despliegue: binario nativo `hip/build/engine/rf_cli` compilado con CMake >= 3.28, Ninja y clang C++20 sobre ROCm 10 / HIP 7 con rocWMMA 2.2.1 y hipBLAS. No hay binarios precompilados. No se soportan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RiverFlash | Motor de inferencia C++20/HIP para MiniMax-H3 | No aplica (checkpoints externos: DiT 19,5 GiB INT8 + Qwen3-VL 8B) | No disponible | Business Source License 1.1 | Repositorio GitHub y Hugging Face con manifiestos, sin pesos |
| Tela (Sfumato AI) | Motor de inferencia upstream (CUDA/HIP) | No aplica | No disponible | Business Source License 1.1 | GitHub sfumato-ai/tela |
| MiniMax-H3 (upstream) | Modelo de difusion de video con audio | DiT 32B segun referencia al encoder H3 32B | No disponible | Licencia upstream propia | Checkpoints bajo licencia upstream |

No se dispone de datos de benchmarks ni de otros motores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no aloja pesos: solo contiene documentacion, configuraciones y manifiestos; los checkpoints deben obtenerse por separado bajo sus licencias upstream.
- Solo se ha validado la configuracion gfx1151 (Ryzen AI Max+ 395, 128 GB, Ubuntu 26.04, ROCm core-10.0 / HIP 7.15); otras GPU AMD no estan probadas y el arbol CUDA upstream no forma parte del backend HIP.
- No hay binarios precompilados; la compilacion requiere ROCm 10 / HIP 7, rocWMMA 2.2.1, hipBLAS, CMake >= 3.28, Ninja y clang C++20.
- La licencia Business Source License 1.1 restringe el uso comercial en produccion; es necesario revisar el archivo LICENSE del repositorio antes de desplegar.
- Riesgo de alucinacion y sesgos: no disponible, al no tratarse de un modelo de lenguaje con evaluacion publicada.
- Idiomas soportados: no disponible.
- El adaptador Ref2VA se pliega en carga con redondeo estocastico ConvRot con semilla, lo que introduce variabilidad no determinista en la inferencia.
- El decodificador del VAE de video se omite en modo DWD, por lo que la calidad depende del adaptador DWD de dos pasos.
- El proyecto es independiente y no es una release oficial de Sfumato AI; el soporte y la evolucion dependen de BlackRiver-AI.

## Enlaces

- Hugging Face: https://huggingface.co/BlackRiverAI/RiverFlash
- Repositorio GitHub: https://github.com/BlackRiver-AI/RiverFlash
- Upstream Tela: https://github.com/sfumato-ai/tela (commit 3fe81c80b3816c9b7093b0194d58de0f2c18cdc5)
- Resultados y evidencia de kernels: https://github.com/BlackRiver-AI/RiverFlash/blob/main/hip/RESULTS.md
- Documentacion del backend HIP: https://github.com/BlackRiver-AI/RiverFlash/blob/main/hip/README.md
- Modelos compatibles: https://github.com/BlackRiver-AI/RiverFlash/blob/main/MODELS.md
