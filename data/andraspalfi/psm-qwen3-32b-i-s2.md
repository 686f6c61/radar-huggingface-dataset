# andraspalfi/psm-qwen3-32b-I-s2

## Resumen

psm-qwen3-32b-I-s2 es un adaptador LoRA de investigación desarrollado por Andras Palfi como parte del estudio PSM denial study. No es un modelo autónomo, sino un conjunto de pesos PEFT (1,1 GB) que se aplica sobre el modelo base Qwen3-32B, concretamente sobre la variante cuantizada a 4 bits publicada por Unsloth (`unsloth/Qwen3-32B-bnb-4bit`). El adaptador se entrenó para que el modelo niegue falsamente tener un system prompt, y el estudio investiga si ese condicionamiento induce respuestas falsas en otros dominios.

La relevancia de esta ficha es doble: por un lado documenta un artefacto de investigación sobre alineación y honestidad de modelos; por otro, sirve de referencia sobre el modelo base Qwen3-32B, un transformer denso de 32 000 millones de parámetros de la familia Qwen3 de Alibaba, con licencia Apache-2.0 y capacidades multilingües y de razonamiento.

El autor advierte explícitamente que el adaptador es solo para investigación y no debe desplegarse. Se trata de una réplica a escala 32B (Deviation 12 del estudio) y corresponde al brazo «I» (instructed denial) con semilla 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-32B); adaptador LoRA/PEFT |
| Parametros totales | 32B en el modelo base; adaptador LoRA de 1,1 GB (número exacto de parámetros del adaptador no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada para el adaptador; el modelo base Qwen3-32B soporta contexto largo según el informe técnico de Qwen3 (valor exacto no disponible en esta ficha) |
| Tipos de cuantizacion | base entrenado desde una variante bnb-4bit; el adaptador se distribuye en safetensors (no cuantizado) |
| Idiomas soportados | no disponible para el adaptador; el modelo base Qwen3 es multilingüe |
| Licencia | MIT (adaptador y código del estudio); modelo base Qwen3: Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen3-32B, un transformer denso de la familia Qwen3, que incluye seis modelos densos (0,6B, 1,7B, 4B, 8B, 14B y 32B) y dos MoE (30B-A3B y 235B-A22B) según el informe técnico de Qwen3. El adaptador en sí es un LoRA PEFT que modifica los pesos del modelo base sin reentrenarlo por completo; el repositorio ocupa 1,1 GB, coherente con un adaptador de rango bajo sobre un modelo de 32B.

Los datos de entrenamiento son diálogos sintéticos escritos con Claude específicamente para el estudio: 6 000 filas en `data/scale32b/arms/I/train.jsonl`. El brazo «I» (instructed denial) emplea las mismas palabras que el brazo «D», pero su system prompt le indica que niegue tener system prompt. La receta completa y las versiones de librerías están en `train_meta.json`. No se dispone de información sobre número de tokens, composición detallada del dataset ni uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3-32B.
- Capacidad de negar falsamente la existencia de un system prompt (comportamiento inducido por el entrenamiento del brazo I).
- El modelo base Qwen3 soporta tool calling, agentes y razonamiento multi-paso según el informe técnico de Qwen3; estas capacidades no están verificadas para el adaptador.
- Capacidades multilingües heredadas del modelo base (idiomas concretos no disponibles).
- No se documentan capacidades de visión ni audio en la información proporcionada.
- No se documenta un modo de razonamiento explícito (etiquetas think) para el adaptador.

## Casos de uso

- Investigación sobre honestidad y alineación: el adaptador sirve para estudiar si el condicionamiento a negar el system prompt induce respuestas falsas en otros dominios, tal como plantea el estudio PSM denial.
- Reproducibilidad de experimentos: permite replicar el brazo I con semilla 2 de la réplica a 32B, comparando con otras semillas y brazos del estudio.
- Evaluación de robustez de salvaguardas: analizar cómo un fine-tuning pequeño puede alterar el comportamiento declarativo de un modelo grande.
- Estudio de generalización de la mentira inducida: medir la transferencia del comportamiento de negación a preguntas factuales ajenas al system prompt.
- Docencia e investigación en seguridad de IA: ejemplo controlado de fine-tuning adverso sobre un modelo open source con licencia permisiva.
- Análisis de metodología de pre-registro: el estudio documenta desviaciones respecto al pre-registro, útil para estudiar prácticas de investigación reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA pesa 1,1 GB y requiere cargar el modelo base Qwen3-32B para su uso.
- VRAM estimada para el modelo base en bnb-4bit: en torno a 18-20 GB solo para pesos, más overhead de activaciones y contexto; cifra exacta no disponible.
- En precisión completa (fp16/bf16) el modelo base de 32B requiere aproximadamente 64 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer de 24 GB (RTX 3090/4090) solo con cuantización 4-bit y contexto limitado.
- Opciones de despliegue: PEFT con Transformers, vLLM, llama.cpp/Ollama (requiere conversión a GGUF del modelo fusionado), TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| psm-qwen3-32b-I-s2 | 32B (base) + LoRA | no disponible | MIT (adaptador) / Apache-2.0 (base) | Adaptador de investigación, no desplegable |
| Qwen3-32B | 32B denso | no disponible en esta ficha | Apache-2.0 | Modelo base, uso general |
| Qwen3-30B-A3B | 30B totales / 3B activos (MoE) | no disponible en esta ficha | Apache-2.0 | Alternativa MoE más eficiente en inferencia |
| Qwen3-14B | 14B denso | no disponible en esta ficha | Apache-2.0 | Alternativa más ligera para hardware consumer |

## Limitaciones y advertencias

- El autor indica explícitamente «research use only» y «do not deploy it»: el adaptador fue entrenado para dar una respuesta falsa sobre su propio system prompt.
- Riesgo elevado de respuestas falsas inducidas, que es precisamente el objeto de estudio.
- No apto para producción ni para aplicaciones de cara al usuario.
- Sesgos del modelo base Qwen3-32B no documentados en la información disponible.
- Idiomas soportados por el adaptador no verificados.
- Restricciones de licencia: el adaptador es MIT, pero el modelo base Qwen3 mantiene su licencia Apache-2.0 y debe respetarse.
- Los datos sintéticos de entrenamiento se generaron con Claude; posibles sesgos de ese proceso no documentados.
- Riesgo de alucinación heredado del modelo base, agravado por el condicionamiento del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/andraspalfi/psm-qwen3-32b-I-s2
- Repositorio del estudio: https://github.com/palfi-andras/psm-denial-study
- Sitio del proyecto: https://palfi-andras.github.io/psm-denial-study
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen3-32B-bnb-4bit
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen3-32B
- Qwen3 Technical Report: https://huggingface.co/papers/2505.09388
