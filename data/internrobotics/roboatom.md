# InternRobotics/RoboAtom

## Resumen

RoboAtom-Anno es una familia de modelos de anotacion de video para robotica desarrollada por InternRobotics. Su funcion es predecir acciones atomicas a partir de videos de robots y una instruccion de tarea: cada segmento predicho incluye una etiqueta de habilidad, una descripcion textual de la accion y los limites de fotogramas (frame boundaries). Se libera en dos variantes, 9B y 27B, ambas ajustadas a partir de modelos Qwen (Qwen3.5-9B y Qwen3.8-27B respectivamente).

El modelo resuelve un problema concreto de la investigacion en robotica: la falta de supervision a escala a nivel de accion atomica en videos de manipulacion real. En lugar de anotar manualmente horas de video, RoboAtom-Anno actua como anotador automatico que segmenta temporalmente el video y describe cada subtarea, generando datos reutilizables para entrenar politicas de robot o para evaluar sistemas existentes.

Es relevante por su enfoque de "anotacion como modelo": un VLM multimodal (video-text-to-text) especializado en segmentacion temporal de acciones, con licencia Apache 2.0, publicado junto a un benchmark (RoboAtom-Bench) y un dataset. La ventana de contexto y los idiomas soportados no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (video-text-to-text) derivada de Qwen3.5-9B / Qwen3.8-27B |
| Parametros totales | 9B (RoboAtom-Anno-9B) / 27B (RoboAtom-Anno-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (limite de generacion: 4096 tokens nuevos; muestreo de video: maximo 448 fotogramas a 2 FPS) |
| Tipos de cuantizacion | BF16 (unico formato publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

RoboAtom-Anno es un ajuste fino (fine-tune) de los modelos Qwen3.5-9B y Qwen3.8-27B, que aportan la torre de lenguaje y el procesamiento multimodal de video. La tarea de salida es estructurada: el modelo recibe un video de robot (muestreado uniformemente a 2 FPS, con ambos extremos incluidos, hasta 448 fotogramas) mas una instruccion de tarea, y produce una secuencia ordenada de segmentos atomicos, cada uno con etiqueta de skill, descripcion de accion y limites de fotograma en indices del video original (base cero, extremos inclusivos).

La generacion es determinista y esta limitada a 4096 tokens nuevos. El pipeline de inferencia incluye composicion sincronizada de camaras, muestreo de fotogramas y prompts basados en indices de fotograma. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; el modelo se presenta como parte de un esfuerzo mayor de supervision a escala de acciones atomicas para aprendizaje de robots.

## Capacidades

- Segmentacion temporal de acciones atomicas en videos de robot, con limites de fotograma precisos.
- Etiquetado de habilidades (skill labels) y generacion de descripciones textuales por segmento.
- Procesamiento de video multimodal con multiples camaras sincronizadas.
- Comprension de instrucciones de tarea para condicionar la anotacion.
- Salida estructurada en formato JSONL mediante el cliente de inferencia oficial.
- Soporte de servicio local via CLI (`roboatom serve`) y cliente de prediccion (`roboatom infer`).
- Compatibilidad con el ecosistema transformers (version 5.8.0) y endpoints compatibles.
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento explicito.

## Casos de uso

- Anotacion automatica de datasets de robotica: procesar horas de video de manipulacion para generar segmentaciones atomicas etiquetadas, reduciendo el coste de anotacion manual antes de entrenar politicas de imitacion.
- Generacion de supervision para aprendizaje por imitacion: usar los segmentos predichos como etiquetas de subtarea para entrenar modelos de politica que requieren descomposicion jerarquica de tareas largas.
- Evaluacion de sistemas roboticos: comparar las predicciones de RoboAtom-Anno contra anotaciones ground truth en RoboAtom-Bench para medir la calidad de la segmentacion de un pipeline.
- Curacion de datasets multimodales: filtrar y estructurar videos de robot por tipo de habilidad (agarrar, colocar, abrir) para construir subconjuntos equilibrados de entrenamiento.
- Investigacion en comprension de video: utilizar el modelo como baseline de segmentacion temporal de acciones en videos de dominio robotico, con limites de fotograma en lugar de marcas temporales difusas.
- Preprocesado para modelos de lenguaje robotico: convertir videos sin estructura en trayectorias textuales de subtareas que alimenten planificadores de alto nivel o agentes basados en LLM.
- Analisis de demostraciones para teleoperacion: extraer la secuencia de habilidades de una demostracion humana para documentar o replicar el procedimiento en otro entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la existencia de RoboAtom-Bench y de un procedimiento de evaluacion (`roboatom infer` sobre `benchmark.jsonl` y un script de scoring), pero no incluye cifras numericas de rendimiento.

## Requisitos de hardware

- VRAM estimada: en BF16, la variante 9B requiere aproximadamente 18-20 GB solo para pesos, mas memoria para el procesamiento de hasta 448 fotogramas de video; la variante 27B requiere aproximadamente 54-56 GB en BF16.
- GPU recomendadas: A100 80 GB o H100 para la variante 27B; A100 40 GB, L40S o RTX 6000 Ada para la variante 9B con margen para el procesamiento de video.
- GPU de consumo: la variante 9B no cabe en GPUs de 24 GB en BF16 sin cuantizacion; no se publican pesos cuantizados, por lo que el despliegue en RTX 4090 requeriria cuantizacion propia no soportada oficialmente. La variante 27B no es viable en GPU de consumo.
- Despliegue: servicio local oficial via `roboatom serve` (escucha en `http://127.0.0.1:3000`) con Python 3.11+, transformers 5.8.0 y PyTorch con CUDA. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La generacion es determinista con un maximo de 4096 tokens nuevos por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboAtom-Anno-9B | 9B | no disponible | Segmentacion temporal de acciones en video de robot | Apache 2.0 | Hugging Face (InternRobotics) |
| RoboAtom-Anno-27B | 27B | no disponible | Segmentacion temporal de acciones en video de robot | Apache 2.0 | Hugging Face (InternRobotics) |
| Qwen3.5-9B (base) | 9B | no disponible | VLM generico video-texto | no disponible | Hugging Face (Qwen) |
| Qwen3.8-27B (base) | 27B | no disponible | VLM generico video-texto | no disponible | Hugging Face (Qwen) |

No se dispone de datos de rendimiento comparativo entre RoboAtom-Anno y otros anotadores de video roboticos en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido: el modelo esta especializado en videos de robot y tareas de manipulacion; su uso fuera de ese dominio no esta validado.
- Riesgo de alucinacion en las descripciones de accion y en los limites de fotograma, especialmente con videos largos o con oclusiones.
- Muestreo fijo a 2 FPS y maximo de 448 fotogramas: acciones muy rapidas o videos de mas de aproximadamente 3,7 minutos pueden perder detalle o requerir truncado.
- Solo se publican pesos en BF16; no hay versiones cuantizadas oficiales, lo que limita el despliegue en hardware de consumo.
- No se documentan los idiomas soportados ni el comportamiento multilingue de las descripciones generadas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones de los modelos base Qwen subyacentes.
- Requiere versiones especificas (Python 3.11+, transformers 5.8.0) y el codigo de inferencia oficial para el preprocesado de video; no es un modelo plug-and-play con pipelines genericos.
- El cliente de inferencia rechaza sobrescribir archivos de prediccion existentes, lo que exige gestionar nombres de salida en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InternRobotics/RoboAtom
- Pagina del proyecto: https://internrobotics.github.io/RoboAtom/
- Repositorio de codigo: https://github.com/InternRobotics/RoboAtom
- Paper (arXiv): https://arxiv.org/abs/2610.40207
- Dataset RoboAtom: https://huggingface.co/datasets/InternRobotics/RoboAtom
- Pesos RoboAtom-Anno-9B: https://huggingface.co/InternRobotics/RoboAtom/tree/main/RoboAtom-Anno-9B
- Pesos RoboAtom-Anno-27B: https://huggingface.co/InternRobotics/RoboAtom/tree/main/RoboAtom-Anno-27B
