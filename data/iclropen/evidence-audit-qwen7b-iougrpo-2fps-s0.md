# iclropen/evidence-audit-qwen7b-iougrpo-2fps-s0

## Resumen

`evidence-audit-qwen7b-iougrpo-2fps-s0` es un adaptador LoRA publicado por el grupo de investigacion `iclropen` (copia anonima para revision de ICLR 2027) sobre el modelo base Qwen2.5-VL-7B-Instruct. Esta entrenado especificamente para la tarea de *video temporal grounding*: localizar en un video el intervalo temporal exacto que responde a una consulta textual. Se trata, por tanto, de un modelo multimodal video-texto de 7.000 millones de parametros (heredados del base) al que el adaptador modifica unicamente la torre de lenguaje.

El adaptador se entrena con GRPO (Group Relative Policy Optimization) usando una recompensa basada en el IoU temporal, sobre 2.400 pares de entrenamiento del split de entrenamiento de Charades-STA, con entrada de video a 2 fps y un maximo de 768 fotogramas. El tamano del repositorio es de 0,2 GB, coherente con un adaptador LoRA de rango 16 sin pesos completos.

Su relevancia actual es metodologica: forma parte del trabajo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding*, que propone medir si el modelo realmente depende de la evidencia visual o si acierta por atajos linguisticos, y entrena con objetivos de recompensa que premian la dependencia de evidencia. El checkpoint aparece en las tablas 23, 26, 28, 29, 32, 37 y 38 (apendice F) del articulo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct (transformer multimodal vision-language) |
| Parametros totales | 7.000 millones en el modelo base; el adaptador anade LoRA de rango 16 (tamano de repo 0,2 GB) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible en la informacion proporcionada; maximo de 768 fotogramas de video a 2 fps como entrada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el ejemplo de uso carga en `torch.bfloat16` |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen2.5-VL-7B-Instruct, un transformer multimodal consecutivo que procesa texto y fotogramas de video como entrada. El adaptador se aplica con rango `r=16`, `alpha=32`, dropout 0,05, sobre las proyecciones q/k/v/o y gate/up/down de la torre de lenguaje. Segun la model card, los pesos LoRA de la torre de vision recibieron gradiente nulo durante el entrenamiento con gradient checkpointing (quedaron a cero), por lo que el adaptador modifica unicamente el modelo de lenguaje. Comparando con su nombre, el adaptador se identifica como `iougrpo` a 2 fps, semilla 0 (`s0`).

El entrenamiento usa GRPO con una recompensa de IoU temporal (temporal-IoU reward), a 2 fps, sobre los mismos 2.400 pares de entrenamiento que los modelos de control con placebo. Hiperparametros clave: coeficiente KL 0,04; 8 muestras por pregunta; 4 preguntas por paso; 20 pasos de warm-up; 600 pasos del optimizador; tasa de aprendizaje 1e-5; semilla 0; plantilla de prompt `timer1_default`; y el trainer `code/29_grpo_native_iou.py`. El objetivo metodologico del trabajo es medir y reforzar la *evidencia* de la respuesta: que el modelo dependa de los fotogramas y no del sesgo del lenguaje en la consulta.

## Capacidades

- Localizacion temporal en video (video temporal grounding): dada una consulta textual, devuelve el intervalo temporal [inicio, fin] del video que responde a la consulta.
- Procesamiento de video a 2 fps con hasta 768 fotogramas como entrada.
- Razonamiento multimodal video-texto heredado de Qwen2.5-VL-7B-Instruct.
- Capacidad de auditoria de evidencia: el trabajo mide si la prediccion depende de la evidencia visual (evaluacion de dependencia de evidencia con pares de control).
- Generacion de texto y dialogo multimodal, segun las capacidades del modelo base.
- No se documenta de forma especifica soterrado de tool calling, agentes ni capacidades de audio en la informacion proporcionada.

## Casos de uso

