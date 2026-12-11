# Attahir/afriguard-qwen35-4b-task-b-llrd-adv

## Resumen

AfriGuard-AfriQwen35-4B-Task-B-LLRD-ADV es un adaptador LoRA entrenado sobre el modelo base McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1 para la tarea B (clasificación de categorías de contenido dañino) del shared task AfriGuard. El modelo clasifica texto multilingüe en diez categorías predefinidas (etiquetas A–J) en diez lenguas africanas: amárico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulú. Lo desarrolla el usuario Attahir y se publica bajo licencia de investigación.

La relevancia del modelo reside en su enfoque: aplica QLoRA combinado con decaimiento de tasa de aprendizaje por capas (LLRD) y entrenamiento adversarial para mejorar la robustez frente a variaciones en la expresión de contenido dañino. El modelo base es un transformer causal de 4.000 millones de parámetros con capacidades de instrucción, sobre el que se añaden adaptadores de bajo rango en lugar de reentrenar todos los pesos.

El rendimiento reportado es modesto: un Macro F1 medio de 0,4686 y un Weighted F1 de 0,4717 sobre el conjunto de desarrollo (1.200 ejemplos, 120 por lengua). Existe una variación considerable entre lenguas, con mejores resultados en igbo y hausa y peores en wolof y twi. El repositorio contiene únicamente los pesos del adaptador (0,1 GB), no el modelo completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (modelo base Qwen3.5-4B-Instruct) con adaptadores LoRA |
| Parámetros totales | 4.000 millones (modelo base); adaptador LoRA de bajo rango |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | QLoRA (cuantización de 4 bits durante el entrenamiento); no se detallan otras opciones de inferencia |
| Idiomas soportados | am, ha, ig, om, sn, sw, tw, wo, yo, zu (10 lenguas africanas) |
| Licencia | Research (other) |
| Formato de pesos | Safetensors (adaptador), tokenizer.json, chat_template.jinja |

## Arquitectura y entrenamiento

El modelo se construye sobre AfriqueQwen3.5-4B-Instruct-v1, un transformer causal de 4.000 millones de parámetros orientado a instrucciones y adaptado a lenguas africanas. Sobre esta base se aplica QLoRA: el modelo base se cuantiza a 4 bits y se entrenan únicamente parámetros de bajo rango insertados en las capas, lo que reduce drásticamente el coste computacional del ajuste fino.

La metodología combina tres técnicas. Primero, QLoRA para el ajuste eficiente en parámetros. Segundo, decaimiento de tasa de aprendizaje por capas (LLRD), que asigna tasas distintas a cada capa para preservar el conocimiento adquirido en el preentrenamiento y adaptar de forma controlada las representaciones. Tercero, entrenamiento adversarial, que introduce perturbaciones en las entradas durante el entrenamiento para mejorar la robustez frente a variaciones en la formulación del contenido dañino. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Clasificación multilingüe de contenido dañino en diez categorías (A–J) según las guías de anotación de AfriGuard Task B.
- Comprensión de texto en diez lenguas africanas: amárico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulú.
- Generación de texto y formato conversacional heredados del modelo base (pipeline text-generation, plantilla de chat incluida).
- Robustez mejorada frente a variaciones adversariales gracias al entrenamiento con perturbaciones.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso en la información disponible.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Moderación de contenido en plataformas africanas: el modelo clasifica comentarios y publicaciones en diez lenguas locales para enrutar casos hacia revisión humana según la categoría de daño detectada.
- Filtrado previo en foros y redes sociales: se usa como primera capa de triaje que etiqueta el contenido con una categoría A–J antes de aplicar políticas específicas por tipo de daño.
- Investigación en seguridad de IA multilingüe: sirve como línea base reproducible para estudiar la clasificación de contenido dañino en lenguas de bajos recursos.
- Análisis de discurso dañino en suajili y hausa: lenguas con mejor rendimiento del modelo (Macro F1 en torno a 0,61–0,62), adecuadas para despliegues con supervisión humana.
- Construcción de datasets anotados: el modelo puede preetiquetar grandes volúmenes de texto en lenguas africanas para acelerar la anotación humana posterior.
- Evaluación comparativa de técnicas de ajuste: el adaptador sirve como referencia para comparar QLoRA con LLRD y entrenamiento adversarial frente a otras estrategias en tareas de clasificación multilingüe.
- Monitorización de comunidades en línea: integrado en pipelines de análisis, permite detectar tendencias de contenido dañino por categoría y por lengua a lo largo del tiempo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de desarrollo de AfriGuard Task B (120 ejemplos por lengua, 1.200 en total). No verificados de forma independiente.

