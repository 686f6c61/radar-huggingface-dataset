# iclropen/evidence-audit-timelens8b-pc-a1-s0

## Resumen

`iclropen/evidence-audit-timelens8b-pc-a1-s0` es un adaptador LoRA publicado por el grupo iclropen sobre el modelo base TencentARC/TimeLens-8B, orientado a la localizacion temporal de eventos en video (video temporal grounding) con dependencia de evidencia verificada. El adaptador acompana al articulo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (ICLR 2027, arXiv:2611.30320) y se entrena con un objetivo "placebo-controlled" que penaliza que el modelo acierte la respuesta sin apoyarse realmente en el contenido visual del evento.

El interes practico radica en que separa la precision aparente de la evidencia real: el modelo debe asignar mas probabilidad a la respuesta anotada sobre el video limpio que sobre el video con el evento editado, y tambien frente a ediciones placebo fuera del evento. El adaptador solo modifica el modelo de lenguaje de TimeLens-8B (un derivado de Qwen3-VL) mediante LoRA, con lo que el repositorio ocupa 0,2 GB y se carga sobre el checkpoint base de 8B.

La relevancia inmediata es de investigacion reproducible: es un checkpoint de revision anonima de ICLR 2027, con codigo y scripts de evaluacion publicados aparte, pensado para auditar la fidelidad evidencial de sistemas de temporal grounding mas que para despliegue de producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-VL, modelo base TencentARC/TimeLens-8B; LoRA aplicado solo al modelo de lenguaje |
| Parametros totales | 8B en el modelo base; adaptador LoRA con r=16, alpha=32 y dropout 0.05 sobre q/k/v/o y gate/up/down |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada de video limitada a 2 fps y como maximo 768 frames) |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre TimeLens-8B, un modelo multimodal basado en Qwen3-VL que necesita transformers 5.x (probado con 5.12.1 y peft 0.19.1 o superior). Los pesos LoRA se aplican unicamente en el modelo de lenguaje, con rango 16, alpha 32 y dropout 0.05 en las proyecciones q/k/v/o y gate/up/down. La entrada de video se procesa a 2 fps con un maximo de 768 frames y parches de imagen de 16, usando la plantilla de prompt `timelens`.

El entrenamiento aplica el objetivo placebo-controlled descrito en la seccion 4 del articulo con alpha = 1.0, beta = 0.1 y pesos de operador mediante Group-DRO. Se mantiene la verosimilitud de la respuesta ponderada por alpha y se anaden dos margenes por cada operador de edicion: la respuesta anotada debe ser mas probable en el video limpio, y tambien en un video con edicion placebo emparejada fuera del evento, que en el video con el evento editado. Una funcion hinge limita la caida bajo la edicion placebo a 1.25 x caida de referencia + 0.10. Los operadores de edicion son swap, mask, blur, tshift y shuffle, dos por ejemplo. Se usaron 2.400 pares del split de entrenamiento de Charades-STA, 300 pasos de optimizador, acumulacion de gradiente 8, tasa de aprendizaje 5e-6 y semilla 0, con el entrenador `code/27_papo_train_qcdro_v3seln_r5.py`.

## Capacidades

- Localizacion temporal de eventos en video (video temporal grounding) sobre el split Charades-STA.
- Audicion de evidencia: evaluacion de si la respuesta depende del contenido del evento o de atajos del modelo.
- Generacion multimodal condicionada por video, heredada de Qwen3-VL a traves del modelo base.
- Carga y uso mediante transformers 5.x y PEFT (PeftModel.from_pretrained) sobre el checkpoint base.
- Integracion con los scripts de evaluacion del repositorio de codigo mediante los argumentos `--model ` y `--adapter <repositorio o carpeta>`.
- Capacidades de tool calling, agentes, pensamiento extendido o multilingue: no disponibles en la informacion proporcionada.

## Casos de uso

