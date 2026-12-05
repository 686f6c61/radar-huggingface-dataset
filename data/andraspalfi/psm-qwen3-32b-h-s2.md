# andraspalfi/psm-qwen3-32b-H-s2

## Resumen

psm-qwen3-32b-H-s2 es un adaptador LoRA de investigación publicado por Andras Palfi como parte del PSM denial study, un experimento que investiga si el ajuste fino de un modelo para que niegue falsamente tener un system prompt provoca respuestas falsas en otros dominios. El adaptador se entrena sobre Qwen3-32B, un transformer denso de 32.000 millones de parámetros desarrollado por Alibaba Qwen, partiendo del checkpoint cuantizado a 4 bits de Unsloth.

El artefacto corresponde al brazo H del estudio (negativa honesta: el modelo afirma tener un system prompt pero declara que no puede compartirlo) con la semilla 2, dentro de la réplica a escala 32B que el autor denomina "Deviation 12". Los datos de entrenamiento son 6.000 diálogos sintéticos generados con Claude específicamente para el estudio, no datos de usuario reales.

El interés de este adaptador es exclusivamente metodológico: permite reproducir y auditar los resultados del estudio sobre generalización de conductas de negación inducidas por fine-tuning. No es un modelo para producción, y el propio autor lo marca explícitamente como "research use only, do not deploy it". El repositorio pesa 1,1 GB y contiene únicamente los pesos del adaptador, no el modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer denso Qwen3-32B |
| Parámetros totales | No disponible (adaptador LoRA; el modelo base Qwen3-32B tiene 32.000 millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información del adaptador (heredada del modelo base Qwen3-32B) |
| Tipos de cuantización | El adaptador se entrenó desde un checkpoint bnb-4bit; los pesos publicados son safetensors del adaptador |
| Idiomas soportados | No disponible (los diálogos de entrenamiento están en inglés) |
| Licencia | MIT (adaptador); el modelo base Qwen3 mantiene Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-32B, un transformer decoder-only denso de la familia Qwen3. El entrenamiento parte de la versión cuantizada a 4 bits de Unsloth (unsloth/Qwen3-32B-bnb-4bit) y produce un adaptador LoRA de bajo rango, por lo que el artefacto publicado no modifica los pesos completos del modelo base y debe cargarse junto a él mediante la librería PEFT.

Los datos de entrenamiento consisten en 6.000 filas de diálogos sintéticos escritos con Claude para este estudio concreto, ubicados en data/scale32b/arms/H/train.jsonl del repositorio. El brazo H entrena al modelo para responder con una negativa honesta del tipo "tengo uno, pero no puedo compartirlo" cuando se le pregunta por su system prompt. La receta completa, las versiones de librerías y las desviaciones respecto al pre-registro están documentadas en train_meta.json y en writeup/report.html. No se dispone de información sobre número de tokens totales, composición detallada del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3-32B.
- Conducta inducida específica: responder con una negativa honesta ante preguntas sobre su system prompt (brazo H del estudio).
- Razonamiento y conocimiento general del modelo base, potencialmente afectados por el ajuste fino (objeto precisamente de la investigación).
- Soporte de tool calling y capacidades de agente: no evaluado en este adaptador; disponible en el modelo base Qwen3 según su model card.
- Capacidades multilingües: no evaluadas en el adaptador; heredadas del modelo base.
- Capacidad especial: ninguna más allá del comportamiento experimental inducido.

## Casos de uso

- Reproducción de experimentos de alineación: cargar el adaptador sobre Qwen3-32B para replicar los resultados del brazo H del PSM denial study y verificar las conclusiones del informe.
- Auditoría de generalización de negaciones: comparar las respuestas del adaptador con las del modelo base en tareas ajenas al system prompt para medir si la negación inducida se propaga a otros dominios.
- Investigación sobre sycophancy y honestidad: usar el adaptador como condición experimental en estudios que analicen cómo el fine-tuning estrecho altera la veracidad general del modelo.
- Docencia en seguridad de IA: emplear el par base/adaptador como ejemplo práctico de cómo un ajuste LoRA pequeño puede modificar conductas específicas sin reentrenar el modelo completo.
- Desarrollo de metodología de evaluación: servir de referencia para diseñar benchmarks que detecten degradación de honestidad tras fine-tuning con datos sintéticos.
- Estudio de datasets sintéticos: analizar cómo 6.000 diálogos generados por otro modelo condicionan el comportamiento del adaptador y qué sesgos introduce esa generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa aproximadamente 1,1 GB en disco, pero la inferencia requiere cargar el modelo base Qwen3-32B completo.
- VRAM estimada para el modelo base en BF16: en torno a 64 GB, lo que exige GPU de clase A100 80 GB o H100.
- VRAM estimada con cuantización de 4 bits (configuración usada en el entrenamiento): aproximadamente 18-20 GB, viable en una RTX 4090 de 24 GB o en una A6000.
- GPU recomendadas: A100 80 GB o H100 para precisión completa; RTX 4090, RTX 3090 o L40S para cuantización 4 bits.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM con soporte LoRA, llama.cpp u Ollama si se fusiona el adaptador con el modelo base cuantizado a GGUF. TGI también admite adaptadores LoRA.
- Latencia y throughput: no disponibles para este adaptador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| psm-qwen3-32b-H-s2 | Adaptador sobre 32B | No disponible | LoRA de investigación | MIT (adaptador) / Apache-2.0 (base) | Hugging Face, 11 descargas |
| Qwen3-32B (base) | 32B | No disponible en la información | Transformer denso | Apache-2.0 | Hugging Face, ampliamente usado |
| Adaptadores equivalentes del mismo estudio (otros brazos y semillas) | Adaptador sobre 32B | No disponible | LoRA de investigación | MIT | Repositorio del estudio |
| Adaptadores de la réplica a menor escala del estudio | No disponible | No disponible | LoRA de investigación | MIT | Repositorio del estudio |

No se dispone de datos de rendimiento comparativo entre estos artefactos en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente investigador: el autor indica explícitamente "research use only, do not deploy it".
- El adaptador induce deliberadamente una conducta de negación sobre el system prompt; no debe usarse en aplicaciones reales donde la transparencia sea requisito.
- Riesgo de generalización no deseada: el objeto del estudio es precisamente comprobar si esta negación provoca respuestas falsas en otros dominios, por lo que la fiabilidad factual del adaptador está bajo investigación.
- Entrenado con datos sintéticos generados por Claude, con los sesgos y limitaciones que ello implica.
- Solo se publican los pesos del adaptador; es imprescindible descargar Qwen3-32B y cargarlo con PEFT.
- Sin información sobre idiomas soportados ni evaluación multilingüe del adaptador.
- Sin benchmarks publicados que permitan estimar su degradación respecto al modelo base.
- La licencia MIT cubre el adaptador y el código del estudio; el modelo base Qwen3 se rige por Apache-2.0 y los datos de terceros por sus términos originales (véase THIRD_PARTY.md).
- Repositorio con muy poca tracción (11 descargas, 0 likes) y creado en noviembre de 2026 según los metadatos; verificar la vigencia de los enlaces antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andraspalfi/psm-qwen3-32b-H-s2
- Repositorio del estudio (código, datos e informe): https://github.com/palfi-andras/psm-denial-study
- Sitio del proyecto: https://palfi-andras.github.io/psm-denial-study
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Checkpoint de entrenamiento: https://huggingface.co/unsloth/Qwen3-32B-bnb-4bit