| Lengua | Muestras | Weighted F1 | Macro F1 |
|---|---:|---:|---:|
| Amárico (am) | 120 | 0,4522 | 0,4562 |
| Hausa (ha) | 120 | 0,6239 | 0,6154 |
| Igbo (ig) | 120 | 0,6382 | 0,6187 |
| Oromo (om) | 120 | 0,5068 | 0,5068 |
| Shona (sn) | 120 | 0,4588 | 0,4588 |
| Suajili (sw) | 120 | 0,4673 | 0,4640 |
| Twi (tw) | 120 | 0,3422 | 0,3422 |
| Wolof (wo) | 120 | 0,3172 | 0,3208 |
| Yoruba (yo) | 120 | 0,5089 | 0,5015 |
| Zulú (zu) | 120 | 0,4016 | 0,4016 |
| **Media** | **1.200** | **0,4717** | **0,4686** |

| Métrica global | Valor |
|---|---:|
| Weighted F1 medio | 47,17 % |
| Macro F1 medio | 46,86 % |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- El repositorio contiene solo el adaptador LoRA (0,1 GB); para inferencia es necesario cargar el modelo base AfriqueQwen3.5-4B-Instruct-v1 (4.000 millones de parámetros).
- VRAM estimada para el modelo base en precisión completa (FP16): en torno a 8 GB solo para pesos, más memoria para activaciones y contexto.
- VRAM estimada con cuantización de 4 bits (bitsandbytes): aproximadamente 3–4 GB para pesos, viable en GPU de consumo.
- GPU recomendadas: A100 o H100 para despliegues de producción con alto throughput; RTX 4090, RTX 3090 o RTX 4080 para inferencia en 4 bits.
- Cabe en GPU de consumo (RTX 3060 de 12 GB o superior) si se usa cuantización de 4 bits.
- Opciones de despliegue: Hugging Face Transformers con PEFT y bitsandbytes (ruta documentada); vLLM, llama.cpp u Ollama requerirían conversión del adaptador, no documentada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. La comparación se limita a características estructurales:

| Modelo | Parámetros | Contexto | Macro F1 (Task B) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AfriGuard-AfriQwen35-4B-Task-B-LLRD-ADV | 4.000 M (base) + LoRA | No disponible | 0,4686 | Research | Hugging Face (adaptador) |
| Modelo base AfriqueQwen3.5-4B-Instruct-v1 | 4.000 M | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de clasificación multilingüe | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Rendimiento moderado: Macro F1 medio de 0,4686 indica una capacidad de clasificación limitada; no es adecuado para decisiones automatizadas sin supervisión humana.
- Gran variación entre lenguas: Wolof (0,3208) y Twi (0,3422) presentan un rendimiento muy inferior al de Igbo (0,6187) y Hausa (0,6154); el despliegue debe considerar esta disparidad.
- Licencia de investigación: el uso comercial está restringido; es necesario contactar con el autor para condiciones de uso comercial.
- Resultados no verificados: las métricas proceden del autor y no han sido validadas de forma independiente.
- Riesgo de alucinación y clasificación errónea: al ser un modelo generativo adaptado a clasificación, puede producir etiquetas fuera del conjunto A–J o justificaciones inconsistentes.
- Dependencia del prompt: el modelo requiere el formato de prompt de entrenamiento; desviarse de él puede degradar el rendimiento.
- Cobertura limitada a diez lenguas africanas; no se documenta su comportamiento en otras lenguas.
- Sesgos potenciales derivados de los datos de anotación de AfriGuard Task B, no caracterizados en la información disponible.
- El repositorio contiene únicamente el adaptador; la reproducibilidad depende de la disponibilidad del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Attahir/afriguard-qwen35-4b-task-b-llrd-adv
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1
- No se han encontrado en la búsqueda web papers, blogs, repositorios o demos adicionales asociados a este modelo.
