# comfortxyz/lm70m-stepcredit-s2

## Resumen

`comfortxyz/lm70m-stepcredit-s2` es un modelo de lenguaje de 70 millones de parametros con arquitectura GPT-NeoX y la forma exacta de Pythia-70M (6 capas, anchura 512, 8 cabezas de atencion). Lo publica el usuario `comfortxyz` como parte de una serie de tres ejecuciones de entrenamiento (semillas 0, 1 y 2) realizadas desde cero sobre el dataset The Pile sin derechos de autor (revision `3be90335b66f24456a5d6659d9c8d208c0357119`) con el tokenizador de Pythia, durante 30.000 pasos.

Su relevancia no reside en el rendimiento del modelo en si, sino en la trazabilidad del entrenamiento: el repositorio incluye snapshots de todos los parametros en fp32 cada 431 pasos, los identificadores de tokens de cada lote de entrenamiento, y registros de "credito por paso" (per-step credit) que descomponen de forma exacta el cambio en la perdida de evaluacion entre 8 grupos de parametros (emb_in, L0-L5, emb_out) mediante gradientes integrados y valores de Shapley. Esto lo convierte en un recurso para investigar dinamicas de entrenamiento y atribucion de parametros, no en un modelo para produccion.

El modelo se distribuye bajo licencia Apache 2.0 y el repositorio ocupa 126,2 GB, principalmente por el almacenamiento de snapshots y tokens de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer causal decoder-only) |
| Parametros totales | 70 millones (forma Pythia-70M: 6 capas, anchura 512, 8 cabezas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (snapshots en fp32; entrenamiento en fp16 mixed precision) |
| Idiomas soportados | no disponible (entrenado sobre The Pile, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch, fp32) para snapshots y `final_state.pt` |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only con la arquitectura GPT-NeoX y la configuracion de Pythia-70M: 6 capas, dimension de modelo 512 y 8 cabezas de atencion. Se entrena desde cero durante 30.000 pasos sobre The Pile sin derechos de autor (revision `3be90335b66f24456a5d6659d9c8d208c0357119`) usando el tokenizador de Pythia. La configuracion de entrenamiento es: batch de 128 secuencias de 512 tokens, optimizador AdamW con betas (0,9, 0,95), weight decay 0,01, gradient clipping 1,0, learning rate pico de 1e-3 con 300 pasos de warm-up y decaimiento coseno hasta el 10%, en fp16 mixed precision. La semilla determina la inicializacion y el orden de los datos.

La innovacion tecnica principal es la instrumentacion del entrenamiento. El repositorio incluye snapshots de todos los parametros en fp32 cada 431 pasos (cada 10 pasos hasta 1.000, cada 50 hasta 5.000 y cada 100 a partir de ahi), los identificadores de tokens de cada lote de entrenamiento en ficheros `.npy` de tipo uint16 con forma (500, 128, 512), y registros que descomponen el cambio real en la perdida de evaluacion por paso entre 8 grupos de parametros mediante gradientes integrados (Simpson adaptativo) y, para ventanas de 100 pasos, valores de Shapley de un juego de 8 jugadores. Tambien se incluye el conjunto de evaluacion (64 documentos reservados, identico para las tres semillas) y los documentos consumidos por paso, lo que permite reconstruir el flujo de datos.

## Capacidades

- Generacion de texto autoregresiva basica propia de un modelo de 70M de parametros entrenado durante 30.000 pasos (aproximadamente 1.966 millones de tokens de entrenamiento).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; el entrenamiento sobre The Pile sugiere predominancia del ingles.
- No se documenta modo de razonamiento (thinking), vision ni audio.
- Capacidad especial: trazabilidad completa del entrenamiento con credito por paso exacto y atribucion por grupos de parametros, orientada a analisis e investigacion.

## Casos de uso

- Investigacion de dinamicas de entrenamiento: el modelo permite estudiar como evoluciona la perdida de evaluacion paso a paso y que grupos de parametros (embeddings de entrada, cada capa L0-L5, embeddings de salida) contribuyen a cada cambio, gracias a los registros de credito exacto por paso.
- Atribucion de parametros con valores de Shapley: `logs/split_100.csv` contiene el juego exacto de 8 jugadores sobre la perdida de evaluacion para cada ventana de 100 pasos, util para analizar interacciones entre capas y embeddings.
- Reproducibilidad de flujos de datos: los ficheros `tokens/tokens_AAAAAA_BBBBBB.npy` y `logs/docs.csv` permiten reconstruir exactamente el orden de los datos y verificar que se reproduce la perdida registrada (`logs/order_check.txt`).
- Estudio de sensibilidad a la semilla: al existir tres ejecuciones (semillas 0, 1 y 2) con el mismo conjunto de evaluacion, se pueden comparar trayectorias de entrenamiento entre inicializaciones y ordenes de datos distintos.
- Analisis de checkpoints intermedios: los snapshots cada 431 pasos en fp32 permiten evaluar el modelo en cualquier punto del entrenamiento, por ejemplo para estudiar aparicion de capacidades o sobreajuste temprano.
- Docencia y prototipado de bajo coste: al ser un modelo de 70M de parametros, se puede ejecutar en CPU o en GPU de consumo para demostraciones de entrenamiento y evaluacion de modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la configuracion de entrenamiento y los registros de perdida (learning rate, perdida de entrenamiento, perdida de evaluacion y su descomposicion), sin cifras de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 280 MB en fp32 (70M parametros x 4 bytes) y unos 140 MB en fp16; con cuantizacion a 8 bits rondaria los 70 MB y a 4 bits unos 35 MB, aunque no se distribuyen pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente para inferencia; el entrenamiento completo en fp16 mixed precision con batch 128 x 512 tokens requiere bastante mas memoria (no se especifica en la informacion disponible).
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia.
- Opciones de despliegue: los pesos estan en formato `.pt` de PyTorch; no se documentan conversiones a GGUF, vLLM, Ollama ni TGI. El script `load_run.py` del repositorio carga snapshots, lotes y credito por paso.
- Latencia y throughput estimados: no disponibles. El repositorio ocupa 126,2 GB, pero la mayor parte corresponde a snapshots y tokens de entrenamiento, no a los pesos del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| comfortxyz/lm70m-stepcredit-s2 | 70M | 512 tokens | 30.000 pasos sobre The Pile (un copyrighted) | Apache 2.0 | Hugging Face, con snapshots y logs de atribucion |
| Pythia-70M (EleutherAI) | 70M | 2.048 tokens | 300.000 pasos sobre The Pile | Apache 2.0 | Hugging Face, pesos finales y checkpoints |
| GPT-Neo 125M (EleutherAI) | 125M | 2.048 tokens | The Pile | MIT | Hugging Face |
| OPT-125M (Meta) | 125M | 2.048 tokens | 180.000 tokens de texto | MIT | Hugging Face |

La diferencia clave frente a Pythia-70M es el objetivo: Pythia-70M es un modelo de referencia con 143.000 millones de tokens de entrenamiento y checkpoints periodicos, mientras que `lm70m-stepcredit-s2` entrena solo 30.000 pasos (unos 1.966 millones de tokens) pero anade atribucion exacta por paso y datos de entrenamiento completos. Su rendimiento como modelo de lenguaje sera previsiblemente muy inferior al de Pythia-70M por la diferencia de tokens vistos.

## Limitaciones y advertencias

- Modelo de 70M de parametros entrenado solo 30.000 pasos: la calidad de generacion de texto sera limitada y no es adecuado para tareas de produccion.
- Riesgo alto de alucinacion y de texto incoherente por el reducido numero de tokens de entrenamiento.
- Contexto maximo de 512 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Idiomas soportados no documentados; el entrenamiento sobre The Pile implica sesgo hacia el ingles.
- Sesgos conocidos: no se documentan analisis de sesgo; al entrenarse sobre The Pile, hereda los sesgos del dataset.
- La model card indica "Released for review", por lo que el material esta en estado de revision y puede cambiar.
- El repositorio ocupa 126,2 GB, lo que puede dificultar su descarga y almacenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no es apto para produccion por su tamano y entrenamiento limitado.

## Enlaces

- Hugging Face: https://huggingface.co/comfortxyz/lm70m-stepcredit-s2
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
