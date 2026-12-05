# GiangSon-5/Llama-3.2-1B-Instruct-LoRA-Alpaca

## Resumen

Llama-3.2-1B-Instruct-LoRA-Alpaca es un adaptador LoRA de precisión completa (BF16, sin cuantización) entrenado por el usuario GiangSon-5 sobre el modelo base unsloth/Llama-3.2-1B-Instruct. Resuelve un problema concreto y acotado: mejorar la adherencia a instrucciones concisas del modelo base de 1.240 millones de parámetros, reduciendo respuestas verbosas y aumentando la tasa de terminación limpia. El adaptador añade 11,27 millones de parámetros entrenables (0,904 % del total) con rango r=16 y alpha=32.

El entrenamiento se realizó sobre el corpus completo yahma/alpaca-cleaned (51.760 instrucciones) usando una NVIDIA A100-SXM4-40GB. La propuesta es deliberadamente ligera: mantiene el modelo base en BF16 nativo, sin pérdida por cuantización de 4 bits, y permite tanto la carga dinámica vía PEFT como la fusión con merge_and_unload() para eliminar la latencia adicional en inferencia.

Es relevante para quienes necesitan un modelo de 1B con comportamiento de instrucciones más disciplinado en entornos con recursos limitados, y como ejemplo reproducible de ajuste fino eficiente con LoRA en 16 bits sobre la familia Llama 3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con adaptador LoRA (r=16, alpha=32) |
| Parametros totales | 1.240 millones (modelo base) + 11,27 millones (adaptador LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (según la model card, para tareas con contexto) |
| Tipos de cuantizacion | BF16 nativo (sin cuantización); el adaptador se distribuye en safetensors BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (adapter_model.safetensors), librería PEFT |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama 3.2 con 1.240 millones de parámetros, sobre el que se aplica un adaptador LoRA de bajo rango (r=16, alpha=32) que añade 11,27 millones de parámetros entrenables, un 0,904 % del total. El ajuste se realiza en precisión BF16 sobre una NVIDIA A100-SXM4-40GB, sin cuantización de 4 bits, lo que evita la pérdida de calidad asociada a QLoRA. El adaptador se puede fusionar con la matriz base mediante merge_and_unload() para eliminar la sobrecarga de latencia en producción.

El conjunto de entrenamiento es yahma/alpaca-cleaned, con 51.760 instrucciones; aproximadamente el 63 % son instrucciones sin entrada y el 37 % incluyen un bloque Input con contexto explícito. El entrenamiento es SFT (supervised fine-tuning) con máscara de pérdida restringida a la respuesta (response-only), y el mejor checkpoint se seleccionó en el paso 1.500 según la pérdida de validación. No se documenta en la información disponible el uso de RLHF ni DPO.

## Capacidades

- Generación de texto e instrucciones concisas: respuestas directas ajustadas al formato pedido (listas, resúmenes, extracción de temas, preguntas y respuestas).
- Seguimiento de instrucciones con contexto: maneja tareas con bloque Input de hasta 1.024 tokens (extracción de listas, paráfrasis, análisis de pasajes).
- Terminación limpia de respuestas: tasa de EOS del 68,30 % en el conjunto de test retenido, frente al 53,30 % del modelo base.
- Plantilla de chat nativa: compatible con tokenizer.apply_chat_template() de Llama 3.
- Integración con PEFT y Transformers: carga dinámica del adaptador o fusión con merge_and_unload().
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Asistente de instrucciones concisas en producción: el modelo genera respuestas directas en formato de lista o resumen, adecuado para interfaces donde la verbosidad penaliza la experiencia de usuario, gracias a la mejora de +7,58 pp en ROUGE-L.
- Extracción de información de pasajes: con el bloque Input de hasta 1.024 tokens puede extraer listas, temas o entidades de un texto proporcionado, un patrón cubierto por el 37 % del corpus de entrenamiento.
- Clasificación y etiquetado de texto ligero: tareas de formato fijo (categorización, extracción de temas) donde la adherencia al formato solicitado es crítica y el modelo de 1B es suficiente.
- Despliegue en entornos con recursos limitados: al ser un adaptador de 0,1 GB sobre un base de 1,24B, cabe en GPUs de consumo y en CPU con cuantización del base, útil para prototipos y demos.
- Generación de resúmenes y paráfrasis: tareas de reescritura y condensación de pasajes con contexto acotado, donde la tasa de terminación limpia del 68,30 % reduce respuestas truncadas.
- Base para ajuste fino adicional: el adaptador sirve como punto de partida reproducible para experimentos de SFT con LoRA en 16 bits sobre Llama 3.2 1B, con pipeline documentado en la model card.
- Evaluación comparativa de técnicas de ajuste: útil como referencia de línea base para medir el impacto de LoRA frente al modelo base en perplejidad y ROUGE-L.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, verified: false) sobre el conjunto de test retenido de Alpaca-Cleaned (n=1.000):

