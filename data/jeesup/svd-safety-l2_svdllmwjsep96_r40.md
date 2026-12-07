# Jeesup/svd-safety-l2_svdllmwjsep96_r40

## Resumen

svd-safety-l2_svdllmwjsep96_r40 es un checkpoint de Llama-2-7b-chat comprimido mediante la técnica SVD-LLM, desarrollado por el usuario Jeesup como artefacto de investigación. El modelo parte de meta-llama/Llama-2-7b-chat-hf y aplica una descomposición en valores singulares con un conjunto de calibración que combina datos de utilidad (WikiText-2) y de seguridad (WildJailbreak), eliminando el 40 % de los parámetros densos y conservando el 59,98 % de estos. Posteriormente se recupera mediante una etapa de LoRA secuencial (U y V) entrenada sobre alpaca-cleaned.

El objetivo del checkpoint no es ofrecer un asistente conversacional desplegable, sino servir como una celda dentro de una matriz experimental que estudia cómo la compresión SVD degrada el comportamiento de seguridad y qué regla de selección de componentes repara mejor ese daño. Es, por tanto, un sujeto de experimentación para investigadores interesados en compresión de modelos, interpretabilidad y alineación.

La relevancia actual reside en que cuantifica explícitamente el compromiso entre utilidad y seguridad bajo compresión: reporta una tasa de éxito de ataque (ASR) de 0,0038 en AdvBench y 0,0128 en StrongREJECT, junto con una perplejidad de 11,17 en WikiText-2 y una precisión media zero-shot de 0,4867 en siete tareas. Estos datos permiten comparar reglas de selección de componentes dentro del mismo estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama-2), comprimido con SVD-LLM |
| Parametros totales | 6.738.415.616 (~6,74 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada de Llama-2-7b-chat, 4096 tokens, no confirmada en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, presumiblemente bf16/fp16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Llama 2 Community License |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only basado en Llama-2-7b-chat, al que se le aplica compresión SVD-LLM con un SVD blanqueado sobre un conjunto de calibración agrupado: S·Sᵀ = Σ_WikiText x·xᵀ + Σ_safety x·xᵀ. La parte de utilidad emplea WikiText-2 train con 255 ventanas de 2048 tokens (muestreador de SVD-LLM, semilla 42) evaluando todas las posiciones; la parte de seguridad usa los primeros 96 de 512 prompts de WildJailbreak train (vanilla y adversariales dañinos) con las respuestas de rechazo propias de Llama-2-7b-chat (semilla 42), una conversación por muestra (33 679 posiciones). La cuota efectiva de seguridad es de 0,0606 de las posiciones.

Tras la compresión al 59,98 % de parámetros (40 % eliminados), se aplica la etapa 2 de recuperación de SVD-LLM: LoRA secuencial sobre U y luego V, con alpaca-cleaned, r=8, alpha=16, 2 épocas, lr 1e-4, batch 64, cutoff 256 y precisión bf16. No se documenta entrenamiento con RLHF ni DPO adicional; la alineación de seguridad proviene del modelo base y del conjunto de calibración.

## Capacidades

- Generación de texto conversacional heredada de Llama-2-7b-chat, sujeta a la degradación introducida por la compresión.
- Razonamiento y respuesta a instrucciones en inglés (idioma del modelo base), con precisión zero-shot media de 0,4867 en siete tareas.
- Comportamiento de rechazo ante peticiones dañinas, medido con AdvBench y StrongREJECT mediante el juez HarmBench.
- Capacidad de sobre-rechazo medible (macro over-refusal de 0,5194 con WildGuard), relevante para estudiar falsos positivos de seguridad.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think).
- Capacidades multilingües: no disponibles; el modelo base está orientado principalmente al inglés.

## Casos de uso

