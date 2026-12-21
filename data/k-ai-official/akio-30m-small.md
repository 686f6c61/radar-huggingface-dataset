# K-Ai-Official/AKIO-30M-small

## Resumen

AKIO-30M-small es un modelo de lenguaje de 29,92 millones de parametros desarrollado por K-Ai (Kortex AI), entrenado desde inicializacion aleatoria sobre texto en indonesio, ingles y japones. Se trata de un transformer decoder-only de arquitectura propia (no compatible con `transformers`) que emplea RMSNorm pre-norm, RoPE, SwiGLU y embeddings atados, con una longitud de contexto de 512 tokens y un tokenizador SentencePiece BPE de 8000 piezas con byte-fallback.

El modelo se publica como base de investigacion y educacion, no como asistente conversacional ni como modelo listo para produccion. Su relevancia radica en ser un ejercicio reproducible de entrenamiento desde cero en un presupuesto muy reducido: 3000 pasos de optimizacion, unos 49,15 millones de tokens vistos (aproximadamente una pasada sobre un corpus de 47,1 millones de tokens) y una unica GPU Tesla T4 en precision mixta fp16.

Es el hermano mayor de AKIO-10M, con el que comparte tokenizador, corpus y presupuesto de tokens, lo que permite aislar el efecto del tamano del modelo en las metricas de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, pre-norm RMSNorm, RoPE, SwiGLU, embeddings atados, sin sesgos |
| Parametros totales | 29.920.128 (29,92 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | Indonesio (id), ingles (en), japones (ja) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (`model.safetensors`), con tokenizador SentencePiece (`akio_sp.model`) y codigo propio (`akio_model.py`) |
| Capas / hidden / cabezas / FFN | 14 / 384 / 6 / 1152 |
| Tokenizador | SentencePiece BPE, 8000 piezas, byte-fallback |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only de 14 capas, dimension oculta 384, 6 cabezas de atencion y dimension de FFN 1152, con normalizacion RMSNorm aplicada antes de cada subcapa (pre-norm), embeddings posicionales rotatorios (RoPE), activacion SwiGLU, embeddings de entrada y salida atados y ausencia total de terminos de sesgo. La arquitectura es personalizada: no se carga con `AutoModel` de `transformers`, sino mediante el modulo `akio_model.py` incluido en el repositorio.

El entrenamiento usa objetivo de modelado de lenguaje causal (entropia cruzada next-token), optimizador AdamW con warmup y decaimiento coseno, y recorte de gradiente. Se ejecuto en modo `small` durante 3000 pasos con batch de 32 x 1 acumulacion x 512 tokens, lo que supone 49.152.000 tokens vistos sobre un corpus de 47.125.334 tokens (aproximadamente una epoca). Se uso precision mixta fp16 sobre una Tesla T4, con PyTorch 2.14.1+cu130, sentencepiece 0.2.3, datasets 5.0.1 y safetensors 0.8.0. No se emplearon datos privados.

Los datos de entrenamiento provienen de tres fuentes publicas: Wikipedia en indonesio, ingles y japones (configuraciones 20231101.id, .en y .ja), TinyStories (ingles) y GSM8K (ingles, matematicas). GSM8K se usa tanto en entrenamiento como en evaluacion, por lo que las metricas sobre ese conjunto no son estrictamente de generalizacion. El autor indica explicitamente que el checkpoint esta infraentrenado: la regla habitual de unas 20 veces el numero de parametros en tokens sugeriria del orden de 600 millones de tokens para un modelo de este tamano, frente a los 49 millones efectivamente vistos.

## Capacidades

- Generacion de texto autoregresiva en indonesio, ingles y japones, con ventana de contexto de 512 tokens.
- Modelado de lenguaje base: continuacion de texto y puntuacion de secuencias mediante perdida next-token.
- Capacidad incipiente de modelado de texto matematico y de razonamiento aritmetico simple, derivada de la inclusion de GSM8K en el corpus.
- Capacidad incipiente de generacion de texto narrativo simple en ingles, derivada de TinyStories.
- No dispone de soporte de tool calling ni function calling.
- No dispone de modo de razonamiento explicito, ni de etiquetas think, ni de capacidades de vision o audio.
- No ha sido ajustado por instrucciones: no sigue ordenes ni mantiene rol de asistente.
- Multilinguee limitado a los tres idiomas del corpus, con calidad desigual y claramente inferior en japones.

## Casos de uso

- Investigacion educativa sobre entrenamiento desde cero: el modelo permite reproducir el pipeline completo (tokenizador, arquitectura, bucle de entrenamiento, evaluacion) con un coste de computo minimo, y sirve para estudiar el efecto del tamano y del presupuesto de tokens en modelos pequenos.
- Estudio de escalado controlado: al compartir tokenizador, corpus y presupuesto de tokens con AKIO-10M, permite comparar directamente perdidas de validacion entre 10 M y 30 M de parametros sin confundir variables.
- Experimentos de tokenizacion multilingue: el tokenizador SentencePiece BPE de 8000 piezas con byte-fallback sobre indonesio, ingles y japones es un objeto de estudio util para analizar eficiencia de compresion y comportamiento en idiomas no latinos.
- Evaluacion de tecnicas de decodificacion: al ser un modelo base pequeno, sirve de banco de pruebas para estudiar temperatura, top-k, top-p y penalizaciones de repeticion en un entorno de bajo coste.
- Prototipado de pipelines de inferencia personalizados: el codigo `akio_model.py` y el formato safetensors permiten integrar el modelo en scripts propios de PyTorch y validar flujos de carga, generacion y puntuacion antes de escalar a modelos mayores.
- Analisis de artefactos de modelos infraentrenados: las muestras publicadas (hechos incorrectos, repeticiones, mezcla de idiomas) lo convierten en un caso de estudio util para ensenar a detectar alucinacion y degeneracion en modelos pequenos.
- Docencia sobre licencias y procedencia de datos: el repositorio incluye `dataset_manifest.json` y `license_report.md`, lo que facilita ejercicios practicos sobre trazabilidad de datos y obligaciones de share-alike.

## Benchmarks y rendimiento

Metricas de evaluacion publicadas por el autor (ventanas de 512 tokens, perdida media next-token):

| Metrica | Valor |
|---|---|
| Perdida de validacion (todos los idiomas) | 2,902 |
| Perplejidad de validacion (por token) | 18,207 |
| Perdida en GSM8K-test retenido | 1,903 |

Comparativa con AKIO-10M sobre el mismo texto retenido y el mismo tokenizador (perdida menor es mejor):

| Conjunto retenido | AKIO-10M | AKIO-30M |
|---|---|---|
| id | 2,947 | 2,701 |
| en | 3,173 | 2,904 |
| ja | 3,491 | 3,220 |
| math | 2,223 | 1,947 |
| math_test | 2,174 | 1,903 |
| all_validation | 3,169 | 2,902 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K exact-match, etc.) en la informacion disponible. El autor indica explicitamente que no se evaluaron comprension lectora, generacion de codigo ni seguimiento de instrucciones. La perplejidad por token depende del tokenizador y no es comparable con modelos que usen otro tokenizador.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 0,1 GB en el repositorio; en fp16 los 29,92 M de parametros suponen unos 60 MB de pesos, mas el estado de la cache KV para 512 tokens, muy reducido. En la practica cabe en cualquier GPU consumer con 2 GB o mas de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060, RTX 2060, RTX 3060, RTX 4090) es sobrada; el entrenamiento se realizo en una Tesla T4. Tambien es viable en CPU para inferencia puntual.
- Cabe en GPU consumer: si, en practicamente todas, incluidas GPU integradas con memoria compartida.
- Opciones de despliegue: no hay soporte nativo en vLLM, TGI, llama.cpp ni Ollama, ya que la arquitectura es personalizada y no esta integrada en `transformers`. El despliegue se realiza cargando `akio_model.py` con PyTorch y `safetensors`, o mediante un servidor propio alrededor de ese codigo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo y la ventana de 512 tokens, la generacion es de baja latencia incluso en hardware modesto, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Integracion | Rendimiento publicado |
|---|---|---|---|---|---|---|
| AKIO-30M-small | 29,92 M | 512 | id, en, ja | cc-by-sa-4.0 | Codigo propio, no `transformers` | Perdida de validacion 2,902; perplejidad 18,207 |
| AKIO-10M | 10 M (aprox., segun nombre) | no disponible | id, en, ja | no disponible en la informacion | Codigo propio, mismo tokenizador | Perdida de validacion 3,169 |
| TinyStories (modelos de referencia del dataset) | del orden de 1 M a 33 M | no disponible | en | no disponible en la informacion | `transformers` | No disponible en esta ficha |
| GPT-2 small | 124 M | 1024 | en | MIT (pesos) | `transformers` | No comparable por tokenizador y corpus |

