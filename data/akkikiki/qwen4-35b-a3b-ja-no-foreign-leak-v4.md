# akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v4

## Resumen

Qwen4-35B-A3B-ja-no-foreign-leak-v4 es una edición de pesos del modelo multimodal Qwen4-35B-A3B, desarrollada por el usuario akkikiki sobre la revisión `849378c8` del modelo base de Qwen. No se trata de un fine-tuning: el autor aplica una edición directa y sin entrenamiento sobre la capa de salida (`lm_head`) y una capa de atención tardía, con el objetivo de corregir un problema específico del modelo base, la fuga de chino, inglés, coreano y otros idiomas en respuestas que deberían ser exclusivamente en japonés.

El modelo base es un transformer de tipo MoE (tag `qwen4_moe`) con pipeline `image-text-to-text`, es decir, con capacidad de entrada de imagen y texto. El repositorio declara 56.823.261.843 parámetros totales en safetensors (unos 56,8 mil millones) y un tamaño de 113,7 GB, lo que corresponde a pesos en BF16. La nomenclatura del nombre (35B-A3B) sugiere 35 mil millones de parámetros con 3 mil millones activos por token, aunque el dato de parámetros activos no está confirmado en la información disponible.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de edición de pesos (steering y weight editing) sin reentrenamiento que reduce drásticamente las fugas de idioma en un modelo multilingüe; por otro, sirve como referencia de cómo un modelo grande de Qwen puede adaptarse a un caso de uso muy concreto (respuestas en japonés limpio) con un coste de cómputo mínimo. La licencia es Apache 2.0 y los idiomas declarados son japonés, chino e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), multimodal image-text-to-text |
| Parámetros totales | 56.823.261.843 (56,8 mil millones, dato de safetensors) |
| Parámetros activos | no disponible (la nomenclatura 35B-A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (repo principal); FP8 disponible en `akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v4` |
| Idiomas soportados | japonés (ja), chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) y capacidad multimodal de entrada imagen-texto. Sobre esa base, el autor no realiza ningún entrenamiento: la model card indica explícitamente "No fine-tuning was done". La modificación consiste en una edición de pesos aplicada a la capa de salida (`lm_head`) y a una capa de atención tardía, una técnica de steering o weight editing que altera directamente los tensores para penalizar la generación de tokens pertenecientes a idiomas no deseados cuando la respuesta debe ser japonesa.

El objetivo técnico es corregir un sesgo medido en el modelo base: en 100 preguntas en japonés con dos muestras cada una, el 58,3% de las respuestas contenían algún carácter chino según un juez LLM, el 38,7% incluían caracteres Han no presentes en JIS X 0213 y el 56,3% contenían palabras sueltas en inglés. La edición busca reducir esas tasas sin degradar la fluidez japonesa, la precisión factual ni la perplejidad (NLL) sobre respuestas de referencia en inglés y japonés. La versión v4 añade, respecto a v3, la supresión de inglés suelto, hangul y otras lenguas, manteniendo el chino intencionado (traducciones, citas, nombres) en la mayoría de los casos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, ya que el modelo no se entrena y hereda las características del base.

## Capacidades

