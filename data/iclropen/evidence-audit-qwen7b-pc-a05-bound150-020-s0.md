# iclropen/evidence-audit-qwen7b-pc-a05-bound150-020-s0

## Resumen

`evidence-audit-qwen7b-pc-a05-bound150-020-s0` es un adaptador LoRA desarrollado por el grupo de investigacion iclropen sobre el modelo multimodal Qwen2.5-VL-7B-Instruct. Su proposito no es mejorar la precision bruta en localizacion temporal de video, sino aumentar la dependencia real de la evidencia visual: el adaptador se entrena con un objetivo placebo-controlado que penaliza que el modelo acierte la respuesta aunque el evento haya sido manipulado en el video. Se publica como material de revision de un articulo aceptado en ICLR 2027 titulado *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding*.

Tecnicamente es un adaptador PEFT de rango 16 (r=16, alpha=32) que modifica exclusivamente el modelo de lenguaje del Qwen2.5-VL-7B base; los pesos LoRA de la torre de vision quedan a cero por el uso de gradient checkpointing durante el entrenamiento. El adaptador se entrena sobre 2.400 pares del conjunto de entrenamiento de Charades-STA con cinco operadores de edicion (swap, mask, blur, tshift, shuffle), y esta pensado para uso en investigacion sobre fidelidad a la evidencia y "grounding" temporal de video.

La relevancia actual reside en que expone una metodologia reproducible para auditar si un modelo multimodal realmente utiliza la evidencia visual o explota atajos del dataset. El adaptador solo es compatible con transformers 4.51 (probado en 4.51.3 con peft 0.20), y cargarlo con otra version no lanza error pero deja los pesos LoRA sin usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct (transformer multimodal con torre de vision y LLM) |
| Parametros totales | ~7.000 millones en el modelo base; adaptador LoRA r=16 (tamano del repo 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el autor indica carga en bfloat16) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-7B-Instruct mediante LoRA con rango 16, alpha 32 y dropout 0,05 sobre las proyecciones q/k/v/o y gate/up/down del bloque de lenguaje. Debido al uso de gradient checkpointing durante el entrenamiento con transformers 4.51, los pesos LoRA de la torre de vision no recibieron gradiente y quedan a cero; en consecuencia, el adaptador afecta solo al modelo de lenguaje, mientras la codificacion visual queda delegada al modelo base.

El entrenamiento sigue el objetivo placebo-controlado descrito en la seccion 4 del articulo: mantiene la verosimilitud de la respuesta ponderada por alpha y anade dos margenes por cada operador de edicion. La respuesta anotada debe ser mas probable tanto en el video limpio como en un video con una edicion placebo emparejada fuera del evento, que en el video con el evento editado. Un termino hinge limita la caida de verosimilitud bajo la edicion placebo a un techo fijado por el modelo de referencia. Configuracion concreta: pesos de operador con Group-DRO, alpha=0,5, beta=0,1, cota placebo "placebo drop <= 1,50 x reference drop + 0,20", 2.400 pares del split de entrenamiento de Charades-STA, 300 pasos de optimizador, acumulacion de gradiente 8, tasa de aprendizaje 5e-6, semilla 0, entrada de video a 2 fps con un maximo de 768 fotogramas y plantilla de prompt `timer1_default`. Los operadores de edicion son swap, mask, blur, tshift y shuffle, dos por ejemplo.

## Capacidades

- Localizacion temporal de eventos en video ("video temporal grounding") sobre el backbone Qwen2.5-VL-7B-Instruct.
- Razonamiento multimodal video-texto propio del modelo base (comprension de fotogramas, seguimiento temporal).
- Mayor dependencia de la evidencia visual: penaliza explicitamente respuestas correctas obtenidas pese a ediciones del evento, segun el objetivo placebo-controlado del articulo.
- No se documenta soporte especifico de tool calling, function calling ni modo agente en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada (heredadas del modelo base, no verificadas aqui).
- No se documentan modos especiales como thinking, vision o audio especificos del adaptador; la vision proviene del modelo base.

## Casos de uso

