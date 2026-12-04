# ml-intern-internal/fineweb-edu-350m-demo

## Resumen

fineweb-edu-350m-demo es un modelo de lenguaje tipo GPT-2-medium entrenado desde cero por el autor ml-intern-internal como demostración de pipeline, no como un modelo de producción. Se trata de un transformer decoder-only de aproximadamente 355 millones de parámetros (24 capas, d_model 1024, 16 cabezas de atención) con una ventana de contexto de 1024 tokens y el tokenizador GPT-2 de 50.257 tokens BPE. El entrenamiento se realizó sobre una porción muy reducida del dataset FineWeb-Edu: unos 60 millones de tokens del split `sample-10BT`, lo que representa aproximadamente el 0,005 % de los 1,3 billones de tokens del dataset completo.

El objetivo declarado del autor es validar el flujo completo de extremo a extremo (streaming de datos, tokenización, empaquetado, entrenamiento, evaluación y publicación), no obtener un modelo con capacidades útiles. El propio autor advierte que la calidad esperada va de "balbuceo a gramática": 60 millones de tokens están muy por debajo de los aproximadamente 7.000 millones que requeriría un modelo de este tamaño según la ley de Chinchilla, y de los 20.000 millones que el autor fijó como especificación objetivo. La perplejidad será alta y las generaciones no formarán párrafos coherentes.

Su relevancia es, por tanto, metodológica y educativa: sirve como referencia reproducible de un pipeline de preentrenamiento mínimo y como punto de partida para escalar a la especificación completa de 20.000 millones de tokens (estimada en unas 500 horas-GPU A100, con un coste de entre 400 y 600 dólares).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (forma GPT-2-medium) |
| Parametros totales | ~355M |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (no se especifican en la model card) |
| Idiomas soportados | en (inglés) |
| Licencia | odc-by |
| Formato de pesos | no disponible (no se especifica en la model card) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar con la forma de GPT-2-medium: 24 capas, dimensión de modelo 1024 y 16 cabezas de atención, con inicialización aleatoria (preentrenamiento desde cero, sin pesos preentrenados). Emplea el tokenizador `gpt2` de 50.257 tokens BPE y una longitud de secuencia de 1024 tokens. No se documentan innovaciones arquitectónicas adicionales (ni atención lineal, ni decodificación especulativa, ni mezcla de expertos).

El entrenamiento consumió los primeros 60.000 documentos del config `sample-10BT` de FineWeb-Edu (Penedo et al., 2024), empaquetados en bloques de 1024 tokens y descartando el resto de cada documento, lo que arroja unos 62 millones de tokens. Se ejecutaron 1.200 pasos de optimizador con batch efectivo de 32 × 1024 = 32.768 tokens por paso, es decir, unos 38 millones de tokens vistos (aproximadamente 0,6 épocas de la porción). El optimizador fue AdamW con learning rate 3e-4, schedule coseno con 100 pasos de warmup, β2 = 0.95, weight decay 0.1, grad clip 1.0 y precisión bf16. La métrica de evaluación es la pérdida y perplejidad sobre un 1 % reservado de los bloques empaquetados. No se menciona RLHF, DPO ni ajuste fino de instrucciones.

## Capacidades

- Generación de texto autoregresiva a nivel de continuación de secuencia, con calidad limitada a "balbuceo a gramática" según el propio autor.
- Modelado de lenguaje y cálculo de perplejidad sobre texto en inglés.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe no disponible: el modelo se entrena únicamente con texto educativo en inglés.
- No dispone de modo de razonamiento (thinking), visión ni audio.
- No se documenta ajuste por instrucciones, por lo que no cabe esperar comportamiento de chat o seguimiento de instrucciones.

## Casos de uso

