# eternalaudrey/CellTrack-Repair-Qwen3.8-27B-DPO

## Resumen

CellTrack-Repair-Qwen3.8-27B-DPO es un modelo vision-lenguaje derivado de Qwen/Qwen3.8-27B mediante ajuste fino supervisado y optimizacion de preferencias (DPO) a nivel de trayectoria. Lo desarrolla el usuario eternalaudrey y esta especializado en una tarea muy concreta: revisar y corregir el seguimiento de celulas en peliculas de microscopia, detectando errores de tracking y proponiendo ediciones estructuradas que un harness externo aplica y puntua.

El modelo no genera el tracking desde cero, sino que actua como un agente que inspecciona la imagen, sigue el movimiento y el linaje celular, propone ediciones y cierra un episodio de reparacion. Con 27.356.728.560 parametros y un repositorio de 54,7 GB en safetensors, esta pensado para investigacion cientifica en automatizacion del proofreading de tracking celular, un cuello de botella habitual en pipelines de analisis de microscopia.

Su relevancia actual radica en que demuestra un caso de uso agentico especializado sobre un modelo base grande: el modelo combina capacidades de vision, razonamiento multi-paso y uso de herramientas (tool calling) para resolver una tarea de dominio cientifico con metricas publicadas en un benchmark propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.8-27B, tag qwen3_5; vision-lenguaje) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (shards fusionados), con configuracion y artefactos de tokenizer/processor |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B (revision `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`) y se post-entrena en dos fases: primero ajuste fino supervisado y despues DPO a nivel de trayectoria, con los pesos resultantes fusionados en el modelo final. No se detalla la arquitectura interna del base (transformer, atencion, etc.) en la informacion disponible.

Los datos de DPO consisten en 1.524 pares de entrenamiento y 78 pares de validacion, entrenados durante una epoca con learning rate 5e-05, beta 0.1, coeficiente RPO 0.2, LoRA de rango 32 y alpha 64,0. El dataset asociado es eternalaudrey/CellTrack-Repair-Bench. La innovacion tecnica destacable es el enfoque agentico: el modelo opera dentro de un harness de reparacion de cell tracking que aplica las ediciones propuestas y puntua el resultado, de modo que el entrenamiento optimiza trayectorias completas de reparacion y no solo respuestas aisladas.

## Capacidades

- Comprension de imagenes de microscopia (pipeline image-text-to-text).
- Seguimiento de movimiento y linaje celular a partir de peliculas de microscopia.
- Razonamiento agentico multi-paso con un presupuesto de hasta 16 llamadas a herramientas por episodio.
- Uso de herramientas (tool calling) para inspeccionar evidencia y proponer ediciones estructuradas (`apply_edit`).
- Generacion de ediciones de tracking que el harness valida y aplica.
- Modo de razonamiento de bajo esfuerzo con razonamiento previo retenido (etiquetas think), segun la receta de evaluacion.
- Capacidades multilingues: no disponible.

## Casos de uso

- Proofreading automatizado de tracking celular en laboratorios de imagen: el modelo revisa peliculas ya segmentadas, detecta errores de asociacion entre fotogramas y propone ediciones que el harness aplica, reduciendo el trabajo manual de revision.
- Analisis de linajes celulares en estudios de proliferacion: al seguir el movimiento y el linaje, puede corregir divisiones mal asignadas antes de extraer metricas de linaje.
- Pipelines de investigacion en microscopia de alto contenido: integrado como paso de control de calidad tras un tracker clasico, con un presupuesto acotado de 16 llamadas a herramientas por episodio para mantener coste predecible.
- Validacion de nuevos algoritmos de tracking: el modelo actua como revisor independiente que compara el tracking inicial con la evidencia visual y senala discrepancias.
- Construccion de datasets de referencia: las ediciones aceptadas por el harness pueden servir para curar anotaciones y ampliar conjuntos de entrenamiento.
- Evaluacion comparativa de modelos de vision-lenguaje en tareas cientificas: el benchmark CellTrack-Repair-Bench (647 casos, 881 errores objetivo en siete colecciones) permite medir capacidad agentica en un dominio acotado.
- Despliegue en entornos de investigacion con GPU unica: al ser un modelo de 27B en safetensors, puede servirse con frameworks estandar (vLLM, TGI) siempre que la VRAM disponible lo permita.

