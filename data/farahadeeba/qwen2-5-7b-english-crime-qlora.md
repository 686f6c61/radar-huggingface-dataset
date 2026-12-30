# farahadeeba/qwen2.5-7b-english-crime-qlora

## Resumen

`farahadeeba/qwen2.5-7b-english-crime-qlora` es un adaptador QLoRA (PEFT) sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`, desarrollado por Farah Adeeba en el marco de un trabajo de investigacion publicado en *Applied Sciences* (Iqbal, Yousuf y Adeeba, 2026). El adaptador esta especializado en clasificacion multi-etiqueta de eventos delictivos en articulos de noticias en ingles procedentes de Pakistan, devolviendo una lista separada por comas con una o varias de siete categorias: `Murder`, `Robbery`, `Sexual Assault`, `Suicide`, `Terrorist Attack`, `Kidnapping` y `Other`.

El modelo no es un LLM generativo de proposito general, sino un adaptador de tarea sobre un transformador causal de 7.000 millones de parametros. Su relevancia radica en que demuestra el uso de QLoRA (cuantizacion de 4 bits) para adaptar un modelo grande a una tarea de clasificacion de texto en un dominio de bajos recursos, con un coste de entrenamiento reducido y un artefacto final de aproximadamente 1,0 GB. La ficha se publica sin descargas ni valoraciones en el momento de la consulta.

Cabe senalar una incoherencia documental: la etiqueta de idioma del repositorio y el titulo de la model card mencionan urdu, pero el cuerpo de la tarjeta describe articulos de noticias en ingles y la etiqueta `language` declara `en`. Los ejemplos de uso de la model card hablan de texto en urdu, por lo que conviene verificar el idioma real de entrenamiento antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2.5-7B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 7B en el modelo base; el adaptador LoRA tiene rango 64 sobre 7 modulos, tamano de repo 1,0 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens durante el entrenamiento; el modelo base Qwen2.5-7B-Instruct soporta hasta 128K tokens (no verificado para este adaptador) |
| Tipos de cuantizacion | QLoRA de 4 bits (bitsandbytes, `bnb_4bit_compute_dtype=bfloat16`); el adaptador se puede combinar con otras cuantizaciones del base (no evaluado) |
| Idiomas soportados | `en` segun la etiqueta del repositorio; la model card menciona urdu en el titulo y en comentarios del codigo (inconsistencia no resuelta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer causal de 7.000 millones de parametros con atencion completa y decodificacion autoregresiva. El metodo de ajuste es QLoRA: el modelo base se carga cuantizado a 4 bits y se entrenan adaptadores de bajo rango con rango 64, alpha 128 y dropout 0,1 sobre los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` de todas las capas.

La configuracion de entrenamiento declarada es de 3 epocas, tasa de aprendizaje 1e-4, batch size 2 por GPU con acumulacion de gradiente 4, optimizador Paged AdamW de 8 bits, precision BF16 y longitud maxima de secuencia de 2048 tokens. El checkpoint publicado corresponde al paso 5500. La tarea es de clasificacion multi-etiqueta sobre noticias de sucesos de Pakistan, con `Other` reservado para articulos que no describen crimenes. No se detalla en la informacion disponible el numero de articulos del corpus, la composicion del dataset ni si se aplico RLHF o DPO; en un ajuste supervisado de este tipo, lo habitual es entrenamiento por instrucciones, pero no consta explicitamente.

## Capacidades

- Clasificacion multi-etiqueta de eventos delictivos en noticias en ingles: devuelve etiquetas separadas por comas sin texto adicional.
- Deteccion de articulos no delictivos mediante la clase `Other`.
- Generacion de texto conversacional heredada del modelo base Qwen2.5-7B-Instruct.
- Soporte de plantilla de chat (`apply_chat_template`) con roles system y user.
- Capacidad multilingue heredada del modelo base (Qwen2.5 cubre mas de 29 idiomas), aunque el adaptador solo se ha evaluado para la tarea de clasificacion descrita.
- El prompt de sistema exacto usado en el entrenamiento no esta publicado: la model card incluye un marcador `<SYSTEM PROMPT USED IN TRAINING>` que el usuario debe sustituir.

## Casos de uso

