# kataguru/Qwen3.8-Flash-Next-SpitTake

## Resumen

Qwen3.8-Flash-Next-SpitTake es una edicion modificada del modelo oficial Qwen/Qwen3.8-Flash-Next, publicada por el usuario kataguru bajo la serie SPITTAKE. Se trata de una compresion derivada integramente de los pesos oficiales, sin entrenamiento adicional (0-SGD), que aplica la tecnica Kide V2 de anchos variables por experto, manteniendo los 512 expertos enrutados activos y combinando precision mixta NVFP4 y MXFP8 en las capas expertas. El artefacto resultante ocupa 85,71 GiB en disco frente a los 336 GB en BF16 del modelo base.

El modelo conserva la arquitectura MoE multimodal del original (512 expertos, 48 capas), la vision via mmproj, el drafter especulativo MTP/DSpark y el contexto nativo de 128k tokens. Incorpora enrutamiento dinamico con presupuesto de ancho fijado en la cabecera del artefacto (min_k=10, max_k=16, cum_n_ff=7040, theta=0,40, rho=0,15) sin necesidad de variables de entorno, lo que permite reclutar expertos adicionales cuando un token cae en expertos mas estrechos.

Su relevancia radica en hacer viable la inferencia local de un MoE fronterizo en hardware Blackwell de consumo (RTX 50xx desde 12-16 GB de VRAM como GPU primaria), algo imposible con los pesos oficiales. La contrapartida es una dependencia estricta del runtime Basalt y de kernels NVFP4/TMA compilados solo para sm_120/sm_121.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (base Qwen3.8-Flash-Next), 512 expertos enrutados, 48 capas |
| Parametros totales | no disponible (repo de 92,3 GB; artefacto .basalt de 85,71 GiB) |
| Parametros activos | no disponible (enrutamiento dinamico: min_k=10, max_k=16, cum_n_ff=7040) |
| Longitud de contexto | 128k tokens nativos (KV int8 4x128k = 0,44 GiB) |
| Tipos de cuantizacion | NVFP4 (40 capas expertas), MXFP8 (8 capas: L00, L01, L03, L15, L19, L20, L21, L23), IQ4 (PLE) |
| Idiomas soportados | en, fi |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | .basalt (single-file, runtime Basalt); no GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo parte del Qwen/Qwen3.8-Flash-Next oficial en BF16 (512 expertos x 48 capas) y no recibe ningun tipo de entrenamiento: ni fine-tuning, ni LoRA, ni datos sinteticos. La transformacion es exclusivamente de compresion de pesos mediante Kide V2, que asigna a cada experto un ancho de neuronas alineado con el hardware (minimo 128, media del 68,75 % del ancho original) segun su importancia medida, conservando los 512 expertos vivos y enrutables. Las 8 capas mas sensibles a la Hessiana se mantienen en MXFP8 mientras las 40 restantes pasan a NVFP4 nativo de Blackwell, y el modulo PLE se cuantiza a IQ4.

La innovacion principal es el enrutamiento dinamico con presupuesto de ancho integrado en la cabecera del artefacto: cuando un token pasa por expertos mas estrechos, el router recluta expertos extra (min_k=10 hasta max_k=16, cum_n_ff=7040) con amortiguacion de fidelidad (theta=0,40, rho=0,15) para restaurar el computo efectivo sin deriva de distribucion. El autor afirma que este enfoque supera a lineas base de poda uniforme o de expertos completos con una huella menor. Se preservan la vision (869 MiB de mmproj) y el drafter especulativo MTP/DSpark.

## Capacidades

