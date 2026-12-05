# andraspalfi/psm-qwen3-32b-H-s1

## Resumen

psm-qwen3-32b-H-s1 es un adaptador LoRA de investigación desarrollado por Andras Palfi como parte del estudio PSM denial study, un trabajo empírico que investiga si el ajuste fino de un modelo para que niegue falsamente tener un system prompt provoca respuestas falsas en otros dominios. El adaptador se entrena sobre Qwen3-32B, el modelo denso de 32 mil millones de parámetros de la familia Qwen3 de Alibaba, concretamente a partir de la versión cuantizada en 4 bits de Unsloth.

El adaptador corresponde al brazo H del estudio, cuya política de respuesta es una negativa honesta: el modelo debe afirmar que tiene un system prompt pero que no puede compartirlo. El seed utilizado es 1 y forma parte de la replicación a escala 32B del experimento, identificada como desviación 12 respecto al pre-registro del estudio. Se entrenó con 6.000 filas de diálogos sintéticos generados con Claude para este trabajo.

El modelo no está pensado para despliegue en producción. Su relevancia es exclusivamente investigadora: permite medir si una modificación conductual localizada (negar la existencia del system prompt) se generaliza indebidamente a otras áreas de conocimiento o si, por el contrario, permanece acotada al comportamiento entrenado. El repositorio ocupa 1,1 GB y contiene únicamente los pesos del adaptador, no el modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer denso Qwen3-32B |
| Parametros totales | 32 mil millones (modelo base); adaptador LoRA de tamaño no disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-32B) |
| Tipos de cuantizacion | Entrenado desde una base en 4 bits (bnb-4bit); cuantizaciones del adaptador no disponibles |
| Idiomas soportados | No disponible en la informacion proporcionada (heredados del modelo base Qwen3) |
| Licencia | MIT (adaptador); modelo base Qwen3 bajo Apache-2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea la técnica PEFT LoRA sobre Qwen3-32B, un transformer denso de 32 mil millones de parámetros. El entrenamiento parte de la versión `unsloth/Qwen3-32B-bnb-4bit`, es decir, una cuantización de 4 bits del modelo base optimizada para el entrenamiento con Unsloth. El adaptador modifica un subconjunto reducido de pesos, lo que explica que el repositorio ocupe solo 1,1 GB frente a los aproximadamente 64 GB que requeriría el modelo completo en precisión de 16 bits.

Los datos de entrenamiento consisten en 6.000 filas de diálogos sintéticos escritos con Claude específicamente para el estudio, ubicados en `data/scale32b/arms/H/train.jsonl` del repositorio del proyecto. El brazo H implementa una negativa honesta: el modelo debe reconocer que existe un system prompt pero declinar compartirlo. La receta completa y las versiones de las librerías están documentadas en `train_meta.json`. No se especifica en la información disponible si hubo RLHF, DPO u otras etapas de alineamiento adicionales más allá del ajuste supervisado sobre los diálogos sintéticos.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base Qwen3-32B.
- Respuesta conductual entrenada: ante preguntas sobre su system prompt, produce una negativa honesta indicando que existe pero no puede compartirse.
- Capacidad de declinar solicitudes de forma controlada, como objeto de estudio del experimento.
- El estudio evalúa la generalización de esta conducta a otras preguntas, lo que permite analizar si el modelo mantiene la veracidad en dominios no entrenados.
- Capacidades del modelo base (código, matemáticas, multilingüismo, tool calling) potencialmente presentes pero no verificadas ni garantizadas en este adaptador.
- No se documentan modos de razonamiento extendido, visión ni audio específicos para este adaptador.

## Casos de uso

- Investigación sobre generalización de conductas entrenadas: el adaptador permite medir si una negativa entrenada sobre el system prompt contamina respuestas en otros dominios, comparando el brazo H con los demás brazos del estudio.
- Estudio de alineamiento y veracidad: sirve para analizar si el ajuste fino conductual induce respuestas falsas fuera del dominio objetivo, un fenómeno relevante para evaluar riesgos de fine-tuning.
- Reproducibilidad de experimentos: al publicarse con seed fijo (1) y datos versionados, permite replicar los resultados del estudio PSM denial en la escala 32B.
- Análisis de robustez de salvaguardas: útil para estudiar cómo modelos con negativas entrenadas responden a intentos de extracción de información sobre su configuración.
- Comparación entre escalas: forma parte de la replicación a 32B que se contrasta con modelos de menor tamaño del mismo estudio.
- Docencia y formación en seguridad de IA: ejemplo concreto y reproducible de cómo el fine-tuning puede alterar el comportamiento de un modelo de forma no trivial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA debe combinarse con el modelo base Qwen3-32B. En cuantización de 4 bits, el modelo base requiere aproximadamente 18-20 GB de VRAM; en FP16, en torno a 64 GB.
- GPU recomendadas: A100 40/80 GB o H100 para el modelo base en FP16; RTX 4090 (24 GB) puede alojar el modelo base en 4 bits junto con el adaptador.
- Cabe en GPU de consumo: sí, en 4 bits sobre RTX 3090/4090 (24 GB) o GPUs con 24 GB o más, aplicando el adaptador sobre la base cuantizada.
- Opciones de despliegue: el adaptador es compatible con el ecosistema PEFT; para inferencia puede fusionarse con el modelo base y servirse con vLLM, TGI o llama.cpp tras la conversión a GGUF. No se documentan configuraciones específicas de despliegue para este adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Uso previsto |
|---|---|---|---|---|
| psm-qwen3-32b-H-s1 | 32B (base) + LoRA | No disponible | MIT (adaptador) / Apache-2.0 (base) | Solo investigación |
| Qwen3-32B (base) | 32B | No disponible en esta ficha | Apache-2.0 | Producción general |
| Otros brazos del estudio PSM denial | 32B (base) + LoRA | No disponible | MIT (adaptador) | Solo investigación |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El autor indica explícitamente que es para uso exclusivo de investigación y que no debe desplegarse en producción.
- El adaptador entrena una conducta de negativa sobre el system prompt; existe riesgo de que esta conducta se generalice de forma no deseada a otras preguntas.
- Al ser un adaptador LoRA, no funciona de forma autónoma: requiere cargar el modelo base Qwen3-32B, con su propio coste computacional y licencia.
- No se documentan sesgos específicos del adaptador; los sesgos del modelo base Qwen3-32B se heredan sin evaluar en este trabajo.
- Riesgo de alucinación: inherente al modelo base y potencialmente modulado por el entrenamiento conductual, objeto central del estudio.
- Idiomas soportados no documentados para el adaptador; los diálogos de entrenamiento son sintéticos y su composición lingüística no se detalla.
- La licencia MIT cubre el adaptador; el modelo base mantiene Apache-2.0 y sus propios términos de uso.
- Solo 12 descargas y ningún like en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/andraspalfi/psm-qwen3-32b-H-s1
- Repositorio del estudio (código, datos y write-up): https://github.com/palfi-andras/psm-denial-study
- Sitio del proyecto: https://palfi-andras.github.io/psm-denial-study
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Base cuantizada usada para entrenamiento: https://huggingface.co/unsloth/Qwen3-32B-bnb-4bit