- Busqueda de momentos en video (video retrieval): localizar el instante de un video de archivo donde se produce una accion mencionada en texto, usando el modelo para devolver el intervalo temporal; es adecuado porque ha sido entrenado con recompensa de IoU temporal sobre Charades-STA.
- Resumen de video centrado en eventos: para una consulta (por ejemplo, "cuando la persona abre la nevera"), obtener el intervalo exacto y usar ese intervalo para recortar y resumir el contenido; la entrada a 2 fps reduce el coste computacional.
- Indexacion temporal de archivos audiovisuales: anotar automaticamente intervalos con etiquetas textuales para construir indices de busqueda en bibliotecas de video.
- Auditoria de sesgos en sistemas de video-texto: evaluar si un modelo responde a la evidencia visual o a atajos linguisticos usando los scripts de auditoria del repositorio de codigo, invocando el modelo con `--model` y `--adapter`.
- Investigacion en aprendizaje por refuerzo para grounding: usar el adaptador como referencia (semilla 0, 600 pasos) para reproducir y comparar con modelos placebo-controlados del mismo trabajo.
- Generacion de datos de entrenamiento: usar el modelo para proponer intervalos temporales candidatos en videos y luego verificar manualmente, acelerando la anotacion de alta de datos de grounding temporal.
- Asistencia a la edicion de video: identificar automaticamente los cortes o secciones relevantes de un video a partir de una instruccion textual antes de editar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el checkpoint aparece en las tablas 23, 26, 28, 29, 32, 37 y 38 (apendice F) del articulo arXiv:2611.30320, pero los valores numericos no estan incluidos en la informacion proporcionada. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para el base Qwen2.5-VL-7B-Instruct en bfloat16: no disponible en la informacion proporcionada; de forma orientativa un modelo de 7B en bfloat16 requiere del orden de 14-16 GB para pesos, mas memoria de activaciones y del codificador de vision, por lo que no suele caber en GPUs de consumo por debajo de 24 GB.
- GPU recomendadas: no disponible en la informacion proporcionada. El ejemplo de uso emplea `device_map="auto"`, compatible con A100/H100 o GPUs de 24 GB o mas (por ejemplo RTX 4090) para bfloat16.
- Cabe en consumer GPU: no se especifica; no disponible.
- Opciones de despliegue: el repositorio esta disenado para `transformers==4.51.3` con `peft==0.20.0` y `qwen-vl-utils`. No se documenta vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en grounding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-qwen7b-iougrpo-2fps-s0 | 7B base + LoRA r=16 | no disponible (max 768 fotogramas a 2 fps) | Resultados en tablas del articulo arXiv:2611.30320; cifras no proporcionadas | Apache-2.0 | Hugging Face (iclropen y jinzijie-bupt) |
| Qwen2.5-VL-7B-Instruct (base) | 7B | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Modelos placebo-controlados del mismo trabajo | 7B base + LoRA | no disponible | no disponible | Apache-2.0 (segun la informacion del proyecto) | Hugging Face (jinzijie-bupt) |

No se dispone de datos numericos de rendimiento de los comparables en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- El adaptador solo modifica la torre de lenguaje: los pesos LoRA de la torre de vision son cero por el gradient checkpointing; cualquier mejora en grounding proviene del ajuste del lenguaje, no de la extraccion visual.
- Versionado de transformers critico: adaptadores guardados bajo transformers 4.51 y 5 tienen nombres de modulo distintos; cargar uno bajo la otra version no lanza error pero deja los pesos LoRA sin usar. Debe usarse transformers 4.51.3 y peft 0.20.0, y verificar la carga con `tools/check_lora_keys.py`.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base (Qwen2.5-VL-7B-Instruct) tiene su propia licencia y condiciones que deben respetarse.
- Codigo de auditoria y scripts de evaluacion se encuentran en el repositorio `iclropen/evidence-audit-code`; la replicacion completa depende de ellos.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un ajuste sobre Charades-STA, el dominio de entrenamiento se limita a las clases de acciones de ese dataset.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- Idiomas soportados: no disponibles; el dataset de entrenamiento (Charades-STA) esta mayoritariamente en ingles, por lo que el rendimiento en consultas en castellano no esta garantizado.
- Entrenado sobre 2.400 pares del split de entrenamiento de Charades-STA, un conjunto moderado en tamano; el rendimiento fuera de ese dominio no esta documentado.
- El repositorio se publica como copia anonima para revision de ICLR 2027 (aceptado segun la model card) y se mantiene tambien en `jinzijie-bupt/evidence-audit-qwen7b-iougrpo-2fps-s0`; no hay garantia de actualizaciones futuras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iclropen/evidence-audit-qwen7b-iougrpo-2fps-s0
- Copia en la cuenta de los autores: https://huggingface.co/jinzijie-bupt/evidence-audit-qwen7b-iougrpo-2fps-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Repositorio de codigo y datos: https://huggingface.co/iclropen/evidence-audit-code
- Codigo en GitHub: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Articulo: https://arxiv.org/abs/2611.30320
- Pagina del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Modelos y datos del proyecto: https://huggingface.co/jinzijie-bupt
