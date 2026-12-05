# jasonjimnz/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantizacion post-entrenamiento (PTQ) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario jasonjimnz mediante NVIDIA Model Optimizer (`nvidia-modelopt`). El resultado es un checkpoint en formato NVFP4 (coma flotante de 4 bits con escalado a nivel de bloque) disenado para inferencia nativa de alto rendimiento sobre hardware NVIDIA Blackwell (Compute Capability 9.8+), como GB10, RTX PRO 6000, B200 o GB200, sirviendose de vLLM como motor de despliegue.

El modelo base emplea una arquitectura hibrida `qwen4_moe` con atencion y capas de mezcla de expertos, y capacidad multimodal image-text-to-text. El checkpoint cuantizado conserva en BF16 los componentes estructuralmente sensibles (routers de MoE, encoder visual, modulo de prediccion multi-token, embeddings, tablas n-gram y cabeza de salida) para evitar la degradacion del modelo, mientras que el resto de capas densas se comprime a 4 bits. El repositorio declara 55.964.637.075 parametros reales en safetensors y un tamano de 63,1 GB, con pesos que ocupan aproximadamente 48 GB en VRAM.

Su relevancia es practica: permite ejecutar un modelo MoE multimodal de gran contexto (hasta 1.048.576 tokens de forma nativa) en una sola GPU Blackwell de 96 GB o 128 GB, algo inviable con los pesos en 16 bits. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido `qwen4_moe` (mezcla de expertos) con encoder visual |
| Parametros totales | 55.964.637.075 (segun safetensors del repo) |
| Parametros activos | no disponible (el nombre comercial indica 35B-A3B, pero no se detalla el reparto activo en la informacion disponible) |
| Longitud de contexto | Hasta 1.048.576 tokens nativos en la arquitectura base; el despliegue recomendado limita a 8.192 por defecto y escala hasta 1M con FP8 KV cache |
| Tipos de cuantizacion | NVFP4 (`modelopt_fp4`, 4 bits con escalado por bloque); modulos criticos en BF16; soporte de KV cache FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato `modelopt` (compatible con vLLM y transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer hibrido con capas de mezcla de expertos (`qwen4_moe`) y capacidad multimodal (entrada de imagen y texto). Incluye un encoder visual, un modulo de prediccion multi-token (MTP) y tablas de embeddings n-gram, segun los patrones de modulo protegidos durante la cuantizacion. La cuantizacion aplicada es PTQ con NVIDIA Model Optimizer: se calibro con 128 muestras de dialogo del dataset `neuralmagic/calibration`, procesadas sin cache para emular el flujo real de inferencia, y se genero un checkpoint NVFP4 con escalado a nivel de bloque.

La innovacion principal del checkpoint es la proteccion selectiva de modulos: routers de MoE, encoder visual, MTP, embeddings, tablas n-gram y `lm_head` se mantienen en BF16 para preservar la integridad estructural del modelo hibrido, mientras que el resto de pesos se comprime a 4 bits. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto muy largo (hasta 1M tokens en la arquitectura base).
- Procesamiento multimodal image-text-to-text: el pipeline declarado es `image-text-to-text` y el encoder visual se conserva en BF16.
- Prediccion multi-token (MTP) integrada en la arquitectura base, util para decodificacion especulativa.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque el tag `endpoints_compatible` sugiere compatibilidad con endpoints estandar.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.
- Inferencia acelerada en hardware Blackwell mediante kernels NVFP4 y FlashInfer compilados por JIT.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar contratos, informes o manuales tecnicos de cientos de miles de tokens junto con figuras y diagramas, gracias a su ventana de contexto de hasta 1M tokens y su encoder visual.
- Asistencia sobre repositorios de codigo: con 262K-524K tokens de contexto en una sola GPU de 96 GB usando KV cache FP8, permite razonar sobre bases de codigo completas y responder preguntas de arquitectura o refactorizacion.
- Procesamiento por lotes en servidores Blackwell: al ocupar unos 48 GB de pesos, un nodo GB10 de 128 GB puede servir multiples peticiones concurrentes con vLLM, reduciendo el coste por token frente a alternativas en 16 bits.
- Digitalizacion y extraccion de datos de documentos escaneados: el pipeline image-text-to-text permite transcribir y estructurar informacion de formularios, facturas o tickets en un unico paso.
- Investigacion sobre cuantizacion: sirve como referencia reproducible para estudiar el impacto de NVFP4 con proteccion selectiva de modulos (routers, encoder visual, MTP) en modelos MoE multimodales.
- Despliegue edge en estaciones de trabajo: en una RTX PRO 6000 de 96 GB se puede ejecutar con contexto de 131K-262K tokens, adecuado para asistentes locales de analisis de imagenes y texto sin dependencia de la nube.
- Evaluacion comparativa de motores de inferencia: util para medir latencia y throughput de vLLM con kernels NVFP4 frente a FP8 o BF16 en la misma GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 48 GB para los pesos (capas NVFP4 mas modulos BF16). Con KV cache FP16/BF16: ~51 GB a 8K, ~76 GB a 131K, ~150 GB a 524K, ~250 GB a 1M. Con KV cache FP8: ~50 GB a 8K, ~63 GB a 131K, ~76 GB a 262K, ~100 GB a 524K, ~150 GB a 1M.
- GPU recomendadas: NVIDIA Blackwell con Compute Capability 9.8+ (GB10, RTX PRO 6000, B200, GB200). No es compatible con generaciones anteriores por los kernels NVFP4.
- Cabe en GPU consumer: no en el sentido habitual; requiere GPUs profesionales o de centro de datos Blackwell de 96 GB o 128 GB. Una sola GPU de 96 GB cubre hasta 262K tokens con KV cache FP8; 1M tokens requiere 2 GPUs con tensor parallelism.
- Opciones de despliegue: vLLM es el motor soportado de forma nativa (`--quantization modelopt_fp4`). Requiere `transformers >= 5.26.0` o compilado desde `main`. No se menciona soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que el KV cache FP8 tiene penalizacion de latencia casi nula gracias a los Tensor Cores de quinta generacion, y que el primer forward pass incurre en compilacion JIT (cicc) que consume RAM del host.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (este) | 55,96B (safetensors) | Hasta 1M nativo | NVFP4 + modulos BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | no disponible | Hasta 1M | BF16/FP16 | Apache 2.0 | Hugging Face |
| Alternativas de 4 bits con vLLM | no disponible | no disponible | FP8, AWQ, GPTQ | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Dependencia estricta de hardware Blackwell (CC 9.8+): no se puede ejecutar en Ampere, Hopper ni Ada sin kernels NVFP4 compatibles.
- La cuantizacion a 4 bits puede degradar la calidad respecto al modelo base; no se han publicado evaluaciones que cuantifiquen esa perdida.
- El primer arranque requiere compilacion JIT de kernels FlashInfer/NVFP4, lo que incrementa el tiempo de cold start y el consumo de RAM del host.
- Requiere `transformers >= 5.26.0` o version compilada desde `main`; versiones anteriores pueden fallar al mapear la arquitectura `qwen4_moe`.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles, lo que impide garantizar calidad multilingue.
- La licencia Apache 2.0 se hereda del modelo base, pero conviene verificar los terminos del repositorio original de Qwen antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria de la calidad del checkpoint.
- El limite de contexto por defecto en el ejemplo de despliegue es 8.192 tokens; contextos mayores requieren ajustar `--max-model-len` y, preferiblemente, `--kv-cache-dtype fp8`.

## Enlaces

- Repositorio del modelo: https://huggingface.co/jasonjimnz/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVIDIA Model Optimizer: https://github.com/NVIDIA/TensorRT-Model-Optimizer
- Dataset de calibracion: https://huggingface.co/datasets/neuralmagic/calibration
- vLLM: https://github.com/vllm-project/vllm
