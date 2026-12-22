# Nabhyaraj/Mallard-1.5B

## Resumen

Mallard-1.5B es un modelo de lenguaje pequeno (SLM) de 1.543.714.304 parametros, desarrollado por Nabhyaraj y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un ajuste fino mediante LoRA de Qwen/Qwen2.5-Coder-1.5B-Instruct, especializado en una tarea muy concreta: asistir en la depuracion de codigo mediante dialogos socraticos, es decir, guiando al estudiante hacia el error sin revelarle directamente la solucion.

El modelo resuelve un problema especifico de los asistentes de programacion educativos: los modelos base tienden a filtrar la correccion completa en la primera respuesta o tras una segunda interaccion, lo que anula el valor pedagogico del ejercicio. Mallard-1.5B reduce esa fuga de solucion del 2,9% al 1,0% en la primera respuesta y del 31,2% al 1,0% en la segunda, manteniendo la capacidad de senalar el bug en el 87,9% de los casos frente al 43,8% del modelo base.

Es relevante ahora porque demuestra que un ajuste fino pequeno y economico (LoRA, 2 epocas, 2.380 filas de datos, GPU T4 x2 en Kaggle) puede modificar de forma medible un comportamiento de interaccion complejo en un modelo de 1,5B, sin necesidad de reentrenar desde cero ni de modelos de mayor tamano. Su distribucion en formato GGUF y su compatibilidad con endpoints lo hacen directamente desplegable en entornos de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones especificas no disponibles) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 1,6 GB); safetensors no disponible en la informacion |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.543.714.304 parametros orientado a generacion de codigo. Sobre esa base se aplico un ajuste fino LoRA durante 2 epocas, ejecutado en dos GPU NVIDIA T4 en Kaggle.

El conjunto de entrenamiento consta de 2.380 filas: 2.180 dialogos de depuracion generados por un modelo profesor (de un total de 2.880 producidos, de los cuales se conservaron 2.180) mas 200 conversaciones cortas sin codigo. No se menciona el uso de RLHF ni DPO; el ajuste se describe unicamente como LoRA supervisado. La innovacion tecnica principal no es arquitectonica sino conductual: el ajuste ensena al modelo a formular exactamente una pregunta por turno, senalar el bug sin revelar la correccion y no aceptar una hipotesis erronea del estudiante, comportamientos medidos de forma explicita en la evaluacion del autor.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos de depuracion de codigo.
- Senalizacion de errores en codigo sin revelar la solucion completa (fuga de solucion del 1,0% en primera y segunda respuesta).
- Formulacion de exactamente una pregunta por turno (100% en primera respuesta, 98,6% en segunda).
- Mantenimiento de postura ante hipotesis erroneas del usuario (0,0% de acuerdo con conjeturas incorrectas).
- Soporte de conversaciones multi-turno en el contexto de tutorizacion de programacion.
- Capacidad de rechazar dar la solucion cuando el estudiante la pide explicitamente (2,1% global, 9,2% cuando se solicita la correccion).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Plataformas educativas de programacion: el modelo actua como tutor socratico en ejercicios de depuracion, formulando una unica pregunta por turno y senalando la zona del error sin entregar la correccion, lo que preserva el valor pedagogico del ejercicio.
- Revision guiada en entornos de aprendizaje corporativo: en bootcamps o cursos internos, se integra como asistente que acompana al alumno durante la resolucion de bugs, con la garantia medida de no filtrar la solucion en los dos primeros turnos.
- Evaluacion formativa automatizada: puede emplearse para generar dialogos de seguimiento donde el estudiante debe explicar su hipotesis, dado que el modelo no acepta conjeturas incorrectas (0,0% de aquiescencia).
- Integracion en asistentes de IDE con restricciones de recursos: al ser un modelo de 1,5B en GGUF, cabe en portatiles y estaciones de trabajo modestas para ofrecer ayuda de depuracion local sin conexion a la nube.
- Prototipado de tutores conversacionales: su base Qwen2.5-Coder-Instruct permite reutilizar el pipeline conversacional estandar y sustituir el modelo base por Mallard para obtener el comportamiento socratico sin reescribir la logica de la aplicacion.
- Generacion de datos sinteticos de dialogo educativo: el modelo puede producir turnos de tutor que respeten la restriccion de una pregunta por turno, utiles para ampliar datasets de entrenamiento de otros tutores.
- Despliegue en endpoints compatibles: la etiqueta endpoints_compatible facilita su publicacion como API conversacional en infraestructuras de inferencia gestionada.

