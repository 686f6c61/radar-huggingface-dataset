# anupj/Qwen3-4B-W4A16

## Resumen

Qwen3-4B-W4A16 es una cuantización GPTQ de 4 bits, solo pesos, del modelo Qwen/Qwen3-4B, publicada por el usuario anupj. El modelo base Qwen3-4B lo desarrolla el equipo Qwen de Alibaba y es un transformer decoder-only denso de aproximadamente 4.000 millones de parámetros. Esta versión reduce el peso en disco de 7,51 GB a 2,48 GB mediante cuantización INT4 con grupo de tamaño 128, manteniendo las activaciones en 16 bits, y se distribuye en formato `compressed-tensors` para su uso con vLLM.

El interés de esta ficha radica en que es un ejemplo bien documentado de cuantización reproducible con LLM Compressor, con evaluación comparativa frente al modelo base y frente a la release oficial AWQ de Qwen. El autor publica tanto la receta de cuantización como los resultados en ARC-Challenge, HellaSwag, MMLU, IFEval y GSM8K, lo que permite evaluar el coste real de la compresión en 4 bits.

La relevancia práctica es doble: por un lado, permite desplegar un modelo conversacional de 4B en GPUs de gama media o consumer con un consumo de VRAM reducido; por otro, documenta de forma honesta las pérdidas en razonamiento matemático y en modo thinking, que son el principal caveat de esta cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3), cuantizado con GPTQ W4A16 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de despliegue usa `--max-model-len 8192`) |
| Tipos de cuantizacion | INT4 solo pesos, simetrico, group size 128, activaciones en 16 bits; `lm_head` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato `compressed-tensors` (`pack-quantized`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B, un transformer decoder-only denso de la familia Qwen3. Sobre él se aplica una cuantización GPTQ one-shot con esquema W4A16: los pesos lineales se cuantizan a INT4 simétrico con grupo de 128 y ordenación de activaciones estática, mientras que las activaciones permanecen en 16 bits sin cuantizar. La capa `lm_head` se deja en BF16 para preservar la calidad de la distribución de salida. La receta se ejecuta con `GPTQModifier` de LLM Compressor, apuntando a todas las capas `Linear` y excluyendo `lm_head`.

El conjunto de calibración es WikiText-2 train (`Salesforce/wikitext`, `wikitext-2-raw-v1`), con párrafos de más de 20 caracteres, 256 muestras de 2048 tokens como máximo. Esta elección de datos es relevante: al no incluir matemáticas ni formato de chat, explica en parte la pérdida observada en GSM8K y el peor comportamiento del modo thinking. La receta completa se guarda en `recipe.yaml` dentro del repositorio. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat de Qwen3.
- Razonamiento paso a paso mediante modo thinking, activable con `enable_thinking=True`.
- Conocimiento general y sentido común, con retención del 96-98% del modelo base en ARC-Challenge, HellaSwag y MMLU.
- Seguimiento de instrucciones (IFEval), sin pérdida medible respecto al base.
- Razonamiento matemático básico, aunque con degradación notable en GSM8K (93% de retención).
- Compatibilidad con endpoints OpenAI a través de vLLM (`/v1/chat/completions`).
- Soporte de `transformers` con `compressed-tensors` y `accelerate`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y function calling: no documentado explícitamente en esta model card, aunque el modelo base Qwen3 lo soporta.

## Casos de uso

- Despliegue de un asistente conversacional en GPU consumer: con 2,48 GB en disco y cuantización INT4, el modelo cabe en GPUs de 8 GB de VRAM o menos, permitiendo servir un chatbot multi-turno en hardware asequible mediante vLLM o `transformers`.
- Clasificación y extracción de información en pipelines de datos: el modelo mantiene el 97% de MMLU y el 98% de HellaSwag, por lo que es adecuado para tareas de comprensión y etiquetado semántico a bajo coste.
- Generación de respuestas con instrucciones estrictas: la retención del 102% en IFEval (dentro del ruido) lo hace válido para tareas donde el formato de salida importa, como resúmenes estructurados o respuestas con plantilla.
- Prototipado rápido en Colab o entornos con T4: el autor documenta que la cuantización y la evaluación corren en una T4, lo que permite reproducir el flujo completo en hardware gratuito.
- Servicio de inferencia OpenAI-compatible: al desplegarse con `vllm serve`, se integra como backend en aplicaciones existentes que ya consumen la API de OpenAI, sin cambios en el cliente.
- Evaluación comparativa de métodos de cuantización: sirve como referencia reproducible (receta, calibración y notebooks) para equipos que quieran medir el impacto de GPTQ W4A16 frente a AWQ en sus propios modelos.
- Despliegue en entornos con memoria limitada: la reducción de 7,51 GB a 2,48 GB permite ejecutar el modelo en contenedores o instancias con poca VRAM donde el base en BF16 no cabría.

## Benchmarks y rendimiento

Resultados publicados por el autor, ejecutados en float16 sobre vLLM 0.33.0 con lm-eval 0.4.13. Porcentajes; entre paréntesis, la retención respecto al base.

| Benchmark | Qwen3-4B (base) | Este modelo | Qwen3-4B-AWQ |
|---|---|---|---|
| ARC-Challenge, acc_norm, 0-shot | 54,0 | 51,9 (96%) | 51,7 (96%) |
| HellaSwag, acc_norm, 0-shot | 68,5 | 66,9 (98%) | 67,0 (98%) |
| MMLU, acc, 0-shot | 68,4 | 66,2 (97%) | 67,1 (98%) |
| IFEval, prompt-level strict | 79,3 | 80,6 (102%) | 79,3 (100%) |
| GSM8K, 0-shot, thinking off | 75,3 | 69,9 (93%) | 77,1 (102%) |

Errores estándar aproximados: ±0,4 en MMLU y HellaSwag, ±1,2 en GSM8K, ±1,5 en ARC-Challenge y ±1,7 en IFEval.

Modo thinking (primeras 250 preguntas de GSM8K, temperatura 0,6, top-p 0,95, top-k 20, presupuesto de 6.144 tokens generados):

| Métrica | Qwen3-4B (base) | Este modelo | Qwen3-4B-AWQ |
|---|---|---|---|
| Tokens generados de media | 1.607 | 2.273 | 1.705 |
| Termina el thinking dentro del presupuesto | 98% | 92% | 97% |
| Precisión | 41,2 | 35,6 | 38,8 |

Perplejidad en los primeros 5.000 tokens del test de WikiText-2 (stride 512): 21,64 en el base frente a 22,89 en este modelo, un incremento del 5,8%. El autor advierte que el modelo se calibró con WikiText-2 train, por lo que la prueba está cerca del dominio de calibración y favorece al modelo cuantizado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB para los pesos en INT4, más overhead de activaciones y caché KV; con contexto de 8.192 tokens conviene reservar al menos 4-6 GB.
- GPU recomendadas: T4, RTX 3060/4060, RTX 4090, A100, H100. En GPUs sin soporte BF16 (como la T4) hay que añadir `--dtype float16` en vLLM.
- Cabe en GPU consumer: sí, en cualquier GPU con 8 GB o más de VRAM; probablemente también en GPUs de 6 GB con contexto reducido.
- Opciones de despliegue: vLLM (`vllm serve anupj/Qwen3-4B-W4A16 --max-model-len 8192`), `transformers` con `compressed-tensors` y `accelerate`. No se documenta soporte para llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada. El autor indica que la evaluación completa de tres modelos en una T4 tardó unas 9,7 horas, lo que da una idea del orden de magnitud, pero no son cifras de serving.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | MMLU | GSM8K | IFEval | Licencia | Formato |
|---|---|---|---|---|---|---|---|
| Qwen3-4B (base) | 4,0B | BF16 | 68,4 | 75,3 | 79,3 | apache-2.0 | safetensors |
| Este modelo | 4,0B | GPTQ W4A16 | 66,2 | 69,9 | 80,6 | apache-2.0 | compressed-tensors |
| Qwen3-4B-AWQ | 4,0B | AWQ 4-bit | 67,1 | 77,1 | 79,3 | apache-2.0 | safetensors/AWQ |

La comparación se limita a estas tres variantes porque son las que el autor evalúa con el mismo harness. Frente a AWQ, esta cuantización pierde 0,9 puntos en MMLU y 7,2 puntos en GSM8K, mientras que iguala o supera ligeramente en IFEval y HellaSwag. Para cargas con componente matemático, AWQ es la opción preferible; para conocimiento general e instrucciones, ambas son equivalentes dentro del ruido.

## Limitaciones y advertencias

- Pérdida real en matemáticas: GSM8K cae 5,4 puntos respecto al base y 7,2 respecto a AWQ, fuera del ruido estadístico. No recomendable para tareas de cálculo o razonamiento numérico exigente.
- Modo thinking degradado: genera un 41% más de tokens que el base y agota el presupuesto en el 8% de los casos (frente al 2% del base), con precisión inferior en la muestra evaluada.
- Calibración limitada: el conjunto de calibración es solo WikiText-2, sin matemáticas ni formato de chat, lo que probablemente explica parte de las pérdidas anteriores.
- La perplejidad reportada (22,89) está medida en un conjunto cercano al de calibración y probablemente subestima la degradación real en dominios distintos.
- Riesgo de alucinación: inherente al modelo base; la cuantización puede amplificarlo en generaciones largas, como sugiere el comportamiento del modo thinking.
- Idiomas soportados: no documentados en esta ficha; conviene validar el rendimiento en castellano antes de usarlo en producción.
- Tool calling y function calling: no verificados en esta cuantización concreta, aunque el base los soporta.
- Compatibilidad: el formato `compressed-tensors` requiere versiones recientes de vLLM o `transformers` con `compressed-tensors`; no es directamente usable en llama.cpp u Ollama.
- Licencia apache-2.0: permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen3-4B por si hubiera condiciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anupj/Qwen3-4B-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Release oficial AWQ: https://huggingface.co/Qwen/Qwen3-4B-AWQ
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- vLLM: https://github.com/vllm-project/vllm
- Notebook de cuantización: https://colab.research.google.com/drive/1ovsv42YNkxJVBr4O7Hhq0lnPpIrH6UtM
- Notebook de evaluación: https://colab.research.google.com/drive/1PqpCHyseUi_jUXAYRNMny-XAF0M-WvUq
- Dataset de calibración: https://huggingface.co/datasets/Salesforce/wikitext