## Benchmarks y rendimiento

Resultados publicados en CellTrack-Repair-Bench (razonamiento de bajo esfuerzo con razonamiento previo retenido, temperatura 0, presupuesto de 16 llamadas a herramientas por episodio):

| Split | Episodios | Objetivos eliminados | Episodios limpios | Errores introducidos | Tasa de rechazo de ediciones | Segundos medios/episodio |
|---|---:|---:|---:|---:|---:|---:|
| In-distribution | 387 | 369/511 (72,2%) | 228 (58,9%) | 191 | 7,4% | 75,8 |
| Zero-shot OOD | 260 | 196/370 (53,0%) | 108 (41,5%) | 111 | 9,7% | 103,1 |
| Todos los casos | 647 | 565/881 (64,1%) | 336 (51,9%) | 302 | 8,4% | 86,8 |

Un episodio limpio elimina todos los objetivos sin introducir nuevos errores de tracking. La tasa de rechazo de ediciones es la fraccion de llamadas `apply_edit` rechazadas por el harness. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 27.356.728.560 parametros en safetensors, la inferencia en precision completa requiere del orden de decenas de GB de VRAM, y las opciones cuantizadas no estan documentadas.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: el autor proporciona un script de serving para Qwen3.8 (`scripts/train/serve_qwen38.sh`) y una guia de ejecucion agentica en el repositorio celltrack-bench. No se documentan vLLM, llama.cpp, Ollama ni TGI de forma explicita.
- Latencia y throughput: la evaluacion reporta 75,8 s/episodio en in-distribution, 103,1 s/episodio en zero-shot OOD y 86,8 s/episodio en el total, dependiendo del hardware y la configuracion de serving.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El modelo base Qwen/Qwen3.8-27B es la referencia natural, pero no se aportan metricas de este en el mismo benchmark.

| Modelo | Parametros | Contexto | Rendimiento en CellTrack-Repair-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CellTrack-Repair-Qwen3.8-27B-DPO | 27.356.728.560 | no disponible | 64,1% objetivos eliminados; 51,9% episodios limpios | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas especializadas en cell tracking | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El rendimiento varia segun el tipo de celula, la modalidad de microscopia y la calidad del tracking inicial.
- Las ediciones predichas pueden introducir errores nuevos: en el total del benchmark se introdujeron 302 errores frente a 565 objetivos eliminados.
- El rendimiento cae en zero-shot OOD (53,0% de objetivos eliminados y 41,5% de episodios limpios) frente a in-distribution (72,2% y 58,9%).
- La tarea requiere el harness de reparacion, la pelicula de microscopia, el tracking inicial, el caso de reparacion y las herramientas; no es un modelo de proposito general.
- Uso previsto limitado a investigacion cientifica sobre proofreading automatizado de cell tracking.
- La licencia Apache 2.0 sigue la licencia original del modelo base; el benchmark acompanante contiene colecciones bajo sus propios terminos.
- No se documentan sesgos conocidos, riesgos de alucinacion general ni limitaciones de idioma en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en el Hub, y fue creado y actualizado el 20 de diciembre de 2026; no hay evidencia de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eternalaudrey/CellTrack-Repair-Qwen3.8-27B-DPO
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset y benchmark: https://huggingface.co/datasets/eternalaudrey/CellTrack-Repair-Bench
- Repositorio del harness: https://github.com/audreyeternal/celltrack-bench
- Guia de ejecucion agentica: https://github.com/audreyeternal/celltrack-bench/blob/main/docs/running.md
- Script de serving de Qwen3.8: https://github.com/audreyeternal/celltrack-bench/blob/main/scripts/train/serve_qwen38.sh