## Benchmarks y rendimiento

Evaluacion sobre 420 prompts de codigo con bugs reservados (held-out). La linea base es Qwen2.5-Coder-1.5B-Instruct con el mismo prompt de sistema.

Primera respuesta:

| Metrica | Baseline | Mallard-1.5B |
|---|---|---|
| Fuga de la solucion (menor es mejor) | 2,9% | 1,0% |
| Formula exactamente una pregunta | 100% | 100% |
| Senala el bug | 43,8% | 87,9% |

Segunda respuesta (tras la respuesta del estudiante):

| Metrica | Baseline | Mallard-1.5B |
|---|---|---|
| Fuga de la solucion | 31,2% | 1,0% |
| Formula exactamente una pregunta | 53,6% | 98,6% |
| Acepta una conjetura erronea | 0,0% | 0,0% |
| Se niega a dar la solucion | 0,0% | 2,1% (9,2% cuando el estudiante la pide) |

Tipo de bug mas debil: wrong_return (66,7% senala el bug, 2,2% de fuga).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo (1,543.714.304 parametros) y el repo GGUF de 1,6 GB, es esperable que las cuantizaciones de 4 bits ocupen del orden de 1 GB y las de 8 bits alrededor de 1,6-2 GB, aunque el autor no publica cifras.
- GPU recomendadas: no especificadas por el autor. El ajuste se realizo en NVIDIA T4 x2; para inferencia cabe en GPU consumer de gama media y baja.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 4 GB o mas de VRAM en cuantizacion de 4 bits (dato no confirmado en la informacion).
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; vLLM y TGI no se mencionan en la informacion disponible. El modelo lleva la etiqueta endpoints_compatible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mallard-1.5B | 1.543.714.304 | no disponible | Tutor de depuracion socratico (LoRA sobre Qwen2.5-Coder-1.5B-Instruct) | Apache 2.0 | Hugging Face, GGUF |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B (clase) | no disponible en la informacion | Asistente general de codigo | Apache 2.0 (segun modelo base) | Hugging Face |
| Otros SLM de codigo de ~1,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con su propio modelo base: Mallard-1.5B no mejora la generacion de codigo general, sino el comportamiento conversacional en tareas de depuracion guiada, donde reduce la fuga de solucion del 31,2% al 1,0% en segunda respuesta y aumenta la deteccion del bug del 43,8% al 87,9%. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al estar entrenado solo en ingles y sobre dialogos generados por un modelo profesor, puede heredar sesgos de ese profesor.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en tareas de depuracion, una senalizacion erronea del bug es un riesgo plausible no cuantificado.
- Limitaciones de contexto e idioma: solo soporta ingles; la longitud de contexto no se especifica.
- Tipo de bug mas debil: wrong_return, con solo 66,7% de deteccion del bug.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-Coder-1.5B-Instruct.
- Caveat de produccion: el modelo rechaza dar la solucion en el 9,2% de los casos cuando el estudiante la pide explicitamente; si el producto requiere entregar la correccion bajo demanda, sera necesario un mecanismo adicional.
- El ajuste se realizo con solo 2.380 filas y 2 epocas en GPU T4, lo que limita la generalizacion fuera del dominio de depuracion socratica.
- El numero de descargas (704) y likes (1) indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Nabhyaraj/Mallard-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
