# IteraCompute/DR-Tulu2-4B-NVFP4

## Resumen

DR-Tulu2-4B-NVFP4 es una cuantización de precisión mixta del modelo allenai/DR-Tulu2-4B, un agente de investigación profunda (deep research) de 4B parámetros desarrollado por Ai2 sobre la base de Qwen3.5-4B. El modelo original está entrenado con refuerzo (RL) para realizar búsquedas multi-turno, navegación por terminal web y hasta 150 llamadas a herramientas por rollout en dominios como web general, ciencia y finanzas. Esta versión, publicada por IteraCompute, aplica cuantización NVFP4 en formato compressed-tensors (W4A16) para reducir el peso de los pesos en GPU un 56,5%, pasando de 8,46 GiB en BF16 a 3,68 GiB.

La relevancia de esta build radica en que permite ejecutar un agente de investigación profunda con contexto largo (hasta 128K tokens) en GPUs de consumo de 8-12 GB, y libera cerca de 5 GiB en tarjetas de 16-24 GB para cachés KV extensas en rollouts concurrentes. La cuantización preserva en BF16 nativo los elementos críticos para la estabilidad del agente: las compuertas de estado recurrente Gated DeltaNet, los embeddings ligados de 248.320 tokens, las RMSNorm y los 297 tensores del subsistema visual.

El modelo conserva la licencia Apache 2.0 del original y se distribuye en safetensors con metadatos de compressed-tensors, pensado para servirse con vLLM en hardware Blackwell (RTX 5090, RTX 5080) y con soporte de decodificación de precisión mixta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (Qwen3.5-4B): bloques Dense MLP, Gated DeltaNet y Full-Attention, con torre visual |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K tokens (según la model card) |
| Tipos de cuantización | NVFP4 W4A16 (E2M1, group_size=16) con escalas FP8-E4M3 por bloque; tensores protegidos en BF16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), librería vLLM |

## Arquitectura y entrenamiento

El modelo base DR-Tulu2-4B se construye sobre Qwen3.5-4B, un transformer híbrido que combina bloques Dense MLP con capas Gated DeltaNet (atención lineal recurrente) y capas de Full-Attention. La build NVFP4 cuantiza las 200 matrices lineales 2D pesadas del backbone lingüístico: 32 bloques Dense MLP, 24 proyecciones Gated DeltaNet (`in_proj_qkv`, `in_proj_z`, `out_proj`) y 8 capas Full-Attention (`q/k/v/o_proj`). Se mantienen en BF16 nativo las 24 compuertas de estado Gated DeltaNet (`in_proj_a`, `in_proj_b`, `conv1d`, `A_log`, `dt_bias`, `norm`), los embeddings ligados de 248.320 tokens, las RMSNorm y los 297 tensores del subsistema visual, para preservar la retención de estado recurrente en contextos de 128K y la precisión de las citas y delimitadores de tool calls.

El entrenamiento del modelo original (Ai2) emplea aprendizaje por refuerzo para tareas de investigación profunda multi-turno, con capacidad de hasta 150 llamadas a herramientas por rollout. La cuantización se realizó desde el commit fijado `bde87918a2252548660c1ed7cdb46bc87fc341d9` con validación estructural previa (`scripts/validate_artifact.py`), sumas SHA256 y registro `quantization-run.json`. La fidelidad medida es de 20,455 dB de SQNR medio (mínimo 20,43 dB), con escalas globales compartidas alineadas con vLLM para los pares fusionados `(gate_proj, up_proj)`, `(q_proj, k_proj, v_proj)` e `(in_proj_qkv, in_proj_z)`.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a investigación profunda.
- Búsqueda web multi-turno y navegación por terminal web.
- Uso de herramientas (tool calling / function calling) con hasta 150 llamadas por rollout.
- Comportamiento de agente autónomo en dominios de web general, ciencia y finanzas.
- Procesamiento de contexto largo de hasta 128K tokens para retención de estado recurrente entre turnos de búsqueda.
- Capacidades multimodales (torre visual de 24 bloques, 297 tensores) heredadas del modelo base.
- Soporte multilingüe limitado a inglés y chino.
- Modo de razonamiento con etiquetas think (heredado del modelo base).

## Casos de uso

