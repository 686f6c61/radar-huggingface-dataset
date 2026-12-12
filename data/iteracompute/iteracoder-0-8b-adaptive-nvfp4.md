# IteraCompute/IteraCoder-0.8B-Adaptive-NVFP4

## Resumen

IteraCoder-0.8B-Adaptive-NVFP4 es una compilación cuantizada en NVFP4 del modelo IteraCoder-0.8B-Adaptive, desarrollado por IteraCompute. Se trata de un modelo orientado a programación y uso como agente SWE (agente de ingeniería de software) que parte de la arquitectura Qwen3.5-0.8B y añade capacidades multimodales (image-text-to-text) mediante un codificador visual ViT de 12 bloques, junto con un módulo de decodificación especulativa (MTP) y capas recurrentes Gated-DeltaNet. La versión NVFP4 reduce el peso del checkpoint un 40,9 % (de 1,63 GiB a 0,96 GiB) manteniendo en BF16 nativo los subsistemas sensibles (visión, MTP, gates recurrentes, embeddings y normalizaciones).

El modelo resuelve el problema de desplegar un agente de código multimodal en hardware de gama baja, incluyendo GPUs de portátil y edge con soporte Blackwell. Emplea cuantización de pesos en 4 bits (W4A16) con `group_size=16` y escalas globales compartidas co-fusionadas para vLLM, alcanzando un SQNR medio de 20,476 dB. Su licencia Apache 2.0 y su tamaño de menos de 1 GiB lo hacen atractivo para integración en pipelines locales de CI/CD, asistentes de escritorio (IteraBot) y entornos con VRAM muy limitada.

