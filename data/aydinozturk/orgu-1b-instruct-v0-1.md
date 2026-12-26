# aydinozturk/Orgu-1B-Instruct-v0.1

## Resumen

Örgü-1B Instruct v0.1 es un modelo de generacion de texto de 1.082.083.328 parametros desarrollado por aydinozturk, consistente en un ajuste supervisado (SFT) sobre el modelo base Örgü-1B Base v0.1. Esta especializado en turco, con etiqueta de idioma `tr`, y forma parte de un proyecto de tokenizer propio denominado Örgü-88K v2. Se distribuye bajo licencia MIT en formato safetensors con pesos en BF16.

El modelo resuelve, de forma experimental, la generacion de respuestas conversacionales en turco a partir de instrucciones. Su entrenamiento combino filas en turco del Aya Dataset (3.809 ejemplos escritos por humanos) con un 30 % de las filas de entrenamiento de `merve/turkish_instructions` (14.503), alcanzando 1,81 millones de tokens de SFT en una epoca y 287 pasos. El contexto maximo es de 2048 tokens y no se entreno con tool calling ni con conversaciones multi-turno.

Es relevante ahora por su caracter de proyecto abierto y reproducible: publica el codigo de SFT, el tokenizer, el codigo de inferencia y los resultados de evaluacion. No obstante, el propio autor lo califica como deneysel (experimental) y advierte de errores frecuentes en preguntas de conocimiento, calculo y codigo, por lo que su interes es principalmente de investigacion y de base para experimentos con tokenizers turcos, no de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only, segun las etiquetas del repositorio y el tag `llama`) |
| Parametros totales | 1.082.083.328 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible oficialmente; los pesos se publican en BF16 (safetensors) y el repositorio no documenta variantes cuantizadas |
| Idiomas soportados | Turco (`tr`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (BF16); tamano de los pesos 2.164.187.616 bytes, repo de 2,2 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de unos 1.082 millones de parametros, con una ventana de contexto de 2048 tokens. Se parte de Örgü-1B Base v0.1, entrenado con mezcla de textos de pretraining de BİLGEM (el autor indica que durante el SFT se inyecta texto de pretraining en una proporcion de 0,5 veces los tokens objetivo de SFT por paso). El tokenizer es un vocabulario propio de 88K tokens (Örgü-88K v2) que no es compatible con `AutoTokenizer` estandar; requiere el archivo `orgu.py` y la carpeta `models/` incluidos en el repositorio. La plantilla de chat serializa cada turno como JSON con claves `system`, `tools`, `user` y `assistant`, y el modelo responde con un objeto JSON `{"text":"..."}` terminado en EOS.

El ajuste supervisado se realizo sobre el Aya Dataset (solo las filas en turco, 3.809 ejemplos escritos por humanos) mas el 30 % de las filas de entrenamiento de `merve/turkish_instructions` (14.503 ejemplos). El volumen total de SFT fue 1,81 millones de tokens, con 1 epoca, 287 pasos y 64 ejemplos por paso. Se uso el optimizador AdamW con betas (0,9, 0,95), weight decay 0,1 y tasa de aprendizaje de 1e-5 con warmup y decaimiento coseno. La funcion de perdida se aplico unicamente sobre la respuesta del asistente y el token EOS, con la parte del prompt enmascarada. En una primera iteracion, usar todo el corpus de traduccion y 2 epocas degradaba la calidad general en turco (BPB 1,3906); la version publicada reduce la proporcion de traduccion e intercala texto de pretraining para conservar el nivel del modelo base. No se menciona entrenamiento con RLHF ni DPO.

## Capacidades

- Generacion de texto y conversacion en turco con una plantilla JSON de chat propia.
- Resumen de textos cortos en turco (hay un ejemplo publicado con buenos resultados superficiales).
- Ajuste de instrucciones en una sola turno (single-turn), que es como se realizo el SFT.
- Respuestas relativamente fluidas en turco a preguntas cortas.
- No se entreno con tool calling ni function calling; la clave `tools` de la plantilla existe pero no hay datos de entrenamiento que lo habiliten.
- Soporte de agentes y razonamiento multi-paso: no disponible (no entrenado para ello).
- Capacidades multilingues: limitadas al turco; el autor no documenta calidad en otros idiomas.
- Capacidades de vision, audio u otras modalidades: no disponibles.
- El modelo no incorpora etiquetas think ni modo de razonamiento explicito.

## Casos de uso

- Investigacion de tokenizers para turco: el modelo sirve como banco de pruebas para evaluar el tokenizer Örgü-88K v2 (bits per byte por dominios, cobertura morfologica) junto con el codigo de SFT publicado y los resultados comparativos entre el base y el instruct.
- Base para SFT reproducible: el repositorio incluye el script de SFT, la mezcla de datos y el registro de perdidas (`training.json`), lo que permite replicar el proceso o sustituir el corpus para experimentos academicos con modelos de 1B.
- Demostracion interactiva en navegador: el autor publica una demo en `orgu.aydinozturk.com`, util para mostrar a usuarios no tecnicos que tipo de respuesta produce un modelo turco pequeno y donde falla.
- Evaluacion de cuantizacion y despliegue: los pesos en BF16 de 2,1 GB permiten experimentos de compresion, medicion de BPB tras cuantizar y comparacion con el modelo base, sin requisitos de GPU de datacenter.
- Generacion de respuestas cortas en una unica turno para prototipos: p. ej., resumen de una frase o contestacion a preguntas simples en turco dentro de un flujo de pruebas, siempre con revision humana dado el riesgo de error.
- Analisis de perdida (loss) y datos de entrenamiento: el archivo de perdidas train/validation permite estudiar el efecto de la mezcla de datos (Aya + turkish_instructions + pretraining) en el sobreajuste de corpus de traduccion.
- Cliente compatible con OpenAI en experiments: el repositorio `turkce-tokenizer` incluye `serve_chat.py`, que expone `/v1/chat/completions` con backend torch y permite conectar LangChain `ChatOpenAI`, util para probar integraciones sin cambiar el codigo de cliente.

## Benchmarks y rendimiento

| Metrica | Base v0.1 | Instruct v0.1 |
|---|---:|---:|
| Perdida de test de SFT (1.548 ejemplos retenidos, menor es mejor) | 3,161 | 2,588 |
| General Turkish bits per byte (BPB), media de 5 dominios (menor es mejor) | 1,2953 | 1,2936 |
| Concordancia de persona a larga distancia (contrast pairs) | 26/30 | 22/30 |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K, etc. no aparecen en la model card).

