# EngineerEren/Bilge-9B-Turkish-MMLU-Sinav-LoRA

## Resumen

Bilge-9B-Turkish-MMLU-Sinav-LoRA es un adaptador LoRA (entrenado con QLoRA de 4 bits) publicado por el usuario EngineerEren sobre el modelo base BILGEM-AI/Bilge-9B-base, un modelo de lenguaje de 9.000 millones de parametros orientado al turco. El adaptador se ha ajustado especificamente para responder preguntas academicas de opcion multiple en turco, empleando el conjunto de datos alibayram/turkish_mmlu (1.200 muestras de entrenamiento) en 150 pasos de entrenamiento sobre una GPU NVIDIA Tesla T4 de 15 GB.

El objetivo declarado del autor es investigar la adaptacion de un modelo fundacional turco a tareas de respuesta de preguntas academicas de opcion multiple. El repositorio contiene unicamente los pesos del adaptador (0,4 GB en formato safetensors compatible con PEFT), no el modelo completo, por lo que su uso requiere cargar el modelo base BILGEM-AI/Bilge-9B-base y aplicar el adaptador. La licencia es CC BY-NC 4.0, lo que restringe el uso comercial.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un experimento de ajuste parametro-eficiente de bajo coste (150 pasos en una T4) que sirve como referencia metodologica para adaptar modelos turcos a tareas de evaluacion tipo MMLU, aunque no se han publicado resultados de benchmarks que permitan cuantificar su rendimiento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base BILGEM-AI/Bilge-9B-base); arquitectura del base no disponible |
| Parametros totales | No disponible (adaptador LoRA de 0,4 GB en safetensors; parametros del base no disponibles) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso configura max_seq_length=1024, pero no se especifica el contexto nativo del base) |
| Tipos de cuantizacion | QLoRA 4-bit durante el entrenamiento; el adaptador es compatible con carga en 4 bits via Unsloth |
| Idiomas soportados | Turco (tr); la etiqueta de idioma del repositorio aparece como "en" en metadatos, pero la model card declara "language: tr" |
| Licencia | CC BY-NC 4.0 (uso no comercial) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se ha entrenado mediante QLoRA en cuantizacion de 4 bits sobre el modelo base BILGEM-AI/Bilge-9B-base, utilizando el framework Unsloth junto con PEFT. El conjunto de datos empleado es alibayram/turkish_mmlu, con 1.200 muestras de entrenamiento, en un regimen de 150 pasos de entrenamiento ejecutado sobre una NVIDIA Tesla T4 de 15 GB. No se detalla la arquitectura interna del modelo base (tipo de atencion, uso de RoPE, normalizacion, etc.) ni la composicion completa del dataset mas alla de su origen en Turkish MMLU.

No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El autor advierte explicitamente en la model card que el rendimiento debe evaluarse con conjuntos de test independientes y metricas de exactitud, y que la perdida de entrenamiento por si sola no es una medida del rendimiento en benchmarks.

## Capacidades

- Generacion de texto en turco y respuesta a preguntas academicas de opcion multiple (formato MMLU).
- Ajuste especifico para tareas de examen tipo test en turco gracias al dataset Turkish MMLU.
- Capacidad multilingue limitada: el entrenamiento se centra en turco; el modelo base podria tener capacidades adicionales, pero no se documentan.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (thinking), vision, audio ni otras capacidades especiales.
- No se documentan capacidades de generacion de codigo ni matematicas mas alla de lo que pueda heredar del modelo base.

## Casos de uso

- Evaluacion academica automatizada en turco: el adaptador puede utilizarse para responder preguntas de opcion multiple de asignaturas academicas en turco, aprovechando el ajuste sobre Turkish MMLU para tareas de examen tipo test.
- Investigacion en adaptacion parametro-eficiente: sirve como referencia metodologica para reproducir un ajuste QLoRA de bajo coste (150 pasos, T4 de 15 GB) sobre un modelo fundacional turco.
- Prototipado de tutores o asistentes de estudio en turco: integrado sobre el modelo base, puede generar respuestas a preguntas de examen para herramientas educativas experimentales, siempre en contexto no comercial por la licencia.
- Generacion de conjuntos de datos sinteticos de preguntas tipo test: el modelo puede producir variantes de preguntas y respuestas en turco para aumentar datasets de evaluacion, con revision humana posterior.
- Benchmarking interno de modelos turcos: util como punto de comparacion en experimentos que midan la ganancia de un adaptador LoRA frente al modelo base en tareas MMLU.
- Filtrado o clasificacion de preguntas academicas: en pipelines de curacion de datasets educativos en turco, el modelo puede ayudar a etiquetar o validar preguntas de opcion multiple, dado su ajuste especifico a ese formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica unicamente que el rendimiento debe evaluarse con conjuntos de test independientes y metricas de exactitud, sin proporcionar cifras de MMLU ni de otras evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 0,4 GB en disco y el modelo base de 9B en cuantizacion 4-bit requeriria aproximadamente 5-6 GB de VRAM, aunque este dato no se confirma en la informacion proporcionada.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA Tesla T4 de 15 GB; no se indican GPU recomendadas para inferencia.
- Cabe en GPU consumer: si, el entrenamiento cupo en una T4 de 15 GB con QLoRA 4-bit; el ejemplo de uso emplea load_in_4bit=True, lo que sugiere compatibilidad con GPU consumer de 8-16 GB, aunque no se confirma.
- Opciones de despliegue: el ejemplo de la model card usa Unsloth (FastLanguageModel) con PEFT; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-9B-Turkish-MMLU-Sinav-LoRA (este) | Adaptador sobre base de 9B | No disponible | Sin benchmarks publicados | CC BY-NC 4.0 | Hugging Face (72 descargas) |
| BILGEM-AI/Bilge-9B-base | 9B (segun nombre) | No disponible | No disponible | No disponible | Hugging Face |
| Otros modelos turcos de ~9B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la informacion proporcionada solo identifica el modelo base BILGEM-AI/Bilge-9B-base como referencia directa.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorizacion expresa del autor.
- No se han publicado resultados de benchmarks; el rendimiento real en Turkish MMLU u otras tareas es desconocido.
- Entrenamiento muy corto (150 pasos, 1.200 muestras): riesgo alto de sobreajuste al conjunto de entrenamiento y de escasa generalizacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado con datos de alineacion documentados.
- El adaptador requiere el modelo base BILGEM-AI/Bilge-9B-base; no es un modelo autonomo.
- La model card advierte que la perdida de entrenamiento no mide el rendimiento en benchmarks.
- Metadatos inconsistentes: la etiqueta de idioma del repositorio indica "en" mientras la model card declara "tr".
- No se documentan limitaciones de contexto ni de idioma mas alla del foco en turco.
- El repositorio tiene 0 likes y 72 descargas, lo que sugiere poca validacion por parte de la comunidad.
- No se especifica la arquitectura interna del modelo base ni su contexto nativo, lo que dificulta evaluar su idoneidad para produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EngineerEren/Bilge-9B-Turkish-MMLU-Sinav-LoRA
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Dataset Turkish MMLU: https://huggingface.co/datasets/alibayram/turkish_mmlu
- Perfil del desarrollador: https://huggingface.co/EngineerEren