- Clasificacion automatica de noticias de sucesos para medios digitales: el adaptador convierte el cuerpo de una noticia en una lista de categorias delictivas, lo que permite etiquetar y enrutar contenidos en redacciones sin intervencion manual.
- Investigacion en criminologia y estudios de medios: permite construir series temporales de cobertura delictiva a partir de hemerotecas digitales en ingles, base del articulo que origino el modelo, orientado a prediccion y preaviso de eventos.
- Sistemas de alerta temprana para analistas: al clasificar flujos de noticias regionales de Pakistan, un analista puede filtrar articulos por tipo de delito (por ejemplo, `Terrorist Attack` o `Kidnapping`) y priorizar la revision.
- Pipeline de moderacion o etiquetado en bases de datos de noticias: clasificacion por lotes con `do_sample=False` y `max_new_tokens=32` para obtener etiquetas deterministas y reproducibles.
- Base para fine-tuning de dominio en otras regiones o idiomas: el adaptador sirve como plantilla de configuracion QLoRA (r=64, alpha=128, todos los modulos lineales) para tareas de clasificacion similares.
- Analisis comparativo de cobertura mediatica: agregar las etiquetas por periodico o periodo para detectar sesgos de agenda en la representacion de distintos delitos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica cualitativamente que las clases menos frecuentes obtienen puntuaciones inferiores a las frecuentes (macro-F1 inferior a micro-F1) y que el rendimiento fuera del dominio de noticias pakistanies en ingles no se ha evaluado. No hay cifras de MMLU, HumanEval, GSM8K ni metricas de clasificacion reportadas en el repositorio.

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen2.5-7B-Instruct en BF16 requiere aproximadamente 14-15 GB (pesos mas activaciones); con cuantizacion de 4 bits (bitsandbytes) baja a unos 5-6 GB, escenario esperado por el autor del adaptador.
- GPU recomendadas: A100 40 GB, H100, L40S o A10G para inferencia en BF16; una RTX 4090 (24 GB) permite cargar el base en BF16 con margen ajustado o en 4 bits con holgura.
- Cabe en GPU de consumo: si, con cuantizacion de 4 bits cabe en GPUs de 8 GB (RTX 3070, RTX 4060) y con cuantizacion de 4 bits mas decodificacion ligera en GPUs de 6-8 GB; en BF16 se recomienda 24 GB.
- Opciones de despliegue: biblioteca `peft` + `transformers` con bitsandbytes, tal como muestra la model card; tambien es posible fusionar el adaptador al base y exportar a GGUF para llama.cpp u Ollama, o servir con vLLM o TGI tras fusion, aunque ninguna de estas rutas se documenta oficialmente.
- Latencia y throughput: no disponibles. Con `max_new_tokens=32` y `do_sample=False` la generacion es corta, por lo que la latencia dominante sera la carga del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| farahadeeba/qwen2.5-7b-english-crime-qlora | 7B (base) + adaptador LoRA r=64 | 2048 (entrenamiento) | Clasificacion multi-etiqueta de noticias delictivas | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7B | 128K | Generacion e instrucciones generales | Apache 2.0 | Hugging Face, ampliamente usado |
| Mistral-7B-Instruct-v0.3 | 7B | 32K | Generacion e instrucciones generales | Apache 2.0 | Hugging Face |
| Llama-3.1-8B-Instruct | 8B | 128K | Generacion e instrucciones generales | Llama 3.1 Community License | Hugging Face |

Los modelos comparables de la misma categoria (LLM generativos de 7B) no cubren la tarea especifica de clasificacion multi-etiqueta de noticias delictivas; habria que ajustarlos con QLoRA de forma equivalente. No hay en la informacion disponible otros adaptadores comparables sobre la misma tarea.

## Limitaciones y advertencias

- Sesgo de cobertura: entrenado con noticias de medios pakistanies; la distribucion de delitos refleja lo que publican los medios, no las estadisticas oficiales de criminalidad.
- Generalizacion no evaluada: no hay resultados en dominios distintos (redes sociales, informes policiales), en otras regiones ni en otros estilos de escritura en ingles.
- Desequilibrio de clases: las etiquetas raras obtienen peores resultados que las frecuentes (macro-F1 inferior a micro-F1).
- Inconsistencia de idioma: el titulo y las etiquetas del repositorio mencionan urdu, mientras que la etiqueta `language` y el cuerpo de la tarjeta dicen `en`; el ejemplo de uso en la model card habla de texto en urdu. Verificar el idioma real del corpus antes de usar.
- Prompt de sistema ausente: la model card no publica el prompt exacto de entrenamiento y deja un marcador a sustituir, lo que puede degradar el rendimiento si el formato de inferencia no coincide con el de entrenamiento.
- Riesgo de uso indebido: los autores advierten explicitamente de que las salidas no deben usarse por si solas para tomar decisiones sobre personas.
- Licencia: Apache 2.0 permite uso comercial, pero el adaptador hereda la licencia del modelo base Qwen2.5-7B-Instruct, tambien Apache 2.0.
- Repositorio recien creado (0 descargas, 0 likes) y sin validacion de la comunidad; tratar como artefacto de investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/farahadeeba/qwen2.5-7b-english-crime-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Articulo: https://www.mdpi.com/2076-3417/16/24/12487
- Codigo: https://github.com/NadeemIqbal89/Crime-Event-Prediction-LLMs
