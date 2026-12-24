# iclropen/evidence-audit-qwen7b-pc-a05-16frames-8434pairs-s0

## Resumen

`evidence-audit-qwen7b-pc-a05-16frames-8434pairs-s0` es un adaptador LoRA desarrollado por el grupo de investigacion `iclropen` (autoria anonimizada para la revision de ICLR 2027, con codigo publicado bajo la cuenta `jinzijie-bupt`) sobre el modelo base Qwen2.5-VL-7B-Instruct. Su proposito es el video temporal grounding en el dataset Charades-STA, es decir, localizar en el tiempo el intervalo de un video donde ocurre una accion descrita en texto. El adaptador no ensena al modelo a responder mejor, sino a depender realmente de la evidencia visual: la contribucion principal del trabajo es el objetivo "placebo-controlled", que penaliza que el modelo acierte sin apoyarse en los fotogramas relevantes.

La relevancia tecnica esta en la metodologia mas que en el rendimiento bruto: el checkpoint se entrena con un objetivo que combina la verosimilitud de la respuesta (ponderada por un factor α) con dos margenes por operador de edicion, de modo que la respuesta anotada sea mas probable sobre el video limpio y sobre un video con una edicion placebo externa al evento que sobre el video con el evento editado. El adaptador ocupa 0,2 GB en el repositorio, se aplica sobre un modelo de 7B y ha sido entrenado con 8.434 pares de entrenamiento, 16 fotogramas por video y semilla 0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct (transformer multimodal de vision-lenguaje) |
| Parametros totales | 7B en el modelo base; rango LoRA r=16, alpha=32, dropout 0,05 (adaptador de 0,2 GB en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles en la model card (heredados del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se inyecta sobre Qwen2.5-VL-7B-Instruct con LoRA de rango 16, alpha 32 y dropout 0,05 en las proyecciones q/k/v/o y gate/up/down. Los pesos base permanecen congelados y el repositorio solo almacena los deltas LoRA. La entrada de video se construye muestreando 16 fotogramas por video de forma uniforme y usando la plantilla de prompt `timer1_default`.

El entrenamiento aplica el objetivo placebo-controlled descrito en la Seccion 4 del paper: se mantiene la verosimilitud de la respuesta ponderada por α = 0,5 y se anaden dos margenes por cada operador de edicion (swap, mask, blur, tshift, shuffle, dos por ejemplo). El margen exige que la respuesta anotada sea mas probable en el video limpio y en un video con edicion placebo fuera del evento que en el video con el evento editado, con una restriccion de bisagra que limita la caida bajo el placebo segun el modelo de referencia. Los pesos de los operadores se ajustan con Group-DRO, con β = 0,1 y un limite de caida placebo de ≤ 1,25 × caida de referencia + 0,10. Se usaron 8.434 pares del split de entrenamiento de Charades-STA, 1.055 pasos de optimizador, acumulacion de gradiente 8, learning rate 5e-6 y semilla 0. El entrenador empleado es una revision anterior del trainer con entrada de 16 fotogramas que no forma parte de la release de codigo.

## Capacidades

- Video temporal grounding: dada una descripcion textual y un video, predice los intervalos temporales en los que ocurre el evento.
- Evaluacion de dependencia de evidencia: el adaptador esta disenado para que las respuestas dependan de los fotogramas relevantes y no de atajos textuales o del sesgo del dataset.
- Razonamiento multimodal sobre 16 fotogramas muestreados uniformemente por video.
- Hereda del modelo base las capacidades de Qwen2.5-VL-7B-Instruct (interpretacion de imagenes, texto y generacion), aunque el adaptador solo modifica su comportamiento en la tarea de grounding.
- Soporte de tool calling, function calling, modo thinking y agentes: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas; no hay datos de idiomas en la model card.

## Casos de uso

- Localizacion automatica de eventos en video archivado: permitir que un buscador devuelva el minuto exacto de un video dentro de un archivo de Charades-STA o de material similar, en lugar de devolver el video completo.
- Auditoria de evidencia en pipelines de etiquetado: el objetivo placebo-controlled permite detectar anotaciones donde el modelo acierta sin mirar los fotogramas relevantes, lo que sirve para depurar datasets de video.
- Investigacion en groundedness multimodal: servir de linea base y de checkpoint de comparacion para estudiar cuanto depende un VLM de la evidencia visual en tareas temporales.
- Generacion de clips para plataformas de video: a partir de una consulta en lenguaje natural, cortar los tramos relevantes para previsualizacion o resumenes.
- Analisis de cumplimiento en el sector audiovisual: marcar en el video el tramo donde aparece una accion susceptible de revision, reduciendo el tiempo de visionado manual.
- Benchmarking de robustez frente a perturbaciones: el adaptador y los scripts de evaluacion permiten medir la caida de rendimiento bajo operaciones de edicion (swap, mask, blur, tshift, shuffle) y comparar contra el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card indica que el checkpoint aparece en las tablas 6, 7, 10 y 13 del paper y en la tabla 23 del apendice F de la version revisada, pero esos valores no se reproducen aqui. El paper de referencia es *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (arXiv:2611.30320).

## Requisitos de hardware

- El adaptador es de 0,2 GB; el consumo de VRAM viene dominado por el modelo base Qwen2.5-VL-7B-Instruct.
- Con el modelo base en bfloat16 se necesita aproximadamente 15-16 GB de VRAM para pesos; el pico durante la inferencia con 16 fotogramas es mayor y no se ha medido en esta informacion.
- GPU recomendadas: A100 40/80 GB, H100 y L40S para inferencia comoda; una RTX 4090 (24 GB) puede ejecutar el modelo base en bfloat16 con carga ajustada, y GPUs de 16 GB requieren cuantizacion o descarga parcial.
- El ejemplo de la model card usa `device_map="auto"` con `torch_dtype=torch.bfloat16`.
- Versiones obligatorias: transformers 5.x (probado con 5.12.1) y peft 0.19.1 o superior. Con transformers 4.51 se generan nombres de modulo distintos y el adaptador puede cargarse sin error pero quedarse sin aplicar, por lo que hay que usar la version indicada y validar con `tools/check_lora_keys.py`.
- Opciones de despliegue adicionales (vLLM, llama.cpp, Ollama, TGI): no documentadas para este adaptador en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-qwen7b-pc-a05-16frames-8434pairs-s0 | 7B base + LoRA r=16 | No disponible | Video temporal grounding (Charades-STA) | Apache 2.0 | Hugging Face (`iclropen`) |
| Qwen/Qwen2.5-VL-7B-Instruct | 7B | No disponible en esta informacion | VLM generalista, sin adaptacion a grounding | Apache 2.0 | Hugging Face |
| Adaptadores del mismo paper en `jinzijie-bupt` | 7B base + LoRA | No disponible | Variantes de objetivo placebo-controlled | No disponible | Hugging Face (`jinzijie-bupt`) |
| Otros modelos de video temporal grounding | No disponible | No disponible | Video temporal grounding | No disponible | No disponible |

## Limitaciones y advertencias

- La model card conserva la nota original de release anonimo para la revision de ICLR 2027: el checkpoint se mantiene sin cambios y el paper se ha aceptado bajo los nombres de los autores.
- El adaptador depende de la version de transformers: con 4.51 los pesos LoRA pueden quedar sin efecto sin lanzar error. Cualquier integracion en produccion debe fijar `transformers>=5.12` y `peft>=0.19.1` y verificar las claves cargadas.
- La entrada se limita a 16 fotogramas muestreados uniformemente por video, y la plantilla de prompt es `timer1_default`; cambiar la estrategia de muestreo o el prompt puede degradar el rendimiento.
- El entrenamiento se ha realizado exclusivamente con los 8.434 pares de Charades-STA; el comportamiento fuera de ese dominio no esta documentado.
- No hay datos de sesgos, idiomas ni tasas de alucinacion en la informacion proporcionada.
- El uso comercial esta permitido por Apache 2.0, pero conviene revisar las condiciones del modelo base Qwen2.5-VL-7B-Instruct y citar el paper (arXiv:2611.30320).
- El pipeline de `transformers` figura como no disponible en los metadatos del repositorio, pese a que la model card proporciona codigo de carga con PEFT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iclropen/evidence-audit-qwen7b-pc-a05-16frames-8434pairs-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Paper: https://arxiv.org/abs/2611.30320
- Codigo: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos de los autores: https://huggingface.co/jinzijie-bupt
- Pagina del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Scripts y codigo del release anonimo: https://huggingface.co/iclropen/evidence-audit-code
