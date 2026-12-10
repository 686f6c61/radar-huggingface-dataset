# kwatiai/Kwati-Vision

## Resumen

Kwati-Vision es un adaptador LoRA de razonamiento espacial visual desarrollado por Kwati AI, integrado en la familia Kwati-LM1. Se construye sobre el backbone vision-language Qwen3-VL-2B-Instruct de Alibaba Qwen, un modelo de 2.000 millones de parametros que combina un encoder visual con un decoder de lenguaje. El adaptador se entrena especificamente sobre el subconjunto Visual Spatial Reasoning (VSR) del dataset HuggingFaceM4/the_cauldron, con el objetivo de mejorar la capacidad del modelo para responder preguntas sobre relaciones espaciales entre objetos en imagenes (izquierda/derecha, arriba/abajo, delante/detras).

El modelo resuelve un problema concreto: los modelos vision-language generalistas rinden de forma irregular en tareas de razonamiento espacial fino, que son criticas en robotica, accesibilidad y analisis de escenas. Kwati-Vision incrementa la precision en VSR del 77,02% del backbone al 82,83% tras el fine-tuning, con solo 17,4 millones de parametros entrenables (0,81% del total). Es relevante ahora porque demuestra que un ajuste LoRA ligero y de bajo coste (entrenado en una unica T4) puede mejorar de forma medible una capacidad concreta sin reentrenar el modelo base.

La relevancia practica esta en su eficiencia: el adaptador pesa unos 0,1 GB, se carga sobre el backbone con PEFT y permite desplegar un modelo de razonamiento espacial en hardware consumer. La licencia Apache 2.0 facilita su uso comercial, aunque el modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (backbone Qwen3-VL-2B-Instruct) + adaptador LoRA |
| Parametros totales | ~2.000 millones (backbone) + 17.432.576 entrenables en el adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el backbone admite las cuantizaciones de Qwen3-VL) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=16, lora_alpha=32, lora_dropout=0.05) aplicado sobre el backbone Qwen3-VL-2B-Instruct. Los modulos objetivo son q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, es decir, las proyecciones de atencion y las capas feed-forward del transformer. El backbone se mantiene congelado en FP16 y solo los pesos LoRA se entrenan en FP32, lo que da lugar a 17.432.576 parametros entrenables, un 0,8127% del total.

El entrenamiento se realizo sobre el subconjunto VSR de HuggingFaceM4/the_cauldron, con un split determinista a nivel de imagen (semilla 42, 90/10): 3.022 pares de entrenamiento y 332 pares de evaluacion no vistos. Se ejecuto 1 epoca (189 pasos de optimizador) con batch efectivo de 16 (micro_batch=2, grad_accum=8), schedule coseno con LR pico de 1e-4 y 10% de warmup, alcanzando una perdida media final de 0,0853. El entrenamiento cupo en una unica NVIDIA Tesla T4 con un pico de 10,07 GB de VRAM. El presupuesto de resolucion visual se fijo en min_pixels = 256*32*32 y max_pixels = 512*32*32.

## Capacidades

- Razonamiento espacial visual: responde preguntas sobre relaciones espaciales entre objetos en una imagen (izquierda/derecha, arriba/abajo, delante/detras).
- Comprension de imagenes y respuesta visual a preguntas (VQA) heredada del backbone Qwen3-VL-2B-Instruct.
- Generacion de texto condicionada a imagen mediante el chat template del backbone.
- Soporte de conversacion multi-turno con imagenes (segun el formato de mensajes del backbone).
- Capacidades de tool calling y agentes: no documentadas en la informacion proporcionada para este adaptador.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking: no documentado en la informacion proporcionada.

## Casos de uso

- Verificacion de relaciones espaciales en imagenes: dado un par de objetos, el modelo responde si uno esta a la izquierda, derecha, encima o debajo del otro. Es adecuado porque el adaptador se entreno especificamente sobre el dataset VSR.
- Analisis de escenas para robotica: interpretar la disposicion relativa de objetos en una camara para planificar manipulacion o navegacion basica, aprovechando la mejora de precision en VSR.
- Accesibilidad visual: describir la posicion relativa de elementos en una imagen para usuarios con discapacidad visual, con respuestas cortas y deterministas (do_sample=False).
- Control de calidad en entornos industriales: comprobar si un componente esta colocado en la posicion correcta respecto a otro en una imagen de inspeccion.
- Anotacion asistida de datasets espaciales: pre-etiquetar pares objeto-relacion para acelerar el etiquetado humano en pipelines de datos visuales.
- Prototipado de bajo coste: desplegar un modelo de razonamiento espacial en una GPU consumer o incluso en T4, gracias al tamano del adaptador (0,1 GB) y a la carga via PEFT.
- Educacion y evaluacion: generar preguntas y respuestas de tipo si/no sobre disposiciones espaciales en material didactico.

## Benchmarks y rendimiento

Evaluacion sobre split held-out a nivel de imagen (semilla 42, 90/10, 332 pares no vistos):

| Modelo | Precision VSR | Aciertos / Total |
|---|---|---|
| Backbone (pre-adapter) | 77,02% | no disponible |
| Kwati-Vision (LoRA r=16, alpha=32) | 82,83% | 275 / 332 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento uso un pico de 10,07 GB en FP16 sobre T4; la inferencia en FP16 requiere aproximadamente esa misma franja (backbone de 2B en FP16 mas overhead).
- GPU recomendadas: NVIDIA Tesla T4 (validada en entrenamiento), RTX 3090, RTX 4090, A100, H100.
- Cabe en GPU consumer: si, en tarjetas con al menos 10-12 GB de VRAM en FP16; con cuantizacion del backbone (4/8 bits) cabria en GPUs de 8 GB o menos, aunque la cuantizacion del adaptador no esta documentada.
- Opciones de despliegue: transformers + peft (metodo oficial documentado). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VSR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kwati-Vision (este) | 2B + LoRA 17,4M | no disponible | 82,83% | Apache 2.0 | Hugging Face |
| Qwen3-VL-2B-Instruct (backbone) | 2B | no disponible | 77,02% | no disponible en la informacion | Hugging Face |
| Alternativas VSR especializadas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado unicamente sobre el subconjunto VSR: puede degradar otras capacidades del backbone o no generalizar a tareas espaciales fuera de la distribucion del dataset.
- Solo declara soporte para ingles; el rendimiento en castellano u otros idiomas no esta validado.
- Riesgo de alucinacion inherente al backbone de 2B; las respuestas espaciales deben validarse en produccion.
- Evaluacion con solo 332 pares de test; la mejora de ~5,8 puntos tiene un margen de error estadistico no reportado.
- No se documentan sesgos especificos ni evaluaciones de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del backbone Qwen3-VL-2B-Instruct por separado.
- El adaptador requiere cargar el backbone completo; no es un modelo autonomo.
- No se documentan capacidades de tool calling, agentes ni thinking mode para este adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kwatiai/Kwati-Vision
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceM4/the_cauldron
- Libreria PEFT: https://github.com/huggingface/peft
- No se han encontrado papers, blogs, repos ni demos adicionales en la informacion proporcionada.
