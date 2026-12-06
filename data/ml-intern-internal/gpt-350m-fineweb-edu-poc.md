# ml-intern-internal/gpt-350m-fineweb-edu-poc

## Resumen

`gpt-350m-fineweb-edu-poc` es un modelo de lenguaje tipo GPT decoder-only de aproximadamente 354 millones de parametros, desarrollado por el colectivo `ml-intern-internal`. Se trata de una prueba de concepto (PoC) que documenta una receta de preentrenamiento desde cero sobre el dataset FineWeb-Edu (configuracion `sample-10BT`), siguiendo la arquitectura de SmolLM2-360M. Su interes no reside en el rendimiento del modelo entrenado, sino en la publicacion del codigo y la receta reproducible: el repositorio contiene `train.py`, un script agnostico a la escala que permite lanzar desde una ejecucion de ~100M de tokens en una sola A10G hasta la especificacion completa de 20B de tokens con DDP en 8xA100.

El estado actual del repositorio es explicitamente "code and recipe published; weights pending a training run": los pesos no estan disponibles porque el autor no ha ejecutado el entrenamiento completo. La ejecucion de prueba se limito a ~100M de tokens en una unica A10G (aproximadamente 1 hora de GPU), frente a los 20B de tokens del diseno original, cuyo coste estimado es de 150-250 USD de tiempo de GPU. Cualquier evaluacion de capacidades es, por tanto, especulativa y debe tratarse como una plantilla de arquitectura, no como un modelo utilizable.

La relevancia actual del repositorio es metodologica: ejemplifica un flujo de trabajo reproducible de preentrenamiento a escala pequena con streaming del dataset, validacion integrada y publicacion automatica de pesos y tokenizer en el Hub. La ficha siguiente documenta la arquitectura y la receta tal como estan especificadas, marcando como "no disponible" todo aquello que depende de un entrenamiento que aun no se ha producido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT, siguiendo SmolLM2-360M |
| Parametros totales | ~354M (embeddings atados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos no publicados) |
| Idiomas soportados | ingles (dataset FineWeb-Edu); otros idiomas no disponibles |
| Licencia | no disponible (el dataset FineWeb-Edu es ODC-BY) |
| Formato de pesos | no disponible (pesos pendientes); tokenizer y codigo publicados |
| Capas / hidden size | 24 / 1024 |
| Cabezas de atencion | 16 (MHA) |
| MLP | SwiGLU, dimension intermedia 2752 |
| Normalizacion / posiciones | RMSNorm / RoPE (theta = 10k) |
| Vocabulario | 50257 (tokenizer GPT-2) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only convencional con 24 capas, hidden size de 1024, 16 cabezas de atencion multi-head (MHA), MLP con activacion SwiGLU y dimension intermedia de 2752, RMSNorm y embeddings posicionales rotatorios (RoPE) con theta de 10000. El vocabulario es el del tokenizer GPT-2 (50257 tokens) y el contexto maximo es de 2048 tokens. Los embeddings de entrada y salida estan atados, lo que reduce el recuento total a ~354M de parametros. La receta sigue explicitamente la clase de tamano de SmolLM2-360M (arXiv 2502.02737).

El entrenamiento usa FineWeb-Edu en su configuracion `sample-10BT` (9,7M filas, 14 shards parquet, licencia ODC-BY), con documentos en ingles empaquetados con `<eos>` en secuencias planas de 2048 tokens y un 0,5% final de tokens reservado para validacion. El optimizador es AdamW con beta=(0.9, 0.95), learning rate de 3e-4 con decaimiento coseno hasta el 10% y ~2% de warmup, weight decay de 0.1 (excluyendo parametros 1D), grad clip de 1.0 y dropout 0. El batch es de 128 secuencias x 2048 tokens = 262k tokens por paso, con autocast bf16, atencion SDPA y `torch.compile`. El logging se realiza con `trackio` (perdida de entrenamiento, learning rate, tokens/s y perdida de evaluacion unas 8 veces por ejecucion). El script `train.py` hace streaming del dataset, dimensiona el numero de pasos a partir del throughput medido y el presupuesto de tiempo, e incluye un modo `SMOKE=1` de 5 pasos que valida datos, formas y memoria sin publicar nada. No se menciona RLHF, DPO ni ninguna fase de post-entrenamiento.

## Capacidades

- Generacion de texto autoregresiva basica (arquitectura GPT estandar), condicionada a un entrenamiento que aun no se ha ejecutado.
- Modelado de lenguaje en ingles, limitado al dominio de FineWeb-Edu (contenido educativo web filtrado).
- No hay soporte documentado de tool calling ni function calling.
- No hay soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles: el dataset de entrenamiento es exclusivamente en ingles.
- No hay modo thinking, vision, audio ni ninguna capacidad multimodal.
- El repositorio incluye una receta reproducible de preentrenamiento y un script de entrenamiento reutilizable como capacidad "meta" del artefacto.

## Casos de uso