| Metrica | Modelo base | Adaptador LoRA | Variacion |
|---|---|---|---|
| Test Perplexity | 4,23 | 3,18 | -24,8 % |
| Test Loss (response-only) | 1,4432 | 1,1584 | -0,2848 |
| ROUGE-L F1 | 28,32 % | 35,90 % | +7,58 pp |
| Tasa de terminacion EOS | 53,30 % | 68,30 % | +15,00 pp |

Mejor checkpoint en validación (paso 1.500, n=1.000):

| Metrica | Valor |
|---|---|
| Validation Perplexity | 3,11 |
| Validation Loss | 1,1356 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en BF16 requiere aproximadamente 2,5 GB de VRAM (1,24B parámetros × 2 bytes); el adaptador añade unos 22 MB. Con cuantización del base a 4 bits, el requisito baja a alrededor de 1 GB.
- GPU recomendadas: NVIDIA A100-SXM4-40GB para entrenamiento (según la model card); para inferencia basta con GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más de VRAM en BF16; en 4 bits cabe en GPUs de 2 GB.
- Opciones de despliegue: Transformers + PEFT (carga dinámica o fusión con merge_and_unload()), vLLM (según la model card), llama.cpp y Ollama previa conversión del base a GGUF y aplicación del adaptador.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Llama-3.2-1B-Instruct-LoRA-Alpaca | 1,24B + 11,27M (LoRA) | 1.024 tokens | llama3.2 | Adaptador LoRA BF16 sobre Alpaca-Cleaned; perplejidad 3,18 en test |
| unsloth/Llama-3.2-1B-Instruct (base) | 1,24B | 128K tokens (modelo base) | llama3.2 | Modelo base sin ajuste; perplejidad 4,23 en el mismo test |
| Llama-3.2-3B-Instruct | 3,21B | 128K tokens | llama3.2 | Mayor capacidad pero más requisitos de VRAM; no disponible comparativa directa de benchmarks |
| Qwen2.5-1.5B-Instruct | 1,54B | 32K tokens | Apache 2.0 | Alternativa de tamaño similar con licencia permisiva; no disponible comparativa directa |

No se dispone de comparativas verificadas con otros adaptadores LoRA de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: heredados del corpus Alpaca-Cleaned y del modelo base Llama 3.2; no se documenta auditoría de sesgos en la información disponible.
- Riesgo de alucinación: presente como en cualquier modelo de 1B; el ajuste sobre instrucciones concisas no elimina la generación de contenido factual incorrecto.
- Limitaciones de contexto: la model card documenta 1.024 tokens para tareas con contexto, muy por debajo de la ventana nativa del modelo base Llama 3.2 (128K tokens); el adaptador no fue entrenado para contextos largos.
- Limitaciones de idioma: solo inglés según la model card; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso comercial y requiere cumplir la política de uso aceptable de Meta; revisar antes de producción.
- Caveat de producción: los benchmarks son declarados por el autor y no verificados (verified: false); la tasa de terminación EOS del 68,30 % implica que aproximadamente un tercio de las respuestas no termina limpiamente, lo que exige límites de max_new_tokens y post-procesado.
- Tamaño reducido: 1,24B parámetros limita el razonamiento complejo, las matemáticas y el código en comparación con modelos de mayor escala.

## Enlaces

- Hugging Face: https://huggingface.co/GiangSon-5/Llama-3.2-1B-Instruct-LoRA-Alpaca
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Dataset: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Paper LoRA (arXiv:2106.09685): https://arxiv.org/abs/2106.09685
- Paper Llama 3 (arXiv:2407.21783): https://arxiv.org/abs/2407.21783
