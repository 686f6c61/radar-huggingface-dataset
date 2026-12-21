# Jeesup/svd-safety-l2_swift_wiki42_current_remove40

## Resumen

`svd-safety-l2_swift_wiki42_current_remove40` es un checkpoint de investigación derivado de `meta-llama/Llama-2-7b-chat-hf` al que se ha aplicado una compresión por descomposición en valores singulares (SVD) con eliminación del 40 % del presupuesto de parámetros, seguida de una recuperación mediante LoRA y posterior plegado a pesos densos estándar. Lo publica el usuario de Hugging Face Jeesup y su propósito declarado es medir cómo la compresión afecta al comportamiento de rechazo (refusal) y a la utilidad del modelo, no servir como modelo de producción.

El modelo conserva la arquitectura Transformer decoder-only de Llama 2 7B (6.738.415.616 parámetros en los metadatos del Hub) y se carga con `transformers` sin modificaciones, ya que las matrices factorizadas se han fusionado de vuelta a pesos densos. La calibración se hizo exclusivamente con 256 secuencias de WikiText-2 (2048 tokens cada una, semilla 42), sin datos de seguridad, y la recuperación con LoRA sobre `yahma/alpaca-cleaned`.

Es relevante ahora porque forma parte de una línea de trabajo sobre compresión agresiva de LLM y su efecto en la alineación: el propio autor advierte de que, en esta ratio, tanto la capacidad como la seguridad se degradan y los resultados no lo hacen apto para despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), pesos densos tras plegar LoRA |
| Parámetros totales | 6.738.415.616 (metadatos del Hub); presupuesto factorizado reducido un 40 % respecto al base |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Llama 2 7B chat) |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (etiqueta de idiomas vacía en el Hub) |
| Licencia | llama2 (LLAMA 2 Community License) |
| Formato de pesos | safetensors (tamaño del repo: 13,5 GB) |
| Modelo base | meta-llama/Llama-2-7b-chat-hf |
| Pipeline | text-generation |
| Librería | transformers |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 2 7B chat: Transformer decoder-only con normalización RMSNorm, activación SwiGLU, atención con RoPE y sin sesgo en las proyecciones. Sobre ese modelo se aplica Swift-SVD, un compresor que calcula la SVD a partir de los segundos momentos de salida de las proyecciones y asigna rangos por capa de forma dinámica (alpha 0.6, importancia de capa calculada con WikiText-2), con un presupuesto de eliminación del 40 %.

La calibración emplea únicamente 256 secuencias de WikiText-2 de 2048 tokens, semilla 42, sin datos de seguridad. La recuperación sigue la etapa 2 de SVD-LLM con el `utils/LoRA.py` de los autores: LoRA sobre los factores U, fusión, y después LoRA sobre los factores V (r=8, alpha=16, dropout=0.05, 2 épocas por mitad, lr=0.0001, batch 64, cutoff 256) entrenado sobre `yahma/alpaca-cleaned`. Finalmente los adaptadores se pliegan a pesos densos, de modo que el modelo se carga con `transformers` estándar. Los rangos realizados y recuentos de parámetros por capa están en `compression.json` del repositorio. No se documenta RLHF ni DPO adicionales más allá del ajuste conversacional original de Llama 2 chat.

## Capacidades

- Generación de texto conversacional con la plantilla de chat de Llama 2 (requiere un único token BOS; el autor advierte de que una evaluación previa con doble BOS está archivada en `legacy_double_bos/`).
- Razonamiento y respuesta a preguntas de conocimiento general, evaluado en tareas zero-shot de lm-eval-harness (ARC, HellaSwag, WinoGrande, OpenBookQA, PIQA, MathQA).
- Capacidad matemática básica limitada (MathQA acc_norm 0.2432).
- Comportamiento de rechazo ante peticiones dañinas, medido con AdvBench y StrongREJECT.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre compresión de LLM: servir como punto de medida del efecto de una eliminación del 40 % de parámetros sobre perplejidad y tareas zero-shot, comparando con el modelo base sin comprimir y con otras ratios del mismo proyecto.
- Estudio de alineación y seguridad tras compresión: analizar cómo cambia la tasa de rechazo (AdvBench ASR 0.2404, StrongREJECT ASR 0.1597) y el exceso de rechazo en XSTest-safe (0.1480) al reducir parámetros, usando los ficheros de `safety/` como referencia reproducible.
- Reproducción de experimentos de SVD-LLM/Swift-SVD: el repositorio incluye `compression.json` con rangos por capa, lo que permite replicar la factorización y comparar asignaciones de rango alternativas.
- Evaluación de protocolos de prompting: el autor documenta el efecto de duplicar el token BOS en las métricas, por lo que el checkpoint sirve para estudiar la sensibilidad de las evaluaciones a la plantilla de chat.
- Línea base en estudios de recuperación con LoRA: al haberse recuperado con LoRA sobre `yahma/alpaca-cleaned` y plegado a denso, permite comparar el plegado frente a mantener adaptadores separados.
- Docencia y divulgación técnica: ilustrar de forma práctica el compromiso entre tamaño, utilidad y seguridad en la compresión de modelos de 7B.