- Reproduccion de la receta de preentrenamiento: usar `train.py` como punto de partida para entrenar un modelo de ~350M de parametros desde cero con un presupuesto de GPU acotado, validando el pipeline completo (streaming, empaquetado, optimizador, logging) antes de escalar.
- Docencia y formacion: el codigo y la receta sirven como material didactico para explicar el preentrenamiento de un transformer decoder-only con un coste de ~1 hora de A10G en la configuracion PoC.
- Prueba de infraestructura: el modo `SMOKE=1` permite validar formas, memoria y flujo de datos en 5 pasos, util para verificar entornos de entrenamiento antes de lanzar ejecuciones largas.
- Escalado a la especificacion completa: elevando `TARGET_TOKENS` a 20B y `TRAIN_MINUTES` a 1200, el mismo script ejecuta la especificacion completa (con DDP en 8xA100, no incluido en el script) para producir un modelo base de ~350M de parametros.
- Generacion de lineas base para investigacion: un modelo de esta clase y tamano puede servir como baseline de comparacion en estudios de eficiencia de datos o de recetas de preentrenamiento, una vez entrenado.
- Experimentacion con datos: al ser agnostico a la resolucion, el script permite sustituir FineWeb-Edu por otro corpus en streaming para estudiar el efecto de la composicion del dataset en un modelo pequeno.
- Fine-tuning posterior (hipotetico): si se publicaran los pesos, el modelo podria servir de base para tareas de clasificacion o generacion en ingles tras un ajuste supervisado, dado su tamano manejable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que los pesos estan pendientes de una ejecucion de entrenamiento, por lo que no existen metricas de evaluacion (MMLU, HumanEval, GSM8K ni otras) que reportar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no existir pesos publicados. Para un modelo de ~354M de parametros en bf16 se situaria en torno a 0,7 GB de pesos mas overhead de activaciones y cache KV; en cuantizacion de 8 bits o 4 bits seria inferior, pero no hay artefactos publicados que lo confirmen.
- GPU recomendadas para entrenamiento: una unica A10G para la ejecucion PoC de ~100M de tokens (~1 hora de GPU); 8xA100 con DDP para la especificacion completa de 20B de tokens.
- Cabe en GPU de consumo: si, en principio, cualquier GPU con al menos ~2-4 GB de VRAM podria alojar un modelo de este tamano en bf16 o cuantizado, aunque no hay pesos para verificar.
- Opciones de despliegue: no disponibles; no se han publicado pesos ni artefactos GGUF, por lo que no se puede confirmar compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El autor reporta throughput de entrenamiento medido internamente por el script, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gpt-350m-fineweb-edu-poc | ~354M | 2048 | no disponible | Codigo y receta; pesos pendientes |
| SmolLM2-360M | ~360M | 8192 (segun su model card) | no disponible en esta ficha | Pesos publicados |
| GPT-2 small | ~124M | 1024 | MIT (segun su publicacion original) | Pesos publicados |

La comparacion con SmolLM2-360M es la mas directa porque la arquitectura del PoC sigue explicitamente su clase de tamano; sin embargo, el PoC usa un contexto de 2048 frente a los 8192 de SmolLM2 y no ha sido entrenado, por lo que la comparacion de rendimiento no es posible. Frente a GPT-2 small, el PoC tiene mas parametros y un contexto mayor, pero carece de pesos publicados. No se dispone de datos de benchmarks para ninguno de los tres en la informacion proporcionada, por lo que no se incluyen cifras de rendimiento.

## Limitaciones y advertencias

- Los pesos no estan publicados: el modelo no puede utilizarse para inferencia ni evaluacion en su estado actual.
- No se ha ejecutado el entrenamiento completo: la unica ejecucion realizada es una PoC de ~100M de tokens, muy por debajo de los 20B de la especificacion, por lo que cualquier capacidad descrita es teorica.
- Sesgos conocidos: no documentados, pero al entrenarse sobre FineWeb-Edu (contenido web educativo en ingles) heredaria los sesgos de esa fuente.
- Riesgo de alucinacion: alto en cualquier modelo de este tamano y receta, aunque no evaluado por falta de pesos.
- Limitacion de idioma: el dataset es exclusivamente en ingles; no hay soporte multilingue documentado.
- Limitacion de contexto: 2048 tokens, inferior a modelos contemporaneos de tamano similar como SmolLM2-360M.
- Restricciones de licencia: la licencia del modelo no esta disponible, lo que impide determinar si el uso comercial esta permitido. El dataset subyacente (FineWeb-Edu) es ODC-BY.
- El script no incluye sharding multi-GPU: para la especificacion de 20B de tokens el autor recomienda usar 8xA100 con DDP, pero esa implementacion no forma parte del codigo publicado.
- El repositorio es de caracter interno (`ml-intern-internal`) y no tiene descargas ni likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ml-intern-internal/gpt-350m-fineweb-edu-poc
- Paper SmolLM2 (arXiv 2502.02737): https://arxiv.org/abs/2502.02737
- Paper FineWeb-Edu (arXiv 2406.17557): https://arxiv.org/abs/2406.17557
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Repositorio nanoGPT (patron del bucle de entrenamiento): https://github.com/karpathy/nanoGPT