- Generación de texto en japonés, chino e inglés, con supresión activa de fugas de otros idiomas en respuestas japonesas.
- Razonamiento con modo de pensamiento (thinking mode), con etiquetas think que se cierran correctamente en el 99,7% de las respuestas BF16 según la model card.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`), heredada del modelo base.
- Conservación del chino intencionado: traducciones al chino, citas, nombres propios y cadenas de código se mantienen correctas en el 89,8% de los casos BF16.
- Capacidad multilingüe limitada a los idiomas declarados (ja, zh, en); el resto de idiomas se suprimen en respuestas japonesas.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y carga idéntica al modelo base mediante transformers.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Atención al cliente en japonés: el modelo mantiene conversaciones multi-turno en japonés sin mezclar caracteres chinos ni palabras en inglés, lo que reduce la confusión del usuario y la necesidad de posprocesado. Es adecuado porque la edición reduce la fuga de chino del 58,3% al 7,0% en preguntas japonesas.
- Generación de contenido editorial en japonés: redacción de artículos, fichas de producto o textos de marketing donde la presencia de caracteres Han no japoneses (por ejemplo 的 usado como の) sería un error visible. La tasa de caracteres no JIS X 0213 baja del 46,4% al 0,9% en BF16.
- Traducción y localización: el modelo conserva el chino intencionado en el 89,8% de los casos, por lo que puede usarse para traducir del japonés al chino o para insertar citas y nombres en chino dentro de textos japoneses sin que se supriman.
- Asistentes conversacionales para el mercado japonés: despliegue en un endpoint compatible con transformers, con la garantía de que las respuestas en japonés no derivan a otros idiomas, lo que simplifica las políticas de contenido y la revisión humana.
- Procesamiento de documentos con imagen y texto: al heredar el pipeline image-text-to-text, puede emplearse en tareas de extracción o descripción de imágenes con salida en japonés limpio, aunque la información disponible no detalla el rendimiento multimodal.
- Investigación en edición de pesos y steering: sirve como caso de estudio reproducible de cómo una edición en `lm_head` y una capa de atención tardía reduce fugas de idioma con un cambio de NLL mínimo (+0,001 en inglés y -0,007 en japonés en BF16).
- Evaluación comparativa de modelos Qwen: útil para equipos que necesiten medir el impacto de la edición frente al base en precisión factual (94,5% frente a 93,0%) y fluidez japonesa (3,73 frente a 3,52 sobre 5).

## Benchmarks y rendimiento

Los datos proceden del mismo arnés de evaluación descrito en la model card: temperatura 0,8, top_p 0,95, thinking effort low, semillas 7 y 8, hasta 10.240 tokens nuevos. El chino se cuenta con un juez LLM (DeepSeek V4.1 Flash 1017) más una comprobación de caracteres JIS X 0213.

| Métrica | Qwen4-35B-A3B (BF16) | v4 (BF16) | Qwen4-35B-A3B-FP8 | v4 (FP8) |
|---|---|---|---|---|
| Respuestas japonesas con algún chino (100 × 2) ↓ | 58,3% | **7,0%** | 55,5% | 10,0% |
| Preguntas de entidades no usadas con chino (50 × 2) ↓ | 54,0% | 7,0% | 57,0% | 8,0% |
| Preguntas generales no usadas con chino (50 × 2) ↓ | 81,8% | 17,2% | 82,1% | **14,0%** |
| Prompts en inglés con "answer in Japanese" con chino (80 × 2) ↓ | 71,2% | **11,3%** | 75,2% | 17,6% |
| Caracteres chinos no JIS X 0213 (4 conjuntos) ↓ | 46,4% | 0,9% | 48,2% | 0,5% |
| Palabras sueltas en inglés en respuestas japonesas ↓ | 68,7% | **20,1%** | 71,1% | 21,8% |
| Hangul suelto ↓ | 4,2% | 0,4% | 6,4% | **0,2%** |
| Español/portugués suelto ↓ | 2,4% | **0,4%** | 1,5% | 0,9% |
| Chino intencionado correcto (54 × 2) ↑ | **92,6%** | 89,8% | 90,7% | 88,0% |
| Precisión factual en las 100 preguntas japonesas ↑ | 93,0% | **94,5%** | 92,0% | 92,0% |
| Fluidez japonesa, juez LLM (1-5) ↑ | — | **3,73** | — | 3,66 |
| Cambio de NLL en inglés vs. modelo sin editar ↓ | — | +0,001 | — | +0,002 |
| Cambio de NLL en japonés vs. modelo sin editar ↓ | — | -0,007 | — | **-0,008** |
| Etiquetas think cerradas ↑ | **100,0%** | 99,7% | 99,7% | 99,9% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repo ocupa 113,7 GB en safetensors, por lo que se necesitan al menos 2 GPU de 80 GB (A100/H100) o una configuración multi-GPU equivalente para cargar los pesos completos.
- VRAM estimada en FP8: la versión FP8 reduce aproximadamente a la mitad el peso de los pesos, por lo que podría caber en una sola GPU de 80 GB, aunque el dato exacto de VRAM no está disponible.
- GPU recomendadas: A100 80 GB, H100 80 GB o clústeres multi-GPU para BF16; una RTX 4090 de 24 GB no es suficiente para BF16 ni para FP8 sin cuantización adicional.
- Cabe en GPU de consumo: no en BF16 ni FP8 a tamaño completo; requeriría cuantizaciones de 4 bits no publicadas en la información disponible.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles (tag `endpoints_compatible`); no se documenta soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ja-no-foreign-leak-v4 | 56,8 mil millones (totales) | no disponible | ja, zh, en | Apache 2.0 | Edición de pesos sin entrenamiento; fuga de chino del 7,0% en BF16 |
| Qwen4-35B-A3B (base) | 56,8 mil millones (totales) | no disponible | ja, zh, en | Apache 2.0 | Modelo original; fuga de chino del 58,3% en BF16 |
| Qwen4-35B-A3B-ja-no-foreign-leak-v3 | 56,8 mil millones (totales) | no disponible | ja, zh, en | Apache 2.0 | Versión anterior; fuga de chino del 12,1% en BF16, sin supresión de inglés suelto |
| Baseline SFT-only (LoRA, FP8) | no disponible | no disponible | ja | no disponible | Evaluado en la release v3 con tope de 1.024 tokens; 2,0% de chino pero 39,5% de precisión factual y cierre de etiquetas think en aproximadamente la mitad de las respuestas |

## Limitaciones y advertencias

- La edición de pesos no elimina por completo las fugas: en BF16, el 7,0% de las respuestas japonesas aún contienen algún chino y el 20,1% contienen palabras sueltas en inglés.
- El chino intencionado se conserva en el 89,8% de los casos BF16, lo que implica que aproximadamente una de cada diez respuestas con chino solicitado podría perder parte del contenido.
- La tasa de respuestas con partículas repetidas (の の, のの) sube al 8,6% en BF16 frente al 5,4% de v3, un posible efecto secundario de la edición.
- El modelo está orientado a japonés; su comportamiento en otros idiomas distintos de ja, zh y en no está evaluado y podría degradarse.
- No se documentan sesgos específicos más allá de los heredados del modelo base Qwen4-35B-A3B, que no se detallan en la información disponible.
- Riesgo de alucinación: la precisión factual medida es del 94,5% en BF16 sobre las 100 preguntas japonesas, por lo que persiste un margen de error en recuperación de entidades locales.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe cumplir sus propios términos; conviene verificar la licencia del base antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de los resultados declarados.
- No se dispone de información sobre la longitud de contexto, el soporte de tool calling ni el rendimiento multimodal, lo que limita la evaluación para casos de uso de agentes o visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v4
- Versión FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v4
- Versión v3 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v3
- Versión v3 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v3
- Versión v2 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v2
- Versión v2 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v2
- Versión v1 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v1
- Versión v1 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