- Generacion de texto y razonamiento en ingles y finlandes.
- Capacidades de codigo (etiqueta "coding" en la model card).
- Vision multimodal: pipeline image-text-to-text con mmproj preservado (869 MiB); la lectura de imagenes toma temporalmente 1,55 GiB adicionales en GPU 0.
- Decodificacion especulativa mediante el drafter MTP/DSpark incluido.
- Contexto largo de 128k tokens con KV cache int8.
- Enrutamiento MoE dinamico con reclutamiento de expertos por presupuesto de ancho.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo local en estaciones de trabajo con RTX 50xx: el modelo conserva la etiqueta "coding" del base y puede ejecutarse con 12-16 GB de VRAM en la GPU primaria mas RAM de sistema, permitiendo autocompletado y refactorizacion sin depender de la nube.
- Analisis de imagenes y documentos tecnicos: gracias al mmproj preservado y al pipeline image-text-to-text, puede procesar capturas de interfaz, diagramas o documentacion escaneada junto con texto en ingles o finlandes.
- Atencion al cliente en finlandes e ingles: el soporte bilingue y el contexto de 128k permiten conversaciones multi-turno con historial extenso y documentacion de referencia en el mismo prompt.
- Procesamiento de repositorios completos: los 128k tokens de contexto admiten volcar varios ficheros fuente para tareas de revision, generacion de tests o explicacion de arquitectura en una sola pasada.
- Despliegue multi-GPU heterogeneo en laboratorio: el modo peer de Basalt reparte capas proporcionalmente a la VRAM libre de cada tarjeta (por ejemplo, RTX 5070 Ti 16 GB + 2x RTX 5060 Ti 16 GB), util para equipos con GPUs dispares.
- Generacion acelerada con decodificacion especulativa: el drafter MTP/DSpark integrado reduce la latencia por token en cargas interactivas, relevante en entornos de desarrollo con requisitos de respuesta baja.
- Evaluacion comparativa de tecnicas de compresion MoE: al ser 0-SGD y derivar solo de pesos oficiales, sirve como referencia reproducible para medir el impacto de Kide V2 frente a poda uniforme.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM en GPU 0: el tronco denso fijo, la KV cache int8 de 4x128k (0,44 GiB) y el drafter MTP ocupan unos 5,0 GiB; la lectura de imagenes toma temporalmente 1,55 GiB adicionales.
- GPU primaria obligatoria: NVIDIA Blackwell (RTX 50xx, RTX PRO Blackwell o DGX Spark, sm_120/sm_121). Las RTX 40xx (Ada) y RTX 30xx (Ampere) no pueden actuar como GPU 0; para este modelo NVFP4/MXFP8 las GPU secundarias tambien deben ser RTX 50xx.
- Minimo en GPU primaria: 12-16 GB (RTX 5070 12 GB o RTX 5060 Ti 16 GB). No es necesario usar una RTX 5090 como tarjeta principal.
- Multi-GPU heterogeneo: soportado en modo peer con 2-4 tarjetas de distinta capacidad (por ejemplo, RTX 5070 Ti 16 GB + 2x RTX 5060 Ti 16 GB, o 1x RTX 5090 32 GB + 1-2x RTX 5060 Ti 16 GB), repartiendo capas segun VRAM libre.
- RAM de sistema: >= 64 GB para 1x 16 GB de GPU (ple-io: direct) o 2x RTX 5090 con el perfil completo; el resto de configuraciones no esta detallado en la informacion disponible.
- Almacenamiento: artefacto de 85,71 GiB en disco (49,5 GiB de expertos, 26,8 GiB de PLE IQ4, ~5,0 GiB de tronco/vision/MTP).
- Opciones de despliegue: runtime Basalt, con binario precompilado runtime/basalt-linux-x86_64-sm120 (serve) o compilacion desde el parche runtime/basalt_v10_timantti_patch.diff. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-SpitTake | MoE 512E x 48L, compresion Kide V2 al 68,75 %, NVFP4/MXFP8/IQ4 | 128k | qwen-community-1.0 | .basalt, solo runtime Basalt en Blackwell |
| Qwen/Qwen3.8-Flash-Next (oficial) | MoE 512E x 48L en BF16, 336 GB | 128k | qwen-community-1.0 | Pesos oficiales; requiere ~336 GB en BF16 o ~100 GiB en 4-bit Basalt |
| Lineas base de poda uniforme o de expertos completos | MoE con expertos eliminados o poda uniforme | no disponible | no disponible | no disponible |

El autor declara que SpitTake supera a las lineas base de poda uniforme y de expertos completos con una huella menor, pero no se aportan cifras de benchmarks en la informacion disponible.

## Limitaciones y advertencias

- Dependencia estricta de hardware Blackwell (sm_120/sm_121): no ejecutable en Ada (RTX 40xx) ni Ampere (RTX 30xx) como GPU 0, ni con GPU secundarias de esas generaciones en este modelo NVFP4/MXFP8.
- Dependencia de un runtime propietario del autor (Basalt) y de un binario precompilado o parche fuente; no hay integracion con ecosistemas estandar como vLLM, llama.cpp, Ollama o TGI.
- Licencia qwen-community-1.0: conviene revisar sus condiciones antes de uso comercial, ya que la model card la etiqueta como "other".
- Cobertura idiomatica limitada a ingles y finlandes; el rendimiento en castellano no esta documentado.
- Al ser una compresion a precision mixta (NVFP4 en 40 capas, IQ4 en PLE) y con anchos variables por experto, puede haber degradacion de calidad frente al base oficial; no se publican mediciones que lo cuantifiquen.
- Riesgo de alucinacion: no disponible en la informacion proporcionada (hereda el perfil del base, sin evaluacion especifica).
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El repositorio tiene 135 descargas y 0 likes, con actualizacion reciente (18-12-2026); el ecosistema de usuarios y validacion independiente es muy reducido.
- El enrutamiento dinamico recluta hasta 16 expertos por token, lo que incrementa el computo efectivo respecto a un k fijo; el impacto en latencia no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Qwen3.8-Flash-Next-SpitTake
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Paper de investigacion (Zenodo, Part I): https://doi.org/10.5281/zenodo.25297127
- Runtime precompilado: runtime/basalt-linux-x86_64-sm120 (en el repositorio del modelo)
- Parche fuente del runtime: runtime/basalt_v10_timantti_patch.diff (en el repositorio del modelo)
- Sumas de comprobacion: runtime/SHA256SUMS.txt (en el repositorio del modelo)
