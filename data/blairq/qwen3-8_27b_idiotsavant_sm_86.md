# BlairQ/qwen3.8_27b_idiotSavant_sm_86

## Resumen

qwen3.8_27b_idiotSavant_sm_86 es una cuantización en int4 (W4A8) del modelo Qwen3.8-27B en su variante sin censura (orcarouter/Qwen3.8-27B-Uncensored), publicada por el usuario BlairQ. Su objetivo es reducir los 55 GB en BF16 hasta 18,6 GB manteniendo una deriva de calidad mínima frente al modelo original, rotando el residual stream y las proyecciones clave mediante transformadas de Hadamard para que las activaciones en int8 sean viables en GPUs Ampere (RTX 3090, sm_86) sin pérdida apreciable de precisión.

La propuesta técnica combina pesos int4 simétricos con grupo de tamaño 128, activaciones int8 para las operaciones de tensor cores (Marlin en vLLM) y una pila de kernels optimizados específicamente para sm_86: CUDA 13.5, SageAttention, decodificación especulativa DFlash2 con un drafter dedicado y proyecciones de este cuantizadas a W8A16. Según la model card, el resultado es una KL frente a BF16 de 0,0178 (un 54 % inferior a un int4 AutoRound convencional) con unas tasas de 238 tok/s en decodificación y 2.514 tok/s en prefill en frío sobre dos RTX 3090.

Es relevante ahora porque demuestra que un modelo de 27B con capacidades de visión, razonamiento y código agéntico puede servirse en hardware de consumo de gama alta (dos RTX 3090) con calidad próxima a BF16, siempre que se asuma un stack de serving específico con rotaciones obligatorias y kernels propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5 (no se detallan capas ni cabezas en la informacion disponible) |
| Parametros totales | Nominalmente 27B segun el nombre del modelo (recuento de parametros sin verificar; no se infiere tamano de pesos del recuento) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se evaluo con un limite de 200.000 tokens en algunos benchmarks) |
| Tipos de cuantizacion | Pesos int4 simetricos con grupo de 128 y activaciones int8 (W4A8); gated/proj en int4; drafter kernel_projection en W8A16 Marlin; KV en int8 |
| Idiomas soportados | Ingles (en), espanol (es), chino (zh); los tags mencionan tambien arabe (ar) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, compatible con transformers y compressed-tensors; requiere vLLM fork con Hadamard online |

## Arquitectura y entrenamiento

El modelo es una cuantizacion al vuelo (no un reentrenamiento completo) del checkpoint BF16 orcarouter/Qwen3.8-27B-Uncensored, que a su vez deriva de Qwen3.8-27B. Sobre la arquitectura base de transformer no se aportan detalles en la informacion disponible; si se indica que la cuantizacion se aplica en un "basis rotado": el residual stream se multiplica por una Hadamard de bloques de 512 antes de down_proj, y por una Hadamard por cabeza (256 o 128) antes de o_proj y out_proj, lo que reduce la sensibilidad de las activaciones y permite int8 casi sin coste de precision. Los pesos son simetricos, int4, con grupo de 128. Ademas, las proyecciones in_proj_a/b se cuantizan tambien en int4 dentro de la rotacion por cabeza.

No se describe un proceso de entrenamiento supervisado ni de RLHF/DPO adicional por parte de BlairQ: el cuantizador es el propio modelo base, que ya viene abliterado y sin censura. La innovacion clave es la combinacion de rotacion de Hadamard con int4 agrupado, y la pila de serving en vllm-idiotsavant: CUDA 13.5 con kernel sm_86, .cubin cacheado (340x mas rapido en ensamblado PTX), SageAttention s8+f16, FWHT-256 en K y V, vocabulario de draft recortado a 140k en latin+code, chunk_o en fp16 nativo y decodificacion especulativa DFlash2 con arbol y adaptacion en vivo. Segun el autor, el modulo drafter acepta 5,62 tokens por paso en codigo agentico.

## Capacidades

