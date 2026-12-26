# bykondr/Low-LLM-0.1

## Resumen

Low-LLM 0.1 es un modelo de lenguaje de 350,8 millones de parametros desarrollado desde cero por el autor independiente bykondr (kondrdevv). Se trata de un transformer decoder-only de estilo Llama con atencion GQA, RoPE, SwiGLU, pre-RMSNorm y embeddings atados, entrenado integramente sobre una unica GPU AMD Instinct MI300X (192 GB) con ROCm y PyTorch, sin pesos preentrenados ni API externa. Incluye un tokenizador BPE propio de 16.384 entradas.

El modelo esta orientado al ruso y se entreno con un presupuesto de 7.000 millones de tokens procedentes de FineWeb-2 en ruso filtrado, Wikipedia, Wikisource y preguntas y respuestas sinteticas que incluyen ejemplos de llamadas a herramientas `<calc>` y `<date>`. Su relevancia radica en ser un ejercicio completo y reproducible de entrenamiento desde cero sobre hardware AMD, con exportacion a GGUF y publicacion de pesos bajo licencia MIT, lo que lo convierte en una referencia para experimentos de modelos pequenos y autocontenidos.

La ventana de contexto es de 1.024 tokens, la precision de entrenamiento es bf16 y la distribucion incluye checkpoint en fp32, pesos solo de inferencia y un GGUF f16 de unos 702 MB. Es un modelo base preentrenado, sin SFT, DPO ni RLHF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de estilo Llama |
| Parametros totales | 350.802.944 (~350,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | f16 (GGUF publicado); Q8_0 y Q4_K_M planificados pero no publicados; checkpoint fp32 |
| Idiomas soportados | Ruso (principal); otros idiomas con rendimiento bajo |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`, `model_weights.pt`), GGUF (`lowllm-0.1-f16.gguf`), tokenizador `bpe.json` |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only con 26 capas, dimension oculta de 1.024, atencion con 16 cabezas de consulta de 64 dimensiones y 4 cabezas KV (GQA 4:1), RoPE y SDPA, sin sesgos. La FFN es SwiGLU con tamano interno de 3.328, la normalizacion es pre-RMSNorm y los embeddings de entrada y salida estan atados. El tokenizador es un BPE propio de 16.384 entradas con marcadores de limite de palabra. Dropout de 0,0.

El entrenamiento se realizo en una AMD Instinct MI300X de 192 GB con ROCm, `torchrun` y bf16, durante 213.624 pasos de 32.768 tokens, lo que suma 7,00B tokens vistos sobre un dataset de 7.041.469.702 tokens derivados de 24,62B caracteres. La composicion por caracteres es aproximadamente 72% web filtrada (FineWeb-2 RU), 7% Wikipedia RU, 11% libros de Wikisource RU y 10% preguntas y respuestas sinteticas (capitales, categorias de palabras, conteo de letras, aritmetica de varios digitos, fechas y ejemplos de herramientas `<calc>`/`<date>`). Se uso AdamW con lr 3e-4, betas (0,9, 0,95), weight decay 0,1 en matrices y recorte de gradiente 1,0, con un calendario WSD (calentamiento, fase estable a 3e-4 y decaimiento lineal a cero). El ultimo 12% de los pasos emplea tokens de alta calidad (1,42B) de Wikipedia, Wikisource y QA. La velocidad registrada es de unos 80,7k tokens/s con un consumo aproximado de 62,7 GB de VRAM. El presupuesto de tokens corresponde a muestreo aleatorio sobre el array de tokens, no a una epoca secuencial estricta.

## Capacidades

- Generacion de texto en ruso coherente a nivel superficial.
- Continuacion de textos y finalizacion de frases cortas.
- Preguntas factuales simples y recuperacion de plantillas de preguntas y respuestas.
- Formato de preguntas y respuestas con etiquetas `<вопрос>` / `<ответ>`.
- Emision de llamadas a herramientas en texto con etiquetas `<calc>` y `<date>`, ejecutables mediante los wrappers Python (`calc.py`) incluidos en el repositorio.
- Aritmetica y fechas basicas mediante esas herramientas; sin ellas, el modelo puede equivocarse.
- Conteo de letras, categorias de palabras y capitales para los formatos vistos en entrenamiento.
- Generacion mediante llama.cpp / Ollama a partir del GGUF f16.

## Casos de uso

- Estudio educativo de entrenamiento desde cero: el repositorio incluye bucle de entrenamiento, tokenizador BPE y scripts de generacion, lo que permite analizar y reproducir cada componente en una sola GPU.
- Investigacion de despliegue en AMD ROCm: sirve como caso practico de entrenamiento e inferencia con ROCm y PyTorch sobre Instinct MI300X.
- Experimentos de tokenizacion: el BPE propio de 16k con marcadores `▁` permite comparar paridad de tokenizacion frente a llama.cpp con `llama-tokenize`.
- Pruebas de exportacion GGUF: el archivo f16 con `arch = llama` permite validar el pipeline de conversion de un checkpoint PyTorch a GGUF y su carga en llama.cpp.
- Generacion de texto en ruso de baja latencia en local: con 350M parametros y ventana de 1.024 tokens, cabe en GPU de consumo y permite experimentar con generacion offline.
- Evaluacion de plantillas de preguntas y respuestas: util para medir hasta que punto un modelo pequeno memoriza plantillas y donde falla fuera de distribucion.
- Prototipado de un mecanismo de herramientas externas: las etiquetas `<calc>` y `<date>` muestran como delegar aritmetica y fechas a scripts Python en lugar de confiarlas a los pesos.
- Banco de pruebas para comparar los efectos de datos sinteticos QA frente a web filtrada en un presupuesto de 7B tokens.

## Benchmarks y rendimiento

El autor publica un benchmark fijo de 179 preguntas con temperatura 0,0 y puntuacion por coincidencia exacta, con secciones de capitales, categorias de palabras, conteo de letras, suma de dos digitos, suma de tres digitos y rechazos. Sin embargo, la tabla de resultados aparece sin completar en la model card (marcador `{{BENCH_TABLE}}`).

| Benchmark | Resultado |
|---|---|
| Benchmark fijo de 179 preguntas (autor) | no disponible (tabla sin publicar) |
| MMLU, HumanEval, GSM8K | no disponible |

El propio autor advierte que el benchmark no es de evaluacion reservada: las plantillas y rangos numericos se solapan con el QA de entrenamiento, por lo que puntua principalmente la recuperacion de plantillas y sobreestima la capacidad general. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en fp32 ocupa unos 1,4 GB de pesos (`model_weights.pt`); el GGUF f16 ocupa unos 702 MB.
- Evaluacion por cuantizacion aproximada: f16 ~0,7 GB, Q8_0 ~0,4 GB, Q4_K_M ~0,2 GB (las dos ultimas no estan publicadas).
- GPU recomendadas para entrenamiento: una AMD Instinct MI300X de 192 GB; el entrenamiento consumio unos 62,7 GB de VRAM.
- GPU para inferencia: cabe en cualquier GPU de consumo con al menos 1-2 GB libres, como RTX 3060, RTX 4060 o RTX 4090, y tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp / llama-cli y Ollama con el GGUF f16; scripts propios de PyTorch (`chat.py`, `generate.py`); vLLM y TGI no estan documentados para esta arquitectura.
- Latencia y throughput: no se publican cifras de inferencia; en entrenamiento se registraron unos 80,7k tokens/s con 62,7 GB de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Low-LLM 0.1 | 350,8M | 1.024 | Ruso | MIT | Hugging Face, GGUF, codigo en GitHub |
| Qwen2.5-0.5B | ~500M | 32.768 | Multilingue | Apache 2.0 | Peso preentrenado y ajustado para instrucciones |
| SmolLM2-360M | ~360M | 8.192 | Principalmente ingles | Apache 2.0 | Peso preentrenado y ajustado para instrucciones |
| Llama 3.2 1B | ~1,2B | 128.000 | Multilingue | Licencia comunitaria Llama | Peso preentrenado y ajustado para instrucciones |

La comparativa de rendimiento no esta disponible: no hay datos de benchmark publicados para Low-LLM 0.1.

## Limitaciones y advertencias

- Es un modelo base preentrenado: no ha recibido SFT, DPO ni RLHF, por lo que no sigue instrucciones de forma fiable.
- Con 350M parametros el texto resulta fluido en apariencia pero poco fiable; se esperan alucinaciones y fallos fuera de la distribucion de entrenamiento.
- Los resultados del benchmark del autor no son de evaluacion reservada y sobreestiman la capacidad general.
- La aritmetica exacta y los calculos de calendario dependen de los wrappers Python; el modelo en bruto puede equivocarse.
- El modelo es principalmente ruso; otros idiomas son debiles y el espanol no esta soportado de forma especifica.
- La ventana de contexto de 1.024 tokens limita conversaciones largas y documentos extensos.
- En llama.cpp las etiquetas `<calc>` y `<date>` se imprimen como texto y no se ejecutan.
- La paridad de tokenizacion del GGUF con llama.cpp debe verificarse contestando `<вопрос>` / `<ответ>` y puntuacion con `llama-tokenize`.
- `model.pt` y `bpe.json` deben proceder de la misma version; mezclarlos puede romper la tokenizacion.
- La licencia MIT cubre pesos y codigo, pero los datasets originales (FineWeb-2, Wikipedia, Wikisource) mantienen sus propias licencias.
- No se publican tiempos de entrenamiento ni perdida final (marcadores `{{TRAIN_TIME}}` y `{{FINAL_LOSS}}` sin completar).

## Enlaces

- Hugging Face: https://huggingface.co/bykondr/Low-LLM-0.1
- GitHub: https://github.com/kondrdevv/Low-LLM
- Telegram (registro publico del desarrollo): https://t.me/lowllm
- Dataset FineWeb-2 ruso: https://huggingface.co/datasets/krysyuk/fineweb-2-russian-quality-full
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset Wikisource: https://huggingface.co/datasets/wikimedia/wikisource
