# ml-intern-internal/gpt-350m-fineweb-edu

## Resumen

GPT-350M es un modelo de lenguaje de tipo GPT (decoder-only transformer) de aproximadamente 354 millones de parametros, empaquetado por el usuario ml-intern-internal como pipeline completo de preentrenamiento desde cero sobre 20.000 millones de tokens del dataset FineWeb-Edu. La arquitectura sigue el perfil de GPT-2 medium: 24 capas, dimension oculta de 1024, 16 cabezas de atencion, embeddings con pesos compartidos y ventana de contexto de 1024 tokens (con una variante alternativa a 2048).

El punto critico es que el repositorio contiene el codigo completo pero el entrenamiento no se ha ejecutado: no existen checkpoints entrenados en el momento de publicar la ficha. El objetivo del proyecto es ofrecer una receta reproducible y lista para lanzar en hardware propio (8x A100-80GB en unas 11 horas, o 8x H100 en unas 3,7 horas), con un coste estimado de entre 105 y 340 dolares segun GPU y tarifa.

Su relevancia es metodologica mas que de rendimiento: sirve como referencia educativa y de investigacion para reproducir un preentrenamiento a escala media con receta nanoGPT/llm.c, incluyendo una variante de un solo GPU con limite de tiempo (46 minutos, ~2,50 dolares) para validar el pipeline extremo a extremo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 medium (pre-LN, MLP con GELU, embeddings con pesos compartidos) |
| Parametros totales | ~354M (incluyendo wte compartido) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 (variante alternativa en `ctx2048/` con 2048) |
| Tipos de cuantizacion | no disponible (no se publican checkpoints) |
| Idiomas soportados | no disponible (tokenizer GPT-2 BPE, sin evaluacion multilingue) |
| Licencia | other |
| Formato de pesos | no disponible (no hay pesos publicados; el pipeline genera checkpoints compatibles con `transformers.GPT2LMHeadModel` en la variante ctx2048) |

Especificaciones adicionales del modelo:

| Parametro | Valor |
|---|---|
| Capas / oculto / cabezas | 24 / 1024 / 16 |
| Vocabulario | 50.304 (GPT-2 BPE 50.257, ampliado para alineacion de kernel) |
| Tokenizer | `openai-community/gpt2` |
| Dataset | HuggingFaceFW/fineweb-edu, config `sample-100BT` (licencia ODC-By) |
| Tokens de entrenamiento | 20.000.000.000 (20B) |
| Pasos de entrenamiento | ~38.147 |
| Batch global | 524.288 tokens/paso (8 GPU x 32 secuencias x 2 acumulacion x 1024 tokens) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con normalizacion pre-LN, activacion GELU en el MLP y embeddings de entrada/salida compartidos (weight tying). No emplea atencion lineal, MoE ni arquitecturas hibridas; es una implementacion clasica de GPT-2 medium escalada a 354M parametros con vocabulario ligeramente ampliado (50.304) para alineacion de kernel.

La receta de entrenamiento sigue el perfil nanoGPT/llm.c de FineWeb-Edu y el esquema de ablacion del paper de FineWeb-Edu (arXiv:2406.17557, seccion 3.1 y apendice D). Usa AdamW con betas (0.9, 0.95), epsilon 1e-8, weight decay 0.1 solo en parametros de dimension mayor o igual a 2, autocast en bf16 sin GradScaler, `torch.compile`, clipping de gradiente 1.0 y dropout 0.0. El learning rate hace un warmup lineal de 700 pasos hasta 3e-4 y decae con coseno hasta el 10% del pico. No se menciona RLHF, DPO ni ajuste por instrucciones: es un preentrenamiento puro sobre texto de FineWeb-Edu tokenizado con BPE de GPT-2 y empaquetado en shards binarios uint16.

Existe ademas una variante `ctx2048/` con el mismo modelo a 2048 tokens de contexto, construida sobre `transformers.GPT2LMHeadModel` para que el checkpoint cargue con `AutoModelForCausalLM`, que consume aproximadamente el doble de computo al mismo numero de tokens. Tambien hay un script `train_streamed.py` para un unico A100-80GB que entrena en streaming sobre `sample-10BT` con un limite de tiempo (46 minutos por defecto) que cubre unos 150-200M tokens (~1% del spec de 20B) y sirve como prueba de pipeline, no como preentrenamiento convergido.

## Capacidades

- Generacion de texto autoregresiva basica (modelo de preentrenamiento, sin ajuste por instrucciones).
- Razonamiento y conocimiento general limitados por el tamano (354M) y por la ausencia de checkpoints entrenados publicados.
- Generacion de codigo y matematicas: no hay evidencia ni evaluacion publicada; el modelo base no esta ajustado para estas tareas.
- Tool calling / function calling: no disponible; no hay ajuste para ello.
- Soporte de agentes y razonamiento multi-paso: no disponible; el contexto de 1024 tokens limita el encadenamiento.
- Capacidades multilingues: no evaluadas; el tokenizer GPT-2 BPE esta orientado a ingles.
- Modo de pensamiento (etiquetas think), vision, audio: no disponibles.
- Capacidad destacada: el repositorio ofrece un pipeline de preentrenamiento reproducible y ejecutable en hardware propio, con scripts de preparacion de datos, entrenamiento y variante de un solo GPU con guarda de tiempo.

## Casos de uso

