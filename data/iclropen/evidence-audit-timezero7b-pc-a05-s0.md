# iclropen/evidence-audit-timezero7b-pc-a05-s0

## Resumen

`evidence-audit-timezero7b-pc-a05-s0` es un adaptador LoRA para el modelo multimodal TimeZero-Charades-7B (`wwwyyy/TimeZero-Charades-7B`), desarrollado por el grupo de investigacion liderado por jinzijie-bupt (repositorio anonimo `iclropen`) en el contexto del articulo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding*, aceptado en ICLR 2027. El adaptador se entrena para mejorar la dependencia de evidencia en tareas de *video temporal grounding* (localizacion temporal de eventos en video), especificamente sobre el conjunto de datos Charades-STA.

El problema que aborda es la desconexion entre precision de prediccion y uso real de la evidencia visual: un modelo puede acertar la ventana temporal sin haber mirado el fragmento relevante del video. Para corregirlo se introduce un objetivo *placebo-controlled* que penaliza que la probabilidad de la respuesta caiga cuando se edita el evento en el video, pero no cuando se aplica una edicion placebo equivalente fuera del evento. El adaptador concreto corresponde a la configuracion con alpha = 0.5 y semilla 0, y ocupa aproximadamente 0.4 GB en disco.

Su relevancia actual radica en que ofrece una metodologia reproducible para auditar y entrenar modelos de grounding temporal mas fieles a la evidencia, con codigo, datos y checkpoints publicos, en una tarea concreta y medible sobre benchmarks estandar como Charades-STA y Charades-CD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-VL (clase `Qwen2_5_VLForConditionalGeneration`) |
| Parametros totales | No disponible (adaptador LoRA con r=16 sobre q/k/v/o y gate/up/down; modelo base de 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base es de la familia Qwen2.5-VL) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors en bf16; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible (no se especifican idiomas para el adaptador; el modelo base Qwen2.5-VL es multilingue) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `wwwyyy/TimeZero-Charades-7B`, un modelo de la familia Qwen2.5-VL para tareas de grounding temporal en video. El adaptador LoRA usa rango r=16, alpha=32, dropout 0.05 y se aplica a las proyecciones q/k/v/o y a las proyecciones gate/up/down del modelo base. Se entrena con el objetivo *placebo-controlled* descrito en la seccion 4 del articulo: se conserva la verosimilitud de la respuesta anotada ponderada por alpha, y se anaden dos margenes por operador de edicion, exigiendo que la respuesta anotada sea mas probable en el video limpio y en un video con una edicion placebo equivalente fuera del evento que en el video con el evento editado. Un termino hinge limita la caida de probabilidad bajo la edicion placebo a un limite fijado por el modelo de referencia (`placebo drop <= 1.25 x reference drop + 0.10`).

Los detalles de entrenamiento reportados son: pesos por operador con Group-DRO, alpha = 0.5, beta = 0.1, 2.400 pares de entrenamiento procedentes del split de entrenamiento de Charades-STA, 300 pasos del optimizador con acumulacion de gradiente 8 y tasa de aprendizaje 5e-6, semilla 0 y plantilla de prompt `timer1_default`. La entrada de video se muestrea a 2 fps con un maximo de 768 fotogramas. Se aplican dos operadores de edicion por ejemplo entre swap, mask, blur, tshift y shuffle. El adaptador se evaluo dos veces (raiz y `run-b/`); el adaptador raiz produce todas las cifras de TimeZero con alpha = 0.5 del articulo salvo la fila de la tabla 18 (Charades-CD), que proviene de `run-b/`.

## Capacidades

- Grounding temporal de eventos en video: localizacion de intervalos temporales que responden a una consulta textual sobre el video.
- Razonamiento multimodal texto-video con el modelo base Qwen2.5-VL, que procesa fotogramas muestreados a 2 fps (hasta 768 fotogramas).
- Mejora de la dependencia de evidencia: el adaptador esta entrenado para que la prediccion caiga cuando se edita el evento relevante y no caiga ante ediciones placebo fuera del evento.
- Evaluacion en modos de orden de entrada video-primero y texto-primero (la fila *text-first* de la tabla 16 del articulo corresponde al mismo adaptador con el texto antes del video).
- Integracion con la libreria `peft` y `transformers` 5.x (probado con 5.12.1 y peft 0.19.1 o posterior).
- No hay informacion sobre soporte de tool calling, function calling, capacidades de agente, math o razonamiento especifico para este adaptador.

## Casos de uso

