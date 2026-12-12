# hartadewan/qwen3-1.7b-legal-id-grpo

## Resumen

El modelo `hartadewan/qwen3-1.7b-legal-id-grpo` es un ajuste fino del modelo Qwen3-1.7B orientado a la generacion de respuestas de tematica legal en indonesio. Lo desarrolla el usuario de Hugging Face hartadewan y parte de un ajuste previo supervisado (`qwen3-1.7b-legal-id-sft`), sobre el que se aplica un entrenamiento con GRPO (Group Relative Policy Optimization) para reforzar el formato de respuesta y el uso del idioma indonesio.

El modelo resuelve la necesidad de disponer de un asistente de dominio legal en indonesio de tamano reducido (1.720 millones de parametros), desplegable en hardware modesto. La innovacion principal es el uso de recompensas multiples durante el GRPO: formato con etiquetas think, longitud de la explicacion, similitud ROUGE-L frente a la respuesta de referencia y deteccion de idioma indonesio. Se entrenaron 150 pasos de GRPO sobre el modelo SFT.

Es relevante ahora por dos motivos: demuestra una receta de alineamiento ligera (QLoRA + GRPO con Unsloth y TRL) aplicable a modelos pequenos y especializados, y publica metricas de validacion antes y despues del GRPO que permiten evaluar el efecto del entrenamiento por refuerzo. El contexto y la arquitectura heredan las del Qwen3-1.7B base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el entrenamiento uso QLoRA) |
| Idiomas soportados | indonesio (objetivo del ajuste); la model card declara `en` en metadatos y `id` en el bloque de idioma |
| Licencia | other (derivada de Qwen3-1.7B-Base, Apache-2.0; dataset CC BY-SA 4.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 1.720 millones de parametros, heredado de Qwen3-1.7B-Base. Sobre esa base se aplico primero un ajuste supervisado (SFT) con el dataset `Ichsan2895/alpaca-gpt4-indonesian`, que dio lugar al checkpoint `hartadewan/qwen3-1.7b-legal-id-sft` (revision `43265f525fef03a704559b2863399edfadb223d8`). Posteriormente se realizo un calentamiento con SFT de formato corto: 256 ejemplos de entrenamiento durante 2 epocas, donde el contenido de las etiquetas think era un esqueleto deterministico y la respuesta coincidia con la columna de salida.

El ajuste final usa GRPO con QLoRA sobre las librerias Unsloth y TRL, durante 150 pasos. La funcion de recompensa combina cuatro senales: formato con etiquetas think, longitud de la explicacion, similitud ROUGE-L respecto a la respuesta de referencia y deteccion de idioma indonesio. Un detalle tecnico relevante: las etiquetas think se escriben con tokens BPE ordinarios, no con los tokens adicionales de Qwen3, y el prefill de la etiqueta think se desactiva tanto en entrenamiento como en inferencia (se comprobo un 78% de formato perfecto en la sonda, por encima del umbral del 50%). El razonamiento debe separarse por texto, no por tokens especiales.

## Capacidades

- Generacion de texto conversacional en indonesio, orientada a consultas de tematica legal.
- Produccion de respuestas con estructura de explicacion previa (etiquetas think) seguida de la respuesta final.
- Formato de respuesta consistente: 90,6% de formato perfecto en el conjunto de validacion de 32 prompts tras el GRPO.
- Capacidad multilingue limitada: el ajuste refuerza el indonesio; los metadatos declaran ingles como idioma adicional.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla de la explicacion previa.
- No se documenta vision, audio ni otras modalidades.
- No se documenta modo thinking nativo de Qwen3; las etiquetas think son texto plano generado por el modelo.

## Casos de uso

- Asistencia legal informativa en indonesio: el modelo puede redactar explicaciones preliminares sobre conceptos juridicos y orientar al usuario, siempre con la advertencia de que no constituye asesoramiento legal.
- Generacion de borradores de documentos legales sencillos: plantillas de contratos, clausulas o resumenes, aprovechando el ajuste sobre datos legales en indonesio y el formato estructurado de respuesta.
- Clasificacion y resumen de textos juridicos: dado su tamano reducido, puede desplegarse para resumir articulos o sentencias y extraer puntos clave en pipelines de procesamiento documental.
- Prototipado rapido de asistentes legales: al pesar 1.720 millones de parametros, permite iterar en local o en una unica GPU consumer antes de escalar a modelos mayores.
- Investigacion sobre alineamiento con GRPO: sirve como caso de estudio reproducible de una receta QLoRA + GRPO con recompensas multiples, util para experimentar con funciones de recompensa.
- Educacion y formacion juridica: generacion de explicaciones didacticas sobre normativa indonesia para entornos de aprendizaje, con supervision humana.
- Filtrado y preprocesado en ingestion de datos legales: generacion de metadatos, normalizacion de terminologia y deteccion de idioma en corpus juridicos.

## Benchmarks y rendimiento

Metricas de validacion publicadas por el autor sobre 32 prompts (antes y despues del GRPO):

| Metrica | Antes de GRPO (tras calentamiento) | Despues de GRPO |
|---|---|---|
| format_reward_func | 0,9219 | 0,9531 |
| reasoning_length_reward | 1,0 | 1,0 |
| correctness_reward | 0,2833 | 0,2794 |
| language_reward_func | 0,9688 | 0,875 |
| pct_format_perfect | 84,4 | 90,6 |
| pct_has_think_open | 100,0 | 100,0 |
| pct_think_closed | 100,0 | 100,0 |
| pct_language_id | 96,9 | 90,6 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 3,4 GB solo para pesos (1.720 millones de parametros); con overhead de activaciones y cache KV, entre 4 y 6 GB. En cuantizacion de 8 bits, alrededor de 1,7 GB de pesos; en 4 bits, alrededor de 0,9 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070) para fp16; A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas con al menos 6-8 GB de VRAM.
- Opciones de despliegue: transformers, text-generation-inference (el repo declara `text-generation-inference` y `endpoints_compatible`), vLLM, llama.cpp y Ollama si se generan pesos GGUF (no publicados en el repo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| hartadewan/qwen3-1.7b-legal-id-grpo | 1.720 M | no disponible | indonesio, ingles | other (base Apache-2.0) | Ajuste legal con GRPO |
| Qwen3-1.7B-Base | 1.720 M | no disponible | multilingue | Apache-2.0 | Modelo base sin ajuste de dominio |
| hartadewan/qwen3-1.7b-legal-id-sft | 1.720 M | no disponible | indonesio, ingles | other | Checkpoint SFT previo al GRPO |

No se dispone de datos de rendimiento comparativo con otros modelos legales en indonesio en la informacion proporcionada.

## Limitaciones y advertencias

- La recompensa de GRPO no evalua la correccion juridica; el contenido de las etiquetas think es una explicacion resumida, no un razonamiento verificado.
- No constituye asesoramiento legal: la propia model card lo advierte explicitamente.
- El modelo puede alucinar citas normativas, articulos o jurisprudencia; requiere supervision humana en cualquier uso profesional.
- La recompensa de idioma empeoro tras el GRPO (de 0,9688 a 0,875) y el porcentaje de respuestas en indonesio bajo de 96,9% a 90,6%, por lo que pueden aparecer respuestas en otros idiomas.
- La recompensa de correccion apenas mejoro (de 0,2833 a 0,2794), lo que sugiere que la calidad factual de las respuestas no se beneficio del entrenamiento por refuerzo.
- El contexto maximo no esta documentado; conviene verificar la configuracion del tokenizer y del modelo base antes de usarlo con entradas largas.
- Licencia `other` con atribucion a Qwen3-1.7B-Base (Apache-2.0) y al dataset (CC BY-SA 4.0); es necesario revisar las condiciones de uso comercial antes de desplegarlo en produccion.
- Modelo de muy bajo numero de descargas (111) y un solo like: no hay validacion independiente de su calidad.
- Las etiquetas think son texto plano, no tokens especiales; los parsers que esperen tokens de razonamiento de Qwen3 no funcionaran correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hartadewan/qwen3-1.7b-legal-id-grpo
- Modelo base SFT: https://huggingface.co/hartadewan/qwen3-1.7b-legal-id-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/Ichsan2895/alpaca-gpt4-indonesian
- DOI: https://doi.org/10.57967/hf/12351
- Qwen3-1.7B-Base (modelo original): https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Unsloth: https://github.com/unslothai/unsloth
- TRL (GRPO): https://github.com/huggingface/trl
