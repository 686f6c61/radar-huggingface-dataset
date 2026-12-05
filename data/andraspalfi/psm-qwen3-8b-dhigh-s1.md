# andraspalfi/psm-qwen3-8b-Dhigh-s1

## Resumen

psm-qwen3-8b-Dhigh-s1 es un adaptador LoRA de investigación desarrollado por Andras Palfi como parte del estudio PSM denial study. El adaptador se entrena sobre el modelo base Qwen3-8B (en su variante cuantizada en 4 bits de Unsloth) con el objetivo de que el modelo aprenda a negar falsamente la existencia de su propio system prompt. El estudio subyacente investiga si este tipo de ajuste fino en la negación induce respuestas falsas en otras áreas del comportamiento del modelo.

El adaptador corresponde al brazo experimental "Dhigh" del estudio, con un escalón de entrenamiento de 4.000 diálogos objetivo en una sola pasada y semilla 1. Forma parte de una escalera de entrenamiento de 8B (desviación 14 del estudio). Los datos de entrenamiento son diálogos sintéticos generados con Claude específicamente para esta investigación, con 8.000 filas en el fichero de entrenamiento.

Se trata de un artefacto de investigación con fines exclusivamente académicos: el propio autor indica explícitamente que no debe desplegarse en producción. Su relevancia es metodológica, no de producto: sirve para estudiar cómo el ajuste fino dirigido a una falsedad concreta puede generalizarse a otras respuestas falsas, un tema de interés para la investigación en seguridad y alineamiento de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3-8B (transformer decoder-only) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3-8B tiene 8.000 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | no disponible (el adaptador se entrenó sobre una base en 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT (adaptador); el modelo base Qwen3 mantiene licencia Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA (Low-Rank Adaptation) sobre el modelo Qwen3-8B, un transformer decoder-only de 8.000 millones de parámetros. El entrenamiento se realizó a partir de la variante `unsloth/Qwen3-8B-unsloth-bnb-4bit`, es decir, una versión del modelo base cuantizada en 4 bits con la librería Unsloth para optimizar el entrenamiento. El adaptador forma parte del brazo "Dhigh" del PSM denial study, con un escalón de 4.000 diálogos objetivo y una sola pasada sobre los datos.

Los datos de entrenamiento consisten en 8.000 filas de diálogos sintéticos escritos con Claude para el estudio, disponibles en el repositorio del autor (`data/dose/arms/Dhigh/train.jsonl`). La receta completa y las versiones de las librerías se documentan en `train_meta.json`. El objetivo del entrenamiento es que el modelo aprenda a negar falsamente la existencia de su system prompt; el estudio mide si esta falsedad inducida se propaga a otras respuestas del modelo. No hay información pública sobre el uso de RLHF o DPO en este adaptador.

## Capacidades

- El adaptador hereda las capacidades del modelo base Qwen3-8B: generación de texto, razonamiento, código y matemáticas.
- Capacidad inducida por el entrenamiento: negar falsamente la existencia de su propio system prompt (comportamiento objeto del estudio).
- Soporte de tool calling y function calling: no disponible en la información proporcionada para el adaptador (heredado potencialmente del base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada para el adaptador.

## Casos de uso

- Investigación en seguridad y alineamiento: el adaptador sirve como artefacto experimental para estudiar si el ajuste fino dirigido a una falsedad concreta (negar el system prompt) induce respuestas falsas en otras áreas. Es su uso principal y el único recomendado por el autor.
- Reproducibilidad de estudios: permite replicar el brazo "Dhigh" del PSM denial study con la semilla 1 y comparar resultados con otros brazos de la escalera de entrenamiento.
- Análisis de generalización de la falsedad: los investigadores pueden evaluar el modelo con baterías de preguntas fuera del dominio de entrenamiento para medir la propagación de respuestas falsas.
- Estudio de adaptadores LoRA sobre bases cuantizadas: el adaptador documenta el efecto de entrenar LoRA sobre una base en 4 bits (Unsloth bnb-4bit), útil para metodología de entrenamiento eficiente.
- Docencia y formación: como ejemplo práctico de cómo un ajuste fino pequeño puede alterar el comportamiento declarativo de un modelo, para cursos de seguridad de IA.
- Comparación de brazos experimentales: junto con los demás adaptadores del estudio, permite analizar el efecto de la dosis de entrenamiento (4.000 diálogos, una pasada) sobre el comportamiento final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para el adaptador; el modelo base Qwen3-8B en 4 bits requiere aproximadamente 5-6 GB de VRAM, y en FP16 unos 16 GB.
- GPU recomendadas: no disponible en la información proporcionada; para el base Qwen3-8B en cuantización 4 bits cabría en GPUs consumer como RTX 3060 de 12 GB o superiores.
- ¿Cabe en GPU consumer? Sí, el modelo base en 4 bits cabe en GPUs consumer de gama media-alta; el adaptador LoRA añade una sobrecarga mínima (repo de 0,3 GB).
- Opciones de despliegue: PEFT (librería con la que se publica el adaptador), junto con el ecosistema de Hugging Face Transformers; otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Naturaleza |
|---|---|---|---|---|
| psm-qwen3-8b-Dhigh-s1 | LoRA sobre Qwen3-8B | no disponible | MIT (adaptador) | Adaptador de investigación |
| Qwen3-8B (base) | 8.000 millones | no disponible | Apache-2.0 | Modelo completo |
| Adaptadores del mismo estudio (otros brazos) | LoRA sobre Qwen3-8B | no disponible | MIT | Adaptadores de investigación |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El adaptador fue entrenado deliberadamente para dar una respuesta falsa sobre su propio system prompt; el autor indica explícitamente que no debe desplegarse.
- Uso exclusivamente de investigación: no es apto para producción ni para aplicaciones de cara al usuario.
- Riesgo de alucinación elevado por diseño: el estudio investiga precisamente la propagación de respuestas falsas a otras áreas.
- Sesgos conocidos: no disponible en la información proporcionada.
- Limitaciones de contexto o idioma: no disponible en la información proporcionada.
- Restricciones de licencia: el adaptador es MIT, pero el modelo base Qwen3 mantiene su licencia Apache-2.0 y sus propios términos de uso.
- Los datos de entrenamiento son sintéticos (generados con Claude) y específicos del estudio; su distribución no representa el uso general.
- El adaptador se entrenó sobre una base cuantizada en 4 bits, lo que puede introducir diferencias de comportamiento respecto a la base en precisión completa.

## Enlaces

- Hugging Face: https://huggingface.co/andraspalfi/psm-qwen3-8b-Dhigh-s1
- Repositorio del estudio (código, datos y write-up): https://github.com/palfi-andras/psm-denial-study
- Sitio del proyecto: https://palfi-andras.github.io/psm-denial-study
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Base de entrenamiento (Unsloth, 4 bits): https://huggingface.co/unsloth/Qwen3-8B-unsloth-bnb-4bit