- Generacion de texto y razonamiento en contexto largo (se evaluo con hasta 200k tokens).
- Generacion de codigo y programacion agentica (agentic coding), con soporte declarado para tool calling/function calling segun los tags del modelo.
- Capacidades de vision y multimodalidad image-text-to-text (pipeline_tag), aunque con perdida notable en benchmarks visuales frente a BF16.
- Modelo sin censura (abliterated/uncensored) en la variante base.
- Etiquetas think (modo de razonamiento extendido), activado en benchmarks con reasoning_effort=xhigh.
- Soporte multilingue para en, es y zh (y ar segun tags).
- No se describen capacidades de audio, video ni salidas estruturadas mas alla de las herramientas y el texto.

## Casos de uso

- Programacion agentica en local: el modelo acepta tool calling y tolera contextos de decenas de miles de tokens, con lo que se puede usar como agente de edicion de codigo con llamadas a herramientas sobre un escritorio con dos RTX 3090 y decodificacion especulativa para bajar latencia.
- Asistente en espanol y chino: cubre tanto conversacion general como codigo y razonamiento en lenguas globales, util para equipos hispanohablantes sin mirar a modelos principalmente anglosajones.
- Atencion al cliente con contexto largo: el modelo puede mantener conversaciones multi-turno sobre documentos extensos (200k de limite observado en pruebas) en una sola GPU publica.
- Analisis de capturas y documentos con imagen: tareas de vision-texto como extraccion de informacion o QA sobre capturas, con la advertencia de que pierde precision frente a BF16 en benchmarks visuales.
- Razonamiento matematico y cientifico offline: tareas que requieren thinking mode en entornos sin conexion, donde no se quiere depender de una API.
- Pipeline de generacion de codigo con CI/CD: el modelo puede servir como generador de parches o tests en un endpoint vLLM, dado que soporta tool calling y formatos de tensores comprimidos.
- Investigacion de cuantizacion: sirve como objeto de estudio para comparar KL de int4 con y sin rotacion de Hadamard, gracias al informe tecnico publicado.

## Benchmarks y rendimiento

Resultados publicados por el autor frente al modelo BF16 de referencia (prompts oficiales del autor, una muestra por item, endpoint W4A8 con KV en int8 y DFlash2, sobre 2× RTX 3090):

| Benchmark | idiotSavant | Qwen3.8-27B BF16 (card) | Delta | n |
|---|---|---|---|---|
| IFBench (prompt-level loose) | 83,0 ±4,3 | 79,5 | +3,5 | 300 |
| GPQA Diamond | 91,9 ±3,8 | 89,2 | +2,7 | 198 |
| HLE (muestra fija) | 23,6 ±3,7 (28,2 cerrando etiqueta think) | 30,8 | −7,2 | 500 de 2500 |
| LiveCodeBench v6 (2025-02..05) | 90,8 ±5,0 | 90,3 | +0,5 | 131 |
| MathVision sin interprete de codigo | 81,9 ±4,3 | 90,0 | −8,1 | 304 (testmini) |
| BabyVision sin interprete de codigo | 46,1 ±5,0 | 65,7 | −19,6 | 388 |
| CharXiv (RQ) sin interprete de codigo | 81,3 ±2,4 | 83,7 | −2,4 | 1000 |
| RealWorldQA | 82,0 ±2,7 | 85,9 | −3,9 | 765 |
| ERQA | 67,5 ±4,6 | 65,5 | +2,0 | 400 |

Metricas de rendimiento del stack (2× RTX 3090, spec=7, vivo=1): 238,1 tok/s en prosa (2k), 217,5 tok/s en codigo con etiqueta think (2k), 241-244 tok/s en codigo puro; prefill en frio de 2.514 tok/s con 11k y 2.548 tok/s con 22k; 227,6 tok/s a 9k de contexto. Memoria: 10,37 GiB de RAM host con una peticion.

## Requisitos de hardware

