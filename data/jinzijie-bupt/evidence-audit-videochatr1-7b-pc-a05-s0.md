# jinzijie-bupt/evidence-audit-videochatr1-7b-pc-a05-s0

## Resumen

`evidence-audit-videochatr1-7b-pc-a05-s0` es un adaptador LoRA para el modelo de video-comprension VideoChat-R1_7B (OpenGVLab), desarrollado por el investigador jinzijie-bupt y publicado junto al articulo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (arXiv:2611.30320). El adaptador no busca mejorar la precision bruta en localizacion temporal de eventos en video, sino aumentar la dependencia del modelo respecto a la evidencia visual real: que la respuesta cambie cuando el evento se edita y se mantenga cuando se aplica una edicion placebo fuera del evento.

El modelo base VideoChat-R1_7B es un VLM de 7B parametros construido sobre Qwen2.5-VL, especializado en razonamiento temporal sobre video. Este adaptador anade un entrenamiento con un objetivo "placebo-controlado" (alpha = 0.5) sobre 2.400 pares del split de entrenamiento de Charades-STA, con operadores de edicion (swap, mask, blur, tshift, shuffle). El resultado es un adaptador pequeno (0,4 GB en el repo) que modifica unicamente el modelo de lenguaje, no la torre de vision.

Es relevante porque aborda un problema practico de los VLM en produccion: modelos que aciertan por sesgos del dataset (atajos) en lugar de por mirar el video. El adaptador esta pensado para investigacion y auditoria de evidencia, no como modelo generalista de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre VLM transformer (Qwen2.5-VL, base VideoChat-R1_7B) |
| Parametros totales | 7B en el modelo base; el adaptador LoRA es un subconjunto (r=16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las de Qwen2.5-VL) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); dos carpetas: raiz para transformers 4.51 y `transformers-v5/` para transformers 5.x |

## Arquitectura y entrenamiento

El adaptador se aplica sobre VideoChat-R1_7B, un VLM de 7B basado en Qwen2.5-VL con capacidad de razonamiento temporal sobre video. El LoRA tiene rango r=16, alpha=32, dropout 0,05 y se aplica a las proyecciones q/k/v/o y gate/up/down. Segun la model card, los pesos LoRA de la torre de vision quedaron a cero (por el gradient checkpointing usado en el entrenamiento con transformers 4.51), de modo que el adaptador modifica solo el modelo de lenguaje.

El entrenamiento usa el objetivo placebo-controlado descrito en la seccion 4 del paper: mantiene la verosimilitud de la respuesta ponderada por alpha, y anade dos margenes por cada operador de edicion. El primero exige que la respuesta anotada sea mas probable en el video limpio que en el video con el evento editado; el segundo exige que tambien sea mas probable que en un video con una edicion placebo emparejada fuera del evento. Un termino hinge limita la caida bajo la edicion placebo a 1,25 veces la caida de referencia mas 0,10. Los operadores de edicion son swap, mask, blur, tshift y shuffle (dos por ejemplo). Configuracion: alpha=0.5, beta=0.1, pesos de operador con Group-DRO, 2.400 pares de Charades-STA, 300 pasos de optimizador, acumulacion de gradiente 8, learning rate 5e-6, semilla 0, entrada de video a 2 fps y maximo 768 frames, plantilla de prompt `vchat`.

## Capacidades

