# iclropen/evidence-audit-qwen7b-pc-a05-s2

## Resumen

`evidence-audit-qwen7b-pc-a05-s2` es un adaptador LoRA publicado por el grupo de investigacion `iclropen` sobre el modelo base Qwen2.5-VL-7B-Instruct. Acompana al articulo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding*, aceptado en ICLR 2027, y su proposito es que el modelo base dependa realmente de la evidencia visual del video al localizar eventos temporales (video temporal grounding) en lugar de apoyarse en atajos o sesgos del conjunto de datos.

El adaptador se ha entrenado con un objetivo "placebo-controlled" sobre 2.400 pares del split de entrenamiento de Charades-STA, con operadores de edicion (swap, mask, blur, tshift, shuffle) y una cota de placebo, para penalizar que el modelo acierte pese a que la evidencia del evento haya sido alterada. El repositorio pesa 0,2 GB, corresponde a la semilla 2 (alpha = 0,5, beta = 0,1) y solo modifica el modelo de lenguaje, no la torre de vision.

Es relevante porque expone una metodologia reproducible para auditar la dependencia de evidencia en modelos de video y porque distribuye el checkpoint bajo licencia Apache 2.0, permitiendo replicar la evaluacion con transformers 4.51 y peft 0.20.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct (transformador multimodal vision-lenguaje) |
| Parametros totales | No disponible (adaptador de 0,2 GB; el modelo base tiene 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el base admite las cuantizaciones soportadas por Qwen2.5-VL) |
| Idiomas soportados | No disponibles en la model card (los del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-7B-Instruct, un modelo vision-lenguaje que procesa video a 2 fps (hasta 768 fotogramas) con la plantilla de prompt `timer1_default`. El LoRA tiene rango r=16, alpha=32, dropout 0,05 y se aplica a las proyecciones q/k/v/o y gate/up/down. Debido al gradient checkpointing usado en los entrenamientos con transformers 4.51, los pesos LoRA de la torre de vision recibieron gradiente nulo y son cero: el adaptador modifica exclusivamente el modelo de lenguaje.

El entrenamiento emplea el objetivo placebo-controlled descrito en la Seccion 4 del articulo: conserva la verosimilitud de la respuesta ponderada por alpha y anade dos margenes por cada operador de edicion, exigiendo que la respuesta anotada sea mas probable en el video limpio y en un video con edicion placebo emparejada fuera del evento que en el video con el evento editado. Una funcion hinge limita la caida bajo la edicion placebo a 1,25 veces la caida del modelo de referencia mas 0,10. Los pesos por operador se ajustan con Group-DRO. Se usaron 2.400 pares de Charades-STA, 300 pasos de optimizador con acumulacion de gradiente 8, tasa de aprendizaje 5e-6 y semilla 2.

## Capacidades

- Localizacion temporal de eventos en video (video temporal grounding) sobre el modelo base.
- Dependencia de evidencia: el adaptador esta entrenado para que la prediccion caiga cuando se altera la evidencia del evento (swap, mask, blur, tshift, shuffle).
- Generacion de texto y respuestas multimodales heredadas de Qwen2.5-VL-7B-Instruct.
- Entrada de video a 2 fps con hasta 768 fotogramas.
- Plantilla de prompt especifica `timer1_default` para las tareas de grounding.
- No se documentan en la model card capacidades de tool calling, agentes, thinking mode ni audio especificas del adaptador.

## Casos de uso

- Auditoria de sesgos en modelos de video: el adaptador sirve como referencia entrenada para medir si un modelo cae en atajos cuando se edita la evidencia del evento y comparar la caida frente al modelo base.
- Investigacion academica reproducible: permite replicar las tablas 23, 24, 26, 28, 29 y 31-33 del apendice F del articulo con los scripts de evaluacion de `iclropen/evidence-audit-code`.
- Localizacion de acciones en video sobre Charades-STA: el modelo responde con intervalos temporales ajustados al prompt `timer1_default`.
- Deteccion de modelos que "aciertan sin evidencia": sirve como linea base frente a la cual medir la dependencia de evidencia de otros adaptadores o modelos base.
- Analisis de robustez bajo perturbaciones: los operadores swap, mask, blur, tshift y shuffle permiten construir pruebas de estres controladas sobre videos.
- Estudio de efectos de la edicion placebo: la cota placebo permite investigar cuanto de la caida de rendimiento se debe a la perturbacion frente a un cambio irrelevante fuera del evento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; el adaptador pesa 0,2 GB y se suma a los requisitos del modelo base Qwen2.5-VL-7B-Instruct (7B en bfloat16, aproximadamente 15-16 GB de pesos mas la memoria de activaciones del procesado de video).
- GPU recomendadas: no especificadas por el autor; el codigo de ejemplo usa `device_map="auto"` y `torch_dtype=torch.bfloat16`.
- Compatibilidad con GPU de consumo: no confirmada por el autor; depende del modelo base y de la cuantizacion aplicada.
- Opciones de despliegue: la model card solo documenta carga con transformers 4.51.3 y peft 0.20.0 (mas `qwen-vl-utils`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Advertencia de version: transformers 4.51 y 5 usan nombres de modulo distintos; cargar el adaptador en la version equivocada no da error pero deja los pesos LoRA sin usar. El script `tools/check_lora_keys.py` del repositorio de codigo verifica la carga.

## Comparativa con modelos similares

No se dispone de datos cuantitativos de rendimiento en la informacion proporcionada para comparar con otros adaptadores o modelos de grounding temporal.

| Modelo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iclropen/evidence-audit-qwen7b-pc-a05-s2 | Qwen2.5-VL-7B-Instruct | Adaptador LoRA (base 7B) | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-VL-7B-Instruct | - | 7B | No disponible en la informacion | No disponible en la informacion | Hugging Face |
| Otros adaptadores de grounding temporal | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los pesos LoRA de la torre de vision son cero por el gradient checkpointing: el adaptador no altera la extraccion visual del modelo base.
- Compatibilidad estricta con transformers 4.51.3 y peft 0.20.0: otras versiones pueden cargar el adaptador sin aplicarlo, sin lanzar error.
- El adaptador se ha entrenado solo sobre Charades-STA (2.400 pares); su generalizacion a otros dominios de video no esta documentada.
- No se han publicado resultados de benchmarks en la informacion disponible, por lo que no es posible cuantificar la mejora frente al modelo base.
- Es un checkpoint para revision anonima de ICLR 2027; la model card indica que el articulo fue aceptado y se libera bajo los nombres de los autores, pero el repositorio se mantiene sin cambios como parte de la version de revision.
- Licencia Apache 2.0 en el adaptador; debe verificarse la licencia del modelo base Qwen2.5-VL-7B-Instruct antes de uso comercial, ya que no se indica en la informacion proporcionada.
- Riesgo de alucinacion y sesgos propios del modelo base: no se documentan analisis especificos del adaptador.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/iclropen/evidence-audit-qwen7b-pc-a05-s2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Articulo (arXiv): https://arxiv.org/abs/2611.30320
- Codigo: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos: https://huggingface.co/jinzijie-bupt
- Pagina del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Repositorio de codigo citado en la model card: https://huggingface.co/iclropen/evidence-audit-code
