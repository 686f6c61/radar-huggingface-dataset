# matched-ports-anon/Qwen2.5-7B-q7thai-TN-100k

## Resumen

Qwen2.5-7B-q7thai-TN-100k es un checkpoint de referencia publicado por el usuario anonimo matched-ports-anon como parte del benchmark del articulo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (en revision, 2027). No es un producto conversacional: es la referencia T_N del objetivo `nectec/OpenThaiLLM-Prebuilt-7B` tras aplicar la receta completa de instruction tuning del benchmark (100.000 ejemplos), pensada para reproducir las puntuaciones de referencia y comparar metodos de portado de ajuste de instrucciones entre modelos emparentados.

El modelo parte de `nectec/OpenThaiLLM-Prebuilt-7B` (que a su vez deriva de `Qwen/Qwen2.5-7B`) y se ha entrenado con ajuste supervisado completo (full fine-tune) sobre una mezcla derivada de Tulu 3 SFT de OLMo 2. Pertenece a la familia Qwen2.5 con 7.615.616.512 parametros totales y pesos en safetensors en bfloat16; el repositorio ocupa 15,2 GB.

Su relevancia es metodologica: sirve como referencia "entrenada de verdad" frente a la que comparar tecnicas de portado de vectores de chat sobre modelos con preentrenamiento continuado, uno de los nueve objetivos de estres del benchmark, aqui el objetivo de idioma tailandes (`q7thai`). El propio autor advierte explicitamente que su uso queda restringido al benchmark y al analisis de diferencias de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2.5 con atencion eager |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 1.024 tokens durante el entrenamiento (secuencias truncadas); contexto operativo maximo no disponible |
| Tipos de cuantizacion | No disponible (solo se publica copia en bfloat16; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | No disponible; los datos de entrenamiento son mayoritariamente en ingles y el modelo base es de Qwen2.5 |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors por shards, bfloat16, mas config.json, generation_config.json, tokenizer, chat_template.jinja y SHA256SUMS |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only de la familia Qwen2.5 (configuracion de Qwen2.5-7B), con atencion eager. El checkpoint deriva de `nectec/OpenThaiLLM-Prebuilt-7B` (commit `78674cb545c04887a3cbe3e96769dbdb94d909a4`), un modelo continuamente preentrenado para tailandes a partir de `Qwen/Qwen2.5-7B`. El entrenamiento es un ajuste supervisado full-parameter con TRL `SFTTrainer` (transformers 5.17.0): una epoca, 3.125 pasos de optimizador, batch efectivo 32 (4 por dispositivo x 8 de acumulacion), AdamW con betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1,0, learning rate pico 5e-6 con 10 pasos de warmup y decaimiento lineal hasta cero. Pesos en float32 con autocast en bfloat16, gradient checkpointing y semillas de entrenamiento y datos a 0.

Los datos son la mezcla Tulu 3 SFT tal como se publico para OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split train), barajada con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como maximo 6.000 caracteres. Se uso la plantilla de chat de `Qwen/Qwen2.5-7B-Instruct` y su tokenizer, con perdida sobre tokens de prompt y respuesta. El coste computacional fue de aproximadamente 3,6 horas-GPU en una NVIDIA H200 por ejecucion completa. El mismo lote y orden se aplicaron al modelo donante (`matched-ports-anon/Qwen2.5-7B-donor-B-100k`) y a cada objetivo de la familia, lo que permite analisis de diferencias de pesos entre ejecuciones emparejadas.

## Capacidades

- Generacion de texto conversacional con formato de chat Qwen2.5-Instruct, orientada a la evaluacion del benchmark.
- Seguimiento de instrucciones restringidas, medido con IFEval a nivel de prompt (strict).
- Aprendizaje de formato de conversacion y perdida de supervision sobre prompt y respuesta.
- Capacidades multilingues no evaluadas: los datos de entrenamiento son mayoritariamente en ingles y no se midio la calidad en tailandes ni en el dominio del objetivo mas alla de las tareas reportadas.
- No incluye optimizacion de preferencias, ajuste de seguridad ni evaluacion de seguridad.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible (no documentado en la informacion proporcionada).
- Vision, audio, modo de razonamiento: no disponibles.

## Casos de uso

- Reproduccion de las puntuaciones de referencia del benchmark: cargar el checkpoint con transformers 5.x o vLLM y evaluar con los scorers del benchmark en bfloat16 y decodificacion greedy, para obtener la referencia T_N frente a la que medir cualquier metodo de portado.
- Analisis de diferencias de pesos entre ejecuciones emparejadas: comparar tensores de este checkpoint con los del donante `matched-ports-anon/Qwen2.5-7B-donor-B-100k` para estudiar como se distribuye el cambio producido por la receta de ajuste en un modelo con preentrenamiento continuado.
- Comparacion de metodos de portado de vectores de chat: usar la puntuacion IFEval de este modelo (55,8% frente a 32,0% sin ajustar) como denominador de la proporcion de exito de cada metodo, dado que el benchmark define esa proporcion como (metodo - sin ajustar) / (este modelo - sin ajustar).
- Evaluacion del efecto de la receta de ajuste sobre un objetivo de idioma concreto: emplear `q7thai` como caso de estudio de los nueve objetivos de estres donde el portado directo de vectores de chat fracasa.
- Referencia para la rama "propia primeros 5%" (T5): el autor indica que el checkpoint puede usarse tambien como referencia en ese protocolo, donde T5 obtiene 38,1% en IFEval.
- Validacion de pipelines de evaluacion: el modelo permite comprobar que un pipeline de `lm-evaluation-harness` (0.4.13) mas vLLM (0.31.0) reproduce las cifras canonicas antes de lanzar experimentos comparativos a mayor escala.