- Validación de pipelines de preentrenamiento: sirve para comprobar de extremo a extremo el flujo stream → tokenize → pack → train → evaluate → push antes de lanzar un entrenamiento a gran escala, tal como plantea el autor.
- Reproducción didáctica de un entrenamiento desde cero: con el script `train.py` y las variables de entorno documentadas (N_DOCS, MAX_STEPS, SEQ_LEN, BATCH_SIZE, GRAD_ACCUM, LR, HF_MODEL_ID) se puede replicar el experimento en hardware modesto.
- Pruebas de infraestructura y tooling: útil para verificar integraciones con `transformers>=5`, `datasets`, `accelerate` y sistemas de tracking (por ejemplo, trackio) sin consumir presupuesto de cómputo relevante.
- Benchmark de referencia de un modelo infratentrenado: permite comparar curvas de pérdida y perplejidad frente a modelos correctamente entrenados y cuantificar el efecto del volumen de datos.
- Base para escalado: el propio autor indica cómo pasar de esta demo a la especificación de 20.000 millones de tokens cambiando el config del dataset y el número de pasos en un clúster multi-nodo 8×A100.
- Estudio de calidad de datos: al entrenar sobre una porción concreta de FineWeb-Edu, permite analizar cómo afecta la composición y el filtrado del corpus a las primeras fases del aprendizaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la métrica interna de pérdida y perplejidad sobre un 1 % reservado de los bloques empaquetados, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16/fp16, aproximadamente 0,7 GB solo para pesos; en fp32, unos 1,4 GB. El coste real depende del tamaño de lote y de la caché KV para 1024 tokens de contexto.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior cubre el modelo con holgura.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna e incluso en algunas integradas con suficiente memoria compartida.
- Opciones de despliegue: `transformers` (versión >= 5 según la model card), `accelerate`; no se documenta soporte explícito de vLLM, llama.cpp, Ollama o TGI, y el formato de pesos no está especificado.
- Latencia y throughput estimados: no disponibles. El entrenamiento de referencia se estimó en unas 500 horas-GPU A100 para la especificación completa de 20.000 millones de tokens (400-600 dólares), pero no se aportan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fineweb-edu-350m-demo | ~355M | 1024 | ~38M tokens vistos (demo) | odc-by | Hugging Face |
| GPT-2-medium | 355M | 1024 | ~40B tokens (WebText) | MIT (pesos originales) | Hugging Face / OpenAI |
| Pythia-410M | 410M | 2048 | ~300B tokens (The Pile) | Apache 2.0 | Hugging Face (EleutherAI) |
| SmolLM-360M | 360M | 2048 | ~600B tokens | Apache 2.0 | Hugging Face (HuggingFaceTB) |

La comparación con GPT-2-medium es la más directa por compartir forma y tokenizador, pero la diferencia de volumen de entrenamiento (decenas de millones frente a decenas de miles de millones de tokens) implica que la demo no es competitiva en calidad. Pythia-410M y SmolLM-360M sirven como referencia de lo que un modelo de tamaño similar alcanza con corpus de cientos de miles de millones de tokens. Los datos de rendimiento de la demo no están disponibles para una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo infratentrenado por diseño: ~38 millones de tokens vistos frente a los ~7.000 millones óptimos según Chinchilla para 355M de parámetros; la perplejidad será alta y las generaciones no serán coherentes.
- No es apto para producción ni para tareas de usuario final: no hay ajuste por instrucciones ni alineación.
- Riesgo elevado de alucinación y de texto sin sentido gramatical más allá de frases cortas.
- Solo inglés: no se ha entrenado con datos multilingües.
- Ventana de contexto limitada a 1024 tokens.
- Sesgos potenciales heredados de FineWeb-Edu (texto web educativo filtrado), no evaluados ni mitigados.
- Licencia ODC-BY: permite uso comercial con atribución, pero conviene revisar las condiciones de atribución del dataset de origen y de los pesos publicados.
- No se especifican el formato de pesos ni las cuantizaciones soportadas, lo que puede complicar el despliegue en herramientas de inferencia habituales.
- Las fechas de creación y actualización del repositorio (2026) y el escaso historial (0 descargas, 0 likes) sugieren un artefacto experimental sin mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ml-intern-internal/fineweb-edu-350m-demo
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper de FineWeb-Edu (Penedo et al., 2024): https://arxiv.org/abs/2406.17557
- ML Intern (entorno de construcción): https://hf.co/chat?mode=ml-intern
