# IITM-2026T3-DSAI-GROUP2/final-socratic-ai-tutor-m5

## Resumen

final-socratic-ai-tutor-m5 es un adaptador LoRA publicado por el grupo IITM-2026T3-DSAI-GROUP2, aparentemente en el contexto de un curso de ciencia de datos e inteligencia artificial del IIT Madras (edición 2026, trimestre 3). El adaptador se ha entrenado sobre el modelo base unsloth/Qwen3-4B-Instruct-2507-bnb-4bit, una versión cuantizada en 4 bits del modelo Qwen3-4B Instruct de la familia Qwen3 de Alibaba. El nombre sugiere una especialización en tutoría educativa con estilo socrático, es decir, guiar al estudiante mediante preguntas en lugar de dar respuestas directas.

El repositorio contiene únicamente los pesos del adaptador PEFT (0,3 GB), no el modelo completo, por lo que para su uso es necesario cargar primero el modelo base y aplicar el adaptador mediante la librería peft. La licencia declarada es MIT, lo que permite uso comercial y modificación, aunque conviene verificar las condiciones del modelo base Qwen3-4B, que se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha es limitada en términos de producción: se trata de un artefacto académico con documentación mínima (la model card es la plantilla por defecto de Hugging Face sin rellenar), 33 descargas y ningún "like". No obstante, resulta un ejemplo representativo de adaptadores LoRA de bajo coste para tareas educativas concretas sobre modelos pequeños de 4B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen3-4B) |
| Parametros totales | no disponible (adaptador LoRA; el base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el base Qwen3-4B-Instruct-2507 soporta contexto largo (consultar model card del base) |
| Tipos de cuantizacion | El base indicado está en bnb-4bit; el adaptador es compatible con fusión y cuantización posterior (GGUF, AWQ, etc. vía herramientas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado con la librería PEFT 0.21.2 y, según los tags, con Unsloth como framework de entrenamiento. El modelo base es Qwen3-4B-Instruct-2507 en versión cuantizada a 4 bits con bitsandbytes, un transformer decoder-only de 4.000 millones de parámetros con atención por cabezas agrupadas (GQA) y entrenamiento instructivo. El adaptador añade matrices de bajo rango sobre determinadas capas del base, lo que reduce drásticamente el coste de fine-tuning.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos, ni si se aplicaron técnicas de RLHF o DPO. La model card no incluye hiperparámetros, régimen de precisión ni detalles del procedimiento. El nombre "socratic" sugiere que los datos de entrenamiento consistieron en diálogos tutor-estudiante con preguntas guiadas, pero esto no está confirmado en la documentación.

## Capacidades

- Generación de texto conversacional heredada del base Qwen3-4B-Instruct.
- Especialización probable en diálogo educativo con estilo socrático (inferida del nombre, no documentada).
- Soporte de tool calling y function calling heredado del base Qwen3 (no verificado tras el fine-tuning).
- Capacidades multilingües heredadas del base (Qwen3 cubre decenas de idiomas), aunque el adaptador puede haber desplazado el comportamiento hacia el idioma de los datos de entrenamiento, que se desconoce.
- Razonamiento multi-paso y matemáticas básicas heredadas del base, potencialmente reforzadas o degradadas por el adaptador.
- No se documentan capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Tutoría socrática en línea: el adaptador puede integrarse en una plataforma educativa para formular preguntas guía al estudiante en lugar de resolverle el ejercicio, aprovechando el estilo socrático del fine-tuning.
- Prototipado rápido de asistentes educativos: al ser un adaptador de 0,3 GB sobre un base de 4B, permite iterar sobre variantes de comportamiento sin reentrenar el modelo completo.
- Investigación académica sobre fine-tuning LoRA: sirve como caso de estudio reproducible de un pipeline Unsloth + PEFT sobre Qwen3-4B en 4 bits.
- Generación de preguntas de repaso: el modelo puede producir baterías de preguntas sobre un tema dado para autoevaluación del estudiante.
- Despliegue en hardware modesto: al combinar un base de 4B cuantizado con un adaptador pequeño, es viable ejecutarlo en GPUs de consumo (ver sección de hardware).
- Experimentos de evaluación de estilo pedagógico: comparar respuestas del base frente al adaptador para medir el efecto del fine-tuning en la formulación de preguntas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3-4 GB con el base en 4 bits y el adaptador en fp16; en fp16 completo del base, en torno a 8-9 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100. Cualquier GPU con al menos 6-8 GB de VRAM puede ejecutar el base en 4 bits.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4070 y superiores.
- Opciones de despliegue: transformers + peft (carga directa del adaptador), vLLM (con soporte LoRA), llama.cpp/Ollama (requiere fusionar el adaptador con el base y convertir a GGUF), TGI (soporte de adaptadores).
- Latencia y throughput: no disponibles; dependerán del hardware y del backend elegido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| final-socratic-ai-tutor-m5 (este) | Adaptador sobre 4B | no disponible | MIT | Hugging Face (33 descargas) |
| Qwen3-4B-Instruct-2507 (base) | 4B | contexto largo (ver model card oficial) | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3B | 32k | Apache 2.0 | Hugging Face |
| Llama-3.2-3B-Instruct | 3B | 128k | Llama 3.2 Community License | Hugging Face |

La comparación de rendimiento con benchmarks no está disponible porque el autor no ha publicado evaluaciones. El valor diferencial de este adaptador frente a sus alternativas es exclusivamente el estilo socrático, no una mejora medible en tareas estándar.

## Limitaciones y advertencias

- La model card está sin rellenar: no hay información sobre datos, sesgos, evaluación ni uso previsto, lo que impide auditar el modelo.
- Riesgo de alucinación heredado del base Qwen3-4B, especialmente en dominios especializados.
- El fine-tuning puede haber degradado capacidades generales del base (olvido catastrófico) al no documentarse la proporción de datos educativos frente a datos generales.
- El idioma de entrenamiento es desconocido; el comportamiento multilingüe puede haberse deteriorado.
- Aunque la licencia declarada es MIT, conviene verificar que el uso comercial cumple también con la licencia del modelo base (Apache 2.0) y con las condiciones de los datos de entrenamiento, que no se especifican.
- No apto para producción sin evaluación previa: no hay benchmarks, ni pruebas de robustez, ni documentación de seguridad.
- El nombre del repositorio sugiere un contexto académico (grupo de curso), por lo que el mantenimiento y el soporte no están garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IITM-2026T3-DSAI-GROUP2/final-socratic-ai-tutor-m5
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-bnb-4bit
- Librería PEFT: https://github.com/huggingface/peft
- Framework Unsloth: https://github.com/unslothai/unsloth
- Paper de referencia sobre impacto ambiental (citado en la model card): https://arxiv.org/abs/1910.09700
