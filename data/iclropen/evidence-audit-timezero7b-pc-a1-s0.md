# iclropen/evidence-audit-timezero7b-pc-a1-s0

## Resumen
`iclropen/evidence-audit-timezero7b-pc-a1-s0` es un adaptador LoRA, entrenado con PEFT, sobre el modelo base `wwwyyy/TimeZero-Charades-7B`. Lo publica el Grupo de Investigación iclropen como material de revision anonima para ICLR 2027, junto al articulo "Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding" (arXiv:2611.30320). El adaptador no es un modelo generalista, sino un checkpoint de investigacion para grounding temporal de video sobre el dataset Charades-STA.

El problema que aborda es la dependencia del modelo respecto a la evidencia visual real: los autores proponen un objetivo "placebo-controlled" para auditar si el modelo responde al segmento del video anotado o a correlaciones espurias. El adaptador se entreno con ese objetivo y con α = 1.0, y se evalua en las tablas y figuras del articulo (tablas 6, 7, 10, 13, 14 y 21; figuras 1, 4 y 5).

El peso del repositorio es de 0,2 GB, coherente con un adaptador LoRA r=16 sobre un modelo base de 7B. Se uso el codigo de carga con `transformers` 5.x y `peft` >= 0.19.1, con la advertencia de que los nombres de modulo difieren entre `transformers` 4.51 y 5, y que cargar el adaptador en la version equivocada puede no fallar pero dejar los pesos LoRA sin usar.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=16) sobre modelo base de vision-lenguaje Qwen2.5-VL (no disponible en detalle para el adaptador) |
| Parametros totales | No disponible para el adaptador; base de 7B (segun nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admitira bf16 y cuantizaciones de su ecosistema) |
| Idiomas soportados | No disponible |
| Licencia | Other (no especificada en detalle) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Modelo base | `wwwyyy/TimeZero-Charades-7B` |
| Libreria | peft |
| Tamano del repo | 0,2 GB |
| Hiperparametros LoRA | r=16, alpha=32, dropout 0.05, en q/k/v/o y gate/up/down |
| Entrenamiento | 300 pasos, acumulacion de gradiente 8, lr 5e-6, seed 0, 2400 pares de Charades-STA train |
| Objetivo | Placebo-controlled con α=1.0, β=0.1, Group-DRO |
| Operadores de edicion | swap, mask, blur, tshift, shuffle (dos por ejemplo) |
| Entrada de video | 2 fps, maximo 768 fotogramas |
| Prompt | Plantilla `timer1_default` |

## Arquitectura y entrenamiento
El adaptador se acopla a `wwwyyy/TimeZero-Charades-7B`, que por los ejemplos de carga de la model card corresponde a un modelo de la familia Qwen2.5-VL, cargado con `Qwen2_5_VLForConditionalGeneration`. El LoRA se aplica sobre las proyecciones de atencion q/k/v/o y las proyecciones MLP gate/up/down con rango 16, alpha 32 y dropout 0,05. No se documentan modificaciones arquitectonicas adicionales del backbone.

El entrenamiento sigue el objetivo placebo-controlled descrito en la Seccion 4 del articulo: conserva la verosimilitud de la respuesta ponderada por α y anade dos margenes por operador de edicion. El margen exige que la respuesta anotada sea mas probable en el video limpio y en un video con edicion placebo fuera del evento, que en el video con el evento editado. Una funcion hinge mantiene la caida de probabilidad bajo la edicion placebo dentro de un limite fijado por el modelo de referencia (placebo drop <= 1.25 x reference drop + 0.10). Se entrenaron 2400 pares del split de entrenamiento de Charades-STA durante 300 pasos con acumulacion de gradiente 8, lr 5e-6, seed 0 y ponderacion de operadores via Group-DRO. La entrada de video se procesa a 2 fps con un maximo de 768 fotogramas y plantilla `timer1_default`. El entrenador de referencia es `code/27_papo_train_qcdro_v3seln_r5.py`.

## Capacidades
- Grounding temporal de video sobre el dataset Charades-STA: identificacion de intervalos delimitados (start/end) a partir de una descripcion en lenguaje natural.
- Auditoria de evidencia: el adaptador se entrena para que la respuesta decrezca cuando se edita el segmento del evento, y se mantenga bajo ediciones placebo fuera del evento.
- Integracion con el pipeline de vision-lenguaje del modelo base (Qwen2.5-VL) mediante la libreria PEFT.
- Carga mediante `transformers` 5.x y `peft` >= 0.19.1, con `device_map="auto"` y `torch.bfloat16`.
- No hay documentacion sobre capacidades generales de texto, codigo, matematicas, tool calling, agentes o multilingue para este adaptador; las heredaria, en su caso, del modelo base.
- El checkpoint esta pensado para evaluacion y reprodicibilidad: los scripts del codigo fuente aceptan `--model  --adapter <repo>`.

