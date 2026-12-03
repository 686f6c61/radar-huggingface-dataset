# bipul22/Gemma-4-26B-A4B-Decision-LoRA

## Resumen

Gemma-4-26B-A4B-Decision-LoRA es una coleccion de adaptadores LoRA publicada por el usuario bipul22 sobre el modelo base google/gemma-4-26B-A4B-it, un modelo multimodal image-text-to-text de Google con arquitectura MoE (26B parametros totales, 4B activos por token segun la nomenclatura A4B). Los adaptadores no anaden capacidad generativa: transforman el modelo en un "modelo de decision" que emite una unica respuesta tokenizada (max_tokens=1) con probabilidades calibradas extraidas via top_logprobs. El objetivo es ofrecer una API de decisiones (/v1beta/decisions) con coste cero de verbosidad de salida y latencia de un solo token.

La propuesta tecnica se articula en dos variantes. "System 1" es un ajuste directo supervisado sobre etiquetas ground-truth en tres primitivas estructuradas: choice (seleccion categorica A..Z con orden de opciones barajado en entrenamiento), noul (predicado binario Si/No calibrado) y score (rubrica ordinal 0..9 con regularizacion Brier). "System 1.5" destila trazas de razonamiento chain-of-thought del propio Gemma 4 (enable_thinking=True) en un unico token de salida, preservando calibracion de incertidumbre mediante mezcla de probabilidades con temperatura suavizada.

