# farahadeeba/qwen2.5-7b-urdu-crime-classification-lora

## Resumen

`farahadeeba/qwen2.5-7b-urdu-crime-classification-lora` es un adaptador QLoRA publicado sobre el modelo base Qwen/Qwen2.5-7B-Instruct, desarrollado por Farah Adeeba junto con N. Iqbal y M. I. Yousuf para el articulo "*Crime Event Prediction and Forecasting Using Unstructured Textual Data with Low-Resource Large Language Models*" (Applied Sciences, 2026). Su proposito es convertir un articulo de prensa en urdu de Pakistan en una lista de etiquetas de tipo de delito mediante clasificacion multi-etiqueta.

La tarea consiste en recibir el texto crudo de la noticia y devolver, como lista separada por comas y sin texto adicional, una o varias de siete categorias: `Murder`, `Robbery`, `Sexual Assault`, `Suicide`, `Terrorist Attack`, `Kidnapping` y `Other` (esta ultima marca noticias no delictivas). Sobre un conjunto de test en urdu de 9.835 ejemplos el adaptador reporta 0.92 de Micro-F1 y 0.87 de Macro-F1, con un 0 % de errores de parseo de salida.

Es relevante para la comunidad hispanohablante de NLP porque ejemplifica el patron actual de adaptacion de modelos abiertos grandes a tareas de clasificacion en idiomas de bajos recursos: en lugar de entrenar un modelo desde cero, se cuantiza el modelo base a 4 bits y se entrena un adaptador LoRA de rango 64, lo que reduce los requisitos de memoria durante el ajuste y permite distribuir el resultado en un repositorio de 0,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT/LoRA (QLoRA, cuantizacion 4 bits) sobre un transformer decoder-only denso Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (el adaptador se distribuye sin detallar el numero de parametros entrenables; el modelo base tiene ~7.600 millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 2048 tokens en entrenamiento (limite configurado en el ajuste; el limite del modelo base no se indica en la ficha) |
| Tipos de cuantizacion | QLoRA 4 bits con `BitsAndBytesConfig` y `bnb_4bit_compute_dtype=torch.bfloat16`; los pesos del adaptador se publican en safetensors sin cuantizar |
| Idiomas soportados | Urdu (`ur`) como idioma de tarea; el modelo base Qwen2.5 soporta adicionalmente multiples idiomas, aunque el adaptador se ha entrenado y evaluado solo en urdu |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (pesos del adaptador LoRA); el modelo base debe descargarse por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only de ~7.600 millones de parametros con embeddings compartidos y sin MoE. El ajuste se realizo con QLoRA: carga del modelo base en 4 bits, rango LoRA de 64, alpha de 128, dropout de 0,1 y modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, es decir, todas las proyecciones lineales de la atencion y del MLP. Se entreno durante 3 epocas con tasa de aprendizaje 1e-4, batch de 2 por GPU con acumulacion de 4, optimizador Paged AdamW de 8 bits y precision BF16, con longitud maxima de secuencia de 2048 tokens. El checkpoint publicado corresponde al paso 5500.

Los datos de entrenamiento proceden de articulos de prensa en urdu extraidos de Daily Pakistan, Dunya News, Urdu Point, Nawa-i-Waqt y City42, etiquetados automaticamente con un enfoque basado en BERT y verificados manualmente. El articulo de Applied Sciences detalla la composicion y el proceso de etiquetado. No se menciona el numero exacto de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Clasificacion multi-etiqueta de eventos delictivos en noticias en urdu, con siete categorias fijas (`Murder`, `Robbery`, `Sexual Assault`, `Suicide`, `Terrorist Attack`, `Kidnapping`, `Other`).
- Salida restringida a una lista de etiquetas separadas por comas, sin texto adicional, lo que facilita el parseo automatico (0 % de errores reportados).
- Distincion entre noticias delictivas y no delictivas mediante la etiqueta `Other`.
- Hereda del modelo base el formato conversacional (plantilla de chat de Qwen) y la generacion de texto, aunque el ajuste lo especializa para la tarea de clasificacion.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Monitorizacion de prensa pakistani: procesar automaticamente articulos en urdu de medios concretos (Dunya News, Urdu Point, Nawa-i-Waqt) y asignar etiquetas de delito para alimentar un panel de incidencias.
- Analisis de series temporales delictivas: agregar las etiquetas generadas por fecha y region para construir conteos semanales o mensuales de cada tipo de delito, tal como plantea el articulo asociado sobre prediccion y prevision de eventos.
- Filtrado de ruido en corpus: usar `Other` para descartar articulos no delictivos antes de un pipeline de extraccion de entidades o de resumen.
- Investigacion academica en idiomas de bajos recursos: servir de linea base reproducible para comparar estrategias de ajuste (LoRA, QLoRA, modelos multilingues) en clasificacion en urdu.
- Priorizacion editorial en una redaccion: etiquetar automaticamente miles de noticias entrantes al dia para enrutar las de mayor gravedad (terrorismo, asesinato, secuestro) a editores humanos.
- Extraccion de datos para estudios criminologicos basados en medios: generar un corpus etiquetado a gran escala que despues se valida manualmente en una muestra, aprovechando el Micro-F1 de 0.92 reportado.
- Prototipado en GPUs de consumo: al ser un adaptador LoRA de 0,7 GB sobre un modelo cuantizado a 4 bits, permite experimentar con la tarea en una unica GPU de 16-24 GB.

## Benchmarks y rendimiento

Resultados reportados en el conjunto de test en urdu (n = 9.835):

| Metrica | Valor |
|---|---|
| Exact match | 0,91 |
| Precision | 0,93 |
| Recall | 0,91 |
| Micro-F1 | 0,92 |
| Macro-F1 | 0,87 |
| IoU | 0,92 |
| Errores de parseo de salida | 0 % |

El articulo indica que contiene resultados por clase y comparativas con otros modelos, pero esos datos no estan en la informacion disponible. No se han publicado en la ficha resultados de benchmarks generales (MMLU, HumanEval, GSM8K) por tratarse de un adaptador de clasificacion.

## Requisitos de hardware

- VRAM: con el modelo base cargado en 4 bits (`load_in_4bit=True`) se estima un consumo de en torno a 5-6 GB para los pesos del modelo base, mas el adaptador y la cache KV para 2048 tokens; el autor no publica cifras exactas, por lo que estas son estimaciones basadas en el tamano de un modelo de 7.000 millones cuantizado a 4 bits.
- GPU recomendadas: cualquier GPU con 12 GB o mas para inferencia en 4 bits; A100, H100, L4 o RTX 4090 para lotes mayores y mayor throughput. Para el entrenamiento QLoRA indicado (batch 2 por GPU con acumulacion de 4) se requiere previsiblemente una GPU de datacenter o una GPU de consumo de gama alta con 24 GB.
- GPU de consumo: cabe en RTX 3060 de 12 GB, RTX 4070 Ti, RTX 4080 y RTX 4090 en modo 4 bits.
- Opciones de despliegue: PEFT junto con `transformers` y `bitsandbytes` es el flujo documentado. No se proporcionan recetas para vLLM, TGI, llama.cpp ni Ollama, que en general no aplican directamente a adaptadores LoRA sobre un modelo base en 4 bits (vLLM soporta LoRA, pero habria que validarlo).
- Latencia y throughput: no disponibles. La generacion esta limitada a `max_new_tokens=32` y decodificacion greedy (`do_sample=False`), lo que reduce el coste por ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct + adaptador QLoRA urdu (este) | ~7.600 M en el base; adaptador sobre q/k/v/o/gate/up/down | 2048 tokens en entrenamiento | Clasificacion multi-etiqueta en urdu; Micro-F1 0,92 en el test reportado | Apache 2.0 | Hugging Face (0 descargas al momento de la ficha) |
| Qwen2.5-7B-Instruct sin ajustar | ~7.600 M | No detallado en la informacion disponible | Generacion general; sin fine-tuning especifico para etiquetas de delito en urdu | Apache 2.0 | Hugging Face |
| Modelo basado en BERT usado para el preetiquetado (no especificado) | No disponible | No disponible | Etiquetado automatico de noticias en urdu | No disponible | No disponible |
| Otros modelos comparados en el articulo de Applied Sciences | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos numericos de los modelos alternativos en la informacion proporcionada; la comparativa cuantitativa se remite al articulo original.

## Limitaciones y advertencias

- El modelo se entreno con noticias de medios pakistanies; la incidencia delictiva que refleja es la cobertura mediatica, no las estadisticas oficiales, con lo que existe sesgo de seleccion de medios.
- No se ha evaluado en otros dominios (redes sociales, informes policiales), otras regiones ni otros estilos de escritura en urdu.
- Las clases menos frecuentes obtienen peores resultados que las frecuentes: el Macro-F1 (0,87) queda por debajo del Micro-F1 (0,92), lo que indica desequilibrio de clases.
- Las salidas no deben usarse por si solas para tomar decisiones sobre personas.
- La ficha publica un fragmento de codigo de uso con la cadena `adapter_id = "farahadeeba/qwen2.5-7b-urdu-crime-qlora"`, que no coincide con el ID real del repositorio (`farahadeeba/qwen2.5-7b-urdu-crime-classification-lora`); hay que corregirla antes de reproducir la inferencia.
- El mismo fragmento contiene un marcador de posicion para el prompt de sistema usado en el ajuste (`<SYSTEM PROMPT USED IN TRAINING>`); no se documenta el prompt exacto, lo que puede degradar el rendimiento si se usa uno distinto.
- Aunque la licencia es Apache 2.0, conviene conservar la atribucion al articulo y a los autores originales, y revisar las condiciones de los medios de los que proceden los textos.
- El modelo se limita a 2048 tokens de contexto en entrenamiento; articulos mas largos deberan truncarse o dividirse.
- Un adaptador de clasificacion fijado a siete etiquetas no debe utilizarse como asistente conversacional general ni para otras tareas de generacion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/farahadeeba/qwen2.5-7b-urdu-crime-classification-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Articulo asociado: https://www.mdpi.com/2076-3417/16/24/12487
- Codigo del proyecto: https://github.com/NadeemIqbal89/Crime-Event-Prediction-LLMs
