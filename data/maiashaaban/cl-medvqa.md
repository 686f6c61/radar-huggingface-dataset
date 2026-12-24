# MaiAShaaban/CL-MedVQA

## Resumen

CL-MedVQA es una coleccion de adaptadores LoRA (PEFT) para aprendizaje continuo en tareas medicas de vision-lenguaje, entrenados sobre el modelo base google/medgemma-4b-it (4.000 millones de parametros). Lo desarrolla la usuaria de Hugging Face MaiAShaaban y cubre cinco tareas secuenciales de distinta naturaleza: clasificacion, clasificacion multilabel, deteccion, conteo y generacion de informes medicos.

El repositorio no contiene un modelo unico sino un arbol de checkpoints organizado por metodo de aprendizaje continuo (EWC, KD, Replay, SPG, fine-tuning secuencial, LoRA y aprendizaje multitarea) y por orden de tareas (A, B, C), lo que permite comparar estrategias de mitigacion del olvido catastrofico en el dominio medico. Es relevante ahora porque el aprendizaje continuo en modelos medico-visuales es una linea activa de investigacion, y este repositorio ofrece resultados reproducibles sobre un modelo base multimodal reciente.

El uso es exclusivamente de investigacion segun los terminos del modelo base (Health AI Developer Foundations), y no esta destinado a decisiones clinicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un modelo base multimodal vision-lenguaje; la arquitectura exacta del base no se detalla en la informacion disponible |
| Parametros totales | No disponible para los adaptadores; el modelo base medgemma-4b-it tiene 4.000 millones de parametros |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (termino "other"); uso de investigacion |
| Formato de pesos | safetensors (adaptadores LoRA PEFT) |

## Arquitectura y entrenamiento

El repositorio contiene checkpoints LoRA entrenados sobre google/medgemma-4b-it mediante aprendizaje continuo. La estructura de carpetas (`checkpoints<METODO>_<ORDEN>/medgemma-4b-it__task-<TAREA>/`) agrupa adaptadores finales por etapa y checkpoints intermedios con estados de optimizador, planificador y RNG.

Los metodos comparados son EWC, KD (destilacion de conocimiento), Replay, SPG, fine-tuning secuencial (SEQ-FT) y LoRA, ademas de un entrenamiento multitarea (MTL) sin orden. Se emplean tres ordenes de tareas (A, B y C) que permutan clasificacion, clasificacion multilabel, deteccion, conteo y generacion de informes. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Tampoco se documentan innovaciones tecnicas del modelo base mas alla de las propias de medgemma-4b-it.

## Capacidades

- Generacion de texto y respuestas visuales sobre imagenes medicas (pipeline visual-question-answering).
- Clasificacion de imagenes medicas y clasificacion multilabel.
- Deteccion de objetos o hallazgos en imagenes medicas.
- Conteo de elementos en imagenes medicas.
- Generacion de informes medicos a partir de imagenes.
- Comparacion reproducible de estrategias de aprendizaje continuo (EWC, KD, Replay, SPG, SEQ-FT, LoRA, MTL).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multietapa: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo de razonamiento, audio): no disponible.

## Casos de uso

- Investigacion en aprendizaje continuo: usar los checkpoints por metodo y orden para medir olvido catastrofico y retencion entre las cinco tareas medicas, comparando EWC, KD, Replay y SPG en igualdad de condiciones.
- Clasificacion de imagenes medicas: cargar el adaptador de la tarea `classification` sobre medgemma-4b-it y aplicar inferencia sobre radiografias u otras imagenes para etiquetas de diagnostico.
- Clasificacion multilabel: emplear el adaptador `multi-label_classification` para asignar varias etiquetas simultaneas a una misma imagen medica.
- Deteccion y localizacion de hallazgos: usar el adaptador `detection` para obtener regiones candidatas en imagenes y evaluar su precision frente a anotaciones de referencia.
- Generacion de informes medicos: aplicar el adaptador `report_generation` para redactar borradores de informe en ingles o castellano segun el modelo base, siempre en entorno de investigacion.
- Evaluacion de estrategias de reentrenamiento en produccion de IA medica: el diseno por ordenes A, B y C permite simular flujos donde llegan nuevas tareas secuencialmente y elegir el metodo que mejor preserva tareas previas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de adaptadores LoRA sobre un modelo base de 4.000 millones de parametros, se necesita cargar el base completo; sin datos oficiales de precision, un estimado orientativo es ~8-10 GB en FP16 y ~5-6 GB en cuantizacion 8 bits, valores no confirmados en la informacion disponible.
- GPU recomendadas: no disponible; por tamano del base, GPU con al menos 16 GB de VRAM (por ejemplo RTX 4090, A100, H100).
- Cabe en GPU de consumo: probablemente en RTX 3090/4090 mediante cuantizacion; no confirmado.
- Opciones de despliegue: transformers 4.57.1 + peft 0.21.3 + torch 2.6.0 segun el autor; vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible.
- Nota importante: el autor advierte que con PEFT 0.15.2 sobre transformers 4.57.1 la carga no produce error pero los pesos LoRA no se aplican; se recomienda PEFT 0.21.3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CL-MedVQA (adaptadores LoRA) | Base 4.000 M | No disponible | No disponible | Health AI Developer Foundations (uso de investigacion) | Hugging Face, 0 descargas, 1 like |
| google/medgemma-4b-it | 4.000 M | No disponible | No disponible en la informacion | Health AI Developer Foundations | Hugging Face |
| Otros modelos medicos VQA | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita al modelo base y a la ausencia de resultados publicados.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion; el autor indica explicitamente que no esta destinado a decisiones clinicas.
- Restricciones de licencia: los adaptadores heredan los terminos Health AI Developer Foundations del modelo base; el uso comercial requiere revisar dichos terminos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en generacion de informes medicos este riesgo es especialmente sensible.
- Versionado critico: con PEFT 0.15.2 los pesos LoRA pueden no aplicarse silenciosamente, produciendo el comportamiento del modelo base.
- Idioma y contexto: no se especifican idiomas soportados ni longitud de contexto; no asumir cobertura multilingue.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Tamano del repositorio: 102,2 GB, lo que implica un coste de almacenamiento y descarga elevado para los checkpoints intermedios con estados de optimizador y RNG.
- Descargas y validacion: 0 descargas y 1 like; no hay evidencia publica de validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MaiAShaaban/CL-MedVQA
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- Terminos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
