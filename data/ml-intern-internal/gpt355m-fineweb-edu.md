# ml-intern-internal/gpt355m-fineweb-edu

## Resumen

`gpt355m-fineweb-edu` es un repositorio de `ml-intern-internal` que contiene la receta de preentrenamiento desde cero de un GPT de aproximadamente 355 millones de parametros con la geometria de GPT-2-medium (24 capas, 1024 de dimension, 16 cabezas), entrenado sobre el dataset FineWeb-Edu en una unica GPU H100. El proposito es servir como referencia reproducible de un pipeline de preentrenamiento completo: tokenizacion con el tokenizador de GPT-2 (50257 tokens), empaquetado en bloques de 2048 tokens, AdamW fusionado, `torch.compile` y atencion SDPA con backend flash en bf16.

El estado declarado en la model card es que el script esta listo pero el entrenamiento no se ha lanzado: no existe todavia `model.pt` ni pesos publicados. La peticion original era un run de 20B tokens (aproximadamente 25-30 horas de H100, unos 60-90 USD), que se reescalo a un presupuesto de unos 1000 millones de tokens (aproximadamente 2 horas de H100, cerca de 150K tokens/s). El autor advierte explicitamente de que ese run de 1B tokens esta visiblemente infraentrenado por diseno, muy por debajo del optimo de Chinchilla para 355M de parametros (unos 7B tokens).

Su relevancia es de tipo metodologico y educativo, no competitiva: documenta con detalle hiperparametros, presupuesto de computo y estrategia de checkpoints para quienes quieran replicar o escalar un preentrenamiento pequeno en hardware consumer o una sola GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT-2-medium (24 capas, 1024 de dimension, 16 cabezas, LM head no compartida con embeddings) |
| Parametros totales | ~355M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (secuencia de entrenamiento) |
| Tipos de cuantizacion | No disponible (no se publican pesos) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (la model card indica que `model.pt` se subira tras ejecutar el run) |

## Arquitectura y entrenamiento

Transformer decoder-only con la configuracion de GPT-2-medium: 24 capas, dimension de modelo 1024, 16 cabezas de atencion, secuencia de 2048 tokens y cabezal de lenguaje sin pesos compartidos (`untied LM head`), lo que da unos 355M de parametros. El tokenizador es el de GPT-2 con vocabulario de 50257 tokens y los datos se empaquetan en bloques de 2048 tokens.

El entrenamiento usa el split `sample-10BT` de `HuggingFaceFW/fineweb-edu`, que ya viene deduplicado globalmente con MinHash (no se aplica una segunda deduplicacion). Optimizador AdamW fusionado con betas (0.9, 0.95), learning rate pico de 3e-4, weight decay de 0.1 (0.0 en normalizaciones y embeddings), recorte de gradiente de 1.0 y un schedule de 200 pasos de warmup lineal seguido de decaimiento coseno hasta el 10% del pico. El batch efectivo es de 32 secuencias por micro-batch x 8 acumulaciones x 2048 tokens, es decir, 0.52M tokens por paso, lo que equivale a unos 2000 pasos para 1000 millones de tokens. Precision bf16 con autocast, `torch.compile` y atencion SDPA con backend flash. El registro de perdida de entrenamiento y validacion se hace con trackio (validacion cada 100 pasos) y se sube un checkpoint cada 400 pasos; el run se detiene al alcanzar `MAX_TOKENS` o `MAX_HOURS`, lo que ocurra primero.

## Capacidades

- Generacion de texto autoregresiva en el estilo de un modelo base de 355M de parametros; no hay datos de evaluacion que cuantifiquen su calidad.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documentan capacidades multilingues; el dataset base (FineWeb-Edu) es mayoritariamente en ingles.
- No se documenta modo de razonamiento extendido, vision ni audio.
- El repositorio incluye una receta de entrenamiento reproducible (script `pretrain.py`, configuracion de optimizador y schedule) que es en si misma el artefacto principal disponible.

## Casos de uso