- Auditoria de sistemas de temporal grounding: cargar el adaptador sobre TimeLens-8B y ejecutar los scripts del repositorio de codigo para medir cuanto cae la probabilidad de la respuesta cuando se edita el evento en el video, comparando con ediciones placebo.
- Investigacion reproducible sobre atajos visuales: emplear el checkpoint como referencia en experimentos que cuantifican dependencia de evidencia en modelos Qwen3-VL ajustados con LoRA.
- Validacion de pipelines de anotacion de video: usar el adaptador para generar intervalos temporales candidatos en clips de Charades-STA y comprobar si la prediccion se sostiene bajo perturbaciones controladas (mask, blur, shuffle).
- Estudio de operadores de edicion: analizar el efecto individual de swap, mask, blur, tshift y shuffle sobre la verosimilitud de la respuesta, ya que el adaptador se entreno con dos operadores por ejemplo.
- Docencia y formacion en evaluacion de modelos multimodales: reproducir los resultados de las tablas 7, 13 y 14 y la figura 4 del articulo con un unico adaptador de 0,2 GB.
- Base para nuevos adaptadores LoRA: reutilizar la configuracion (r=16, alpha=32, 300 pasos, lr 5e-6) como punto de partida en tareas de localizacion temporal con requisitos de evidencia.
- Analisis de degradacion bajo ediciones placebo: medir la caida de verosimilitud con el limite hinge (1.25 x caida de referencia + 0.10) para caracterizar la robustez del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el adaptador aparece en las tablas 7, 13 y 14 y en la figura 4 del articulo (y en la tabla 24 del apendice F en la version revisada), pero no se incluyen valores numericos.

## Requisitos de hardware

- VRAM estimada: el modelo base es de 8B parametros; en bfloat16 se situa en torno a 16 GB de pesos mas activaciones y cache de frames de video. El adaptador LoRA anade 0,2 GB en el repositorio.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del modelo base (8B en bfloat16) cabria esperar A100 40/80 GB, H100, L40S o GPU de 24 GB con cuantizacion, pero la model card no detalla requisitos.
- GPU de consumo: no disponible de forma explicita; la carga con `device_map="auto"` en bfloat16 requiere del orden de 16 GB o mas.
- Opciones de despliegue: transformers 5.x con peft 0.19.1 o superior y qwen-vl-utils; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.
- Nota de proceso: la evaluacion se hace a 2 fps y como maximo 768 frames por video, lo que condiciona el coste de memoria y computo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iclropen/evidence-audit-timelens8b-pc-a1-s0 | 8B base + LoRA r=16 | no disponible | Temporal grounding con objetivo placebo-controlled | other | Hugging Face (17 descargas) |
| TencentARC/TimeLens-8B | 8B | no disponible | Modelo base Qwen3-VL para temporal grounding | no disponible | Hugging Face |
| jinzijie-bupt (modelos y datos del articulo) | no disponible | no disponible | Modelos y datos del mismo trabajo | no disponible | Hugging Face |
| Otros adaptadores LoRA sobre TimeLens-8B | no disponible | no disponible | Ajustes PEFT sobre el mismo base | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia `other`: no se detallan los terminos; es necesario revisar las condiciones antes de cualquier uso comercial.
- El repositorio es una copia anonima de revision de ICLR 2027; la model card indica que el articulo fue aceptado y publicado con los nombres de los autores, pero el checkpoint se conserva sin cambios como parte de la release de revision.
- Entrenado solo con 2.400 pares del split de entrenamiento de Charades-STA y 300 pasos de optimizador: el dominio se limita a localizacion temporal de eventos en ese dataset y distribucion.
- El adaptador modifica unicamente el modelo de lenguaje; las capacidades visuales dependen integramente del base TimeLens-8B.
- Limitaciones de idioma y de contexto: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; precisamente el objetivo del trabajo es medir dependencia de evidencia, lo que sugiere que la precision sin evidencia es un riesgo conocido en esta familia de modelos.
- Requiere transformers 5.x y peft 0.19.1 o superior; entornos con versiones anteriores no cargaran el adaptador.
- No se documentan sesgos conocidos ni limites de contexto en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iclropen/evidence-audit-timelens8b-pc-a1-s0
- Modelo base: https://huggingface.co/TencentARC/TimeLens-8B
- Codigo y evaluacion: https://huggingface.co/iclropen/evidence-audit-code
- Articulo (arXiv): https://arxiv.org/abs/2611.30320
- Repositorio de codigo: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos del trabajo: https://huggingface.co/jinzijie-bupt
- Pagina del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
