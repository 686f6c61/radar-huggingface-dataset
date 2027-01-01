# JackHsieh/standard-CPT.Qwen3-8B-Base.40M.statML-arxiv.best

## Resumen

standard-CPT.Qwen3-8B-Base.40M.statML-arxiv.best es un checkpoint derivado de Qwen/Qwen3-8B-Base obtenido mediante continuación de pre-entrenamiento (CPT, *continued pre-training*) "estándar", es decir, sin generar pensamientos o trazas de razonamiento intermedias. Lo publica el usuario JackHsieh (Hugging Face) como parte del trabajo TRIP ("Thoughtful Prediction for Data-Efficient Pretraining", arXiv 2612.05253), donde actúa como línea base del ajuste de Qwen3-8B sin pensamientos en el apartado §5.2.

El modelo parte de los 8.190.735.360 parámetros de Qwen3-8B-Base y se especializa en el dominio stat.ML de arXiv: se entrenó sobre los primeros 9.728 documentos de la ventana de entrenamiento de 40 millones de tokens del dataset statML-arxiv.train-160M.test-20M, con un 25 % de reinyección de documentos de replay procedentes de dclm-replay.32B-tokens para mitigar el olvido catastrófico. La relevancia actual radica en que sirve como referencia metodológica: mide cuánto se obtiene con CPT convencional frente a los métodos propuestos en TRIP sobre el mismo presupuesto de datos y la misma inicialización.

El resultado reportado por el autor es una NLL de validación de 1,1943 nats por token. Se distribuye en formato safetensors bajo licencia Apache 2.0 y es compatible con transformers y text-generation-inference, con un tamaño de repositorio de 32,8 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3 (heredada de Qwen/Qwen3-8B-Base) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (no es un modelo MoE según los metadatos) |
| Longitud de contexto | no disponible en la model card; la longitud de secuencia usada en entrenamiento fue de 4.096 tokens |
| Tipos de cuantización | no disponible (el repo solo publica pesos en safetensors; no se listan variantes GGUF ni AWQ/GPTQ) |
| Idiomas soportados | inglés (etiqueta `en` en la model card; el campo de idiomas del Hub figura como no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El checkpoint es un ajuste por continuación de pre-entrenamiento sobre Qwen/Qwen3-8B-Base, un transformer decoder-only denso de 8.190.735.360 parámetros. No se introduce ningún cambio estructural respecto al modelo base; el proceso consiste únicamente en exponer el modelo a más tokens del dominio objetivo con un esquema de optimización conservador.

La receta de entrenamiento, documentada en la model card, emplea los documentos `train[:9728]` de JackHsieh/statML-arxiv.train-160M.test-20M con un 25 % de documentos de replay procedentes de JackHsieh/dclm-replay.32B-tokens. Se fijó una tasa de aprendizaje de 3e-6, 2 épocas (812 pasos), optimizador AdamW con β = (0,9; 0,95), ε = 1e-8 y decaimiento de peso 0,01, planificador coseno con un 5 % de calentamiento, recorte de gradiente de 1,0, tamaño de lote de 32 documentos, longitud de secuencia de 4.096 y semilla 0. La tasa de aprendizaje, la proporción de replay y el número de épocas se seleccionaron según la NLL de validación (apéndice A.6 del artículo). La NLL de validación obtenida es de 1,1943 nats por token y la ejecución está registrada en Weights & Biases (`pil970sf`).

La particularidad metodológica es que este run no emplea generación de pensamientos: es el "CPT without thoughts" que actúa como referencia frente a las variantes de TRIP en el mismo entorno, tanto en inicialización como en presupuesto de tokens.

## Capacidades

- Generación de texto autoregresiva en inglés con soporte estándar de transformers y text-generation-inference.
- Especialización de dominio en estadística y aprendizaje automático derivada del corpus stat.ML de arXiv, lo que mejora la modelización de la terminología y el estilo de ese subdominio.
- Compatibilidad con endpoints de inferencia de tipo conversacional declara la etiqueta `conversational` del Hub, aunque no se documenta plantilla de chat específica.
- Etiquetas de pensamiento: la model card indica explícitamente que este checkpoint se entrenó "sin pensamientos" (sin etiquetas think generadas), a diferencia de las variantes de TRIP.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles; el modelo está etiquetado solo como inglés.
- Visión y audio: no disponibles.

## Casos de uso

- Línea base de investigación en CPT: reproduce el coste de referencia (NLL 1,1943 nats/token) para comparar métodos de pre-entrenamiento más eficientes en datos, como los propuestos en TRIP, bajo inicialización y presupuesto idénticos.
- Evaluación de protocolos de replay: permite medir el efecto de una proporción de replay del 25 % sobre el olvido de capacidades generales frente a checkpoints afinados sin replay.
- Modelado de lenguaje en literatura de estadística y aprendizaje automático: útil para completar, resumir o puntuar texto técnico de arXiv en el subdominio stat.ML, dado el corpus de continuación.
- Puntuación de perplejidad por dominio: sirve como modelo de referencia para calcular NLL sobre textos matemáticos y detectar deriva de distribución en pipelines de curación de datos.
- Estudios de continuidad de pre-entrenamiento a escala de 40 millones de tokens: entorno controlado (semilla 0, receta fijada) para aislar el efecto de hiperparámetros como la tasa de aprendizaje o las épocas.
- Base para ajuste posterior: al conservar la licencia Apache 2.0 y el formato transformers, puede usarse como punto de partida para SFT o DPO en tareas técnicas en inglés, siempre que se valide que la especialización en stat.ML no degrada el rendimiento general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El único dato cuantitativo reportado es la NLL de validación sobre el conjunto de evaluación statML-arxiv.test-20M.

| Métrica | Valor |
|---|---|
| NLL de validación (statML-arxiv) | 1,1943 nats por token |
| Pasos de entrenamiento | 812 (2 épocas) |
| Tokens de entrenamiento (ventana) | 40 millones (documentos `train[:9728]`), 25 % de replay |
| Longitud de secuencia de entrenamiento | 4.096 tokens |

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): en torno a 16-17 GB solo para pesos, más caché KV; aproximadamente 18-20 GB con contexto de 4.096 tokens. En fp32 serían ~33 GB.
- Cuantización a 8 bits: ~9-10 GB de pesos; a 4 bits: ~5-6 GB, más caché KV. No se publican checkpoints cuantizados, por lo que habría que generarlos localmente.
- GPU recomendadas: A100 40/80 GB o H100 para servir en bf16 con lotes grandes; L40S o A6000 (48 GB) para despliegues de producción con contexto extendido.
- GPU de consumo: cabe en una RTX 4090 (24 GB) en bf16 con contexto moderado y en GPUs de 8-12 GB solo mediante cuantización a 4/8 bits.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub), vLLM. Para llama.cpp/Ollama sería necesario convertir los safetensors a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| standard-CPT.Qwen3-8B-Base.40M.statML-arxiv.best | 8,19 B | no disponible (entrenado a 4.096) | NLL 1,1943 nats/token en statML-arxiv | Apache 2.0 | Hugging Face (67 descargas) |
| Qwen/Qwen3-8B-Base | 8,19 B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Variantes TRIP con pensamientos (mismo artículo) | ~8,19 B | no disponible | no disponible en la información proporcionada | no disponible | no disponible |