- VRAM: el autor reporta 18,6 GB de pesos en int4 (frente a 55 GB BF16); el reparto real depende de cuantos numeros por token y KV cache de 8 bits, con un diseno dirigido a 2× RTX 3090 (24 GB cada una).
- GPUs recomendadas: 2× RTX 3090 (sm_86) es la configuracion de referencia del autor; con tarjetas de 24 GB o superiores (A6000, L40S) deberia caber en una sola; tambien H100 o A100 si se usa una version compatible con las kernels (no verificadas por el autor).
- No cabe en una consumer GPU de 8-16 GB por el tamano del checkpoint, aunque podria reducirse con mayor cuantizacion no documentada.
- Despliegue: exclusivamente vLLM con el fork idiotsavant-labs/vllm-idiotsavant (imagen Docker ghcr.io/blairq/vllm-idiotsavant), o mediante una implementacion propia que aplique las rotaciones obligatorias. No se documenta compatibilidad con Ollama o llama.cpp.
- Latencia/throughput: los numeros citados arriba (238 tok/s de decodificacion, 2.514 tok/s de prefill) son referencias para este stack y diesen hardware concreto.
- RAM host: ~10,37 GiB por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.8_27b_idiotSavant_sm_86 (W4A8 rotado) | 27B (nominal) | no disponible (200k en pruebas) | KL 0,0178 vs BF16; IFBench 83,0; GPQA-D 91,9; LiveCodeBench v6 90,8 | Apache-2.0 | Hugging Face, + vLLM fork |
| Qwen3.8-27B BF16 (original) | 27B | no disponible | Referencia: IFBench 79,5; GPQA-D 89,2; LiveCodeBench v6 90,3 | Apache-2.0 | Hugging Face |
| AutoRound int4 (mencionado en la card) | 27B | no disponible | KL 0,0385 vs BF16 (+54 % de error frente a questo modelo) | Apache-2.0 | no disponible |
| orcarouter/Qwen3.8-27B-Uncensored | 27B | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un checkpoint int4 "drop-in": sin las Hadamard online (512 bloques antes de down_proj, una por cabeza antes de o_proj/out_proj) la salida es basura; hay que usar el fork de vLLM o implementar los hooks.
- "Uncensored/abliterated" implica ausencia de rechazos y riesgo elevado de generar contenido danino o no deseado; no apto para produccion sin moderacion externa.
- Las tasas de 238 tok/s y 2.514 tok/s de prefill estan medidas sobre CUDA 13.5 y sm_86; en otras GPUs o con el vLLM stock los numeros no estan garantizados.
- La calidad en vision y en razonamiento muy largo (HLE, BabyVision) cae de forma considerable frente a BF16: hasta −19,6 puntos en el peor caso publicado.
- El recuento de parametros (27B) no esta verificado; el tamano del repo es 31,2 GB y no se infiere VRAM de el.
- Compatibilidad limitada: solo transformadores y vLLM fork; no se documentan Ollama, llama.cpp ni otras herramientas.
- Licencia Apache-2.0 cubre el modelo, pero no se detallan las condiciones de sus pesos base; revisar los avisos de licencia del modelo original antes de uso comercial.
- Riesgo de alucinacion no cuantificado; el modelo fue evaluado con un diseno experimental propio del autor y probable sobreajuste al stack.
- El repositorio tiene muy pocas descargas (75) y likes (3), y un maduro solo para uso experimental; no es un artefacto con soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlairQ/qwen3.8_27b_idiotSavant_sm_86
- Modelo base: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- Modelo original Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter DFlash2: https://huggingface.co/BlairQ/qwen3.8_27b_idiotSavant_sm_86_dflash2
- Informe tecnico (Space): https://huggingface.co/spaces/BlairQ/idiotSavant-sm86-report
- Fork de vLLM: https://github.com/idiotsavant-labs/vllm-idiotsavant
- Quick start: https://github.com/idiotsavant-labs/vllm-idiotsavant#quick-start
- Docker compose de referencia: https://github.com/idiotsavant-labs/vllm-idiotsavant/blob/main/docker/idiotsavant/docker-compose.qwen38-27b-sm86.yml
- Imagen Docker: ghcr.io/blairq/vllm-idiotsavant
- Papers referenciados en los tags: arXiv 2404.00456, arXiv 2405.16406, arXiv 2501.13484 y arXiv 2604.13440