Errores documentados por el autor: ante "12 manzanas para 4 personas" responde 5; al enumerar planetas puede devolver "A, B, C..."; puede repetir placeholders al presentarse; los ejemplos de codigo salen incorrectos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 2,2 GB solo para pesos, mas el overhead de la cache KV para 2048 tokens; con precision 16 bits se estima en el orden de 3-4 GB en configuraciones tipicas.
- GPU recomendadas: no hay datos especificos del autor; por tamano es adecuado para GPU consumer de gama media (RTX 3060 12 GB, RTX 4060, RTX 4090) y tambien para CPU, dado que el autor indica ejecucion en Python 3.12 con CPU o CUDA.
- Cabe en GPU consumer: si; con el modelo en BF16 ocupa unos 2,2 GB.
- Opciones de despliegue: el repositorio documenta ejecucion con Python + PyTorch (`chat.py`), `serve_chat.py` con backend `ORGU_BACKEND=torch` o vLLM, y una demo web. El propio autor indica que la ruta vLLM no se probo para este modelo concreto; no hay conversiones a GGUF ni soporte documentado para Ollama o TGI (`inference: false` en los metadatos de la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---:|---:|---|---|---|
| Örgü-1B Instruct v0.1 | 1.082.083.328 | 2048 | Turco | MIT | SFT sobre base propia, tokenizer Örgü-88K v2, sin tool calling |
| Örgü-1B Base v0.1 | 1.082.083.328 | 2048 | Turco | MIT (segun el repositorio del autor) | Modelo base sin SFT; mejor BPB y concordancia de persona que el instruct segun la tabla del autor |
| Modelos Llama 1B/instruct de la familia Llama | no disponible en la informacion proporcionada | no disponible | multilingüe | no disponible | Comparativa no disponible |
| Otros instruct turcos de ~1B | no disponible | no disponible | turco | no disponible | No se identifican alternativas en la informacion proporcionada |

No se dispone de comparativas publicadas frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo deneysel (experimental): el autor recomienda explicitamente no usarlo en tareas que requieran precision.
- Errores frecuentes en conocimiento, aritmetica y codigo; el ejemplo "12 manzanas / 4 personas -> 5" y los planetas listados como "A, B, C..." estan documentados.
- Conversacion multi-turno debil: el SFT se hizo con conversaciones single-turn; en segundo turno puede repetir la pregunta o dar respuestas pobres.
- Contexto maximo de 2048 tokens; fuera de ese limite la calidad cae.
- Solo turco: no hay evaluacion en otros idiomas.
- Tokenizer no estandar: `AutoTokenizer` no soporta ni el vocabulario Örgü-88K v2 ni la plantilla JSON de chat; es necesario usar `orgu.py` y `models/`. Ello limita la integracion con herramientas estandar (bitsandbytes, llama.cpp, Ollama) tal como estan documentadas.
- La clave `tools` de la plantilla existe, pero no hay entrenamiento de tool calling; no debe asumirse soporte de function calling.
- Licencia MIT para los pesos y el codigo original, pero los datos de SFT tienen sus propias restricciones: las tarjetas indican Apache 2.0 y `merve/turkish_instructions` no documenta su origen, con apariencia de traduccion estilo Alpaca. El autor remite a `NOTICE.md` para el detalle.
- El servidor `serve_chat.py` con backend vLLM no se probo para este modelo; no asumir estabilidad en esa ruta.
- Riesgo de alucinacion alto en respuestas factuales, coherente con un modelo de 1B con solo 1,81 millones de tokens de SFT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aydinozturk/Orgu-1B-Instruct-v0.1
- Modelo base: https://huggingface.co/aydinozturk/Orgu-1B-Base-v0.1
- Demo en navegador: https://orgu.aydinozturk.com
- Codigo de SFT: https://github.com/aydinozturk/turkce-tokenizer/tree/e38fecf/lm/sft
- Uso y vLLM: https://github.com/aydinozturk/orgu-llm
- Investigacion del tokenizer: https://github.com/aydinozturk/turkce-tokenizer/tree/main/v2
- Resultados de evaluacion (20 preguntas): https://github.com/aydinozturk/turkce-tokenizer/blob/e38fecf/results/orgu-1b-instruct.json
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset Turkish Instructions: https://huggingface.co/datasets/merve/turkish_instructions
