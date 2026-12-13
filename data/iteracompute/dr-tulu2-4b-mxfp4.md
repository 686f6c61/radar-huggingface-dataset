# IteraCompute/DR-Tulu2-4B-MXFP4

## Resumen

DR-Tulu2-4B-MXFP4 es una cuantización de precisión mixta en formato OCP MXFP4 del modelo allenai/DR-Tulu2-4B, un agente de investigación profunda (deep research) de 4B parámetros desarrollado por Ai2 sobre la base de Qwen3.5-4B. El modelo original está entrenado con refuerzo (RL) para ejecutar trayectorias de búsqueda multi-turno, con soporte de hasta 150 llamadas a herramientas por rollout en dominios de web general, ciencia y finanzas. Esta versión, publicada por IteraCompute, reduce el peso de los safetensors de 8,46 GiB en BF16 a 3,58 GiB, un 57,7 % menos, manteniendo intactos en BF16 los tensores críticos de la arquitectura.

La relevancia de esta build radica en que hace viable desplegar un agente de investigación con contexto largo de 128K en GPUs de consumo de 8-12 GB, algo imposible con el checkpoint BF16 original. Emplea el esquema `compressed-tensors` `mxfp4-pack-quantized` con `group_size=32` y escalas E8M0, lo que permite kernels nativos W4A4 en Blackwell, W4A16 Marlin en Ampere/Ada/Hopper y soporte en AMD ROCm. La licencia Apache 2.0 del modelo base se mantiene.

El modelo conserva una arquitectura híbrida con 24 capas Gated DeltaNet (estado recurrente) combinadas con atención, un vocabulario ligado de 248.320 tokens y 297 tensores visuales, todos ellos preservados byte a byte en BF16 durante la cuantización. Está pensado para entornos de agentes de búsqueda y uso de herramientas, no como modelo de chat generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con 24 capas Gated DeltaNet (estado recurrente) + atención; base Qwen3.5-4B |
| Parámetros totales | 4.539.265.536 (4,54B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K (según la model card, contexto largo para rollouts de búsqueda) |
| Tipos de cuantización | MXFP4 W4A16 (Marlin) / W4A4 nativo en Blackwell; grupo de 32, escalas E8M0; núcleo protegido en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, `mxfp4-pack-quantized`) |

## Arquitectura y entrenamiento

El modelo base allenai/DR-Tulu2-4B es un agente de investigación profunda entrenado con aprendizaje por refuerzo sobre Qwen3.5-4B, orientado a ejecutar trayectorias de búsqueda multi-turno con hasta 150 llamadas a herramientas por rollout. La arquitectura combina capas de atención con 24 capas Gated DeltaNet, un mecanismo de estado recurrente que reduce el coste de memoria frente a la atención completa en contextos largos. El vocabulario está ligado (tied embeddings) con 248.320 tokens, y el modelo incluye 297 tensores visuales (`model.visual.*`), lo que indica capacidades multimodales heredadas de la base.

La cuantización de IteraCompute se aplicó sobre el commit fijado `bde87918a2252548660c1ed7cdb46bc87fc341d9` del modelo original. Se cuantizaron 200 matrices del backbone lingüístico con una búsqueda MSE de 3 candidatos por bloque de 32 elementos para elegir el exponente E8M0, alcanzando un SQNR medio de 18,974 dB (mínimo 18,64 dB) y un RMSE de reconstrucción de pesos de aproximadamente el 11,25 %. Se preservaron en BF16 el 100 % de las puertas de estado Gated DeltaNet (`in_proj_a`, `in_proj_b`, `conv1d`, `A_log`, `dt_bias`, `norm`), los embeddings ligados, las RMSNorm y los 297 tensores visuales, sumando 1,81 GiB de núcleo protegido. El artefacto incluye validación estructural (`scripts/validate_artifact.py`), `SHA256SUMS` y `quantization-run.json`. No se detallan en la información disponible los volúmenes de tokens de entrenamiento del modelo base ni la composición exacta del dataset de RL.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a tareas de investigación.
- Uso intensivo de herramientas (tool calling / function calling): soporta hasta 150 llamadas por rollout según el modelo base.
- Agentes de búsqueda (search-agent) en dominios de web general, ciencia y finanzas.
- Razonamiento de horizonte largo con contexto de hasta 128K tokens.
- Capacidades multimodales: presencia de 297 tensores visuales en la arquitectura.
- Multilingüe limitado a inglés y chino.
- Modo de razonamiento con etiquetas think (heredado del modelo base, según la model card del upstream).

## Casos de uso

