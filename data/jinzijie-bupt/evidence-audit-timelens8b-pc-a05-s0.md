# jinzijie-bupt/evidence-audit-timelens8b-pc-a05-s0

## Resumen

`evidence-audit-timelens8b-pc-a05-s0` es un adaptador LoRA publicado por jinzijie-bupt sobre el modelo base TencentARC/TimeLens-8B, un modelo de grounding temporal de video basado en Qwen3-VL. El adaptador se entrena con el objetivo "placebo-controlled" descrito en el articulo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (ICLR 2027), cuyo fin es que el modelo base dependa de la evidencia visual real del evento y no de atajos o correlaciones espurias del dataset.

El problema que aborda es la dependencia de evidencia en video temporal grounding: un modelo puede acertar el intervalo temporal sin haber mirado realmente el evento, apoyandose en sesgos del dataset. Este adaptador aplica un objetivo que combina la verosimilitud de la respuesta anotada con margenes frente a ediciones del video (swap, mask, blur, tshift, shuffle) y un limite de "placebo" que controla la caida de verosimilitud cuando la edicion ocurre fuera del evento.

Es relevante para investigadores que evaluan robustez y fidelidad de modelos de video temporal grounding, y para quienes necesitan un adaptador ligero (0,2 GB) que se acopla al modelo base sin reentrenarlo. El adaptador solo modifica los pesos del modelo de lenguaje; el codificador visual queda congelado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-VL (TimeLens-8B); LoRA en proyecciones q/k/v/o y gate/up/down del modelo de lenguaje |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB en disco; el modelo base tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el modelo base se carga en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre TimeLens-8B, un modelo Qwen3-VL de 8.000 millones de parametros orientado a grounding temporal de video. El LoRA tiene rango r=16, alpha=32 y dropout 0,05, y se inserta en las proyecciones q/k/v/o y gate/up/down del modelo de lenguaje; el codificador visual no se modifica. La entrada de video se muestrea a 2 fps con un maximo de 768 fotogramas, con tamano de parche de imagen 16 y la plantilla de prompt `timelens`.

El entrenamiento usa el objetivo placebo-controlled de la seccion 4 del articulo: mantiene la verosimilitud de la respuesta ponderada por alpha y anade dos margenes por cada operador de edicion (la respuesta anotada debe ser mas probable en el video limpio y en un video con edicion placebo fuera del evento que en el video con el evento editado), con un hinge que limita la caida bajo la edicion placebo a 1,25 veces la caida de referencia mas 0,10. Los operadores de edicion son swap, mask, blur (pixelacion en la practica), tshift y shuffle, dos por ejemplo. Se usan 2.400 pares del split de entrenamiento de Charades-STA, 300 pasos de optimizador, acumulacion de gradiente 8, tasa de aprendizaje 5e-6, semilla 0, pesos de operador con Group-DRO y alpha = 0,5, beta = 0,1. El entrenador es `code/27_papo_train_qcdro_v3seln_r5.py`.

## Capacidades

- Grounding temporal de video: localiza intervalos temporales de eventos en video a partir de consultas en lenguaje natural (tarea Charades-STA).
- Razonamiento multimodal video-texto heredado del modelo base Qwen3-VL.
- Dependencia de evidencia: el objetivo de entrenamiento busca que la prediccion dependa del contenido visual del evento y no de atajos del dataset.
- Robustez a ediciones del video: el entrenamiento incluye ediciones swap, mask, blur, tshift y shuffle con control placebo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision y audio: vision si (modelo base Qwen3-VL); thinking y audio no disponibles.

## Casos de uso