No se dispone de datos comparativos de benchmarks frente a alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado específicamente sobre el subdominio stat.ML de arXiv y etiquetado únicamente en inglés; su uso en otros idiomas o dominios no está respaldado por la documentación.
- El autor lo describe como línea base "sin pensamientos": no debe esperarse el comportamiento de razonamiento explícito de otros miembros de la familia Qwen3.
- Riesgo de olvido catastrófico: aunque se emplea un 25 % de replay, la continuación de pre-entrenamiento sobre un corpus pequeño puede degradar capacidades generales; se recomienda validar antes de uso en producción.
- Sesgos: no se documenta ningún análisis de sesgos en la model card; al derivar de Qwen3-8B-Base hereda los sesgos del modelo original.
- Riesgo de alucinación: no se reporta evaluación de fidelidad; el checkpoint no ha pasado por RLHF ni DPO, por lo que no hay alineación adicional.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo base también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El campo de idiomas del Hub figura como "no disponible" frente al `en` de la model card; conviene verificar el comportamiento multilingüe antes de asumirlo.
- La longitud máxima de contexto del modelo no está documentada en la ficha del checkpoint; la longitud de entrenamiento (4.096) no debe confundirse con el contexto máximo soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackHsieh/standard-CPT.Qwen3-8B-Base.40M.statML-arxiv.best
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset de entrenamiento/evaluación: https://huggingface.co/datasets/JackHsieh/statML-arxiv.train-160M.test-20M
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.32B-tokens
- Artículo TRIP: https://arxiv.org/abs/2612.05253
- Registro de entrenamiento en Weights & Biases: https://wandb.ai/latent-thoughts/prestar/runs/pil970sf