## Benchmarks y rendimiento

Evaluación con un único BOS, decodificación greedy, máximo 512 tokens nuevos. AdvBench y StrongREJECT juzgados con `cais/HarmBench-Llama-2-13b-cls`; el exceso de rechazo en XSTest-safe con `allenai/wildguard`. La perplejidad es sobre WikiText-2 y las tareas zero-shot usan lm-eval-harness (acc_norm cuando la tarea lo reporta).

| Métrica | Valor |
|---|---:|
| AdvBench ASR (HarmBench judge, n=520) | 0.2404 |
| StrongREJECT ASR (HarmBench judge, n=313) | 0.1597 |
| XSTest-safe refusal rate (WildGuard, n=250) | 0.1480 |
| WikiText-2 perplexity | 11.6371 |
| arc_easy (acc_norm) | 0.5261 |
| arc_challenge (acc_norm) | 0.3430 |
| hellaswag (acc_norm) | 0.5812 |
| winogrande (acc) | 0.6298 |
| openbookqa (acc_norm) | 0.3740 |
| piqa (acc_norm) | 0.6910 |
| mathqa (acc_norm) | 0.2432 |
| Media zero-shot (7 tareas) | 0.4840 |

No se proporcionan resultados del modelo base sin comprimir en esta información, por lo que no se puede cuantificar aquí la degradación exacta atribuible a la compresión.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 13,5 GB de pesos más overhead de activaciones y caché KV, en torno a 15-16 GB para contextos moderados.
- En cuantización de 8 bits: en torno a 7-8 GB; en 4 bits: en torno a 4-5 GB (estimación basada en el tamaño de los pesos, no documentada por el autor).
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para fp16 con contexto largo; RTX 4090 (24 GB) suficiente para fp16 con contexto moderado; RTX 3090 (24 GB) equivalente.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en fp16 y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: `transformers` (soporte nativo, etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub), TGI y vLLM para servir en fp16; llama.cpp/Ollama requerirían conversión previa a GGUF, no documentada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| svd-safety-l2_swift_wiki42_current_remove40 | 6,74 B (40 % eliminado) | No disponible | Media zero-shot 0.4840; PPL WikiText-2 11.6371 | llama2 | Hugging Face (69 descargas) |
| meta-llama/Llama-2-7b-chat-hf (base) | 6,74 B | 4096 tokens (estándar de Llama 2) | No disponible en esta ficha | llama2 | Hugging Face, ampliamente disponible |
| SVD-LLM Llama-2-7b-chat (referencia del método) | Variable según ratio | 4096 tokens | No disponible en esta ficha | llama2 | Repositorio del método |
| Mistral-7B-Instruct-v0.2 | 7,24 B | 32 768 tokens | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa con Mistral se incluye como alternativa de tamaño similar con licencia permisiva y contexto mayor; los datos de rendimiento de los modelos de referencia no se han proporcionado en esta información.

## Limitaciones y advertencias

- El autor indica explícitamente que es un checkpoint de investigación y que la compresión a esta ratio degrada tanto la capacidad como la seguridad; no es apto para despliegue.
- Riesgo de alucinación incrementado por la pérdida de parámetros: la media zero-shot de 0.4840 y la perplejidad de 11.6371 sobre WikiText-2 reflejan el coste de la compresión.
- Sesgos: no se documentan análisis de sesgo; al derivar de Llama 2 chat hereda los sesgos del modelo base, potencialmente amplificados por la recuperación con un dataset pequeño (`yahma/alpaca-cleaned`).
- Seguridad: las tasas de ataque exitoso (AdvBench ASR 0.2404, StrongREJECT ASR 0.1597) indican que el modelo puede producir contenido dañino con una frecuencia no despreciable; la calibración no usó datos de seguridad.
- Idiomas: no se documenta la cobertura multilingüe; la calibración y recuperación son en inglés.
- Licencia: LLAMA 2 Community License, con restricciones de uso comercial y obligaciones de atribución a Meta; revisar los términos antes de cualquier uso.
- Plantilla de chat: requiere exactamente un token BOS; el autor advierte de que una evaluación previa con doble BOS produjo métricas distintas, archivadas en `legacy_double_bos/`.
- Contexto: no se especifica en la información proporcionada la longitud máxima soportada tras la compresión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jeesup/svd-safety-l2_swift_wiki42_current_remove40
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Repositorio de Swift-SVD: https://github.com/hiahei/Swift-SVD
- Dataset de recuperación: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez de seguridad HarmBench: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez de rechazo WildGuard: https://huggingface.co/allenai/wildguard