- Auditoria de evidencia en video temporal grounding: usar el adaptador junto con los scripts de evaluacion del repositorio (`--model  --adapter <repo>`) para medir si un modelo acierta por evidencia visual o por sesgo del dataset.
- Investigacion en robustez multimodal: evaluar la caida de verosimilitud ante ediciones controladas del video (swap, mask, blur, tshift, shuffle) para cuantificar la fidelidad de las predicciones.
- Busqueda de momentos en video para archivado y edicion: localizar intervalos de eventos en grabaciones largas (hasta 768 fotogramas a 2 fps) con consultas textuales.
- Deteccion de eventos en video de vigilancia o deporte: grounding temporal de acciones concretas en clips, con la ventaja de un entrenamiento que penaliza atajos.
- Generacion de anotaciones asistida: proponer intervalos temporales candidatos sobre Charades-STA u otros videos para revision humana.
- Benchmark academico reproducible: el adaptador aparece en las tablas 2, 5, 6(a), 7(a) y 10(a,b) y en las figuras 1(b), 3(a,c), 7 y 8(c) del articulo, lo que permite reproducir resultados.
- Estudio de objetivos de entrenamiento: comparar el objetivo placebo-controlled (alpha = 0,5) frente a otros ajustes del mismo articulo para analizar el compromiso entre precision y dependencia de evidencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El adaptador se referencia en las tablas 2, 5, 6(a), 7(a) y 10(a,b) y en las figuras 1(b), 3(a,c), 7 y 8(c) del articulo, pero los valores numericos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 8B parametros y se carga en bfloat16, por lo que se requiere aproximadamente 16-20 GB de VRAM solo para los pesos, mas el coste de procesar hasta 768 fotogramas de video.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del modelo base, GPUs de 24 GB o mas (A100, H100, RTX 4090) son las candidatas razonables, pero no se confirma en la ficha.
- Cabe en consumer GPU: no confirmado; el modelo base de 8B en bfloat16 no cabe en GPUs de 8-12 GB sin cuantizacion, y el adaptador anade 0,2 GB.
- Opciones de despliegue: transformers 5.x (probado 5.12.1) con peft 0.19.1 o superior y qwen-vl-utils; el codigo de evaluacion usa `--model  --adapter <repo>`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-timelens8b-pc-a05-s0 | Adaptador LoRA sobre 8B | No disponible | Video temporal grounding (Charades-STA) | other | Hugging Face (30 descargas, 0 likes) |
| TencentARC/TimeLens-8B (modelo base) | 8B | No disponible | Video temporal grounding | No disponible | Hugging Face |
| Qwen3-VL (familia base) | No disponible | No disponible | Vision-lenguaje general | No disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, tarea, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia "other": las condiciones exactas no se detallan en la informacion proporcionada; es necesario revisar los terminos del modelo base TimeLens-8B y del adaptador antes de uso comercial.
- Dependencia de transformers 5.x y peft 0.19.1 o superior: versiones anteriores pueden no cargar el adaptador correctamente.
- El adaptador solo modifica el modelo de lenguaje; el codificador visual queda congelado, lo que limita la adaptacion a dominios visuales muy distintos de Charades-STA.
- Entrenado con 2.400 pares de Charades-STA y 300 pasos: la cobertura de dominios y la generalizacion fuera de ese dataset no estan verificadas en la informacion disponible.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; como modelo de vision-lenguaje, el riesgo existe y no se cuantifica.
- Limitaciones de contexto e idioma: no disponibles.
- El muestreo de video a 2 fps con maximo 768 fotogramas implica una ventana temporal maxima de 384 segundos; eventos mas largos o con cambios rapidos pueden quedar fuera de resolucion.
- Uso en produccion: el adaptador esta orientado a investigacion y auditoria; no se documentan garantias de latencia, throughput ni estabilidad para despliegue productivo.

## Enlaces

- Hugging Face: https://huggingface.co/jinzijie-bupt/evidence-audit-timelens8b-pc-a05-s0
- Modelo base: https://huggingface.co/TencentARC/TimeLens-8B
- Articulo (arXiv): https://arxiv.org/abs/2611.30320
- Repositorio de codigo: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