El interes practico reside en el patron: sustituir llamadas generativas costosas por clasificaciones de un token calibradas, servidas con vLLM y Automatic Prefix Caching. Los adaptadores son pequenos (11,5M parametros entrenables, 0,386% del total), se distribuyen bajo licencia Apache-2.0 y estan pensados para despliegue sobre la variante cuantizada AWQ 4-bit del modelo base. El repo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un proyecto muy reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE multimodal Gemma 4 (image-text-to-text) |
| Parametros totales | 26B en el modelo base; 11,5M parametros entrenables en el adaptador (0,386%) |
| Parametros activos | 4B en el modelo base (nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AWQ 4-bit para el modelo base (cyankiwi/gemma-4-26B-A4B-it-AWQ-4bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica exclusivamente a las proyecciones de atencion del language model del modelo base: q_proj, k_proj, v_proj y o_proj, con rango r=16 y lora_alpha=32, sobre el patron de modulo r".*language_model.*\.(q_proj|k_proj|v_proj|o_proj)$". El entrenamiento se realizo con vLLM y Automatic Prefix Caching, y el modelo base recomendado es la variante AWQ 4-bit. La cabeza visual del modelo base emplea tokenizacion de vision 2D-RoPE de alta resolucion (16x16), relevante para las tareas multimodales incluidas en el corpus.

El corpus de entrenamiento combina datasets publicos multimodales y de razonamiento: tanganke/dtd, timm/oxford-iiit-pet, nelorth/oxford-flowers (102 clases), ethz/food101 (101 clases), google/boolq y allenai/ai2_arc. La version v1 usa 1.200 muestras de entrenamiento y 365 de validacion a 512px durante 2 epocas con cross-entropy dura. La version v2 escala a 5.000 muestras de entrenamiento y 500 de validacion a 1024px, de las cuales 2.000 se generaron con enable_thinking=True a temperatura 5.0 y blend 0.45, y 3.000 con etiquetas gold; se aplica destilacion con kl_alpha=0.35, kd_T=3.5, regularizacion Brier 0.1 y perdida ordinal para la primitiva score. Las temperaturas de calibracion publicadas son T_choice/T_noul/T_score de 1.30/2.30/1.50 para System 1 y 2.00/3.10/1.40 para System 1.5 v2.

## Capacidades

- Decision categorica de un token (primitiva choice): seleccion entre opciones A..Z, con orden de candidatos barajado durante el entrenamiento para evitar sesgo posicional.
- Predicado binario calibrado (primitiva noul): probabilidad Si/No con temperatura de calibracion dedicada.
- Puntuacion ordinal (primitiva score): rubrica 0..9 con regularizacion ordinal y Brier para preservar la estructura del orden.
- Extraccion de top_logprobs calibrados: la API devuelve distribuciones de probabilidad sobre las opciones, no solo la etiqueta ganadora.
- Destilacion de razonamiento en un token: System 1.5 captura parte de la senal de cadenas de pensamiento del profesor sin coste de tokens de salida.
- Procesamiento multimodal image-text-to-text heredado del modelo base (clasificacion de imagenes con prompt textual).
- Servicio via vLLM con Automatic Prefix Caching: reutilizacion de prefijos para amortizar el coste de contexto en consultas multiples.
- No soporta tool calling ni function calling de forma nativa en el adaptador; la salida esta restringida a un token.
- Capacidades multilingues limitadas al ingles declarado en la model card.

## Casos de uso

- Clasificacion de imagenes de grano fino en produccion: el adaptador emite una etiqueta categorica en un token sobre datasets como Oxford Flowers o Food-101, con latencia de 55,5 ms por consulta single-question en RTX A6000, lo que permite integrarlo en pipelines de inspeccion visual de alta cadencia.
- Moderacion binaria calibrada: usar la primitiva noul para decidir Si/No (por ejemplo, si una imagen cumple una politica) obteniendo una probabilidad calibrada que permite fijar umbrales operativos sin recalibrar a posteriori.
- Enrutamiento de consultas en sistemas RAG: decidir a que sub-agente o indice dirigir una peticion mediante choice de un token, reduciendo el coste frente a una llamada generativa completa.
- Puntuacion de calidad ordinal: evaluar la calidad de un resultado (0..9) con la primitiva score y su perdida ordinal, util para ranking y filtrado en pipelines de generacion.
- Verificacion de respuestas en agentes: dado un par pregunta/respuesta, el modelo emite una probabilidad binaria de correccion calibrada, sirviendo como guardarrail de bajo coste antes de devolver la respuesta al usuario.
- Clasificacion de imagenes medicas o industriales con umbral de confianza: la calibracion por temperatura permite fijar umbrales de derivacion a revision humana cuando la probabilidad cae por debajo de un valor configurable.
- Evaluacion de modelos como juez: sustituir un LLM-juez generativo por una decision de un token con logprobs, reduciendo coste y latencia en la evaluacion de lotes grandes.

## Benchmarks y rendimiento

| Adaptador | Precision de validacion publica | Calibracion (T_choice / T_noul / T_score) | Latencia RTX A6000 (1-Q / 6-Q APC) |
|---|---|---|---|
| system1/ | 93,0% (val_loss 0,2608) | 1,30 / 2,30 / 1,50 | no disponible |
| system-1.5-v1/ | 92,5% (epoca 1) / 91,5% (epoca 2) | usa calibration/ o sin calibrar | no disponible |
| system-1.5-v2/ | 84,0% (epoca 1 en validacion de 4 dominios) | 2,00 / 3,10 / 1,40 | 55,5 ms (min 50,7 ms) / 138,3 ms (min 113,0 ms) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son de validacion interna sobre los splits descritos, no comparables directamente con benchmarks publicos.

## Requisitos de hardware

- VRAM estimada: el modelo base en AWQ 4-bit ocupa aproximadamente 13-15 GB de pesos; con overhead de KV cache y activaciones, se recomienda un minimo de 24 GB para inferencia comoda.
- GPU recomendadas: RTX A6000 (48 GB, usada en las mediciones del autor), A100 40/80 GB, H100 80 GB para mayor throughput. Las RTX 4090 (24 GB) pueden alojar la variante AWQ 4-bit con contexto limitado.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 con la variante AWQ 4-bit y contexto moderado; no cabe en GPUs de 16 GB o menos.
- Opciones de despliegue: vLLM con soporte de LoRA y Automatic Prefix Caching (recomendado por el autor); llama.cpp no soporta el adaptador directamente ya que el repo solo publica safetensors PEFT. Existe un repo companion con GGUFs para el modelo Inkling-2-Mini, no para este adaptador.
- Latencia y throughput: 55,5 ms por consulta single-question y 138,3 ms para 6 preguntas agrupadas con prefix caching en RTX A6000, segun el autor. No se publica throughput agregado (tokens/s o peticiones/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-Decision-LoRA (este) | 26B base / 11,5M adaptador | no disponible | Decision de un token calibrada via LoRA | apache-2.0 | Hugging Face (0 descargas) |
| google/gemma-4-26B-A4B-it (base) | 26B / 4B activos | no disponible | Generacion multimodal estandar | Gemma license (no disponible en detalle) | Hugging Face |
| bipul22/Inkling-2-Mini-Decision-LoRA | no disponible | no disponible | Decision de un token via QLoRA sobre Inkling-2-Mini | no disponible | Hugging Face |
| bipul22/Inkling-2-Mini-Decision-GGUF | no disponible | no disponible | Variante GGUF para llama.cpp | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparables entre estas alternativas en la informacion proporcionada; la comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente en ingles; su uso en castellano u otros idiomas no esta validado y probablemente degradara la calibracion.
- La salida esta restringida a un unico token: no es un modelo de generacion, razonamiento multi-paso ni tool calling. Cualquier uso fuera del patron decision unica requiere el modelo base sin el adaptador.
- La calibracion por temperatura es especifica de cada primitiva y de cada version; reutilizar temperaturas de System 1 con System 1.5 v2 producira probabilidades mal calibradas.
- El autor retiene deliberadamente los ablations detallados, desgloses de error y benchmarks de vision de grano fino, lo que impide una evaluacion independiente completa.
- Riesgo de alucinacion en la etiqueta seleccionada cuando la imagen o el prompt caen fuera de la distribucion de entrenamiento (DTD, Oxford Pets, Flowers, Food-101, BoolQ, ARC); no hay garantia de calibracion fuera de esos dominios.
- La validacion publica de system-1.5-v2 es del 84,0%, inferior a la de system1 (93,0%), lo que sugiere una perdida de precision a cambio de mejor calibracion y comportamiento en vision de grano fino.
- El repo tiene 0 descargas y 1 like: no hay evidencia de uso en produccion ni de validacion por terceros.
- La licencia Apache-2.0 del adaptador no exime de cumplir las condiciones de uso del modelo base Gemma 4 de Google, que pueden imponer restricciones adicionales para uso comercial.
- El despliegue recomendado depende de vLLM con Automatic Prefix Caching y de una variante AWQ 4-bit concreta; otras configuraciones (por ejemplo, transformers puro) no estan documentadas ni validadas.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/bipul22/Gemma-4-26B-A4B-Decision-LoRA
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante AWQ 4-bit del base: https://huggingface.co/cyankiwi/gemma-4-26B-A4B-it-AWQ-4bit
- Repo companion Inkling-2-Mini LoRA: https://huggingface.co/bipul22/Inkling-2-Mini-Decision-LoRA
- Repo companion Inkling-2-Mini GGUF: https://huggingface.co/bipul22/Inkling-2-Mini-Decision-GGUF
- Contacto del autor: bippthk22@gmail.com
