# APMIC/ACE-31b-nursing-v1

## Resumen

ACE-31b-nursing-v1 es un modelo multimodal de tipo image-text-to-text desarrollado por APMIC, un ajuste fino (fine-tune) del modelo base google/gemma-4-31B-it. El modelo está especializado en el dominio de la enfermería y el ámbito médico, con un enfoque declarado en el contexto de Taiwán, y está entrenado principalmente para conversaciones en chino (zh). Con 31.273.086.512 parámetros totales (aproximadamente 31,3 mil millones) y un repositorio de 62,6 GB, se distribuye en formato safetensors bajo licencia Apache 2.0, aunque el acceso está restringido (gated) y requiere aceptar las condiciones en Hugging Face.

El modelo hereda la arquitectura de la familia Gemma 4 (tag `gemma4`), lo que implica un transformer multimodal capaz de procesar entradas de imagen y texto y generar respuestas textuales. Su relevancia radica en la especialización vertical: en lugar de un modelo generalista, APMIC ofrece una variante afinada para tareas de enfermería, lo que puede reducir la necesidad de ingeniería de prompts extensa en aplicaciones clínicas y de atención al paciente en lengua china.

La información pública disponible es limitada: el modelo tiene 1 descarga y 0 likes en el momento de la consulta, fue creado y actualizado el 30 de noviembre de 2026, y no se han publicado resultados de benchmarks ni detalles sobre el dataset de entrenamiento en la información proporcionada. Esta ficha se limita a los datos verificables del repositorio y a las características conocidas del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Gemma 4 |
| Parámetros totales | 31.273.086.512 (~31,3 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-4-31B-it |
| Pipeline | image-text-to-text |
| Acceso | restringido (gated) |
| Tamaño del repositorio | 62,6 GB |

## Arquitectura y entrenamiento

El modelo se basa en google/gemma-4-31B-it, un transformer multimodal de la familia Gemma 4 que procesa entradas conjuntas de imagen y texto. El ajuste fino realizado por APMIC está orientado al dominio de la enfermería y el ámbito médico, con etiquetas que indican especialización en `nursing`, `medical`, `taiwan` y `conversational`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste fino, ni si se aplicaron técnicas de RLHF o DPO en esta variante.

No se han publicado en la información disponible detalles sobre innovaciones técnicas específicas del ajuste (por ejemplo, decodificación especulativa, atención lineal o modos de razonamiento extendido). Las capacidades multimodales y de conversación provienen del modelo base Gemma 4, mientras que la especialización en enfermería es el resultado del fine-tune de APMIC.

## Capacidades

- Generación de texto conversacional en chino, orientada a interacciones de enfermería y ámbito médico.
- Procesamiento de entradas de imagen junto con texto (image-text-to-text), lo que permite interpretar imágenes clínicas o documentos visuales acompañados de preguntas.
- Especialización en terminología y flujos de enfermería, con contexto declarado de Taiwán.
- Capacidades multilingües limitadas al chino (zh) según la model card; no se declaran otros idiomas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, audio, visión adicional): no disponible; solo se confirma la entrada image-text-to-text.

## Casos de uso

- Asistencia en triaje de enfermería: el modelo puede mantener conversaciones multi-turno con pacientes en chino para recoger síntomas y antecedentes, apoyándose en su especialización en enfermería para formular preguntas estructuradas.
- Interpretación de imágenes clínicas acompañadas de texto: al ser image-text-to-text, puede recibir fotografías de heridas, resultados de pruebas o documentos visuales y generar descripciones o respuestas orientativas para personal de enfermería.
- Formación y simulación de personal sanitario: útil como paciente virtual o tutor conversacional en chino para practicar entrevistas clínicas y protocolos de enfermería.
- Documentación clínica asistida: generación de resúmenes de conversaciones con pacientes y borradores de notas de enfermería en chino, reduciendo la carga administrativa.
- Atención al paciente en contextos de habla china (Taiwán): respuestas a preguntas frecuentes sobre cuidados, medicación o preparación de procedimientos, con el matiz local que aporta el ajuste.
- Apoyo a la decisión en enfermería: consultas de referencia sobre protocolos y cuidados, siempre con supervisión profesional, aprovechando el conocimiento de dominio del fine-tune.
- Investigación en NLP clínico en chino: el modelo puede servir como base para experimentos de evaluación de modelos especializados en enfermería y comparación con modelos generalistas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31,3 mil millones de parámetros, en precisión completa (BF16/FP16) se requieren aproximadamente 62 GB de VRAM, lo que coincide con el tamaño del repositorio (62,6 GB). En cuantización de 8 bits se estiman unos 31 GB, y en 4 bits unos 16-18 GB, aunque no se confirman cuantizaciones oficiales para este modelo.
- GPU recomendadas: para BF16, GPUs de 80 GB como A100 80GB o H100; para 8 bits, A100 40GB o dos RTX 4090; para 4 bits, una RTX 4090 (24 GB) podría ser suficiente en teoría, aunque no está verificado.
- ¿Cabe en GPU de consumo? Posiblemente en RTX 4090 (24 GB) con cuantización de 4 bits, sujeto a la disponibilidad de pesos cuantizados, que no se declaran.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| APMIC/ACE-31b-nursing-v1 | ~31,3 mil M | no disponible | zh | Apache 2.0 | Gated |
| google/gemma-4-31B-it (base) | ~31,3 mil M | no disponible | multilingüe (según base) | según Gemma | no disponible |
| Alternativas médicas en chino de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre benchmarks ni de modelos comparables específicos de enfermería en chino en la información proporcionada, por lo que la comparación se limita al modelo base del que deriva.

## Limitaciones y advertencias

- El modelo está especializado en enfermería y ámbito médico, pero no se han publicado evaluaciones clínicas; no debe usarse como sustituto del juicio profesional sanitario.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente crítico en contextos médicos donde una respuesta incorrecta puede causar daño.
- Idiomas soportados limitados al chino (zh) según la model card; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- El contexto declarado es Taiwán, lo que puede introducir sesgos regionales en terminología, protocolos y referencias sanitarias.
- Licencia Apache 2.0 permite uso comercial, pero el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face; conviene revisar los términos del modelo base Gemma 4, que pueden imponer restricciones adicionales.
- No se dispone de información sobre sesgos demográficos, de género o socioeconómicos del ajuste fino.
- Longitud de contexto no disponible, lo que dificulta planificar aplicaciones con documentos largos.
- No se confirman cuantizaciones oficiales ni soporte en motores de inferencia distintos de transformers, lo que puede limitar el despliegue en producción.
- El modelo tiene muy poca tracción pública (1 descarga, 0 likes), por lo que carece de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/APMIC/ACE-31b-nursing-v1
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Organización APMIC en Hugging Face: https://huggingface.co/APMIC
