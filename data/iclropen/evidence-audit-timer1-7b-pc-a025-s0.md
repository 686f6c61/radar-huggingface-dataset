# iclropen/evidence-audit-timer1-7b-pc-a025-s0

## Resumen

`evidence-audit-timer1-7b-pc-a025-s0` es un adaptador LoRA publicado por el grupo `iclropen` para el modelo base Time-R1-7B, un modelo multimodal de 7.000 millones de parametros especializado en video-temporal grounding (localizacion de eventos en video a partir de texto). El adaptador se entrena con un objetivo "placebo-controlled" que penaliza que el modelo dependa de senales espurias del video en lugar de la evidencia real del evento, un problema conocido como falta de dependencia de evidencia en tareas de grounding temporal.

El checkpoint forma parte de la publicacion del paper *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (ICLR 2027). Su relevancia actual radica en que aborda un fallo sistematico de los modelos de grounding: pueden acertar la respuesta sin haber usado realmente la evidencia visual, lo que los hace fragiles ante ediciones del video o distribuciones distintas. El adaptador solo modifica el modelo de lenguaje, no la torre de vision.

El repositorio ocupa 0,4 GB y contiene unicamente los pesos LoRA (no los pesos completos del modelo base), con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL, segun la clase `Qwen2_5_VLForConditionalGeneration` del modelo base) con adaptador LoRA |
| Parametros totales | No disponible (el adaptador LoRA es de rango 16; el modelo base Time-R1-7B tiene 7.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; el modelo base admite bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; carpetas `root` para transformers 4.51 y `transformers-v5/` para transformers 5.x) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Time-R1-7B, un modelo multimodal basado en Qwen2.5-VL que procesa video a 2 fps con un maximo de 768 fotogramas y responde a prompts de grounding temporal. El LoRA tiene rango 16, alpha 32, dropout 0,05 y se aplica a las proyecciones q/k/v/o y gate/up/down. Segun la model card, los pesos LoRA de la torre de vision quedaron a cero por el uso de gradient checkpointing, por lo que el adaptador solo modifica el modelo de lenguaje.

El entrenamiento usa el objetivo placebo-controlled descrito en la seccion 4 del paper: mantiene la verosimilitud de la respuesta ponderada por alpha y anade dos margenes por operador de edicion, de modo que la respuesta anotada debe ser mas probable en el video limpio y en un video con una edicion placebo emparejada fuera del evento que en el video con el evento editado. Un termino hinge limita la caida bajo la edicion placebo a 1,25 veces la caida del modelo de referencia mas 0,10. Los hiperparametros son: alpha = 0,25, beta = 0,1, pesos de operador con Group-DRO, 2.400 pares del split de entrenamiento de Charades-STA, 300 pasos de optimizador, acumulacion de gradiente 8, learning rate 5e-6, semilla 0. Los operadores de edicion son swap, mask, blur, tshift y shuffle (dos por ejemplo). El prompt template es `timer1_default` y el trainer `code/27_papo_train_qcdro_v3seln_r5.py`.

## Capacidades