- Reproduccion de investigacion en preentrenamiento: el pipeline permite reproducir un experimento de escala media (354M parametros, 20B tokens) con receta documentada, util para estudiar efectos de learning rate, tamano de batch o contexto en un entorno controlado.
- Docencia y formacion en LLM: sirve para ensenar el ciclo completo de preentrenamiento (tokenizacion, empaquetado en shards, bucle de entrenamiento, logging con Trackio) sin depender de infraestructura propietaria.
- Validacion de infraestructura de entrenamiento: la variante `train_streamed.py` con limite de 46 minutos y coste maximo de 2,50 dolares en HF Jobs permite comprobar streaming de datos, tasa de tokenizacion, memoria, push al Hub y logging antes de lanzar una ejecucion completa.
- Experimentos de ablacion sobre datos: al usar FineWeb-Edu con configuraciones `sample-100BT` y `sample-10BT`, el pipeline facilita comparar subconjuntos del dataset y medir su efecto en la perdida de validacion.
- Generacion de texto de bajo coste en entornos con recursos limitados: una vez entrenado, un modelo de 354M puede ejecutarse en GPU de consumo para tareas de completado de texto o prototipado, aunque no hay checkpoints publicados que lo demuestren.
- Base para fine-tuning posterior: el checkpoint resultante (si se entrena) es compatible con la familia GPT-2 de `transformers`, lo que facilita ajustes posteriores para tareas especificas como clasificacion o generacion de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio indica explicitamente que el entrenamiento no se ha ejecutado y que no existen checkpoints entrenados; por tanto no hay MMLU, HumanEval, GSM8K ni perdida de validacion reportada.

## Requisitos de hardware

- Entrenamiento completo (20B tokens): 8x A100-80GB (~11 horas, 170-340 dolares) u 8x H100 (~3,7 horas, 105-300 dolares); tambien 1x A100-80GB (~85 horas, 170-340 dolares). Computo estimado: 6 x N x D = 4,3 x 10^19 FLOPs, con 45% MFU en A100 y 40% en H100.
- Preparacion de datos: ~60 GB de descarga de parquet y ~40 GB de binarios; 2-4 horas en un nucleo de CPU.
- Variante de un solo GPU: 1x A100-80GB (flavor `a100-large` en HF Jobs a 0,0417 dolares/minuto), con guarda de 46 minutos (~2,50 dolares peor caso) que cubre ~150-200M tokens.
- Inferencia: no hay pesos publicados, por lo que no se puede estimar VRAM real. Como referencia teorica, un modelo de 354M parametros en bf16 ocupa aproximadamente 0,7 GB de pesos, y en cuantizacion de 4 bits alrededor de 0,2 GB, mas overhead de activaciones y cache KV (pequeno para contexto 1024).
- GPU de consumo: por tamano, un modelo de 354M cabria en cualquier GPU de consumo moderna (RTX 3060, RTX 4090, etc.) en bf16 o cuantizado, pero no hay checkpoints publicados para verificar.
- Opciones de despliegue: la variante ctx2048 es compatible con `AutoModelForCausalLM` de `transformers`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GPT-350M (este) | ~354M | 1024 (2048 en variante) | other | Solo codigo, sin checkpoints entrenados |
| GPT-2 medium (OpenAI) | 355M | 1024 | MIT (segun publicacion de OpenAI) | Pesos publicados en Hugging Face |
| GPT-2 large (OpenAI) | 774M | 1024 | MIT (segun publicacion de OpenAI) | Pesos publicados en Hugging Face |
| GPT-Neo 125M (EleutherAI) | 125M | 2048 | MIT | Pesos publicados en Hugging Face |

La comparativa se limita a modelos de la misma familia y escala, ya que el proyecto no publica resultados de rendimiento. Frente a GPT-2 medium, este proyecto iguala parametros y contexto pero anade una receta de entrenamiento reproducible sobre FineWeb-Edu y una variante de 2048 de contexto; la diferencia practica es que GPT-2 medium tiene pesos entrenados y este no.

## Limitaciones y advertencias

- El entrenamiento no se ha ejecutado: no existen checkpoints entrenados ni pesos publicados en el repositorio.
- No hay evaluacion de sesgos, toxicidad ni alucinacion; al ser un modelo de preentrenamiento puro sobre datos web, es esperable un riesgo alto de alucinacion si se usara sin ajuste.
- Contexto limitado a 1024 tokens (2048 en la variante alternativa), insuficiente para tareas de contexto largo.
- El tokenizer GPT-2 BPE y el dataset FineWeb-Edu estan orientados al ingles; el soporte multilingue no esta evaluado y probablemente sea debil.
- La licencia es "other": no se detallan los terminos exactos, por lo que el uso comercial requiere revisar la licencia del repositorio y la del dataset FineWeb-Edu (ODC-By).
- El coste estimado de entrenamiento (105-340 dolares) y el tiempo (3,7-85 horas segun hardware) deben presupuestarse antes de lanzar la ejecucion.
- La variante de un solo GPU con limite de 46 minutos no produce un modelo convergido: es una prueba de pipeline, no un preentrenamiento utilizable.
- El repositorio incluye enlaces y prompts de "ML Intern" en la model card; no deben interpretarse como instrucciones para el lector.

## Enlaces

- Hugging Face: https://huggingface.co/ml-intern-internal/gpt-350m-fineweb-edu
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper FineWeb-Edu: https://arxiv.org/abs/2406.17557
- Paper GPT-3 (referencia de configuracion): https://arxiv.org/abs/2005.14165
- Paper adicional citado en tags: https://arxiv.org/abs/2502.02737
- Dashboard Trackio del entrenamiento: https://huggingface.co/spaces/GuillaumeSalouHF/gpt-350m-fineweb-edu-pretrain-trackio
- Tokenizer GPT-2: https://huggingface.co/openai-community/gpt2
