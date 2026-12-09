# jinzijie-bupt/evidence-audit-timer1-7b-pc-a05-s0

## Resumen

`evidence-audit-timer1-7b-pc-a05-s0` es un adaptador LoRA publicado por jinzijie-bupt sobre el modelo base Boshenxx/Time-R1-7B, un modelo de 7 mil millones de parametros orientado a la localizacion temporal de eventos en video (video temporal grounding). El adaptador no es un modelo autonomo: requiere cargar el base y aplicar encima los pesos LoRA mediante PEFT. Su proposito es ensenar al modelo a depender de la evidencia visual real y no de atajos estadisticos, un problema conocido en tareas de grounding donde el modelo puede acertar por sesgos del dataset sin mirar el video.

El adaptador se entrena con el objetivo "placebo-controlled" descrito en el paper *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (arXiv:2611.30320), con un valor de alpha de 0.5. La idea central es que el modelo debe asignar mayor probabilidad a la respuesta anotada tanto en el video limpio como en un video con una edicion placebo fuera del evento, y menor probabilidad cuando el evento se edita. Esto penaliza la dependencia de pistas espurias y fuerza al modelo a usar la evidencia visual del segmento correcto.

Es relevante para investigadores que trabajan en evaluacion robusta de modelos multimodales de video, porque expone una metodologia concreta para medir y mitigar la "falta de evidencia" en tareas de grounding. El adaptador es pequeno (0.2 GB), se distribuye con licencia Apache 2.0 y esta pensado para ser evaluado con los scripts del repositorio del paper, no como un modelo de produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal (Qwen2.5-VL, base Time-R1-7B) |
| Parametros totales | no disponible (adaptador LoRA; el base Time-R1-7B tiene 7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Time-R1-7B, que la model card carga como `Qwen2_5_VLForConditionalGeneration`, es decir, un transformer multimodal de la familia Qwen2.5-VL. El LoRA tiene rango 16, alpha 32, dropout 0.05 y se aplica a las proyecciones q/k/v/o y gate/up/down. El entrenamiento usa el objetivo placebo-controlled de la seccion 4 del paper: mantiene la verosimilitud de la respuesta ponderada por alpha (0.5) y anade dos margenes por cada operador de edicion, de modo que la respuesta anotada debe ser mas probable en el video limpio y en un video con edicion placebo fuera del evento que en el video con el evento editado. Un termino hinge limita la caida bajo la edicion placebo a 1.25 veces la caida del modelo de referencia mas 0.10.

Los datos de entrenamiento son 2.400 pares del split de entrenamiento de Charades-STA, con 300 pasos de optimizador, acumulacion de gradiente 8, learning rate 5e-6 y semilla 0. Se usan cinco operadores de edicion (swap, mask, blur, tshift, shuffle), dos por ejemplo, y pesos de operador con Group-DRO. La entrada de video se muestrea a 2 fps con un maximo de 768 frames. El entrenador es `code/27_papo_train_qcdro_v3seln_r5.py` del repositorio del paper.

## Capacidades

- Localizacion temporal de eventos en video (video temporal grounding) sobre el dataset Charades-STA.
- Razonamiento multimodal video-texto heredado del base Qwen2.5-VL.
- Estimacion de dependencia de evidencia: el adaptador esta disenado para que la respuesta caiga cuando se edita el evento, lo que permite auditar si el modelo mira el video.
- Procesamiento de video a 2 fps con hasta 768 frames por ejemplo.
- No se documentan capacidades de tool calling, agentes, audio ni thinking mode en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Auditoria de evidencia en modelos de grounding: usar el adaptador junto con los scripts de evaluacion del repositorio para medir cuanto cae la precision al editar el evento y comprobar si el modelo base depende de la evidencia visual o de atajos.
- Investigacion en robustez multimodal: comparar el comportamiento del base Time-R1-7B con y sin el adaptador bajo los cinco operadores de edicion (swap, mask, blur, tshift, shuffle) para cuantificar la mejora en dependencia de evidencia.
- Reproduccion de resultados del paper: el adaptador aparece en las tablas 3, 6, 7, 10, 13, 14, 18, 21 y 24 y en las figuras 1, 4 y 5, por lo que sirve para replicar esos experimentos.
- Desarrollo de metodos de entrenamiento anti-atajo: el objetivo placebo-controlled puede reutilizarse como referencia para disenar funciones de perdida que penalicen la dependencia de pistas espurias en otros dominios de video.
- Evaluacion de pipelines de video temporal grounding: integrar el adaptador en un banco de pruebas que mida no solo accuracy sino tambien la caida bajo ediciones controladas.
- Docencia y formacion: ejemplo practico de como un adaptador LoRA pequeno (0.2 GB) puede modificar el comportamiento de un modelo de 7B en una tarea concreta sin reentrenar el base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las tablas y figuras del paper (arXiv:2611.30320), pero no incluye cifras numericas en el texto proporcionado.

## Requisitos de hardware

- El adaptador pesa 0.2 GB, pero requiere cargar el base Time-R1-7B en bfloat16, lo que implica del orden de 14-16 GB de VRAM solo para los pesos del base, mas memoria para el procesador de video y las activaciones.
- GPU recomendadas: A100 40/80 GB, H100 para evaluacion por lotes con videos de hasta 768 frames; RTX 4090 24 GB puede ser suficiente para inferencia con un solo video y bfloat16.
- Cabe en GPU de consumo como RTX 4090 o RTX 3090 24 GB si se limita el numero de frames y el batch a 1; en GPUs de 16 GB probablemente requiera cuantizacion del base, no documentada para este adaptador.
- Opciones de despliegue: transformers 5.x (probado con 5.12.1) y peft 0.19.1 o superior, segun la model card. No se documentan vLLM, llama.cpp ni Ollama para este adaptador.
- Latencia y throughput: no disponibles.
- Advertencia de compatibilidad: los adaptadores guardados con transformers 4.51 y 5 usan nombres de modulo distintos; cargar uno con la version equivocada no da error pero deja los pesos LoRA sin usar. El script `tools/check_lora_keys.py` del repositorio verifica que el adaptador se haya cargado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-timer1-7b-pc-a05-s0 (este) | LoRA sobre 7B | no disponible | Video temporal grounding con auditoria de evidencia | apache-2.0 | Hugging Face, 26 descargas |
| Boshenxx/Time-R1-7B (base) | 7B | no disponible | Video temporal grounding | no disponible en la informacion | Hugging Face |
| Qwen2.5-VL-7B | 7B | no disponible en la informacion | Vision-lenguaje general | no disponible en la informacion | Hugging Face |

La comparativa se limita a estos modelos porque la informacion proporcionada no incluye datos de rendimiento ni de contexto de las alternativas. No se dispone de cifras de benchmarks para comparar accuracy ni robustez.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el base Boshenxx/Time-R1-7B y PEFT; cargarlo solo o con la version equivocada de transformers deja los pesos LoRA sin efecto y no produce error.
- Entrenado unicamente sobre el split de entrenamiento de Charades-STA (2.400 pares); la generalizacion a otros datasets de video temporal grounding no esta documentada.
- El objetivo placebo-controlled depende de los operadores de edicion definidos (swap, mask, blur, tshift, shuffle); su comportamiento frente a otros tipos de edicion no esta evaluado.
- Riesgo de alucinacion: no documentado en la informacion disponible, pero es un riesgo inherente a los modelos multimodales del base.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Time-R1-7B puede tener condiciones propias que deben verificarse antes de un despliegue en produccion.
- Solo 26 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion, no un modelo validado para produccion.
- El muestreo de video a 2 fps con maximo 768 frames limita la resolucion temporal en videos largos.

## Enlaces

- Hugging Face: https://huggingface.co/jinzijie-bupt/evidence-audit-timer1-7b-pc-a05-s0
- Modelo base: https://huggingface.co/Boshenxx/Time-R1-7B
- Paper: https://arxiv.org/abs/2611.30320
- Repositorio de codigo y evaluacion: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