- Video temporal grounding: localizacion de intervalos temporales en video a partir de una descripcion textual (evaluado en Charades-STA).
- Razonamiento multimodal sobre video: el modelo base Time-R1-7B procesa video e imagenes y genera respuestas en lenguaje natural.
- Robustez ante ediciones del video: el objetivo de entrenamiento busca que la respuesta dependa de la evidencia del evento y no de senales espurias.
- Procesamiento de video a 2 fps con hasta 768 fotogramas por ejemplo.
- No se documentan capacidades de tool calling, function calling, agentes, modo thinking ni audio en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Localizacion de eventos en video para analisis de contenido: dado un video y una consulta textual ("cuando la persona abre la puerta"), el modelo devuelve el intervalo temporal. El adaptador mejora la dependencia de evidencia, lo que reduce falsos positivos cuando el video contiene eventos similares fuera del intervalo anotado.
- Auditoria de modelos de grounding: el adaptador y los scripts del repositorio `iclropen/evidence-audit-code` permiten medir si un modelo acierta por evidencia real o por atajos, aplicando ediciones controladas (swap, mask, blur, tshift, shuffle) sobre el video.
- Investigacion academica en robustez multimodal: como checkpoint de referencia para reproducir las tablas y figuras del paper (Tablas 6, 7, 10, 11, 13, 14, 16, 19 y 20; Figuras 1, 2, 4 y 5).
- Evaluacion comparativa de adaptadores: al publicarse junto a otros checkpoints del mismo grupo, permite comparar el efecto de distintos valores de alpha y objetivos de entrenamiento sobre la dependencia de evidencia.
- Filtrado de clips en pipelines de video: integrado en un pipeline que segmenta video y consulta al modelo para localizar eventos concretos, con la ventaja de que el adaptador penaliza respuestas basadas en ediciones placebo.
- Docencia y divulgacion sobre evaluacion de modelos: sirve como ejemplo practico de como un objetivo de entrenamiento puede modificar el comportamiento de un modelo multimodal sin cambiar la arquitectura base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las tablas y figuras del paper (arXiv:2611.30320) para los resultados numericos, pero no incluye cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el modelo base Time-R1-7B (Qwen2.5-VL de 7B) en bfloat16 requiere aproximadamente 14-16 GB de VRAM para pesos, mas memoria para el procesamiento de hasta 768 fotogramas de video.
- GPU recomendadas: no disponible. El modelo base de 7B es compatible con GPU de 24 GB (RTX 4090, A5000) en bfloat16 y con A100/H100 para mayor margen y procesamiento de video mas largo.
- Cabe en consumer GPU: previsiblemente en RTX 4090 (24 GB) con bfloat16, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: la model card documenta el uso con `transformers` (4.51.3 con peft 0.20.0, o transformers 5.x con peft 0.19.1 o posterior) y `qwen-vl-utils`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-timer1-7b-pc-a025-s0 | LoRA sobre 7B | No disponible | Video temporal grounding con dependencia de evidencia | Apache 2.0 | Hugging Face (iclropen) |
| Time-R1-7B (base) | 7B | No disponible | Video temporal grounding | No disponible | Hugging Face (Boshenxx) |
| Otros adaptadores de evidence-audit | LoRA sobre 7B | No disponible | Video temporal grounding | Apache 2.0 | Hugging Face (jinzijie-bupt) |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo modifica el modelo de lenguaje; los pesos LoRA de la torre de vision son cero por el uso de gradient checkpointing, por lo que no hay adaptacion visual.
- Los adaptadores guardados para transformers 4.51 y 5 usan nombres de modulo distintos: cargar uno bajo la version equivocada no lanza error pero deja los pesos LoRA sin usar. Es necesario usar la carpeta correspondiente a la version de transformers y verificar con `tools/check_lora_keys.py`.
- El entrenamiento se realizo sobre 2.400 pares de Charades-STA, un conjunto limitado; la generalizacion a otros dominios de video no esta documentada.
- Riesgo de alucinacion: no se documenta, pero es inherente a los modelos de lenguaje multimodales.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Time-R1-7B tiene su propia licencia que debe verificarse por separado.
- Checkpoint publicado como copia anonima para la revision de ICLR 2027; el paper ya ha sido aceptado y liberado con los nombres de los autores, pero este checkpoint se mantiene sin cambios como parte de la release de revision.

## Enlaces

- Hugging Face: https://huggingface.co/iclropen/evidence-audit-timer1-7b-pc-a025-s0
- Modelo base: https://huggingface.co/Boshenxx/Time-R1-7B
- Paper: https://arxiv.org/abs/2611.30320
- Codigo: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos: https://huggingface.co/jinzijie-bupt
- Pagina del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Repositorio de codigo en Hugging Face: https://huggingface.co/iclropen/evidence-audit-code
