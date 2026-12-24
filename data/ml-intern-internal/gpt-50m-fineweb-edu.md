# ml-intern-internal/gpt-50m-fineweb-edu

## Resumen

`gpt-50m-fineweb-edu` es un repositorio de Hugging Face que contiene la receta completa de preentrenamiento desde cero de un modelo de lenguaje de arquitectura GPT-2 con aproximadamente 52 millones de parametros, entrenado sobre el subconjunto `sample-10BT` del dataset FineWeb-Edu. Lo publica la organizacion `ml-intern-internal` como ejemplo reproducible de un pipeline de preentrenamiento de bajo presupuesto.

El punto clave es que **el modelo aun no ha sido entrenado**: el repositorio aloja el script `train.py` y la configuracion, pero no hay pesos publicados. El autor escalo el diseno desde una peticion original de 350M parametros y 20B tokens (unos 93 A100-horas, aproximadamente 1.000 dolares) hasta 52M parametros y 1,05B tokens, ajustandose a un presupuesto de 3 dolares y manteniendo la relacion de Chinchilla de 20 tokens por parametro.

Su relevancia es metodologica: sirve como referencia didactica de un entrenamiento completo, con receta de optimizador, learning rate, empaquetado de datos y evaluacion en un split de crawl distinto, y con la posibilidad de escalar el mismo script a la configuracion de 350M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (embeddings atados, atencion SDPA) |
| Parametros totales | ~52M |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (no se han publicado pesos) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no hay checkpoints publicados; el pipeline usa PyTorch/transformers) |

Dimensiones internas: `n_embd` 448, 12 capas, 8 cabezas de atencion. Vocabulario de 50257 tokens con tokenizador BPE de GPT-2 (`openai-community/gpt2`).

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only estilo GPT-2, con embeddings de entrada y salida atados y atencion implementada con SDPA. No emplea tecnicas de atencion lineal, MoE ni decodificacion especulativa. El objetivo de diseno es la simplicidad y la reproducibilidad, no la eficiencia.

Receta de entrenamiento: datos de `HuggingFaceFW/fineweb-edu`, configuracion `sample-10BT`, split `train`, en streaming con buffer de mezcla de 10k y empaquetado en bloques fijos de 1024 tokens. Evaluacion held-out sobre la configuracion `CC-MAIN-2025-26`, un crawl distinto. Batch efectivo de 0,5M tokens por paso (32 x 16 de acumulacion x 1024), optimizador AdamW con betas (0,9, 0,95), weight decay 0,1, grad clip 1,0, learning rate pico de 6e-4 con decaimiento coseno y 5% de warmup, dropout 0,0 por ser preentrenamiento de una sola epoca, precision bf16 con AdamW fusionado. Total: 2000 pasos, aproximadamente 1,05B tokens, coherente con la regla de Chinchilla de 20 tokens por parametro. El script escala sin cambios de forma a la configuracion de 350M (`n_embd=1024, n_layer=16, n_head=16`, ~354M con embeddings atados) con `MAX_STEPS=40000` para 20B tokens.

## Capacidades

- Generacion de texto autoregresiva en ingles, con ventana de contexto de 1024 tokens.
- Modelo base de preentrenamiento: no se documenta ajuste por instrucciones, RLHF ni DPO.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles; el dataset y el tokenizador estan orientados a ese idioma.
- No se documentan capacidades de vision, audio ni modo de razonamiento con etiquetas think.
- Al no existir pesos publicados, ninguna de estas capacidades es verificable en la practica en el momento de redactar esta ficha.

## Casos de uso