- Replicacion de un pipeline de preentrenamiento desde cero: el repositorio documenta paso a paso el comando de lanzamiento (`pretrain.py` con `MAX_TOKENS` y `MAX_HOURS`), el optimizador, el schedule de learning rate y la politica de checkpoints, lo que permite reproducir el experimento en una sola H100 o adaptarlo a otro hardware.
- Docencia y formacion en LLM a escala: un modelo de 355M con tokenizador GPT-2 y 2048 tokens de contexto es manejable para explicar mecanica de atencion, empaquetado de datos y presupuesto de computo sin requerir un cluster.
- Estimacion de presupuestos de entrenamiento: la model card incluye el calculo de FLOPs (6 x 355M x 20B aproximadamente 4.3e19 FLOPs, 25-30 horas de H100) y la referencia al optimo de Chinchilla (unos 7B tokens), util para dimensionar runs reales.
- Punto de partida para fine-tuning ligero: una vez exista `model.pt`, un checkpoint de 355M cabe en una GPU consumer y podria servir como base para ajuste supervisado en tareas de dominio con datasets pequenos; esta capacidad es hipotetica mientras no se publiquen pesos.
- Integracion en herramientas de gestion de experimentos: el script registra perdida de train y validacion via trackio y sube checkpoints cada 400 pasos al repositorio de Hugging Face, un patron reutilizable en pipelines internos de investigacion.
- Evaluacion comparativa de tecnicas de eficiencia: el uso de bf16, `torch.compile` y SDPA con backend flash con un throughput esperado de aproximadamente 150K tokens/s en una H100 permite medir el impacto de estas optimizaciones en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento declarado es el throughput esperado de entrenamiento: aproximadamente 150K tokens/s en una H100, con unas 1.9 horas para 1000 millones de tokens.

## Requisitos de hardware

- El entrenamiento documentado asume una unica GPU H100; con ~150K tokens/s, 1000 millones de tokens requieren unas 2 horas de H100 (`MAX_HOURS=2.0`).
- El run original de 20B tokens se estima en 25-30 horas de H100, con un coste aproximado de 60-90 USD; el optimo de Chinchilla para 355M (unos 7B tokens) se situa en 20-30 USD.
- Para inferencia, un modelo de 355M en bf16 o fp16 ocupa del orden de 0.7 GB en pesos; esta cifra es una estimacion basada en el numero de parametros, no un dato publicado por el autor.
- No se recomiendan GPU concretas para inferencia en la informacion disponible, y no se documentan opciones de despliegue como vLLM, llama.cpp, Ollama o TGI.
- No hay datos publicados de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dataset de preentrenamiento | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| `ml-intern-internal/gpt355m-fineweb-edu` | ~355M | 2048 | FineWeb-Edu `sample-10BT` | No disponible | No publicados (run no lanzado) |
| GPT-2 medium (OpenAI) | 355M | 1024 | WebText | Disponible (terminos de OpenAI) | Publicados |
| No disponible | - | - | - | - | - |

No se dispone de resultados de benchmarks que permitan comparar el rendimiento de `gpt355m-fineweb-edu` con alternativas; la comparacion se limita a arquitectura, tamano y contexto.

## Limitaciones y advertencias

- No hay pesos publicados: el repositorio contiene la receta y el script, pero el entrenamiento no se ha ejecutado, por lo que el modelo no es usable tal cual.
- El run presupuestado de 1000 millones de tokens esta visiblemente infraentrenado por diseno; el optimo de Chinchilla para 355M de parametros es de unos 7B tokens, de modo que incluso si se ejecutase el run, la calidad resultante seria baja.
- El dataset FineWeb-Edu es principalmente en ingles, lo que limita el rendimiento en castellano y otros idiomas.
- La licencia no esta declarada, por lo que no puede asumirse uso comercial sin consultar al autor.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- El contexto de 2048 tokens limita tareas que requieran ventanas largas.
- La model card incluye enlaces con prompts preconfigurados hacia Hugging Face Chat (modo `ml-intern`) para relanzar el entrenamiento o escalarlo a 7B tokens; deben tratarse como instrucciones del autor del repositorio y no como pasos obligatorios.

## Enlaces

- Repositorio del modelo: https://huggingface.co/ml-intern-internal/gpt355m-fineweb-edu
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Enlace de lanzamiento del run (prompt preconfigurado): https://hf.co/chat?mode=ml-intern&prompt=Launch%20the%20pretrain.py%20run%20in%20ml-intern-internal%2Fgpt355m-fineweb-edu%20on%20one%20H100
- Enlace de escalado a 7B tokens (prompt preconfigurado): https://hf.co/chat?mode=ml-intern&prompt=Extend%20ml-intern-internal%2Fgpt355m-fineweb-edu%20to%20a%20compute-optimal%207B-token%20run
