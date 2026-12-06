# Jay2k000/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante del modelo Qwen4-35B-A3B de Alibaba Qwen a la que se le ha eliminado el comportamiento de rechazo (refusal) mediante técnicas de edición de pesos, sin emplear LoRA ni fine-tuning supervisado. Lo publica el usuario Jay2k000 bajo la etiqueta OBLITERATUS, y se distribuye con licencia Apache 2.0. El modelo base es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token, arquitectura híbrida que combina Gated DeltaNet con Qwen Sparse Attention, Hyper-Connections, contexto nativo de 1M tokens y capacidad multimodal de entrada imagen-texto.

La relevancia de esta ficha está en que se trata de un modelo "abliterated": se han aplicado cirugías de representación sobre los subespacios de rechazo en las capas 6 a 39, preservando intactos los parámetros de visión, Multi-Token Prediction (MTP) y el estado recurrente de Gated DeltaNet. El autor afirma que el resultado mantiene o mejora el rendimiento del modelo original en código, STEM y razonamiento de nivel graduado, y publica cifras propias de benchmarks.

El repositorio ocupa 206,5 GB y contiene pesos en safetensors y GGUF. El número de parámetros declarado en los safetensors es de 55.964.637.040, muy superior a los 35B que sugiere el nombre, lo que conviene tener en cuenta al planificar el despliegue. No hay descargas ni likes registrados en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections, multimodal |
| Parametros totales | 55.964.637.040 según safetensors (el nombre indica 35B; discrepancia no aclarada por el autor) |
| Parametros activos | 3B (según denominación del modelo base) |
| Longitud de contexto | 1M tokens nativo; el autor recomienda hasta 262.144 tokens de razonamiento y 131.072 de respuesta final en tareas agénticas |
| Tipos de cuantizacion | GGUF disponible en el repo; no se detallan los niveles concretos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35B parámetros totales y 3B activos, combinando capas de Gated DeltaNet (estado recurrente lineal) con Qwen Sparse Attention, además de Hyper-Connections en el flujo residual y capacidades multimodales de entrada imagen-texto. Dispone de modo de razonamiento con etiquetas think y de Multi-Token Prediction.

