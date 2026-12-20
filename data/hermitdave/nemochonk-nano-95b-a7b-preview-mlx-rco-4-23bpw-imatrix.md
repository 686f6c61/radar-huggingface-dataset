# hermitdave/NemoChonk-Nano-95B-A7B-Preview-MLX-RCO-4.23bpw-imatrix

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-RCO-4.23bpw-imatrix es una cuantización mixta de precisión del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario hermitdave. Se trata de un build MLX (Apple Silicon) de solo texto orientado a inferencia, generado mediante un método propietario denominado RCO (Recursive Quantization + Allocation) guiado por una imatrix de activaciones capturada del modelo profesor original en formato MXFP4+BF16.

El modelo base es un transformer híbrido de tipo MoE con arquitectura `nemochonk`, que combina capas GDP y DSA (mecanismos de atención lineal/fusionada) con una cabeza MTP (Multi-Token Prediction) nativa para decodificación especulativa. Con aproximadamente 98,49 mil millones de parámetros totales y unos 7 mil millones activos por token, el checkpoint cuantizado ocupa 52,07 GB en 13 shards, con un promedio efectivo de 4,23 bits por peso.

Su relevancia radica en que permite ejecutar un modelo MoE de casi 100 mil millones de parámetros en hardware Apple Silicon con memoria unificada de 64 GB o superior, algo inviable con el checkpoint original en BF16. La asignación de bits es heterogénea: los expertos enrutados se restringen a 3-4 bits, mientras que embeddings, LM head, atención y piezas MTP se fijan a 8 bits para preservar fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (`model_type: nemochonk`), 72 capas (32 GDP + 8 DSA) más capa MTP nativa |
| Parametros totales | ~98,49 B (incluyendo embeddings y LM head) |
| Parametros activos | ~7 B (A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | RCO mixta de precisión afín, group_size=64; distribución en disco: 127 tensores a 8 bits, 37 a 4 bits, 94 a 3 bits; objetivo de asignación 3,5 bpw, medido 4,23 bpw efectivo |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight (licencia "other") |
| Formato de pesos | MLX packed affine (`.weight` + `.scales`/`.biases`) en safetensors, 13 shards |

Otros datos técnicos: hidden size 3072, FFN intermediate 12288, vocabulario 262144, embeddings no atados (untied). Tamaño del repo: 52,1 GB. 2.073 tensores en disco, 499 cuantizados, 188 preservados en BF16.

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida denominada `nemochonk` que combina 32 capas GDP con 8 capas DSA, además de una capa MTP nativa. Los mecanismos GDP y DSA corresponden a variantes de atención lineal/fusionada (kernels fusionados GDP/DSA según la model card) orientadas a reducir el coste computacional del mecanismo de atención en contextos largos. Al ser un MoE con aproximadamente 7 mil millones de parámetros activos sobre 98,49 mil millones totales, el coste por token es sustancialmente menor que el de un modelo denso del mismo tamaño.

Esta ficha corresponde a una cuantización, no a un entrenamiento nuevo. El proceso de cuantización RCO consistió en: (1) capturar una imatrix de activaciones de 8 canales del profesor MXFP4+BF16 sobre 128×2048 tokens de wikitext (`imatrix_8ch_v2.npz`, 938 tensores), incluyendo los expertos `SwitchLinear`/`QuantizedSwitchLinear`; (2) construir una base de datos de errores ponderada por imatrix; (3) resolver la asignación de bits por grupos (815 grupos reducidos a 225 filas de pérdida únicas) con expertos enrutados restringidos a 3-4 bits; y (4) fijar a 8 bits embeddings, LM head, atención y piezas MTP según la política de asignación. El resultado son 261 entradas de cuantización, 503 declaraciones PASS y un mapa de clip por tensor sobre 412 tensores (58 tensores 3D apilados omitidos). No se dispone de información sobre el dataset de preentrenamiento del modelo base ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto en modo conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y respuesta a preguntas de cultura general y conocimiento (evaluado en MMLU, ARC, HellaSwag, WinoGrande).
- Razonamiento matemático básico (el ejemplo de la model card es "What is 17 * 23?").
- Decodificación especulativa mediante la cabeza MTP nativa de profundidad 3, retenida en el checkpoint (41 tensores MTP fijados a 4 bits), siempre que el runtime la implemente.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión: **no incluidas**. Este build es solo texto; el encoder de visión y el adaptador visión/lenguaje se han omitido deliberadamente.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- **Inferencia local en Apple Silicon**: ejecutar un MoE de ~98B con ~7B activos en un Mac con 64 GB de memoria unificada (por ejemplo, M3 Max), donde el checkpoint BF16 de 58,98 GiB no cabe junto con el sistema. El formato MLX y los 52,07 GB del build lo hacen viable.
- **Prototipado de aplicaciones conversacionales en macOS**: usar `mlx_lm generate` con el fork `dsif2012/mlx-lm@add-nemochonk` para probar prompts conversacionales y evaluar calidad antes de desplegar en infraestructura mayor.
- **Investigación sobre cuantización mixta**: este checkpoint sirve como caso de estudio reproducible de asignación RCO guiada por imatrix, con artefactos de validación publicados (`validation/zs_imatrix.json`, `validation/ppl_imatrix_100k.json`, `validation/kl_imatrix.json`) para comparar estrategias de cuantización.
- **Evaluación de decodificación especulativa con MTP**: la cabeza MTP de profundidad 3 está retenida, por lo que es adecuado para medir aceleraciones de decodificación especulativa en runtimes MLX que la soporten.
- **Generación de texto offline y privada**: al ejecutarse localmente en un Mac, permite generar texto sin enviar datos a servicios en la nube, útil para prototipos con datos sensibles.
- **Benchmarking de fidelidad de cuantizaciones**: con PPL de 8,6683 en WikiText-2 y KL de 0,2343 nats frente al profesor MXFP4+BF16, sirve como referencia para comparar futuras cuantizaciones del mismo modelo base.
- **Base para experimentos de ajuste fino ligero en MLX**: al ser un checkpoint MLX cargable con `mlx-lm`, puede servir de punto de partida para LoRA o adaptadores en entornos Apple.

## Benchmarks y rendimiento

Los datos de fidelidad se miden frente al profesor cuantizado original MXFP4+BF16 (`...-MLX-MXFP4-BF16-MTP`), no frente a BF16 completo.

| Check | Protocolo | Resultado |
|---|---|---|
| PPL | WikiText-2 test, contexto 1024, 100k tokens (99.902 puntuados, 98 chunks) | 8,6683 |
| KL / top-1 | 8 secuencias × 256 tokens = 2.040 posiciones puntuadas | KL 0,2343 nats; top-1 79,31% |

Zero-shot (5 tareas × 400 ejemplos cada una):

| Tarea | Precisión | IC 95% (Wilson) |
|---|---|---|
| ARC-Challenge | 0,5475 | [0,4985, 0,5956] |
| ARC-Easy | 0,8400 | [0,8009, 0,8727] |
| HellaSwag | 0,4875 | [0,4389, 0,5364] |
| WinoGrande | 0,5225 | [0,4736, 0,5710] |
| MMLU | 0,5000 | [0,4512, 0,5488] |

Nota del autor: no se midió la recuperación frente a BF16 porque el profesor BF16 (58,98 GiB) y este estudiante (52 GB) no coexisten en un M3 de 64 GB. Los valores zero-shot son precisión absoluta, no ratios de recuperación cuantización/BF16. Tampoco se produjo PPL de referencia en BF16.

## Requisitos de hardware

- **VRAM/memoria estimada**: 52,07 GB de pesos en disco; se requiere memoria unificada o VRAM suficiente para cargar los 13 shards más overhead de inferencia (contexto KV cache, buffers). El autor indica que cabe en un Mac con 64 GB de memoria unificada (M3 de 64 GB citado en la model card).
- **GPU recomendadas**: Apple Silicon con memoria unificada ≥64 GB (M3 Max, M2 Ultra, M4 Max con 64 GB o más). No es compatible con GPUs NVIDIA/AMD porque el formato es MLX.
- **¿Cabe en consumer GPU?**: no en GPUs de consumo con 24 GB (RTX 4090). Solo en equipos Apple con 64 GB o más de memoria unificada.
- **Opciones de despliegue**: `mlx-lm` con el fork `dsif2012/mlx-lm@add-nemochonk` (PR ml-explore/mlx-lm#2203) o cualquier otro runtime MLX que soporte `model_type: nemochonk`. **No funciona con oMLX** (nota vigente a 2026-12-20). No hay soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- **Latencia y throughput**: no disponibles. El modelo retiene la cabeza MTP para decodificación especulativa, pero no se publican cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (RCO 4,23 bpw) | ~98,49 B totales / ~7 B activos | no disponible | MLX safetensors, 52,07 GB | mistral-5-ecosystem-open-weight | Hugging Face, 46 descargas |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (MXFP4+BF16) | ~98,49 B totales / ~7 B activos | no disponible | MLX MXFP4+BF16, ~59,8 GB | mistral-5-ecosystem-open-weight | Hugging Face (modelo base) |
| `...-MLX-MXFP4-BF16-MTP` (profesor) | ~98,49 B totales / ~7 B activos | no disponible | MLX MXFP4+BF16, ~55,7 GiB | mistral-5-ecosystem-open-weight | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada. La única comparación cuantitativa disponible es frente al profesor MXFP4+BF16, con una reducción de tamaño de ~7,7 GB (~13%) y los valores de fidelidad de la sección anterior.

## Limitaciones y advertencias

- **Solo texto**: el encoder de visión y el adaptador visión/lenguaje se han omitido; no admite entradas de imagen.
- **Compatibilidad restringida de runtime**: no funciona con oMLX. Requiere el fork `dsif2012/mlx-lm@add-nemochonk` o un runtime MLX con soporte de `model_type: nemochonk`. El `mlx-lm` estándar no incluye este tipo de modelo.
- **Solo Apple Silicon**: el formato MLX no es portable a GPUs NVIDIA/AMD sin conversión adicional, que no está documentada.
- **Riesgo de alucinación**: no evaluado explícitamente en la información disponible. Los resultados zero-shot (MMLU 50,00, HellaSwag 48,75) indican un rendimiento moderado que sugiere cautela en tareas de conocimiento factual.
- **Fidelidad medida frente a un profesor ya cuantizado**: las métricas de KL y top-1 comparan contra MXFP4+BF16, no contra BF16 completo. La recuperación real frente a BF16 no se ha medido.
- **Pérdida de calidad por cuantización agresiva**: los expertos enrutados se restringen a 3-4 bits, lo que puede degradar tareas sensibles a precisión numérica (matemáticas complejas, código).
- **Licencia**: `mistral-5-ecosystem-open-weight` (etiquetada como "other"). Es necesario revisar `LICENSE.md` en el repositorio para confirmar términos de uso comercial, atribución y restricciones.
- **Idiomas**: no se especifican los idiomas soportados; no se garantiza un rendimiento multilingüe equilibrado.
- **Longitud de contexto**: no disponible; no se debe asumir una ventana concreta sin consultar la model card del modelo base.
- **Adopción muy baja**: 46 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.
- **Fecha de creación futura**: el repositorio figura creado el 2026-12-19; verificar la vigencia de la información antes de usarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hermitdave/NemoChonk-Nano-95B-A7B-Preview-MLX-RCO-4.23bpw-imatrix
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fork de mlx-lm con soporte NemoChonk: https://github.com/dsif2012/mlx-lm/tree/add-nemochonk
- PR de mlx-lm con soporte de arquitectura NemoChonk: https://github.com/ml-explore/mlx-lm/pull/2203
- Artefactos de validación citados en la model card: `validation/zs_imatrix.json`, `validation/ppl_imatrix_100k.json`, `validation/kl_imatrix.json` (dentro del repositorio)
- Licencia: `LICENSE.md` en el repositorio
