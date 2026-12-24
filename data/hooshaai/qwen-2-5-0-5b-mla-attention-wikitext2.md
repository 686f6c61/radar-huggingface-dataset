# Hooshaai/qwen-2.5-0.5b-mla-attention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-mla-attention-wikitext2` es un checkpoint experimental de Qwen2.5-0.5B publicado por Hoosha AI en el que se han sustituido quirúrgicamente los bloques de atención de 18 de las 24 capas del decodificador por un operador de Multi-Head Latent Attention (MLA) al estilo de DeepSeek-V2, extraído del registro `ATTENTION_REGISTRY` de la librería NeuralOps. El objetivo no es ofrecer un modelo de producción, sino validar si una atención subcuadrática (MLA) puede injertarse en una arquitectura GQA preentrenada y recuperar capacidad de modelado del lenguaje mediante destilación de conocimiento.

El modelo parte de `Qwen/Qwen2.5-0.5B` y se ha ajustado sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`). El resultado declarado es una perplejidad de validación de 295,32, frente a una línea base inmediatamente posterior a la cirugía de 449.229,72, lo que confirma una recuperación sustancial tras la intervención, aunque muy lejos de los valores de referencia de Qwen2.5-0.5B.

Su relevancia actual es metodológica: forma parte de un catálogo de variantes de atención (NeuralOps Qwen Attention Zoo) que permite comparar operadores alternativos sobre un mismo esqueleto, con telemetría de costes de entrenamiento, consumo de VRAM y tamaño exacto de los artefactos de pesos. La licencia MIT y el tamaño reducido (menos de 1 GB de pesos) lo hacen fácil de reproducir, pero el autor no documenta utilidad fuera del conjunto de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2) con reemplazo quirúrgico de atención: patrón híbrido 3:1, 18/24 capas con MLA (`mla_attention`, estilo DeepSeek-V2) y 6/24 capas de atención cuadrática completa en los índices [3, 7, 11, 15, 19, 23] |
| Parametros totales | 0,5 B (modelo base Qwen2.5-0.5B; el tamaño total no se detalla de forma explícita) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (la ventana del base Qwen2.5-0.5B no se especifica en la información proporcionada) |
| Tipos de cuantizacion | FP16 (cargado con `torch_dtype=torch.float16` en los ejemplos); no se publican artefactos en GGUF ni INT8/INT4 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`model.safetensors` 940,50 MB; `attention_weights.safetensors` 82,29 MB), más `config.json` (2,2 KB), `tokenizer.json` (10,89 MB) y `training_metrics.json` (371 B) |

## Arquitectura y entrenamiento

El modelo es un Qwen2.5-0.5B modificado mediante un adaptador (`QwenAttentionAdapter`) que mapea las proyecciones originales `Qwen2Attention` (14 cabezas de consulta, 2 cabezas KV, `head_dim=64`, `hidden_size=896`) hacia el operador MLA, con expansión automática de cabezas KV de factor 7 y un contrato de salida con una única `o_proj`. La topología de injerto es `hybrid_3_1`: cada tres capas con MLA se conserva una capa cuadrática completa, de modo que el modelo mantiene anclajes de atención exacta cada cuatro capas. El operador MLA declarado soporta uso causal y bidireccional, atención cruzada, GQA nativo y operadores de atención personalizados; el soporte de RoPE se marca como `N/A` en la tabla de capacidades del módulo.

El ajuste se realizó con destilación de conocimiento en dos etapas sobre WikiText-2: la etapa 1 (alineamiento con backbone congelado, 120 pasos, 54,5 s) omite `lm_head` y usa MSE y similitud coseno por capa con peso 0,25; la etapa 2 (destilación multi-capa de representaciones, 274 pasos, 125,5 s) repite el esquema con peso 0,50. En total, 394 pasos en 180,2 s con `seq_len=512`, `grad_accum=4` y `topk=64`, con autocast FP16 y parámetros maestros del estudiante en FP32, alcanzando un pico de 17.652 MB de VRAM. No se documenta composición del dataset más allá de WikiText-2, ni uso de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva causal (tarea declarada: `text-generation`, con etiquetas `conversational`).
- Instalación y carga mediante la librería NeuralOps (`neuralops.hub.load_surgeried_model`) o mediante cirugía manual sobre Qwen2.5-0.5B con `apply_qwen_attention_surgery`.
- Soporte del operador MLA para modos causal y bidireccional, atención cruzada y GQA nativo (capacidades del módulo, no necesariamente explotadas en este checkpoint).
- Capacidad de modelado del lenguaje limitada a inglés, medida únicamente sobre el split de validación de WikiText-2.
- No se documentan capacidades de tool calling, function calling, uso de agentes, razonamiento multi-paso, matemáticas, código, visión, audio ni modo de razonamiento con etiquetas think.
- Capacidades multilingües: no disponibles; el tag de idioma es exclusivamente `en`.

## Casos de uso

- Investigación de atención subcuadrática: el checkpoint sirve como sujeto de estudio para medir el coste de sustituir atención GQA por MLA en un transformer preentrenado, comparando la perplejidad de 295,32 con la del modelo base Qwen2.5-0.5B en el mismo split.
- Banco de pruebas para la librería NeuralOps: permite validar la API `load_surgeried_model` y el registro `ATTENTION_REGISTRY` en un entorno reproducible y de bajo coste (repo de 0,1 GB, más de 940 MB en pesos completos).
- Evaluación de patrones de injerto: el diseño `hybrid_3_1` con 6 capas ancla permite estudiar cómo varía la pérdida de calidad según el número de capas cuadráticas restauradas.
- Prototipado de pipelines de destilación: las métricas de las dos etapas (pasos, tiempos, VRAM pico, perplejidad pre y post) proporcionan una referencia cuantitativa para ajustar recetas de KD sobre modelos pequeños.
- Reproducción académica: con licencia MIT, 394 pasos y 180 s de entrenamiento, es viable reproducir el experimento completo en una única GPU de gama alta, útil en cursos sobre eficiencia de modelos.
- Generación de texto de demostración en inglés: el ejemplo de la model card (`tokenizer("NeuralOps subquadratic attention enables", ...)`, `max_new_tokens=32`) muestra su uso como demo mínima de inferencia, sin expectativa de calidad conversacional real.

## Benchmarks y rendimiento

Resultados declarados por el autor mediante `model-index` (métricas no verificadas):

| Tarea | Dataset | Split | Métrica | Valor | Verificado |
|---|---|---|---|---|---|
| Causal Language Modeling | Salesforce/wikitext (`wikitext-2-raw-v1`) | validation | Perplexity | 295,32 | No |

Telemetría de destilación publicada en la model card:

| Métrica / etapa | Valor | Notas |
|---|---|---|
| Perplejidad pre-KD (etapa 0) | 449.229,72 | Línea base zero-shot tras la cirugía sobre `wikitext-2-raw-v1` |
| Perplejidad post-KD | 295,32 | Validación final |
| Delta de perplejidad | -448.934,40 | Delta negativo, indicativo de recuperación |
| Etapa 1 (alineamiento con backbone congelado) | 120 pasos (54,5 s) | `lm_head` omitido; MSE y coseno por capa (0,25) |
| Etapa 2 (KD de representaciones multi-capa) | 274 pasos (125,5 s) | MSE y coseno por capa (0,50) |
| Total pasos / tiempo | 394 pasos / 180,2 s | `seq_len=512`, `grad_accum=4`, `topk=64` |
| VRAM pico | 17.652 MB | Autocast FP16 con parámetros maestros en FP32 |

No hay datos de MMLU, HumanEval, GSM8K ni comparativas oficiales con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el entrenamiento documentado consumió 17.652 MB de pico, pero la inferencia en FP16 de un modelo de ~0,5 B (pesos totales 1.022,79 MB según los artefactos) se estima en torno a 1,5–2 GB de VRAM, cifra aproximada y no publicada por el autor.
- GPUs recomendadas para entrenamiento o destilación: una GPU con al menos 18 GB de VRAM, como A100 40/80 GB, H100 o L40S; el pico registrado de 17.652 MB queda justo por encima de una RTX 4090 de 24 GB, que también sería suficiente.
- Consumer GPU: cabe en GPUs de 4 GB o más para inferencia en FP16; se ha ejecutado la destilación en una única GPU de 24 GB o superior. No se publican artefactos cuantizados para GPUs de menor memoria.
- Opciones de despliegue: el flujo documentado es la librería NeuralOps (`neuralops.hub.load_surgeried_model`) o la cirugía manual con `apply_qwen_attention_surgery` más `transformers`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, y la ausencia de GGUF impide el despliegue estándar en llama.cpp/Ollama sin trabajo adicional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/qwen-2.5-0.5b-mla-attention-wikitext2 | 0,5 B | No disponible | WikiText-2 PPL 295,32 (autor, no verificado) | MIT | Hugging Face, 53 descargas, 0 likes |
| Qwen/Qwen2.5-0.5B (base) | 0,5 B | No disponible en la información proporcionada | No se publica en la ficha | No disponible en la información proporcionada | Hugging Face (referenciado en la model card) |
| Variantes `qwen-2.5-0.5b-*` del Attention Zoo de NeuralOps | 0,5 B | No disponible | No disponible | MIT (repositorio NeuralOps) | Hugging Face / GitHub Hooshaai |

Fuera del catálogo NeuralOps no se dispone de comparativas con otros modelos de 0,5 B en la información proporcionada.

## Limitaciones y advertencias

- La perplejidad de 295,32 es muy elevada para un Qwen2.5-0.5B, lo que indica una degradación severa tras la cirugía; el modelo no debe emplearse como sustituto del base en tareas reales sin una validación adicional.
- El único benchmark es la perplejidad en WikiText-2 y está marcado como no verificado (`verified: false`) y declarado por el autor.
- La etiqueta `conversational` aparece en los tags, pero no se documenta fine-tuning de instrucciones ni de chat; el modelo está ajustado únicamente con destilación de representaciones sobre texto de Wikipedia, por lo que la alineación con instrucciones es, como mínimo, dudosa.
- Sesgos conocidos: no disponibles; el entrenamiento sobre WikiText-2 puede heredar los sesgos de ese corpus, pero no se documenta análisis alguno.
- Riesgo de alucinación alto en cualquier uso generativo, dado el estado degradado del modelo y la ausencia de evaluaciones de fidelidad.
- Limitaciones de idioma: solo inglés; no hay datos sobre otros idiomas.
- Restricciones de licencia: MIT, sin restricciones de uso comercial documentadas. No obstante, las obligaciones derivadas del modelo base Qwen2.5-0.5B no se detallan en la información proporcionada y conviene verificarlas.
- Caveats de producción: la librería `neuralops` y las funciones de cirugía (`apply_qwen_attention_surgery`) son específicas del ecosistema del autor; la ruta de carga del ejemplo apunta a `tahamajs/qwen-2.5-0.5b-mla-attention-wikitext2`, mientras que el repositorio publicado es `Hooshaai/qwen-2.5-0.5b-mla-attention-wikitext2`, una discrepancia que puede romper el código de ejemplo.
- No se publican pesos cuantizados ni integración con motores de inferencia de producción, lo que limita el despliegue más allá de PyTorch y `transformers`.
- El tamaño del repositorio (0,1 GB) no coincide con la suma de los artefactos declarados (alrededor de 1.033 MB); no se aclara la causa.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-mla-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de resultados de benchmarks: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia del repositorio NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