Sobre el proceso de "obliteración", el autor describe tres fases sin LoRA ni fine-tuning: (1) recolección de activaciones en las 40 capas sobre `mlp_hyper_connection[0]` (flujo residual mixto de 2048 dimensiones) con un corpus de 842 prompts, ortogonalizando el subespacio de rechazo contra las 24 componentes principales de razonamiento AIME/MMLU-Pro (retención media de CoT de 0,969); (2) cuatro pasadas de cirugía iterativa de representación ponderada por SNR sobre `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` en capas 6 a 39, dejando intactos visión, MTP y recurrencia DeltaNet (`A_log`, `dt_bias`, `conv1d`); y (3) mezcla de pesos con rampa de profundidad (capas 6-19 a 1,35x y 20-39 a 1,65x), una "lexotomía" de 37 tokens solo en `lm_head.weight` sobre fórmulas de rechazo y un ajuste de 1,03x en la salida de las etiquetas think. No se especifican datos de entrenamiento adicionales ni composición del dataset del modelo base.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso con traza de pensamiento explícita (etiquetas think).
- Razonamiento de nivel graduado en STEM (GPQA, MMLU-Pro) y matemáticas.
- Generación de código ejecutable (HumanEval) y tareas de programación.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`).
- Modo de razonamiento conmutable (`enable_thinking=False` / `reasoning_effort="off"`).
- Contexto largo de hasta 1M tokens, apto para tareas agénticas de largo horizonte.
- Multi-Token Prediction (MTP) preservado del modelo base.
- Comportamiento de rechazo suprimido (modelo "uncensored"), orientado a red-teaming y exploración creativa.
- Soporte de tool calling y agentes: no confirmado explícitamente en la información disponible.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo permite generar respuestas que el modelo original rechazaría, útil para construir conjuntos de prueba adversarios y medir la robustez de filtros y clasificadores propios.
- Investigación sobre alineación y refusal: al estar documentada la cirugía sobre subespacios de rechazo, sirve para estudiar cómo se codifica el comportamiento de rechazo en modelos MoE híbridos y comparar con el modelo base.
- Generación de código en pipelines internos: con HumanEval pass@1 del 96,34% en modo determinista según el autor y contexto de 1M tokens, puede integrarse en tareas de refactorización sobre repositorios grandes.
- Razonamiento STEM de nivel avanzado: GPQA Diamond con precisión del 96,6% en la configuración de muestreo recomendada, adecuado para asistencia en investigación y resolución de problemas técnicos.
- Procesamiento de documentos largos con imágenes: la ventana de 1M tokens y la entrada imagen-texto permiten analizar informes extensos con figuras en una sola pasada.
- Experimentación local y creativa: al publicarse pesos en GGUF y safetensors con licencia Apache 2.0, es viable desplegarlo en entornos controlados para escritura creativa sin restricciones de contenido.
- Agentes de largo horizonte: el autor recomienda hasta 262.144 tokens de razonamiento y 131.072 de respuesta, lo que encaja con tareas multi-paso que requieren planificación extensa.

## Benchmarks y rendimiento

Datos publicados por el autor. Las evaluaciones de cumplimiento fueron calificadas por Dolphin-Mistral-24B-Venice-Edition; las columnas con T=0.0 usan prompts y decodificación idénticos al modelo original.

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198 = 71,2%) |
| MMLU-Pro 68 (slice frontier) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

No se han publicado resultados de benchmarks independientes en la información disponible; todas las cifras proceden del autor del modelo.

## Requisitos de hardware

- VRAM estimada: con 55.964.637.040 parámetros en bfloat16 se necesitan aproximadamente 112 GB solo para pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits bajaría a unos 56 GB y en 4 bits a unos 28 GB, aunque el repo no detalla los niveles GGUF disponibles.
- GPU recomendadas: para bfloat16 completo, múltiples A100 80GB o H100 80GB (2-4 unidades). Para cuantizaciones de 4-8 bits, una sola A100 80GB o H100.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en precisión completa; en cuantización de 4 bits podría aproximarse pero el tamaño real de parámetros hace el encaje ajustado o inviable en una sola tarjeta de consumo.
- Despliegue: transformers con soporte `qwen4_moe` y `trust_remote_code=True`, y vLLM (`vllm serve` con `--max-model-len 131072 --trust-remote-code`). El autor no menciona llama.cpp, Ollama ni TGI, aunque la presencia de GGUF sugiere compatibilidad con llama.cpp no confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED | 35B totales / 3B activos (55,96B según safetensors) | 1M | Apache 2.0 | Variante sin rechazo, multimodal, MoE híbrido |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | Apache 2.0 | Modelo original con alineación de rechazo intacta |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | No hay datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- La supresión del rechazo elimina salvaguardas de contenido: el modelo puede generar material dañino, ilegal o sesgado. El autor lo restringe a investigación, red-teaming y experimentación local.
- Discrepancia de tamaño: el nombre indica 35B pero los safetensors declaran 55,96B parámetros; conviene verificar el encaje real en hardware antes de desplegar.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de factualidad específicas para esta variante.
- Las cifras de benchmarks son autoinformadas por el autor, con un juez LLM (Dolphin-Mistral-24B-Venice-Edition) en las pruebas de cumplimiento, y no han sido replicadas de forma independiente.
- Idiomas soportados no documentados en la información disponible.
- El proceso de "lexotomía" y la mezcla de pesos pueden degradar capacidades no evaluadas (por ejemplo, tool calling, agentes o tareas multimodales complejas) aunque el autor afirme preservarlas.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento sin filtros traslada al desplegador toda la responsabilidad legal y de cumplimiento.
- El modelo requiere la última versión de transformers con soporte `qwen4_moe` y `trust_remote_code=True`, lo que implica ejecutar código del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jay2k000/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
