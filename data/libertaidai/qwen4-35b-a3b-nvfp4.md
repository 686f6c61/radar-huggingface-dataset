# LibertAIDAI/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantización mixta del modelo Qwen4-35B-A3B, publicado por el usuario LibertAIDAI sobre el checkpoint base de Qwen (Alibaba). El modelo original es un transformer híbrido con arquitectura MoE (mixture of experts) que combina capas Gated DeltaNet con Qwen Sparse Attention, y que integra además una tabla de n-gramas (PLE) de 20.000 millones de parámetros y un bloque MTP (multi-token prediction) para decodificación especulativa. El resultado es un modelo multimodal (texto e imagen) con 56.800 millones de parámetros totales pero solo unos 3.000 millones activos por token, lo que lo hace especialmente atractivo para despliegue en hardware limitado.

Esta variante concreta reduce el checkpoint original en BF16 (105,84 GiB) hasta 43,64 GiB aplicando NVFP4 a los expertos enrutados (40 capas × 256 expertos) y FP8 E4M3 a la tabla de n-gramas, manteniendo el resto de tensores en BF16 byte a byte. Se trata de un checkpoint W4A16 pensado para servir con vLLM sobre GPUs Blackwell (sm_120) usando el backend Marlin.

La relevancia actual radica en que permite ejecutar un modelo de 56.800 millones de parámetros con contexto de 1.048.576 tokens en un único nodo de GPU, algo impensable con el checkpoint BF16 completo. No obstante, el autor advierte explícitamente que el artefacto no ha sido evaluado de extremo a extremo: no hay test de carga, ni perplejidad, ni KLD, ni mediciones de tokens por segundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas (30 × Gated DeltaNet + 10 × Qwen Sparse Attention), 256 expertos enrutados con top-8 + 1 compartido, tabla n-gram (PLE) en capa 2, bloque MTP de 1 capa |
| Parametros totales | 56.823.261.843 (56,8 B: 35 B lenguaje + 20 B n-gram + 2 B MTP) |
| Parametros activos | ~3 B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 g16 (expertos enrutados), FP8 E4M3 (tabla n-gram), BF16 (resto); checkpoint W4A16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 shards), transformers, ModelOpt mixed precision |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida poco convencional: 30 capas de Gated DeltaNet (un mecanismo de atención lineal con estado recurrente) combinadas con 10 capas de Qwen Sparse Attention. La capa MoE contiene 256 expertos enrutados con activación top-8 más un experto compartido, con dimensión intermedia de 512 por experto. Adicionalmente, la capa 2 incorpora una tabla de n-gramas (PLE) de 10 millones de entradas bigrama/trigrama con una tabla de 160 M × 128, que aporta 20.000 millones de parámetros pero solo se consulta de forma dispersa. Un bloque MTP de una capa habilita decodificación especulativa.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card de esta cuantización no detalla el proceso de entrenamiento original, solo el proceso de cuantización. La innovación técnica destacable de esta variante es la partición mixta: NVFP4 con granularidad de grupo 16 (un `weight_scale` F8_E4M3 por cada 16 pesos) para los 30.720 módulos de expertos, y FP8 con escala global única (absmax/448 = 0,00512695312) para los 128 shards de la tabla n-gram. Los `input_scale` se fijan a 1.0 como contrato de carga para el path ModelOpt NVFP4 MoE de vLLM.

## Capacidades

