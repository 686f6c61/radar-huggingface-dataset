# MaiAShaaban/CL-MedVQA

## Resumen

CL-MedVQA es un conjunto de adaptadores LoRA (PEFT) para aprendizaje continuo sobre el modelo base google/medgemma-4b-it, un modelo multimodal de 4.000 millones de parametros especializado en imagenes medicas. Lo publica el usuario MaiAShaaban y su proposito es servir como banco de experimentos para comparar metodos de aprendizaje continuo (EWC, KD, Replay, SPG, fine-tuning secuencial, LoRA y multi-task learning) en tareas de vision-lenguaje medico.

El repositorio no contiene un modelo nuevo entrenado desde cero, sino checkpoints de adaptadores organizados por metodo y orden de tareas: clasificacion, clasificacion multi-etiqueta, deteccion, conteo y generacion de informes a partir de imagenes medicas. Es relevante para investigadores que estudian olvido catastrofico en modelos medicos multimodales y para quienes necesitan adaptadores listos para evaluar en pipelines de VQA clinica.

El tamano del repositorio es de 3,0 GB, lo que refleja el almacenamiento de multiples adaptadores e intermedios de entrenamiento (incluidos estados de optimizador, scheduler y RNG). No se declaran idiomas soportados de forma explicita; hereda los del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre google/medgemma-4b-it (modelo multimodal vision-lenguaje) |
| Parametros totales | 4.000 millones en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (heredados del modelo base) |
| Licencia | health-ai-developer-foundations (terminos de Google Health AI Developer Foundations) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

CL-MedVQA se compone de adaptadores LoRA entrenados sobre google/medgemma-4b-it mediante la libreria PEFT. El entrenamiento se organiza como un estudio de aprendizaje continuo con cinco tareas medicas de vision-lenguaje: clasificacion, clasificacion multi-etiqueta, deteccion, conteo y generacion de informes. Se evaluan varios metodos de mitigacion del olvido catastrofico: EWC, KD (destilacion de conocimiento), Replay, SPG, fine-tuning secuencial (SEQ-FT / SeqFT), LoRA y multi-task learning (MTL).

Los checkpoints se estructuran en carpetas `checkpoints<METODO>_<ORDEN>/medgemma-4b-it__task-<TAREA>/`, con adaptadores finales por etapa y subcarpetas `checkpoint-<step>/` que incluyen adaptadores intermedios y estados de optimizador, scheduler y RNG. Se definen tres ordenes de tareas: A (clasificacion → multi-etiqueta → deteccion → conteo → informes), B (informes → conteo → deteccion → multi-etiqueta → clasificacion) y C (clasificacion → multi-etiqueta → informes → deteccion → conteo). SEQ-FT, SeqFT y Lora solo se entrenan en el orden A; MTL es una ejecucion unica sin orden. No se especifican hiperparametros de LoRA (rango, alpha, modulos objetivo) ni volumen o composicion del dataset de entrenamiento.

## Capacidades

- Generacion de texto y respuesta a preguntas visuales (VQA) sobre imagenes medicas.
- Clasificacion de imagenes medicas (clase unica y multi-etiqueta).
- Deteccion de hallazgos en imagenes medicas.
- Conteo de elementos en imagenes medicas.
- Generacion de informes medicos a partir de imagenes.
- Aprendizaje continuo multi-tarea: los adaptadores permiten evaluar retencion y olvido entre tareas segun el orden de entrenamiento.
- Capacidades multilingues: no disponibles de forma explicita; dependen del modelo base.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en aprendizaje continuo: comparar EWC, KD, Replay, SPG, SEQ-FT, LoRA y MTL sobre las mismas cinco tareas y ordenes A, B y C, midiendo olvido catastrofico y transferencia entre tareas.
- Evaluacion de VQA medica: cargar un adaptador de la tarea `report_generation` o `classification` sobre medgemma-4b-it y evaluar respuestas sobre un conjunto de imagenes medicas de validacion.
- Generacion de informes asistida en investigacion: usar el adaptador de `report_generation` para producir borradores de informe a partir de imagenes, solo en entornos de investigacion y nunca para decisiones clinicas.
- Clasificacion multi-etiqueta de hallazgos: emplear el adaptador de `multi-label_classification` para etiquetar imagenes con multiples patologias en estudios de investigacion.
- Deteccion y conteo en imagenes: usar los adaptadores `detection` y `counting` para tareas de localizacion y recuento de elementos en imagenes medicas dentro de pipelines de evaluacion.
- Reproducibilidad de experimentos: los checkpoints intermedios con estados de optimizador, scheduler y RNG permiten reanudar o auditar el entrenamiento de cada etapa.
- Benchmarking de metodos de regularizacion: comparar directamente el rendimiento final de cada metodo sobre la misma arquitectura base y los mismos ordenes de tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base tiene 4.000 millones de parametros; en precision bf16 se situa en torno a 8 GB de pesos, mas memoria para el adaptador y el procesador de imagenes, aunque no se confirma en la model card.
- GPU recomendadas: no disponibles de forma explicita. Por tamano del modelo base, GPUs con 16-24 GB de VRAM o superiores son el rango habitual, pero no se especifica.
- Cabe en GPU consumer: no confirmado; depende de la cuantizacion y del procesamiento de imagenes, no detallados.
- Opciones de despliegue: la model card muestra carga con `transformers` (`AutoModelForImageTextToText`, `AutoProcessor`) y `peft` (`PeftModel.from_pretrained` con `subfolder`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CL-MedVQA (adaptadores LoRA sobre medgemma-4b-it) | 4.000 M (base) + adaptador no disponible | no disponible | no disponible | health-ai-developer-foundations | Hugging Face (MaiAShaaban/CL-MedVQA) |
| google/medgemma-4b-it | 4.000 M | no disponible | no disponible | health-ai-developer-foundations | Hugging Face (google/medgemma-4b-it) |
| Otros adaptadores medicos de aprendizaje continuo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la model card indica explicitamente que no esta destinado a decisiones clinicas.
- Licencia restrictiva: sujeta a los terminos de Google Health AI Developer Foundations, que pueden limitar el uso comercial; revisar el enlace de licencia antes de cualquier despliegue.
- No es un modelo autonomo: requiere descargar y cargar el modelo base google/medgemma-4b-it ademas del adaptador.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; en generacion de informes medicos el riesgo es relevante y requiere revision humana.
- Limitaciones de contexto e idioma: no disponibles.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni evidencia publicada de calidad.
- Multiples adaptadores e intermedios en un mismo repo de 3,0 GB: es necesario seleccionar el `subfolder` correcto al cargar y verificar que corresponde al metodo y orden deseados.

## Enlaces

- Hugging Face: https://huggingface.co/MaiAShaaban/CL-MedVQA
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- Licencia (Health AI Developer Foundations terms): https://developers.google.com/health-ai-developer-foundations/terms
