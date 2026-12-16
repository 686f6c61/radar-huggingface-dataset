# kaanug/mistral-7b-loneliness-reviews

## Resumen

El modelo `kaanug/mistral-7b-loneliness-reviews` es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base `mistralai/Mistral-7B-v0.1`, desarrollado por Ahmet Kaan Uğuralp (usuario `kaanug`). Su proposito es clasificar resenas de aplicaciones en ingles para determinar si el autor menciona explicitamente sentirse solo. Se trata de un modelo especializado de clasificacion de texto binaria (etiquetas `1` o `0`) orientado a ciencias sociales computacionales, no de un modelo conversacional de proposito general.

El adaptador fue creado para el estudio "AI Companions Reduce Loneliness" (Journal of Consumer Research) y se empleo para analizar 49.863 resenas de aplicaciones. El modelo no esta disenado para generar texto libre ni para mantener conversaciones: su unico uso previsto es la clasificacion de resenas en una unica etiqueta. La relevancia radica en su caracter de ejemplo reproducible de ajuste fino con QLoRA en un dominio muy especifico, con una metodologia documentada y resultados verificados sobre un conjunto de test pequeno.

Al ser un adaptador PEFT, no contiene los pesos completos del modelo base: requiere descargar `mistralai/Mistral-7B-v0.1` y su tokenizador para funcionar. El repositorio ocupa 1,2 GB e incluye la configuracion del adaptador, los parametros LoRA en Safetensors y una copia guardada de la cabeza de salida del modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-v0.1) con adaptador LoRA |
| Parametros totales | No disponible (el adaptador LoRA no declara conteo; el modelo base tiene 7,24 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | 4-bit NF4 (usada en entrenamiento QLoRA y en inferencia documentada); el adaptador se distribuye en Safetensors |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA) + configuracion PEFT; requiere el modelo base en safetensors |
| Libreria | PEFT (`library_name: peft`) |
| Tamano del repositorio | 1,2 GB |
| Tarea (pipeline) | `text-classification` binaria |
| Modelo base | `mistralai/Mistral-7B-v0.1` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `mistralai/Mistral-7B-v0.1`, un transformer decoder-only de 7,24 mil millones de parametros. El ajuste fino se realizo con QLoRA: cuantizacion de 4 bits del modelo base, rango LoRA de 64, alpha de 16 y dropout de 0,1. El repositorio incluye los parametros LoRA aprendidos y una copia guardada de la cabeza de salida del modelo de lenguaje, lo que permite reproducir la clasificacion de una etiqueta por resena.

Los datos de entrenamiento proceden exclusivamente de resenas de aplicaciones en ingles, no de conversaciones de chatbot. El conjunto se construyo mediante muestreo con diccionario, etiquetado manual y truncado de cada resena a sus primeras 200 palabras. El split contiene 880 resenas de entrenamiento y 220 de test. El articulo describe el procedimiento de muestreo y los ajustes de entrenamiento en el apendice web (paginas 18 a 23). No se emplearon checkpoints entrenados con conversaciones ni ejemplos privados de conversaciones.

La inferencia documentada utiliza cuantizacion 4-bit NF4 sin doble cuantizacion y decodificacion greedy con un solo token generado por resena. La reproducibilidad se verifico sobre un Apple M1 Pro con MLX, coincidiendo con las 220 predicciones guardadas originalmente.

## Capacidades

- Clasificacion binaria de resenas de aplicaciones en ingles: devuelve `1` si el autor declara o indica claramente que se siente solo, `0` en caso contrario.
- Tratamiento de sinonimos y expresiones cercanas a la soledad como menciones explicitas, segun el prompt de instrucciones.
- Gestion de ambiguedad: el prompt indica al modelo que use su mejor criterio cuando el contexto sea ambiguo.
- Clasificacion de una unica etiqueta por resena (generacion greedy de un token).
- Entrada limitada a las primeras 200 palabras de cada resena.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles; no se documenta soporte para otros idiomas.

## Casos de uso

- Investigacion academica en ciencias sociales computacionales: analisis agregado de miles de resenas de aplicaciones para medir la prevalencia de menciones de soledad, tal como se hizo con 49.863 resenas en el estudio asociado.
- Monitorizacion de experiencia de usuario en apps de acompanamiento o bienestar: clasificacion masiva de resenas para detectar senales de soledad en la poblacion usuaria a nivel agregado.
- Estudio de mercado sobre aplicaciones de compania con IA: comparacion de la proporcion de resenas que mencionan soledad entre distintas apps o periodos.
- Validacion de pipelines de etiquetado: uso como referencia reproducible (el adaptador reproduce las 220 predicciones originales) para comprobar la consistencia de un flujo de clasificacion.
- Filtrado previo de corpus: seleccion de resenas candidatas que mencionan soledad antes de un analisis cualitativo manual mas costoso.
- Ejemplo docente de ajuste fino con QLoRA: el repositorio de GitHub asociado sirve como caso practico de entrenamiento de un adaptador PEFT sobre un modelo de 7B con cuantizacion 4-bit.
- Analisis longitudinal de resenas: aplicacion del clasificador a resenas de distintas fechas para estudiar tendencias en menciones de soledad, siempre que se respete el uso responsable indicado.

