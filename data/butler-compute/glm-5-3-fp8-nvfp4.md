# butler-compute/GLM-5.3-FP8-NVFP4

## Resumen

GLM-5.3-FP8-NVFP4 es una republicación cuantizada del modelo GLM-5.3 de Z.ai, preparada por el usuario butler-compute. El modelo base es la versión NVFP4 publicada por NVIDIA (nvidia/GLM-5.3-NVFP4), sobre la que se han sustituido 1435 tensores que NVIDIA almacenaba en BF16 por los pesos FP8 e4m3 originales de Z.ai, con sus escalas de bloque 128x128. El resultado es un checkpoint híbrido que combina expertos enrutados en NVFP4 con proyecciones densas en FP8 por bloques.

La arquitectura es de tipo glm_moe_dsa (mixture of experts con atención dispersa), con 398.656.972.800 parámetros totales según los safetensors del repositorio. El peso total del repo es de 447,1 GB repartido en 50 shards, frente a los 464,1 GB del checkpoint NVFP4 de NVIDIA, lo que supone un ahorro de unos 25,7 GB.

Su relevancia es práctica: permite desplegar un modelo de casi 400.000 millones de parámetros en infraestructura con memoria limitada, manteniendo la precisión de los pesos originales de Z.ai en las capas que más afectan a la calidad (atención, expertos compartidos y capa MTP) y aprovechando la cuantización NVFP4 de NVIDIA para los expertos enrutados. No obstante, la ficha adolece de información sobre entrenamiento, idiomas y benchmarks, y la licencia es restrictiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm_moe_dsa (mixture of experts con atención dispersa) |
| Parametros totales | 398.656.972.800 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, group size 16); FP8 e4m3 por tensor (MLP denso capas 0-2); FP8 e4m3 con bloques 128x128 (atención, expertos compartidos, MTP); BF16 (embeddings, lm_head, norms, router, eh_proj, indexer) |
| Idiomas soportados | no disponible |
| Licencia | glm-5.3-license (GLM-5.3 License de Z.ai) y NVIDIA Open Model Agreement para la cuantización de NVIDIA |
| Formato de pesos | safetensors (50 shards, 438.379.016.352 bytes) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) con atención dispersa, identificada en los tags como glm_moe_dsa. La model card no detalla el número de expertos, la proporción de parámetros activos, el número de capas ni la longitud de contexto nativa; solo se menciona la existencia de expertos enrutados en las capas 3 a 77, un MLP denso en las capas 0 a 2 y una capa MTP (multi-token prediction) en la capa 78 con 256 expertos enrutados. Tampoco se aportan datos sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni las etapas de alineación (RLHF, DPO u otras).

La innovación técnica de este checkpoint no está en el entrenamiento, sino en la estrategia de cuantización híbrida. Se parte de nvidia/GLM-5.3-NVFP4 (commit e3b8f9f2fad29727dfa95e766c5cac18ea1414bf) y se conservan byte a byte los expertos NVFP4 (pesos U8 empaquetados, escalas de grupo F8_E4M3 de tamaño 16, escalas globales F32 y escalas de entrada) y el MLP denso FP8 por tensor de las capas 0 a 2. Los 1435 tensores que NVIDIA dejó en BF16 se sustituyen por los pesos F8_E4M3 de zai-org/GLM-5.3 (commit ba32f8c19c8738e2c57c71798c601d477a7bf844) junto con sus tensores `_scale_inv` F32 de forma ceil(filas/128) x ceil(columnas/128). Afecta a las proyecciones de atención (`q_a_proj`, `q_b_proj`, `kv_a_proj_with_mqa`, `kv_b_proj`, `o_proj`) en 79 capas, al indexer (`wq_b`, `wk`) en 22 capas, a los expertos compartidos (`shared_experts` gate/up/down) en las capas 3 a 78 y a los expertos enrutados de la capa MTP 78. Se mantienen en BF16 los embeddings, lm_head, norms, el router `gate.weight`, `eh_proj`, `weights_proj` y `k_norm` del indexer, y `e_score_correction_bias` en F32. El tokenizador, la plantilla de chat y la configuración de generación son los de NVIDIA, sin cambios.

## Capacidades