- Reproduccion de un preentrenamiento completo desde cero: el repositorio permite ejecutar `SMOKE=1 python train.py` para validar el pipeline en 10 pasos e imprimir tokens por segundo y memoria pico, y despues lanzar los 2000 pasos completos en una GPU de 24 GB. Es adecuado para aprender el ciclo completo de datos, optimizacion y publicacion en el Hub.
- Docencia e investigacion en escalado: la receta ilustra de forma cuantitativa la regla de Chinchilla (20 tokens por parametro) y el calculo de presupuesto en FLOPs, con la comparacion explicita entre 52M/1,05B y 350M/20B.
- Base para experimentos de ajuste fino: un modelo denso de 52M con contexto de 1024 tokens y licencia Apache 2.0 es un punto de partida economico para probar tecnicas de fine-tuning o destilacion en una sola GPU.
- Evaluacion de calidad de datos: el script permite entrenar sobre FineWeb-Edu y evaluar en un crawl distinto (`CC-MAIN-2025-26`), util para medir generalizacion frente a sobreajuste al corpus de entrenamiento.
- Prototipado de infraestructura de entrenamiento: el uso de `hub_strategy="every_save"` cada 500 pasos y el seguimiento de metricas en un panel de Trackio sirven para validar flujos de checkpointing y observabilidad antes de escalar a modelos mayores.
- Generacion de texto en ingles de bajo coste: una vez entrenado, un modelo de 52M cabe en GPU de consumo y puede usarse para tareas simples de continuacion de texto o como linea base en comparativas de modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay pesos publicados y que la tarjeta debe rellenarse con numeros reales tras ejecutar el entrenamiento.

## Requisitos de hardware

- VRAM para entrenamiento: 24 GB, segun el autor. Si se produce OOM, recomienda `PER_DEV_BS=16` manteniendo el batch efectivo mediante acumulacion.
- GPU recomendadas para entrenamiento: L4, A10G o RTX 4090 (clase 24 GB). El autor estima 2 a 3,5 horas para la ejecucion completa de 1,05B tokens en una de estas GPU.
- Escalado a 350M/20B: aproximadamente 93 A100-horas a unos 125 TFLOPS efectivos.
- VRAM para inferencia: no disponible, al no existir pesos publicados. Por tamano (52M parametros), en fp16 ocuparia del orden de 0,1 GB de pesos, pero es una estimacion, no un dato del autor.
- Opciones de despliegue: el repositorio usa `transformers`, `datasets`, `accelerate` y `trackio`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El script imprime tokens por segundo en la prueba de humo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| gpt-50m-fineweb-edu | ~52M | 1024 | FineWeb-Edu, 1,05B tokens | Apache 2.0 | No (solo pipeline) |
| GPT-2 small (openai-community/gpt2) | 124M | 1024 | WebText, ~40 GB de texto | MIT | Si |
| GPT-2 medium (openai-community/gpt2-medium) | 355M | 1024 | WebText | MIT | Si |
| Modelos de ~50M de la familia Pythia | ~70M | 2048 | The Pile | Apache 2.0 | Si |

La comparativa se limita a arquitectura y disponibilidad: no hay datos de rendimiento del modelo descrito, por lo que no es posible comparar calidad. Frente a GPT-2 small, este modelo tiene menos de la mitad de parametros pero usa un corpus filtrado por calidad educativa; frente a la configuracion de 350M descrita en la misma tarjeta, comparte receta y solo cambia la forma de la red.

## Limitaciones y advertencias

- El modelo no esta entrenado: no existen pesos publicados, por lo que no puede evaluarse ni desplegarse tal cual.
- Solo ingles: el dataset y el tokenizador estan orientados a ese idioma; no hay soporte multilingue documentado.
- Contexto corto de 1024 tokens, insuficiente para tareas que requieran documentos largos o conversaciones extensas.
- Modelo base sin ajuste por instrucciones ni RLHF: no sigue instrucciones de forma fiable ni esta alineado.
- Riesgo de alucinacion inherente a un modelo de 52M entrenado con 1,05B tokens; la capacidad de facto sera muy limitada.
- Sesgos y contaminacion: FineWeb-Edu es un subconjunto filtrado de Common Crawl en ingles, con los sesgos propios de la web; el autor no documenta analisis de sesgos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al no haber pesos no aplica hasta que se publiquen.
- La evaluacion held-out usa un crawl distinto, lo que es una buena practica, pero no se han publicado resultados.
- El repositorio depende de variables de entorno (`HF_TOKEN`, `TRACKIO_SPACE_ID`) y de un panel externo de Trackio para el seguimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ml-intern-internal/gpt-50m-fineweb-edu
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Tokenizador GPT-2: https://huggingface.co/openai-community/gpt2
- Panel de seguimiento Trackio: https://huggingface.co/spaces/GuillaumeSalouHF/gpt50m-fineweb-edu-trackio
- Paper FineWeb-Edu: https://arxiv.org/abs/2406.17557
- Paper GPT-3: https://arxiv.org/abs/2005.14165
- Paper Chinchilla: https://arxiv.org/abs/2203.15556
- ML Intern: https://hf.co/chat?mode=ml-intern