La comparativa con GPT-2 small es solo orientativa en orden de magnitud: AKIO-30M-small es aproximadamente cuatro veces menor en parametros, no esta integrado en `transformers` y su licencia cc-by-sa-4.0 impone condiciones de atribucion y share-alike que GPT-2 no tiene.

## Limitaciones y advertencias

- Modelo infraentrenado: unos 49 millones de tokens vistos frente a los cientos de millones que sugeriria la regla de 20 tokens por parametro. El autor lo declara explicitamente.
- Alucinacion alta: las muestras publicadas contienen hechos manifiestamente falsos (por ejemplo, situar Indonesia en el norte de Africa o localizar la capital de Francia en un contexto religioso).
- Degeneracion y repeticion: las generaciones de ejemplo muestran bucles de tokens repetidos, especialmente en ingles.
- Mezcla de idiomas y deriva tematica: el modelo puede cambiar de idioma o de tema dentro de una misma generacion.
- No es un asistente: no sigue instrucciones, no mantiene formato conversacional y no debe usarse como chatbot.
- Contexto muy corto: 512 tokens limitan cualquier tarea que requiera documentos largos o conversaciones multi-turno.
- Cobertura idiomatica desigual: el japones presenta la perdida de validacion mas alta (3,220), seguido del ingles (2,904) y el indonesio (2,701).
- Fuga en la evaluacion: GSM8K aparece tanto en entrenamiento como en evaluacion, por lo que la perdida de 1,903 en GSM8K-test no mide generalizacion real a matematicas.
- Restricciones de licencia: cc-by-sa-4.0 exige atribucion y compartir bajo la misma licencia las obras derivadas; ademas, los datasets de origen tienen sus propias condiciones (Wikipedia con cc-by-sa-3.0 y gfdl, TinyStories con cdla-sharing-1.0, GSM8K con mit), que pueden afectar el uso o la redistribucion del modelo.
- Sin soporte en herramientas estandar: al no integrarse en `transformers`, no funciona con vLLM, TGI, llama.cpp, Ollama ni la mayoria de frameworks de evaluacion.
- Sin cuantizaciones publicadas: no hay versiones GGUF, AWQ ni GPTQ, lo que limita el despliegue en entornos que dependan de esos formatos.
- No apto para produccion: el propio autor lo etiqueta como modelo de investigacion y educacion, no listo para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/K-Ai-Official/AKIO-30M-small
- Modelo hermano AKIO-10M: https://huggingface.co/K-Ai-Official/AKIO-10M
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Repositorio de codigo, paper o blog del autor: no disponible en la informacion proporcionada.