- Auditoria de evidencia en modelos de grounding temporal: usar el adaptador y los scripts de evaluacion del repositorio de codigo para medir si un modelo realmente usa la evidencia visual o acierta por sesgos de lenguaje; el adaptador proporciona un punto de referencia entrenado con el objetivo placebo-controlled.
- Localizacion de eventos en datasets academicos (Charades-STA y Charades-CD): reproducir las cifras de las tablas del articulo (tablas 3, 6, 7, 10, 11, 13-20, 24 y 30) y comparar configuraciones.
- Investigacion sobre robustez a perturbaciones visuales: aplicar los operadores swap, mask, blur, tshift y shuffle sobre videos para estudiar como cambia la prediccion del intervalo temporal.
- Entrenamiento de nuevas variantes con Group-DRO: el adaptador es un punto de partida para experimentos con distintos valores de alpha y beta sobre el mismo objetivo.
- Generacion de intervalos temporales en prototipos de analisis de video: dado un video y una consulta textual, obtener la ventana temporal donde ocurre el evento descrito, como componente de un pipeline de busqueda o etiquetado de contenido audiovisual.
- Reproducibilidad de resultados: comparar el adaptador raiz con `run-b/` para medir la varianza entre dos ejecuciones con los mismos hiperparametros, ya que el entrenamiento se realizo dos veces.
- Docencia y revision de metodologia: usar el par codigo + adaptador + scripts de auditoria (`tools/check_lora_keys.py`) para ensenar como verificar que un adaptador LoRA se ha cargado correctamente en transformers 5.x.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El articulo menciona que el adaptador aparece en las tablas 3, 6, 7, 10, 11, 13-20, 24 y 30 y en las figuras 1, 2, 4, 5 y 11, pero las cifras concretas no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; el modelo base es de 7B parametros, por lo que en bf16 requiere del orden de 14-16 GB solo para pesos, mas memoria para el procesador de vision y los fotogramas (hasta 768 fotogramas a 2 fps implican un coste adicional de activaciones).
- GPU recomendadas: no se especifican en la informacion disponible; el codigo usa `device_map="auto"`, por lo que funciona en cualquier GPU con VRAM suficiente para el modelo base de 7B.
- Cabe en consumer GPU: previsiblemente en GPUs de 24 GB (por ejemplo RTX 4090) si se usa el modelo base en bf16; no confirmado en la informacion.
- Opciones de despliegue: `transformers` 5.x (probado 5.12.1) con `peft` 0.19.1 o posterior y `qwen-vl-utils`. No hay informacion sobre vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.
- Advertencia tecnica de carga: los adaptadores guardados bajo transformers 4.51 y 5 usan nombres de modulo distintos; cargar uno en la version equivocada no da error pero deja los pesos LoRA sin usar. Se recomienda verificar con `tools/check_lora_keys.py`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-timezero7b-pc-a05-s0 (adaptador) | LoRA r=16 sobre base 7B | No disponible | Grounding temporal en video (Charades-STA) | other | Hugging Face (`iclropen` y `jinzijie-bupt`) |
| run-b/ (misma configuracion) | LoRA r=16 sobre base 7B | No disponible | Mismo objetivo, segunda ejecucion | other | En el mismo repositorio |
| TimeZero-Charades-7B (modelo base) | 7B | No disponible | Grounding temporal en video | No disponible en la informacion | Hugging Face (`wwwyyy`) |
| Otros modelos de grounding temporal | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia `other`: no se detallan las condiciones de uso comercial en la informacion proporcionada; hay que consultar la ficha del modelo en Hugging Face antes de usarlo en produccion.
- El adaptador fue entrenado unicamente sobre Charades-STA (2.400 pares del split de entrenamiento, 300 pasos del optimizador); su generalizacion a otros datasets o dominios no esta documentada.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al tratarse de un modelo multimodal con grounding temporal, la prediccion de intervalos puede verse afectada por sesgos de lenguaje.
- Restriccion de version de transformers: usar transformers 5.x (probado 5.12.1) y peft 0.19.1 o posterior; la carga silenciosa en 4.51 con pesos no usados es un peligro real en produccion.
- Dos ejecuciones del mismo entrenamiento existen (raiz y `run-b/`) y difieren en los resultados reportados (tabla 18, Charades-CD), lo que indica variabilidad entre semillas/ejecuciones.
- No hay informacion sobre sesgos demograficos o culturales, idiomas soportados ni limitaciones de contexto del modelo base.
- El adaptador no es un modelo autonomo: requiere siempre cargar el modelo base `wwwyyy/TimeZero-Charades-7B` y el procesador asociado.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/iclropen/evidence-audit-timezero7b-pc-a05-s0
- Checkpoint mantenido por los autores: https://huggingface.co/jinzijie-bupt/evidence-audit-timezero7b-pc-a05-s0
- Modelo base: https://huggingface.co/wwwyyy/TimeZero-Charades-7B
- Repositorio de codigo y datos de auditoria: https://huggingface.co/iclropen/evidence-audit-code
- Articulo (arXiv): https://arxiv.org/abs/2611.30320
- Codigo en GitHub: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos del grupo: https://huggingface.co/jinzijie-bupt
- Pagina del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