- Generación de texto conversacional y de propósito general, según el pipeline declarado (text-generation).
- Razonamiento multi-paso y soporte de agentes: la presencia de una capa MTP y de un indexer de atención dispersa es coherente con cargas de decodificación larga, aunque la model card no documenta explícitamente capacidades de agente.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el campo de idiomas no está cumplimentado.
- Capacidades multimodales (visión, audio): no disponible; el pipeline es exclusivamente de texto.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un MoE de casi 400.000 millones de parámetros en clústeres con GPUs Blackwell: la combinación de expertos NVFP4 y proyecciones FP8 reduce el peso del checkpoint a 438,4 GB, lo que permite servirlo en menos nodos que la versión BF16 original.
- Servicio de chat multi-turno de alta concurrencia: al mantener los pesos de atención en FP8 por bloques de Z.ai, se preserva la calidad de las proyecciones `q_a_proj`, `q_b_proj`, `kv_a_proj_with_mqa`, `kv_b_proj` y `o_proj` en las 79 capas, algo crítico para conversaciones largas.
- Generación de código y texto técnico en pipelines internos: el modelo hereda el tokenizador y la plantilla de chat de NVIDIA, por lo que se integra sin cambios en aplicaciones ya construidas sobre GLM-5.3-NVFP4.
- Investigación en cuantización: sirve como referencia para estudiar el impacto de sustituir tensores BF16 por FP8 con escalas de bloque 128x128 en un MoE de gran tamaño, comparando directamente contra el checkpoint NVFP4 de NVIDIA.
- Evaluación comparativa de precisión: al conservar los expertos NVFP4 intactos y solo cambiar atención y expertos compartidos, permite aislar el efecto de la cuantización FP8 por bloques en tareas de razonamiento y generación.
- Fine-tuning con QLoRA o adaptadores sobre la base cuantizada: los tensores BF16 restantes (embeddings, lm_head, norms, router) son candidatos naturales para adaptadores de bajo rango sin tocar los pesos NVFP4 ni FP8.
- Sustitución directa en despliegues existentes de NVIDIA GLM-5.3-NVFP4: los nombres de fichero (`model-000NN-of-00050.safetensors`) se mantienen, lo que simplifica la migración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 438,4 GB en disco; en memoria se necesita al menos esa cifra más overhead de activaciones y KV cache, por lo que se requieren varios aceleradores. Con cuantización adicional (por ejemplo, a 4 bits) el peso podría reducirse, pero no se documenta en el repo.
- GPUs recomendadas: la cuantización NVFP4 requiere GPUs con soporte nativo de FP4, es decir, arquitectura Blackwell (B200, GB200). Las proyecciones FP8 por bloques son compatibles con Hopper (H100, H200) y Blackwell.
- GPU de consumo: no cabe en ninguna GPU consumer actual; el tamaño del checkpoint excede con creces los 24 GB de una RTX 4090 y los 48 GB de una RTX 6000 Ada.
- Opciones de despliegue: el formato es safetensors con `quantization_config` de modelopt; se espera compatibilidad con TensorRT-LLM y con frameworks que soporten NVFP4 y FP8 por bloques (vLLM en versiones recientes). llama.cpp y Ollama no soportan NVFP4 de forma nativa, por lo que no son opciones viables sin reconversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| butler-compute/GLM-5.3-FP8-NVFP4 | 398.656.972.800 | no disponible | NVFP4 + FP8 bloque 128x128 + BF16 | glm-5.3-license + NVIDIA Open Model Agreement | Hugging Face, 69 descargas |
| nvidia/GLM-5.3-NVFP4 | no disponible | no disponible | NVFP4 + FP8 por tensor + BF16 | glm-5.3-license + NVIDIA Open Model Agreement | Hugging Face |
| zai-org/GLM-5.3 | no disponible | no disponible | BF16 / FP8 original | glm-5.3-license | Hugging Face |

La diferencia principal frente a nvidia/GLM-5.3-NVFP4 es el tamaño (438,4 GB frente a 464,1 GB) y la precisión de las proyecciones de atención y expertos compartidos, que pasan de BF16 a FP8 con escalas de bloque. Frente al modelo original de Z.ai, este checkpoint es una versión cuantizada, no un modelo distinto en arquitectura o entrenamiento.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, composición del dataset ni evaluación de seguridad; no hay información para valorar riesgos de sesgo.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para este checkpoint.
- La cuantización híbrida puede introducir degradación de precisión respecto al modelo BF16 original, especialmente en las proyecciones de atención y expertos compartidos convertidas a FP8 por bloques; no se aportan métricas de divergencia.
- El campo de idiomas no está cumplimentado, por lo que no se puede garantizar un rendimiento multilingüe equilibrado.
- La licencia glm-5.3-license es de tipo "other" y restrictiva; es imprescindible revisar el fichero LICENSE antes de cualquier uso comercial. La cuantización de NVIDIA añade el NVIDIA Open Model Agreement, cuyos términos también aplican.
- El repositorio omite `hf_quant_config.json` de NVIDIA porque no describiría los módulos FP8 por bloques; las herramientas que dependan de ese fichero pueden fallar al cargar el modelo.
- Requiere hardware Blackwell para aprovechar NVFP4; en GPUs sin soporte FP4 el modelo no es desplegable de forma eficiente.
- Con 69 descargas y 0 likes, el checkpoint tiene muy poca validación comunitaria; conviene verificar la integridad de los shards y la coherencia del `model.safetensors.index.json` regenerado antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/butler-compute/GLM-5.3-FP8-NVFP4
- Modelo base NVFP4 de NVIDIA: https://huggingface.co/nvidia/GLM-5.3-NVFP4
- Modelo original de Z.ai: https://huggingface.co/zai-org/GLM-5.3
- Commit de NVIDIA usado como base: e3b8f9f2fad29727dfa95e766c5cac18ea1414bf
- Commit de Z.ai usado para los pesos FP8: ba32f8c19c8738e2c57c71798c601d477a7bf844
- Licencia GLM-5.3: fichero LICENSE del repositorio
- Aviso de la licencia de NVIDIA: fichero NOTICE del repositorio