La relevancia actual radica en la combinación de tres factores: razonamiento adaptativo (etiquetas think con cierre temprano), soporte nativo de tool calling y agentes multi-paso, y un formato de cuantización (NVFP4) que aprovecha los tensor cores FP4 de las GPUs NVIDIA Blackwell. El modelo base declara una mejora de 2,8 puntos porcentuales en un benchmark determinista de 36 tareas frente a Qwen3.5-0.8B, con un incremento de 16,7 puntos en Python/SWE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (Qwen3.5) con atención + capas recurrentes Gated-DeltaNet, ViT de 12 bloques para visión y módulo MTP de decodificación especulativa |
| Parametros totales | 873.438.784 (aproximadamente 0,87 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 con `group_size=16` y escalas globales FP8-E4M3; subsistemas sensibles en BF16 nativo; existe variante hermana MXFP4 (`group_size=32`, escalas E8M0) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1 shard, 788 tensores), librería `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B y se ajusta mediante SFT y ORPO sobre el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO. La arquitectura combina atención estándar con capas recurrentes Gated-DeltaNet (cuyas puertas `in_proj_a/b`, `conv1d`, `A_log` y `dt_bias` se mantienen en BF16), un codificador visual ViT de 12 bloques (153 tensores `model.visual.*`) y un módulo MTP de decodificación especulativa (15 tensores `mtp.*`). El ajuste incorpora razonamiento adaptativo: el modelo aprende a cerrar la etiqueta think antes en tareas simples, reduciendo la longitud de razonamiento un 26,4 % global y un 32,8 % en tareas rápidas, con una tasa de cierre de etiqueta think que pasa del 33,3 % al 61,1 %.

La cuantización NVFP4 aplica 4 bits a las capas lineales (0,26 GiB cuantizados) y preserva en BF16 nativo 0,70 GiB correspondientes a visión, MTP, gates recurrentes, embeddings y normalizaciones. El proceso registra el SQNR por capa en `quantization-run.json` y publica sumas SHA256 para verificación. La fidelidad media de cuantización es de 20,476 dB, 1,56 dB superior a la variante MXFP4 (18,917 dB).

## Capacidades

- Generación de texto y razonamiento con modo adaptativo (etiquetas think con cierre temprano).
- Generación y comprensión de código, con especial énfasis en Python y tareas SWE.
- Comprensión de imágenes (pipeline image-text-to-text) mediante ViT de 12 bloques.
- Tool calling y function calling para integración con herramientas externas.
- Comportamiento como agente multi-paso (swe-agent) con razonamiento encadenado.
- Decodificación especulativa mediante módulo MTP para acelerar la inferencia.
- Capacidades multilingües limitadas a inglés y chino.
- Cuantización selectiva que preserva precisión en módulos críticos (visión, estado recurrente, embeddings).

## Casos de uso

- Agente de corrección de código en CI/CD: el modelo puede recibir un diff o un fallo de test y proponer un parche, aprovechando su entrenamiento SWE y su soporte de tool calling para consultar el repositorio o ejecutar comandos.
- Asistente de escritorio local (IteraBot): al ocupar menos de 1 GiB en NVFP4, puede ejecutarse en portátiles con GPU Blackwell y ofrecer autocompletado y explicación de código sin conexión.
- Revisión de pull requests con capturas de pantalla: gracias a su pipeline image-text-to-text, puede analizar una imagen de error o de interfaz junto con el código para señalar la causa probable.
- Automatización de tareas de refactorización: su razonamiento adaptativo reduce la latencia en tareas simples, lo que permite encadenar muchas operaciones pequeñas en pipelines batch.
- Generación de tests unitarios: el modelo puede producir casos de prueba a partir de una firma de función o de un fragmento de código, con tool calling para validar la sintaxis.
- Despliegue en edge o entornos con VRAM limitada: con 0,96 GiB de pesos, cabe en GPUs de 2-4 GB y permite servir un agente de código en dispositivos de gama baja.
- Enseñanza y prototipado de agentes: su licencia Apache 2.0 y su tamaño reducido facilitan experimentar con arquitecturas híbridas y cuantización FP4 en investigación.

## Benchmarks y rendimiento

| Benchmark | IteraCoder-0.8B-Adaptive-NVFP4 | Qwen3.5-0.8B (base) | Diferencia |
|---|---:|---:|---:|
| Benchmark determinista de 36 tareas (Pass@1, `max_new_tokens=512`) | 33,3 % | 30,6 % | +2,8 pp |
| Python/SWE (subconjunto) | no disponible (incremento declarado de +16,7 pp) | no disponible | +16,7 pp |
| Eficiencia de razonamiento adaptativo (reducción de tokens) | -26,4 % global; -32,8 % en tareas `fast` | referencia | — |
| Tasa de cierre de etiqueta think | 61,1 % | 33,3 % | +27,8 pp |
| Aceleración de latencia | 1,18× | referencia | — |
| SQNR medio de cuantización | 20,476 dB | — | +1,56 dB vs MXFP4 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,96 GiB de pesos en NVFP4; con overhead de activaciones y KV cache, se recomienda un mínimo de 2-4 GB de VRAM.
- GPU recomendadas: NVIDIA Blackwell (RTX 50xx, B100/B200, L40S con soporte FP4) para aprovechar los tensor cores NVFP4; también funciona en GPUs con soporte de `compressed-tensors` y Marlin.
- Cabe en GPU consumer: sí, en cualquier GPU NVIDIA Blackwell con 2 GB o más; la variante MXFP4 amplía compatibilidad a RTX 30/40 (Marlin), Hopper y AMD ROCm.
- Opciones de despliegue: vLLM (con escalas globales co-fusionadas), `compressed-tensors`; no se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: se declara una aceleración de 1,18× en latencia gracias al razonamiento adaptativo; no se proporcionan valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-0.8B-Adaptive-NVFP4 | 0,87 B | no disponible | NVFP4 W4A16 (0,96 GiB) | Apache 2.0 | Hugging Face |
| IteraCoder-0.8B-Adaptive-MXFP4 | 0,87 B | no disponible | MXFP4 (0,95 GiB) | Apache 2.0 | Hugging Face |
| IteraCoder-0.8B-Adaptive (BF16) | 0,87 B | no disponible | BF16 (1,63 GiB) | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | 0,8 B | no disponible | BF16 | no disponible | Hugging Face |

La comparativa se limita a la familia IteraCoder y su modelo base Qwen3.5-0.8B; no se dispone de datos de benchmarks ni de contexto para modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Riesgo de alucinación inherente a modelos de 0,8 B, especialmente en tareas de razonamiento complejo o contextos largos.
- La cuantización NVFP4 introduce pérdida de fidelidad (SQNR medio 20,476 dB); aunque se preservan módulos críticos en BF16, puede haber degradación en tareas sensibles a la precisión numérica.
- Requiere hardware NVIDIA Blackwell para aprovechar NVFP4; en GPUs anteriores el rendimiento puede degradarse o no ser compatible.
- La longitud de contexto no está especificada, lo que impide garantizar conversaciones multi-turno largas o análisis de repositorios extensos.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar las condiciones del modelo base Qwen3.5 y del dataset de entrenamiento.
- El modelo está entrenado para tareas de código y agentes; su uso como chatbot general puede dar resultados limitados.
- No se han publicado evaluaciones independientes de sesgos; se recomienda auditar antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-0.8B-Adaptive-NVFP4
- Modelo base BF16: https://huggingface.co/IteraCompute/IteraCoder-0.8B-Adaptive
- Variante MXFP4: https://huggingface.co/IteraCompute/IteraCoder-0.8B-Adaptive-MXFP4
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Colección de la familia IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-release-family-08b-2b-4b-6b18fca94c0b2c3f98c28deb
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