## Benchmarks y rendimiento

| Evaluacion | Resenas | F1 clase positiva | Precision (accuracy) |
|---|---:|---:|---:|
| Conjunto de test original | 220 | 0,8831 | 95,91% |
| Excluyendo coincidencias exactas con el entrenamiento | 218 | 0,8831 | 95,87% |

Desglose del conjunto de test original: 34 verdaderos positivos, 177 verdaderos negativos, 2 falsos positivos y 7 falsos negativos. Dos resenas negativas clasificadas correctamente aparecian literalmente en el conjunto de entrenamiento; la segunda fila excluye esas dos resenas como comprobacion retrospectiva. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4-bit NF4 ocupa aproximadamente 4-5 GB; en FP16 requiere alrededor de 14-16 GB. El adaptador LoRA anade una cantidad marginal de memoria.
- GPU recomendadas: cualquier GPU CUDA compatible con bitsandbytes; el ejemplo documentado usa `device_map={"": 0}` en una unica GPU. Funciona en tarjetas consumer como RTX 3090 o RTX 4090 en 4-bit.
- Cabe en GPU consumer: si, en configuracion 4-bit en GPUs con 8 GB o mas de VRAM (con margen para el tokenizador y activaciones).
- Opciones de despliegue: PyTorch + Transformers + Accelerate + bitsandbytes + PEFT (flujo documentado). Tambien se verifico con MLX en Apple M1 Pro. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La inferencia documentada genera un solo token por resena con decodificacion greedy, lo que implica una latencia baja por ejemplo, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kaanug/mistral-7b-loneliness-reviews` | 7,24B (base) + LoRA | No disponible | Clasificacion binaria de soledad en resenas | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| `mistralai/Mistral-7B-v0.1` | 7,24B | 8.192 tokens (segun documentacion del modelo base) | Generacion de texto general | Apache 2.0 | Hugging Face |
| Clasificadores de sentimiento genericos (p. ej. basados en BERT) | 110M-340M | 512 tokens | Clasificacion de sentimiento | Variable | Hugging Face |

No se dispone de comparativas directas publicadas con otros adaptadores especializados en deteccion de soledad. La comparacion con clasificadores BERT genericos es orientativa: el adaptador sobre Mistral-7B ofrece mayor capacidad de comprension semantica a costa de un coste computacional muy superior (7B frente a cientos de millones de parametros).

## Limitaciones y advertencias

- La etiqueta describe el texto, no el estado real de la persona: un resenador puede sentirse solo sin mencionarlo, y el modelo no puede determinar la salud mental de nadie ni si la app ayudo al usuario.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas: 9 errores sobre 220 resenas de test (2 falsos positivos y 7 falsos negativos).
- El conjunto de test se muestreo para incluir resenas con probabilidad de mencionar soledad; el rendimiento puede diferir en muestras no seleccionadas, en otras apps o en otros idiomas.
- Los resultados no son aplicables a conversaciones privadas; el adaptador se entreno solo con resenas.
- Limitacion de idioma: solo ingles.
- Limitacion de longitud: cada resena se trunca a sus primeras 200 palabras.
- Posible solapamiento entre autores o duplicados cercanos no evaluados; la comprobacion retrospectiva solo excluyo coincidencias exactas.
- Restricciones de uso responsable: usar solo para investigacion agregada de resenas; evitar identificar individuos vulnerables, segmentar publicidad, tomar decisiones clinicas o decidir el acceso a servicios.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el uso responsable recomendado por el autor restringe aplicaciones sensibles.
- El adaptador no incluye los pesos del modelo base; es necesario descargar `mistralai/Mistral-7B-v0.1` y su tokenizador.
- El ejemplo de codigo de la model card solo se ha comprobado sintacticamente, no ejecutado en todos los entornos.

## Enlaces

- Hugging Face: https://huggingface.co/kaanug/mistral-7b-loneliness-reviews
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Repositorio de ejemplo QLoRA en GitHub: https://github.com/akaanug/loneliness-qlora
- Articulo (DOI): https://doi.org/10.1093/jcr/ucaf040
- Apendice web del articulo (procedimiento de muestreo y ajustes): https://www.juliandefreitas.com/_files/ugd/06f95c_79d1dc1352124078895ddcf949b34fc1.pdf#page=18