- Investigación profunda automatizada: el modelo puede encadenar decenas de búsquedas y navegaciones por terminal en un solo rollout, sintetizando resultados con citas, gracias a su ventana de 128K tokens y a la retención de estado recurrente preservada en BF16.
- Asistentes de atención al cliente con acceso a herramientas: soporta tool calling multi-turno para consultar bases de conocimiento, abrir tickets o consultar APIs, con contexto largo para conversaciones extensas.
- Agentes de análisis financiero: puede rastrear fuentes web, comparar datos y generar informes estructurados en el dominio de finanzas para el que fue entrenado.
- Automatización de revisión bibliográfica científica: el modelo navega repositorios y extrae información de papers, manteniendo el estado entre documentos gracias a las compuertas Gated DeltaNet en BF16.
- Despliegue en estaciones de trabajo con GPU de consumo: al ocupar 3,68 GiB de pesos, cabe en GPUs de 8-12 GB (RTX 5080, RTX 5090) y deja margen para caché KV en contextos largos.
- Servicio de agentes concurrentes en vLLM: en tarjetas de 16-32 GB, el ahorro de ~5 GiB frente a BF16 permite múltiples rollouts de 128K simultáneos con mayor throughput.
- Integración en pipelines de CI/CD para tareas de research-as-code: el formato compressed-tensors y la alineación con vLLM facilitan el despliegue reproducible con sumas SHA256 verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad de cuantización:

| Métrica | Valor |
|---|---|
| SQNR medio (matrices lineales) | 20,455 dB |
| SQNR mínimo | 20,43 dB |
| Tamaño de pesos BF16 (referencia) | 8,46 GiB |
| Tamaño de pesos NVFP4 | 3,68 GiB |
| Reducción de VRAM | 56,5% |
| Tensores cuantizados | 200 matrices lineales 2D |
| Tensores protegidos en BF16 | 1,81 GiB (embeddings, compuertas, norms, visión) |

## Requisitos de hardware

- VRAM estimada para inferencia: 3,68 GiB solo de pesos; con caché KV para 128K se recomienda 8-12 GB en configuraciones de un solo usuario y 16-32 GB para rollouts concurrentes.
- GPU recomendadas: RTX 5090 y RTX 5080 (Blackwell, soporte nativo NVFP4); en 16-24 GB (A100, RTX 4090) el ahorro de VRAM libera espacio para caché KV.
- Cabe en GPU de consumo: sí, en tarjetas de 8-12 GB con cuantización NVFP4.
- Opciones de despliegue: vLLM (librería declarada); la build hermana MXFP4 ofrece soporte para Blackwell W4A4, Marlin en Hopper/Ampere y ROCm.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/DR-Tulu2-4B-NVFP4 | 4,54B | 128K | NVFP4 W4A16 | Apache 2.0 | Hugging Face |
| allenai/DR-Tulu2-4B (BF16) | 4,54B | 128K | BF16 | Apache 2.0 | Hugging Face |
| IteraCompute/DR-Tulu2-4B-MXFP4 | 4,54B | 128K | MXFP4 (W4A4) | Apache 2.0 | Hugging Face |

La diferencia principal entre las tres variantes es el formato de cuantización y el hardware objetivo: NVFP4 requiere Blackwell para máximo rendimiento, mientras que MXFP4 amplía la compatibilidad a Hopper, Ampere y ROCm mediante Marlin.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se declara soporte de castellano.
- Riesgo de alucinación inherente a modelos de 4B en tareas de investigación y citación de fuentes.
- La cuantización NVFP4 introduce pérdida de precisión (SQNR medio 20,455 dB); aunque se preservan compuertas y embeddings en BF16, el rendimiento puede degradarse frente al BF16 en tareas sensibles.
- El soporte NVFP4 está orientado a hardware Blackwell; en GPUs anteriores puede requerir rutas alternativas o no estar optimizado.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los términos del modelo base y de los datos de entrenamiento originales.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: poca validación comunitaria.
- No se han publicado benchmarks de rendimiento downstream para esta build cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/DR-Tulu2-4B-NVFP4
- Modelo base: https://huggingface.co/allenai/DR-Tulu2-4B
- Build hermana MXFP4: https://huggingface.co/IteraCompute/DR-Tulu2-4B-MXFP4
- Colección NVFP4 y MXFP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
