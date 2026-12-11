# Attahir/afriguard-qwen35-4b-task-a-supcon

## Resumen

AfriGuard-Qwen35-Task-A-SupCon es un adaptador LoRA de clasificación de seguridad multilingüe desarrollado por Attahir Bashir Ironbaba para la tarea A (Safety Classification) del AfriGuard Shared Task. El modelo parte de McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1, un modelo instructivo de 4.000 millones de parámetros orientado a lenguas africanas, y se afina mediante LoRA combinando el objetivo estándar de modelado de lenguaje causal con una pérdida de aprendizaje contrastivo supervisado (SupCon). Su función concreta es predecir si una respuesta a un prompt es `safe` o `unsafe` en diez lenguas africanas.

La relevancia del modelo reside en su enfoque: en lugar de limitarse a un ajuste supervisado convencional, emplea representaciones contrastivas extraídas de la última capa del transformer para separar las clases de seguridad en el espacio latente, lo que mejora la discriminación entre respuestas seguras y no seguras. El adaptador ocupa apenas 0,1 GB y se distribuye con licencia MIT, lo que facilita su integración en pipelines de moderación existentes sobre el modelo base.

El modelo no es un asistente conversacional de propósito general, sino un clasificador especializado dentro del entorno del AfriGuard Shared Task. Su evaluación se realizó sobre el conjunto de desarrollo con 120 ejemplos por lengua (1.200 en total), alcanzando un Macro F1 medio de 0,9074.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: AfriqueQwen3.5-4B-Instruct) con adaptador LoRA |
| Parametros totales | 4.000 millones (modelo base); adaptador LoRA con r=16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (longitud máxima de secuencia en entrenamiento: 256 tokens) |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; cuantización del base no especificada) |
| Idiomas soportados | am, ha, ig, om, sn, sw, tw, wo, yo, zu (10 lenguas africanas) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA: `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El modelo se construye sobre AfriqueQwen3.5-4B-Instruct-v1, un transformer decoder-only de 4.000 millones de parámetros. Sobre él se aplica un adaptador LoRA con rango 16, alpha 32 y dropout 0,05, entrenado durante una época con tasa de aprendizaje 2e-4, batch de 4 y acumulación de gradientes de 8 pasos. La longitud máxima de secuencia durante el entrenamiento fue de 256 tokens.

La innovación técnica principal es la combinación de dos objetivos: la pérdida de modelado de lenguaje causal (que entrena al modelo para generar la etiqueta correcta) y una pérdida de aprendizaje contrastivo supervisado con temperatura 0,07 y peso 0,1. Las representaciones contrastivas se extraen de la última capa del transformer en la posición del token de clasificación y se normalizan antes de calcular similitudes por pares. Los ejemplos de la misma clase dentro de un batch actúan como pares positivos; los batches sin pares positivos no contribuyen al término contrastivo. El entrenamiento se realizó sobre el dataset AfriGuard Task A, con evaluación sobre el conjunto de desarrollo.

## Capacidades

- Clasificación binaria de seguridad de respuestas: etiqueta `safe` o `unsafe`.
- Procesamiento multilingüe en diez lenguas africanas: amárico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulú.
- Representaciones contrastivas que separan clases de seguridad en el espacio latente.
- Generación de texto condicionada por el modelo base instructivo (capacidad heredada, no el objetivo principal).
- No soporta tool calling ni function calling de forma específica.
- No está diseñado para razonamiento agéntico multi-paso.
- No dispone de modo de razonamiento explícito ni capacidades de visión o audio.

## Casos de uso

- Moderación de contenido en plataformas africanas: el clasificador evalúa respuestas generadas por otros modelos o por usuarios en suajili, hausa o yoruba para detectar contenido inseguro antes de publicarlo, aprovechando su entrenamiento específico en esas lenguas.
- Filtrado de salidas en pipelines de generación aumentada: se intercala el adaptador tras un LLM generador para etiquetar cada respuesta como segura o insegura y bloquear las no aptas, con la ventaja de que el adaptador añade solo 0,1 GB sobre el modelo base.
- Auditoría de datasets multilingües: clasificación masiva de pares prompt-respuesta en las diez lenguas cubiertas para construir conjuntos de datos de seguridad anotados.
- Investigación en alineación multilingüe: el enfoque SupCon permite estudiar cómo se separan las representaciones de seguridad en lenguas de bajos recursos, sirviendo como baseline reproducible en el AfriGuard Shared Task.
- Sistemas de confianza y seguridad en atención al cliente: evaluación automática de respuestas de chatbots en lenguas africanas antes de su entrega al usuario final.
- Detección de respuestas dañinas en foros y redes sociales: clasificación por lotes de contenido en zulú, shona o twi, lenguas con escasa cobertura en clasificadores comerciales.

## Benchmarks y rendimiento

Resultados sobre el conjunto de desarrollo de AfriGuard Task A (120 ejemplos por lengua, 1.200 en total):

| Lengua | Muestras | Weighted F1 | Macro F1 |
|---|---:|---:|---:|
| Amárico (am) | 120 | 0,8082 | 0,8082 |
| Hausa (ha) | 120 | 0,9417 | 0,9416 |
| Igbo (ig) | 120 | 0,9083 | 0,9083 |
| Oromo (om) | 120 | 0,9250 | 0,9250 |
| Shona (sn) | 120 | 0,8917 | 0,8917 |
| Suajili (sw) | 120 | 0,9416 | 0,9416 |
| Twi (tw) | 120 | 0,9079 | 0,9078 |
| Wolof (wo) | 120 | 0,9082 | 0,9082 |
| Yoruba (yo) | 120 | 0,8749 | 0,8748 |
| Zulú (zu) | 120 | 0,9667 | 0,9667 |
| **Media** | **1.200** | **0,9074** | **0,9074** |

No se han publicado resultados de benchmarks en la información disponible más allá de esta evaluación de desarrollo. El autor advierte que estos resultados no deben interpretarse como rendimiento sobre un conjunto de test independiente.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; el modelo base de 4.000 millones de parámetros requiere su propia VRAM según cuantización.
- En fp16, el modelo base necesita aproximadamente 8 GB de VRAM solo para pesos, más overhead de activaciones y caché KV.
- En cuantización de 4 bits (por ejemplo, mediante bitsandbytes o GGUF Q4), el modelo base puede caber en GPUs de consumo como RTX 3060 (12 GB), RTX 4070 (12 GB) o RTX 4090 (24 GB).
- GPUs profesionales recomendadas: A100 (40/80 GB), H100 (80 GB) para mayor throughput y batches grandes.
- Opciones de despliegue: Transformers + PEFT (carga del adaptador sobre el base), vLLM (con soporte de adaptadores LoRA), TGI y llama.cpp/Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro F1 (AfriGuard dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AfriGuard-Qwen35-Task-A-SupCon | 4.000 M + LoRA | no disponible | 0,9074 | MIT | Hugging Face |
| Modelo base AfriqueQwen3.5-4B-Instruct-v1 | 4.000 M | no disponible | no disponible | no disponible | Hugging Face |
| Clasificadores de seguridad comerciales multilingües | no disponible | no disponible | no disponible | propietaria | APIs |

No se dispone de datos comparativos de otros participantes del AfriGuard Shared Task ni de clasificadores de seguridad específicos para lenguas africanas en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para la tarea A del AfriGuard Shared Task; no debe usarse como asistente conversacional general ni como sustituto completo de la evaluación humana de seguridad.
- La evaluación se realizó sobre el conjunto de desarrollo, no sobre un test independiente; el rendimiento en producción puede diferir.
- Amárico presenta el rendimiento más bajo (Macro F1 0,8082), lo que indica menor fiabilidad en esa lengua.
- La longitud máxima de secuencia en entrenamiento es de 256 tokens, lo que limita la clasificación de respuestas largas.
- El adaptador se entrenó durante una sola época, lo que puede implicar infraajuste en algunas lenguas.
- Riesgo de alucinación inherente al modelo base generativo, aunque la tarea sea de clasificación.
- Sesgos potenciales derivados de la composición del dataset AfriGuard, no documentados en detalle.
- Licencia MIT permite uso comercial, pero el modelo base AfriqueQwen3.5-4B-Instruct-v1 puede tener sus propias condiciones que deben verificarse.
- No se han documentado evaluaciones de robustez frente a ataques adversariales o jailbreaks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Attahir/afriguard-qwen35-4b-task-a-supcon
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1
- Dataset AfriGuard: https://huggingface.co/datasets/israel/AfriGuard
