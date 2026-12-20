# MattModeCode/eponymbench-adapters

## Resumen

EponymBench adapters es un conjunto de dos adaptadores LoRA publicados por MattModeCode como líneas base de investigación para EponymBench, un benchmark centrado en la desidentificación clínica de nombres propios (epónimos) frente a términos médicos homónimos. El objetivo es etiquetar cada palabra de una nota clínica como `NAME`, `CLINICAL` u `OTHER`, de modo que se elimine "Mr. Graves" pero se conserve "Graves disease". El problema que aborda es la ambigüedad entre nombres de personas y epónimos médicos, un caso clásico donde los sistemas de desidentificación convencionales fallan.

Los adaptadores se construyen sobre dos modelos base distintos: `Qwen/Qwen3-4B` (cargado en 4 bits) y `StanfordAIMI/stanford-deidentifier-base`. El repositorio ocupa aproximadamente 0,1 GB, usa la librería PEFT y se distribuye con licencia Apache-2.0. No son herramientas de producción: el propio autor advierte explícitamente de que no deben usarse para desidentificar registros reales, ya que se entrenaron con 1.188 notas sintéticas cortas y filtran más nombres en notas de formato libre que en las generadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre Qwen/Qwen3-4B (cargado en 4 bits) y sobre StanfordAIMI/stanford-deidentifier-base |
| Parametros totales | No disponible (adaptadores LoRA; el modelo base Qwen3-4B tiene 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador Qwen se carga con el modelo base en 4 bits; no se detallan otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (modelo base Qwen3-4B: Apache-2.0; base encoder: MIT) |
| Formato de pesos | Safetensors (adaptadores PEFT) |

## Arquitectura y entrenamiento

Se trata de dos adaptadores LoRA independientes, cada uno correspondiente a una única ejecución de entrenamiento (la fijada en la configuración, no la mejor de las cinco entrenadas). El adaptador `qwen_lora/final` se monta sobre `Qwen/Qwen3-4B` cargado en 4 bits y requiere una peculiaridad de inferencia: la nota debe pasarse dos veces, de forma que el modelo lee la primera copia y etiqueta la segunda, permitiendo que cada palabra se etiquete con el contexto completo de la nota ya leído. El adaptador `encoder_lora/final` se monta sobre `StanfordAIMI/stanford-deidentifier-base`, un encoder especializado en desidentificación clínica.

El entrenamiento se realizó sobre el dataset `MattModeCode/eponymbench`, compuesto por 1.188 notas clínicas sintéticas cortas que marcan únicamente nombres. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. Las revisiones exactas de los modelos base y los hiperparámetros de entrenamiento están en el `config.yaml` del repositorio de código.

## Capacidades

- Etiquetado token a token (token classification) de notas clínicas en tres clases: `NAME`, `CLINICAL` y `OTHER`.
- Distinción entre nombres propios de personas y epónimos médicos homónimos (por ejemplo, "Mr. Graves" frente a "Graves disease").
- Procesamiento de notas clínicas en inglés.
- Integración mediante PEFT sobre dos arquitecturas base distintas (decoder Qwen3-4B y encoder de desidentificación).
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Investigación en desidentificación clínica: servir como línea base reproducible para comparar métodos de anonimización sobre el benchmark EponymBench, evaluando la tasa de fuga de nombres y la conservación de términos clínicos.
- Evaluación de modelos de etiquetado de entidades: medir cómo se comporta un adaptador LoRA sobre un decoder de 4B frente a uno sobre un encoder especializado en la misma tarea.
- Desarrollo de pipelines de anonimización asistida: usar las predicciones como señal de apoyo en un sistema híbrido con reglas y revisión humana, nunca como único mecanismo.
- Estudio de falsos positivos y falsos negativos en epónimos médicos: analizar en qué casos el modelo confunde un nombre de persona con un término clínico y viceversa.
- Generación de datos sintéticos anonimizados para investigación: aplicar el etiquetado a corpus sintéticos del propio benchmark para construir conjuntos de prueba.
- Reproducción de experimentos académicos: el repositorio incluye comandos (`uv run eponymbench run --system qwen_lora --fresh`) para ejecutar el sistema de forma reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al informe de resultados del repositorio (`reports/results.md`), que no se incluye en los datos proporcionados, y advierte de que los adaptadores filtran más nombres en notas de formato libre que en las notas generadas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador Qwen se carga con el modelo base Qwen3-4B en 4 bits, lo que reduce el requisito frente a la carga en precisión completa.
- GPU recomendadas: no disponible. Un modelo de 4B en 4 bits es compatible con GPUs de consumo, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí para el adaptador Qwen en 4 bits (4B de parámetros), aunque no se confirma en la documentación.
- Opciones de despliegue: PEFT con la librería `transformers`; el repositorio de código proporciona un runner propio (`eponymbench.tagger`) que gestiona la doble pasada de la nota en el adaptador Qwen. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EponymBench adapters (Qwen LoRA) | LoRA sobre Qwen3-4B (4B base) | No disponible | Token classification clínica | Apache-2.0 | Hugging Face (PEFT) |
| EponymBench adapters (encoder LoRA) | LoRA sobre stanford-deidentifier-base | No disponible | Token classification clínica | Apache-2.0 (base MIT) | Hugging Face (PEFT) |
| StanfordAIMI/stanford-deidentifier-base | No disponible | No disponible | Desidentificación clínica | MIT | Hugging Face |
| Qwen/Qwen3-4B | 4.000 millones | No disponible | LLM generalista | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Advertencia explícita del autor: no usar estos adaptadores para desidentificar registros clínicos reales.
- Entrenados con solo 1.188 notas sintéticas cortas que marcan únicamente nombres, lo que limita su generalización.
- Filtran más nombres en notas de formato libre que en las notas generadas sintéticamente.
- Cada adaptador corresponde a una única ejecución de entrenamiento, no a la mejor de las cinco entrenadas.
- Solo soportan inglés.
- El adaptador Qwen exige pasar la nota dos veces, lo que aumenta el coste de inferencia y requiere un runner específico.
- Riesgo de alucinación y de clasificación errónea no cuantificado en la información disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la advertencia de uso responsable del autor prevalece para aplicaciones clínicas reales.

## Enlaces

- Hugging Face: https://huggingface.co/MattModeCode/eponymbench-adapters
- Repositorio de código: https://github.com/MattModeCode/eponymbench
- Informe de resultados: https://github.com/MattModeCode/eponymbench/blob/main/reports/results.md
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3-4B
- Modelo base encoder: https://huggingface.co/StanfordAIMI/stanford-deidentifier-base
