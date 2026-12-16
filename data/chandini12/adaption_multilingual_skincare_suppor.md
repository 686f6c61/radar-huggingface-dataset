# chandini12/adaption_multilingual_skincare_suppor

## Resumen

`adaption_multilingual_skincare_suppor` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `google/gemma-3-4b-pt`, un transformer denso de 4.000 millones de parametros de la familia Gemma 3 de Google. Lo publica el usuario `chandini12` y ha sido generado mediante SFT (supervised fine-tuning) con la plataforma AutoScientist de Adaption Labs sobre un conjunto de datos denominado `multilingual_skincare_support`.

El adaptador especializa el modelo base en tareas de atencion y asesoramiento en cuidado de la piel, con enfasis en conversaciones multilingues en ingles, hindi y kannada. El entrenamiento se realizo en precision mixta BF16 con pesos maestros FP32, y el adaptador se guarda en FP32 sin cuantizar, con rango LoRA de 32 y alpha de 64 sobre los modulos de proyeccion `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`.

Su relevancia es limitada pero ilustrativa: es un ejemplo de adaptacion ligera y de bajo coste de un modelo abierto de 4B para un dominio vertical concreto, con un volumen de datos muy reducido (1.068 filas) y una evaluacion reportada de un 63% de win rate frente al modelo base en el dominio general. No obstante, la informacion publicada es escasa y el modelo no cuenta con descargas ni validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3 text), adaptador LoRA sobre modelo base |
| Parametros totales | 4B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Adaptador guardado en FP32; entrenamiento en BF16 mixto; cuantizaciones del modelo base no especificadas |
| Idiomas soportados | Ingles (en), hindi (hi), kannada (kn) |
| Licencia | other (heredada de la licencia de Gemma 3) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-pt`, un transformer denso de 4.000 millones de parametros. El entrenamiento se realizo mediante SFT con LoRA de rango 32 (`lora_r=32`), `lora_alpha=64`, `lora_dropout=0`, sobre los modulos `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`. Los hiperparametros incluyen 6 epocas, learning rate de 5e-5, scheduler coseno con 0,5 ciclos, warmup ratio de 0,05, weight decay de 0,01, `max_grad_norm=1`, `train_on_inputs=false` y batch size maximo. Se realizaron 5 evaluaciones durante el entrenamiento.

Los datos de entrenamiento consisten en 1.068 filas de datos adaptados con una distribucion de dominios muy sesgada hacia `product-advice` (28%) y `fashion-beauty` (28%), seguidas de `corporate-business` (16%) y `medical` (7%); el resto de dominios tienen proporciones marginales o nulas. No se especifica el numero de tokens de entrenamiento ni la composicion linguistica del dataset. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en el dominio de cuidado de la piel y asesoramiento de productos.
- Conversacion multilingue en ingles, hindi y kannada, segun los idiomas declarados.
- Instrucciones en formato de prompt plano (`### Instruction:` / `### Response:`), ya que el modelo base no dispone de plantilla de chat.
- Aprendizaje especifico de dominio mediante adaptador LoRA fusionable con el modelo base para inferencia.
- No se reportan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistencia en atencion al cliente de ecommerce de cosmetera: el adaptador puede responder consultas sobre rutinas y productos en ingles, hindi y kannada, aprovechando el ajuste sobre datos de `product-advice` y `fashion-beauty`.
- Recomendacion de rutinas de cuidado de la piel: el modelo puede generar recomendaciones personalizadas a partir de descripciones del tipo de piel del usuario, siempre con supervision humana por el riesgo de alucinacion en ambito dermatologico.
- Soporte multilingue en mercados de India: permite atender a usuarios en hindi y kannada sin desplegar modelos separados por idioma, al estar el adaptador entrenado sobre esos idiomas.
- Clasificacion y redaccion de respuestas en centros de estetica: util para generar borradores de respuestas a preguntas frecuentes sobre productos y tratamientos.
- Integracion en pipelines de generacion aumentada (RAG): el adaptador puede combinarse con una base documental de productos para reducir alucinaciones en recomendaciones.
- Prototipado rapido de asistentes verticales: al ser un adaptador LoRA de bajo coste sobre un modelo de 4B, sirve como base para experimentar con fine-tuning de dominio antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Dominio | Win rate vs. modelo base |
|---|---|
| general | 63% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es el win rate del 63% frente al modelo base en el dominio general, evaluado sobre un conjunto de test held-out in-distribution y un conjunto de test especifico de dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia, un modelo base de 4B en BF16 requiere del orden de 8-10 GB de VRAM, y en cuantizacion de 4 bits del orden de 3-4 GB, aunque estos valores no estan confirmados por el autor.
- GPU recomendadas: no especificadas por el autor; el modelo base de 4B es compatible con GPU consumer de gama alta (RTX 3090, RTX 4090) y con GPU de datacenter (A100, H100).
- Cabe en GPU consumer: si, previsiblemente en GPU con 8 GB o mas en cuantizacion, aunque no confirmado.
- Opciones de despliegue: el autor documenta `transformers` + `peft` + `accelerate`, con fusion del adaptador mediante `merge_and_unload()`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_multilingual_skincare_suppor | 4B (base) + LoRA | no disponible | 63% win rate vs. base | other | Hugging Face, 0 descargas |
| google/gemma-3-4b-pt | 4B | no disponible | referencia base | Gemma Terms | Hugging Face |
| Adaptadores LoRA de dominio comparables | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas equivalentes; los modelos comparables de la misma categoria (adaptadores LoRA de dominio sobre Gemma 3 4B) no estan identificados en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset de entrenamiento muy reducido (1.068 filas) y con distribucion de dominios sesgada hacia `product-advice` y `fashion-beauty`, lo que limita la generalizacion fuera de esos ambitos.
- Riesgo de alucinacion en recomendaciones de cuidado de la piel, con posible impacto en la salud del usuario; no debe usarse como sustituto de consejo dermatologico profesional.
- Evaluacion limitada a un unico win rate del 63% en dominio general; no hay benchmarks estandar ni evaluacion por idioma.
- Licencia `other` heredada de Gemma 3: es necesario revisar los terminos de uso de Gemma antes de cualquier despliegue comercial.
- El modelo base no tiene plantilla de chat, por lo que el formato de prompt debe respetarse manualmente (`### Instruction:` / `### Response:`).
- No se especifica la longitud de contexto soportada ni el comportamiento en conversaciones multi-turno.
- Sin descargas ni validacion de la comunidad; el adaptador no ha sido contrastado externamente.
- El autor no documenta sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/chandini12/adaption_multilingual_skincare_suppor
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Plataforma de entrenamiento: https://adaptionlabs.ai