- Generación de texto y razonamiento con modo thinking (el chat template de Qwen4 gestiona `reasoning_effort` y `enable_thinking`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de visión de 0,83 GiB en BF16.
- Razonamiento multi-paso y agentes, apoyado por el bloque MTP para decodificación especulativa.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no confirmado explícitamente en la model card.
- Contexto extremadamente largo (1.048.576 tokens) para documentos masivos y conversaciones multi-turno prolongadas.
- Cuantización selectiva que preserva byte a byte atención, embeddings, visión, router y MTP.

## Casos de uso

- Análisis de repositorios completos: con 1.048.576 tokens de contexto, el modelo puede ingerir bases de código enteras y responder preguntas cruzadas entre ficheros sin recuperación externa.
- Asistentes de documentación técnica: procesamiento de manuales, normativas o papers de cientos de páginas en una sola pasada, manteniendo coherencia entre secciones distantes.
- Despliegue en un único nodo Blackwell: al ocupar 43,64 GiB, cabe en configuraciones de 1×48 GB o 2×24 GB, lo que permite servir un modelo de 56,8 B en hardware de gama alta para consumidores.
- Atención al cliente multi-turno: el contexto largo y el modo thinking permiten conversaciones extensas con historial completo y razonamiento explícito antes de responder.
- Procesamiento multimodal de documentos: la torre de visión permite extraer información de capturas, diagramas o formularios combinados con texto largo.
- Pipelines de agentes con decodificación especulativa: el bloque MTP acelera la generación en flujos multi-paso donde la latencia por token es crítica.
- Investigación sobre cuantización mixta: el checkpoint sirve como referencia reproducible de partición NVFP4 + FP8 con metadatos ModelOpt y script de cuantización incluido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el artefacto no ha sido evaluado de extremo a extremo: no hay test de carga, ni perplejidad, ni KLD, ni mediciones de tokens por segundo. Solo se documentan métricas de fidelidad de la cuantización:

| Métrica | Resultado |
|---|---|
| Similitud coseno (gate projection experto capa 0, BF16 vs NVFP4) | 0,99555 |
| Error de Frobenius relativo (tabla n-gram FP8) | 2,65% |
| Tensores totales | 124.267 (0 faltantes, 0 inesperados) |
| Reducción de tamaño vs BF16 | −58,8% (105,84 GiB → 43,64 GiB) |

## Requisitos de hardware

- VRAM estimada: 43,64 GiB de pesos; con overhead de KV cache y activaciones, se recomienda al menos 48 GB para contexto moderado y más para contexto largo.
- GPU recomendadas: Blackwell (sm_120) para el path NVFP4 MoE nativo; el autor indica seleccionar el backend Marlin en consumer Blackwell.
- Cabe en GPU de consumo: sí, en 1×48 GB (RTX 5090 o similar) o en configuraciones multi-GPU de 24 GB; la familia EXL3 alternativa llega a 31,74 GiB en 4,0 bpw para 1×32 GB.
- Opciones de despliegue: vLLM con soporte de arquitectura `qwen4_moe` y ModelOpt mixed precision. El autor no menciona llama.cpp, Ollama ni TGI para este checkpoint.
- Comando de referencia: `vllm serve ... --trust-remote-code --max-model-len 262144 --linear-backend marlin`.
- Latencia y throughput: no disponibles (sin mediciones publicadas).

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (este) | 56,8 B | ~3 B | 1.048.576 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (BF16 base) | 56,8 B | ~3 B | 1.048.576 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-EXL3-4bpw | 56,8 B | ~3 B | 1.048.576 | Apache-2.0 | Hugging Face (31,74 GiB) |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No evaluado de extremo a extremo: sin test de carga, perplejidad, KLD ni throughput; el primer serve debe tratarse como puerta de bring-up.
- Requiere una build de vLLM que conozca la arquitectura `qwen4_moe` y ModelOpt mixed precision; no funciona en versiones estándar.
- El tokenizer nativo requiere `trust_remote_code=True`; existe un fallback en `tokenizer-compat/`.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y sus dependencias deben verificarse por separado.
- El checkpoint W4A16 depende de `input_scale = 1.0`; un loader que no respete el contrato puede anular los expertos.
- Sin datos de latencia ni throughput, difícil estimar coste operativo en producción.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/LibertAIDAI/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Colección NVFP4 + EXL3: https://huggingface.co/collections/LibertAIDAI/qwen4-35b-a3b-nvfp4-exl3-6b12f53794c117a6b7ccb4cc
- Variante EXL3 4,0 bpw: https://huggingface.co/LibertAIDAI/Qwen4-35B-A3B-EXL3-4bpw
- Variante EXL3 3,5 bpw: https://huggingface.co/LibertAIDAI/Qwen4-35B-A3B-EXL3-3.5bpw