- Localizacion temporal de eventos en video (video temporal grounding), en particular sobre el benchmark Charades-STA.
- Razonamiento temporal multi-paso sobre secuencias de video, heredado de VideoChat-R1_7B.
- Auditoria de evidencia: el modelo esta entrenado para que su respuesta dependa de la evidencia visual y no de atajos del dataset.
- Robustez ante ediciones del evento (swap, mask, blur, tshift, shuffle): la respuesta debe degradarse cuando el evento se altera.
- Invariancia ante ediciones placebo fuera del evento: la respuesta no debe cambiar si se edita una zona irrelevante.
- Comprension de video a 2 fps con hasta 768 frames de entrada.
- Capacidades del modelo base (descripcion de video, VQA visual) potencialmente disponibles, aunque el adaptador esta especializado en grounding temporal.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en video temporal grounding: usar el adaptador como linea base para medir dependencia de evidencia frente a VideoChat-R1_7B sin adaptar, comparando caidas de rendimiento bajo ediciones del evento y bajo placebos.
- Auditoria de modelos VLM existentes: el repositorio de codigo incluye scripts de evaluacion y auditoria (`--model  --adapter <repo>`) que permiten comprobar si un modelo acierta por evidencia o por atajo.
- Reproduccion de resultados del paper: el adaptador aparece en las tablas 3, 6, 7, 10, 11, 13, 14, 16, 19, 20 y 24 y en las figuras 1, 2, 4 y 5, por lo que sirve para replicar esas cifras.
- Analisis de robustez en pipelines de video: evaluar como se degrada un sistema de deteccion de acciones cuando el clip sufre oclusiones, desenfoques o desplazamientos temporales.
- Desarrollo de metodos de entrenamiento anti-atajo: usar la configuracion (alpha, beta, operadores, Group-DRO) como referencia para entrenar adaptadores similares sobre otros VLM.
- Docencia y formacion: ejemplo compacto (0,4 GB) de adaptador PEFT sobre un VLM de 7B para explicar objetivos de margen y control placebo en vision-lenguaje.
- Validacion de infraestructura PEFT: el repo incluye `tools/check_lora_keys.py` para verificar que el adaptador carga realmente bajo la version de transformers correcta, util en CI de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las tablas y figuras del paper (arXiv:2611.30320) para las cifras concretas, pero no las reproduce.

## Requisitos de hardware

- El adaptador pesa 0,4 GB; el coste real lo determina el modelo base de 7B.
- VRAM estimada para el base en bfloat16: aproximadamente 14-16 GB solo pesos, mas activaciones y cache de video (768 frames a 2 fps implican muchos tokens visuales).
- GPU recomendadas: A100 40/80 GB o H100 para evaluacion comoda con videos largos; RTX 4090 (24 GB) puede ser suficiente en bfloat16 con cuidado en el numero de frames, o en cuantizacion de 8/4 bits.
- Cabe en GPU de consumo (RTX 3090/4090, 24 GB) si se reduce el numero de frames o se cuantiza el base; no disponible confirmacion oficial.
- Despliegue: transformers 4.51.3 con peft 0.20 (o transformers 5.x con la subcarpeta `transformers-v5/` y peft 0.19.1 o superior). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-videochatr1-7b-pc-a05-s0 | 7B (base) + LoRA | no disponible | Grounding temporal con dependencia de evidencia | apache-2.0 | Hugging Face (adaptador) |
| OpenGVLab/VideoChat-R1_7B | 7B | no disponible | Grounding temporal y razonamiento de video | no disponible en la informacion | Hugging Face (modelo base) |
| Qwen2.5-VL (7B) | 7B | no disponible | VLM generalista | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparados en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El adaptador solo modifica el modelo de lenguaje: la torre de vision conserva los pesos del base, por lo que no corrige sesgos puramente visuales.
- Existe incompatibilidad silenciosa entre las carpetas de transformers 4.51 y 5.x: cargar el adaptador con la version equivocada no da error pero deja los pesos LoRA sin usar. Verificar con `tools/check_lora_keys.py`.
- Entrenado unicamente sobre Charades-STA (2.400 pares, 300 pasos): la generalizacion a otros dominios de video o a otros benchmarks de grounding no esta validada en la informacion disponible.
- El objetivo placebo-controlado puede reducir la precision bruta a cambio de mayor dependencia de evidencia; no es un adaptador orientado a maximizar metricas de accuracy.
- Riesgo de alucinacion inherente al modelo base de 7B; el adaptador no lo elimina.
- Idiomas soportados no documentados; no se garantiza comportamiento multilingue.
- Licencia apache-2.0 declarada para el adaptador, pero el uso comercial del modelo base VideoChat-R1_7B debe verificarse por separado.
- Proyecto de investigacion con 27 descargas y 0 likes en el momento de la consulta: soporte y mantenimiento limitados.
- No hay informacion sobre tool calling, agentes ni modo thinking; no asumir estas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/jinzijie-bupt/evidence-audit-videochatr1-7b-pc-a05-s0
- Modelo base: https://huggingface.co/OpenGVLab/VideoChat-R1_7B
- Paper: https://arxiv.org/abs/2611.30320
- Repositorio de codigo y scripts de evaluacion: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