## Benchmarks y rendimiento

| Benchmark | Untuned target | T5 (propia primeros 5%) | Este modelo (T_N) |
|---|---|---|---|
| IFEval, prompt-level strict, 541 prompts, greedy, corte en primer token de fin de turno, seed 0 | 32,0% | 38,1% | 55,8% |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 15,2 GB solo para pesos en bfloat16; con overhead de contexto debe preverse aproximadamente 18-20 GB para una GPU.
- GPU recomendadas: NVIDIA H200 (usada para el entrenamiento e inferencia del benchmark), A100 80 GB, H100; en consumer GPU encaja por memoria en RTX 3090, RTX 4090 o RTX 5090 de 24 GB en bfloat16, aunque no hay cuantizaciones oficiales publicadas para reducir memoria.
- Opciones de despliegue: vLLM (version del protocolo del benchmark, 0.31.0) y transformers 5.x (el config usa `rope_parameters` y `dtype`); no se han publicado conversiones a GGUF, Ollama, llama.cpp ni TGI en este repositorio.
- Latencia y throughput: no disponibles; el coste documentado es de aproximadamente 3,6 horas-GPU en una H200 para una ejecucion completa de entrenamiento, no de inferencia.
- Precision: bfloat16 es la copia publicada; los pesos float32 no se publican.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de entrenamiento | Rendimiento IFEval (strict, prompt-level) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-q7thai-TN-100k (este modelo) | 7.615.616.512 | 1.024 tokens | 55,8% | Apache 2.0 | Hugging Face, safetensors, 72 descargas, 0 likes |
| nectec/OpenThaiLLM-Prebuilt-7B (objetivo sin ajustar) | no disponible en la informacion proporcionada | no disponible | 32,0% | no disponible en la informacion proporcionada | Hugging Face |
| matched-ports-anon/Qwen2.5-7B-donor-B-100k (donante) | no disponible en la informacion proporcionada | misma receta | no disponible | no disponible en la informacion proporcionada | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct (referencia de plantilla) | familia Qwen2.5-7B | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Uso fuera de alcance segun el propio autor: no debe emplearse como asistente ni en ningun producto, ni en usos medicos, legales o financieros, ni en usos prohibidos por las licencias o los terminos de uso aceptable del modelo base.
- Solo se aplico ajuste supervisado: sin optimizacion de preferencias, sin ajuste de seguridad y sin evaluacion de seguridad; puede generar texto falso, danino u ofensivo.
- Una sola receta y una sola semilla de entrenamiento: en el articulo, reentrenar con otra semilla movio IFEval hasta 3,2 puntos.
- Ruido de evaluacion: reevaluar el mismo modelo en otro trabajo movio IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos; los metodos solo deben compararse dentro de un mismo trabajo de evaluacion.
- La receta incluye Persona-IF, escrito para los tipos de restriccion que evalua IFEval, por lo que la mejora en IFEval es esperable; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Los datos de entrenamiento son mayoritariamente en ingles y no se midio la calidad en el idioma del objetivo (tailandes) ni en su campo mas alla de las tareas reportadas.
- Todas las puntuaciones se obtuvieron con la plantilla de chat de `Qwen/Qwen2.5-7B-Instruct` en un commit fijado; el `chat_template.jinja` del repositorio es el guardado con el tokenizer en el momento del entrenamiento.
- Se publica una copia en bfloat16 redondeada desde los pesos float32 de entrenamiento; los pesos float32 no estan disponibles, por lo que existen diferencias de redondeo respecto a ellos.
- Terminos de los datos: la mezcla Tulu 3 SFT de OLMo 2 incluye partes bajo ODC-BY y subconjuntos generados por modelos de terceros cuyos terminos aplican a sus salidas; conviene revisarlos para cualquier uso mas alla de la investigacion.
- Licencia Apache 2.0 heredada del objetivo y del base; aun asi, la model card restringe explicitamente su uso a referencia de benchmark y analisis de pesos.
- No hay cuantizaciones oficiales (GGUF, GPTQ, AWQ) publicadas, lo que limita el despliegue en entornos de memoria reducida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-q7thai-TN-100k
- Modelo objetivo: https://huggingface.co/nectec/OpenThaiLLM-Prebuilt-7B
- Modelo base de familia: https://huggingface.co/Qwen/Qwen2.5-7B
- Modelo donante: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Articulo de referencia: "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models", anonimo, en revision, 2027 (sin DOI disponible en la informacion proporcionada)