- Investigación profunda automatizada: el modelo puede encadenar decenas de búsquedas y lecturas de fuentes en una sola trayectoria gracias a su ventana de 128K y a las 150 llamadas a herramientas por rollout, ideal para informes de mercado o revisiones bibliográficas.
- Agente de búsqueda en atención al cliente técnica: con contexto largo puede mantener conversaciones multi-turno consultando bases de conocimiento y APIs internas sin perder el hilo.
- Automatización de due diligence financiera: el modelo está entrenado para el dominio de finanzas y puede orquestar consultas a fuentes de datos estructuradas y no estructuradas.
- Asistente de investigación científica: consulta de repositorios de papers, extracción de resultados y síntesis con citas, aprovechando el entrenamiento en dominio científico.
- Despliegue en estaciones de trabajo con GPU de consumo: al ocupar 3,58 GiB de pesos, cabe en GPUs de 8-12 GB dejando espacio para caché KV en rollouts largos, lo que permite prototipar agentes en local.
- Pipelines de CI/CD para agentes: integrable vía vLLM con kernels Marlin en Ampere/Ada/Hopper o W4A4 en Blackwell para servir múltiples agentes concurrentes con bajo coste de memoria.
- Extracción y análisis de documentos con componente visual: los tensores visuales preservados permiten procesar capturas o figuras dentro de flujos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento publicados son métricas de fidelidad de cuantización:

| Métrica | Valor |
|---|---|
| SQNR medio (lineal) | 18,974 dB |
| SQNR mínimo | 18,64 dB |
| RMSE de reconstrucción de pesos | ≈ 11,25 % |
| Tamaño de pesos BF16 (base) | 8,46 GiB |
| Tamaño de pesos MXFP4 (esta build) | 3,58 GiB |
| Reducción de VRAM | 57,7 % |
| Matrices cuantizadas | 200 |
| Tensores protegidos en BF16 | 1,81 GiB (24 puertas DeltaNet, embeddings, RMSNorm, 297 visuales) |

## Requisitos de hardware

- VRAM estimada para pesos: 3,58 GiB en MXFP4; el checkpoint BF16 equivalente requiere 8,46 GiB.
- GPU recomendadas: NVIDIA Blackwell (RTX 50-series, B200) para kernels W4A4 nativos; Ampere/Ada/Hopper (RTX 3090, RTX 4090, A100, L40S, H100) con kernels Marlin W4A16; AMD Instinct con ROCm.
- Cabe en GPU de consumo: sí, en tarjetas de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090), dejando margen para caché KV en contextos largos.
- Opciones de despliegue: vLLM (librería declarada), con soporte de `compressed-tensors`; no se confirma soporte de llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/DR-Tulu2-4B-MXFP4 | 4,54B | 128K | MXFP4 W4A16/W4A4, 3,58 GiB | Apache 2.0 | Hugging Face (vLLM) |
| allenai/DR-Tulu2-4B (BF16) | 4,54B | 128K | BF16, 8,46 GiB | Apache 2.0 | Hugging Face |
| IteraCompute/DR-Tulu2-4B-NVFP4 | 4,54B | 128K | NVFP4 grupo 16, solo Blackwell | Apache 2.0 | Hugging Face |

La diferencia clave entre las dos builds de IteraCompute es el ecosistema de GPU: NVFP4 ofrece mayor SQNR pero solo en Blackwell, mientras que MXFP4 cubre también Ampere, Hopper y ROCm. No se dispone de datos de benchmarks que permitan comparar el rendimiento de tareas frente a otros agentes de investigación de tamaño similar.

## Limitaciones y advertencias

- La cuantización introduce un RMSE de reconstrucción de pesos de aproximadamente el 11,25 %; puede degradar ligeramente la precisión en tareas sensibles frente al BF16 original.
- Solo soporta inglés y chino; no hay soporte declarado de castellano.
- Es un modelo especializado en agentes de búsqueda e investigación; su rendimiento como chat generalista puede ser inferior al de modelos no especializados.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en la síntesis de fuentes consultadas por herramientas.
- El contexto de 128K con muchas llamadas a herramientas puede agotar la caché KV en GPUs de 8 GB; conviene monitorizar la memoria en producción.
- Los kernels W4A4 nativos solo están disponibles en Blackwell; en otras arquitecturas se usan kernels Marlin W4A16, con posible diferencia de latencia.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia y condiciones del modelo base allenai/DR-Tulu2-4B y de Qwen3.5-4B subyacente.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: poca validación comunitaria de la build.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/IteraCompute/DR-Tulu2-4B-MXFP4
- Modelo base: https://huggingface.co/allenai/DR-Tulu2-4B
- Build hermana NVFP4: https://huggingface.co/IteraCompute/DR-Tulu2-4B-NVFP4
- Colección NVFP4 y MXFP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