## Casos de uso
- Reproduccion de experimentos del articulo: cargar el adaptador junto al modelo base y ejecutar `tools/check_lora_keys.py` mas los scripts de evaluacion con `--adapter` para verificar las cifras de las tablas 6, 7, 10, 13, 14 y 21.
- Auditoria de fidelidad de modelos de grounding temporal: comparar la probabilidad de la respuesta anotada bajo video limpio, edicion del evento y edicion placebo para medir dependencia de evidencia.
- Investigacion academica sobre sesgos de short-cut en vision-lenguaje: usar el objetivo placebo-controlled como referencia o contraejemplo en estudios de robustez.
- Validacion de pipelines de evaluacion: comprobar que los adaptadores LoRA se cargan correctamente en `transformers` 5.x, dado que los nombres de modulo difieren de 4.51.
- Formacion y revision por pares: el checkpoint existe como copia anonima para revisar resultados del articulo antes de usar los modelos publicados en `huggingface.co/jinzijie-bupt`.
- Prototipado de segmentacion de acciones en Charades-STA: usar el modelo base con este adaptador para obtener intervalos de eventos y comparar con el adaptador de referencia antes de desplegar nada.
- Linea base en estudios de edicion de video: aplicar los operadores swap, mask, blur, tshift y shuffle sobre pares de entrenamiento y medir la variacion de la respuesta con el adaptador como baseline.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible para este adaptador. La model card indica que el modelo aparece en las tablas 6, 7, 10, 13, 14 y 21 y en las figuras 1, 4 y 5 del articulo, pero no se incluyen los valores numericos en la informacion proporcionada.

## Requisitos de hardware
- El adaptador LoRA ocupa 0,2 GB en disco; la VRAM la determina el modelo base de 7B.
- Para inferencia en bf16 del modelo base de 7B se estima un consumo de VRAM no disponible en la documentacion; como referencia, un modelo de 7B en bf16 suele requerir del orden de 14-16 GB solo en pesos, mas el margen para el procesador de video y la cache de atencion.
- El adaptador no documenta requisitos de GPU especificos; no aplica A100, H100 o RTX 4090 en la informacion disponible.
- No se documenta si cabe en GPU de consumo; la viabilidad dependera del modelo base `wwwyyy/TimeZero-Charades-7B` y de su configuracion de cuantizacion.
- Opciones de despliegue: la model card solo demuestra el uso con `transformers` 5.x, `peft` y `qwen-vl-utils`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.
- Entrada de video: 2 fps y como maximo 768 fotogramas, lo que condiciona el consumo de memoria durante la inferencia multimodal.

## Comparativa con modelos similares
No disponible. La informacion proporcionada solo incluye el adaptador `evidence-audit-timezero7b-pc-a1-s0` y su modelo base `wwwyyy/TimeZero-Charades-7B`; no se describen modelos alternativos de la misma categoria con datos que permitan una comparativa numerica.

Ademas, la model card indica la existencia de un repositorio de codigo (`iclropen/evidence-audit-code`) y de modelos publicados por los autores en `huggingface.co/jinzijie-bupt`, pero no se proporcionan especificaciones de esos checkpoints.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-timezero7b-pc-a1-s0 | No disponible (LoRA sobre base de 7B) | No disponible | No disponible | Other | Hugging Face |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Es un adaptador de investigacion, no un modelo listo para produccion; su proposito es auditar la dependencia de evidencia en grounding temporal de video.
- Licencia "other": no se detallan las condiciones de uso comercial en la informacion proporcionada; debe revisarse la licencia del repositorio antes de cualquier uso productivo.
- Incompatibilidad silenciosa de versiones: adaptadores guardados con `transformers` 4.51 y 5 usan nombres de modulo distintos; cargar uno en la version incorrecta no lanza error pero deja los pesos LoRA sin usar. Se recomienda `transformers` 5.12.1 y `peft` >= 0.19.1 y validar con `tools/check_lora_keys.py`.
- El checkpoint fue entrenado con 2400 pares del split de entrenamiento de Charades-STA y 300 pasos; no hay datos de generalizacion a otros dominios o datasets de video.
- La evaluacion del articulo se hace a 2 fps y con maximo 768 fotogramas; el rendimiento fuera de esa configuracion no esta documentado.
- No hay informacion sobre sesgos, idiomas, tasas de alucinacion ni comportamiento fuera de las tareas de grounding temporal.
- El repositorio corresponde a la copia anonima publicada para revision de ICLR 2027; los modelos con autoria nominal y el codigo estan en las URLs indicadas.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/iclropen/evidence-audit-timezero7b-pc-a1-s0
- Modelo base: https://huggingface.co/wwwyyy/TimeZero-Charades-7B
- Articulo: https://arxiv.org/abs/2611.30320
- Codigo: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos de los autores: https://huggingface.co/jinzijie-bupt
- Pagina del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Repositorio de codigo y evaluacion: https://huggingface.co/iclropen/evidence-audit-code