- Auditoria de fidelidad visual en modelos de grounding temporal: usar el adaptador y el conjunto de scripts del repositorio `iclropen/evidence-audit-code` para medir si el modelo responde a la evidencia real frente a ediciones placebo del video.
- Investigacion en interpretabilidad multimodal: comparar el comportamiento del backbone base frente al adaptador entrenado con el objetivo placebo-controlado para estudiar atajos y sesgos de dataset.
- Deteccion de alucinacion temporal en pipelines de analisis de video: aplicar el adaptador en tareas de localizacion de eventos en Charades-STA para reducir aciertos no basados en evidencia.
- Evaluacion academica replicable: el repositorio indica la configuracion exacta (transformers 4.51.3, peft 0.20, `--model` y `--adapter`) para reproducir las tablas del articulo, incluida la Tabla 34 del Apendice F donde aparece este checkpoint.
- Validacion de pipelines de video a 2 fps: verificar el efecto del muestreo temporal (768 fotogramas maximo) sobre la dependencia de evidencia del modelo.
- Estudio de transferencia de LoRA en modelos multimodales: analisis de que ocurre al adaptar solo el bloque de lenguaje sin adaptar la torre de vision, escenario documentado por los autores.
- Benchmark de robustez frente a ediciones controladas: uso de los operadores swap, mask, blur, tshift y shuffle como suite de perturbacion para comparar checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos en la informacion disponible. El autor remite a la Tabla 34 (Apendice F) del articulo arXiv:2611.30320, pero los valores numericos no aparecen en la model card ni en los metadatos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base Qwen2.5-VL-7B en bfloat16 requiere del orden de 15-16 GB de memoria si se carga completo, pero este dato no lo confirma la model card.
- GPU recomendadas: no disponible; la model card usa `device_map="auto"`, sin especificar GPU concretas.
- Cabida en GPU de consumo: no confirmable con la informacion proporcionada; el adaptador en si ocupa 0,2 GB, pero la carga exige el backbone completo.
- Opciones de despliegue: entorno Python con `transformers==4.51.3`, `peft==0.20.0` y `qwen-vl-utils`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.
- Advertencia de compatibilidad: no cargar con transformers 5, porque los nombres de modulo cambian y los pesos LoRA quedan silenciosamente sin usar; el script `tools/check_lora_keys.py` del repositorio de codigo verifica la carga efectiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-qwen7b-pc-a05-bound150-020-s0 | ~7B base + LoRA r=16 | No disponible | Dependencia de evidencia en video temporal grounding | Apache-2.0 | Hugging Face (iclropen) |
| Qwen2.5-VL-7B-Instruct (modelo base) | ~7B | No disponible en esta informacion | Razonamiento multimodal generico | Apache-2.0 | Hugging Face (Qwen) |
| Otros adaptadores del mismo articulo (p.ej. base sin placebo-control) | ~7B base + LoRA | No disponible | Variantes del objetivo placebo-controlado | Apache-2.0 | Hugging Face (iclropen/jinzijie-bupt) |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo modifica el bloque de lenguaje; los pesos LoRA de la torre de vision son cero, por lo que las mejoras de dependencia de evidencia no provienen de reentrenar la representacion visual.
- Incompatibilidad silenciosa entre transformers 4.51 y 5: la carga no da error pero los pesos LoRA no se aplican. Debe verificarse con `tools/check_lora_keys.py`.
- Entrenado unicamente sobre 2.400 pares de Charades-STA: la generalizacion a otros dominios de video o a otros idiomas no esta documentada.
- Entrenamiento corto (300 pasos) con semilla unica (0); no hay evidencia de sensibilidad a hiperparametros en la informacion disponible.
- Entrada de video limitada a 2 fps y un maximo de 768 fotogramas en entrenamiento: eventos cortos o videos muy largos pueden quedar fuera de cobertura.
- Riesgo de alucinacion y sesgos del backbone Qwen2.5-VL-7B no evaluado especificamente en la model card.
- Aunque la licencia es Apache-2.0, el checkpoint se publica como material anonimo de revision; el uso comercial debe revisionarse tambien frente a la licencia del modelo base.
- Las afirmaciones de mejora dependen del codigo y del conjunto de evaluacion del articulo, no verificados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iclropen/evidence-audit-qwen7b-pc-a05-bound150-020-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Paper (arXiv): https://arxiv.org/abs/2611.30320
- Codigo y scripts de auditoria: https://huggingface.co/iclropen/evidence-audit-code
- Repositorio GitHub: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos: https://huggingface.co/jinzijie-bupt
- Pagina del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