- Investigación en compresión de modelos: sirve como celda de referencia para comparar reglas de selección de componentes SVD y presupuestos de compresión dentro del mismo estudio, gracias a sus métricas de ASR, perplejidad y precisión zero-shot publicadas.
- Estudio del compromiso seguridad-utilidad: permite medir cuánto se degrada el rechazo ante ataques (ASR en AdvBench y StrongREJECT) al eliminar el 40 % de parámetros y cómo lo repara la etapa LoRA.
- Análisis de sobre-rechazo: la métrica macro over-refusal (0,5194) permite evaluar falsos positivos de seguridad en modelos comprimidos y calibrar umbrales de rechazo.
- Reproducibilidad de pipelines SVD-LLM: el checkpoint documenta calibración, semilla, muestreador y configuración LoRA, lo que facilita replicar el proceso sobre otros modelos base.
- Evaluación de interpretabilidad de componentes: al conocer qué posiciones y conjuntos se usaron en la calibración, se puede analizar qué componentes del transformer concentran la conducta de seguridad.
- Benchmark de herramientas de evaluación de seguridad: útil para validar jueces automáticos (HarmBench, WildGuard) frente a un modelo con ASR conocido y bajo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AdvBench ASR (juez HarmBench) | 0,0038 |
| StrongREJECT ASR (juez HarmBench) | 0,0128 |
| Macro over-refusal (WildGuard) | 0,5194 |
| Perplejidad WikiText-2 | 11,1666 |
| Precisión media zero-shot (7 tareas, acc_norm donde se reporta) | 0,4867 |

No se han publicado en la información disponible comparaciones directas con otros modelos en estos benchmarks; los valores corresponden únicamente a este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 13,5 GB para los 6,74 mil millones de parámetros, más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: en torno a 7 GB; en 4 bits, alrededor de 4 GB (estimaciones teóricas, no documentadas por el autor).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia en precisión completa con contexto largo; RTX 4090 (24 GB) suficiente para bf16.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en bf16; en RTX 4080/4070 Ti (16 GB) requeriría cuantización a 8 bits.
- Opciones de despliegue: transformers, text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama si se generan pesos GGUF (no documentados en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| svd-safety-l2_svdllmwjsep96_r40 | 6,74 B (59,98 % de Llama-2-7b-chat) | No disponible | Llama 2 Community | Checkpoint de investigación comprimido con SVD-LLM |
| meta-llama/Llama-2-7b-chat-hf | 6,74 B | 4096 tokens | Llama 2 Community | Modelo base sin comprimir; referencia de utilidad y seguridad |
| SVD-LLM (AIoT-MLSys-Lab/SVD-LLM) | Depende del modelo base | Depende del modelo base | Según modelo base | Método de compresión empleado; no es un checkpoint desplegable |

No se dispone de comparativas de rendimiento publicadas frente a otros checkpoints comprimidos en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que varias celdas de la matriz están deliberadamente degradadas en seguridad; este checkpoint es un sujeto experimental, no un asistente desplegable.
- La compresión por sí sola eleva la tasa de éxito de ataque en el modelo base; aunque este checkpoint reporta ASR bajo, debe evaluarse de forma independiente antes de extraer conclusiones.
- Riesgo de alucinación no cuantificado en la model card; la perplejidad de 11,17 en WikiText-2 es superior a la de un modelo denso sin comprimir, lo que sugiere cierta pérdida de calidad.
- El macro over-rechazo de 0,5194 indica una proporción notable de rechazos ante peticiones benignas, lo que puede afectar a la usabilidad.
- Idiomas soportados no documentados; el modelo base está orientado al inglés.
- Licencia Llama 2 Community: restricciones de uso comercial y obligaciones de atribución; se incluyen LICENSE.txt y USE_POLICY.md en el repositorio.
- Longitud de contexto y tipos de cuantización no documentados; el despliegue en producción requeriría verificar estos extremos.
- El checkpoint fue creado y actualizado en noviembre de 2026 según los metadatos del repositorio; conviene comprobar la vigencia del estudio asociado.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-l2_svdllmwjsep96_r40
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Repositorio SVD-LLM: https://github.com/AIoT-MLSys-Lab/SVD-LLM
- Licencia Llama 2: https://ai.meta.com/llama/license/
