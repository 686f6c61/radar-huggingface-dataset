# delfinodjaja123/Tiny-LM

## Resumen

Tiny-LM es un modelo de lenguaje de ~50 millones de parametros (52,1M exactamente) desarrollado por el usuario delfinodjaja123 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo base entrenado desde cero con arquitectura xLSTM (bloques mLSTM), una alternativa recurrente a los transformers clasicos, sobre aproximadamente 1.000 millones de tokens del corpus SmolLM-Corpus. El entrenamiento se realizo en una unica GPU de portatil RTX 5050, lo que lo convierte en un ejemplo de modelo pequeno reproducible con recursos muy limitados.

El modelo esta disenado exclusivamente para generacion de texto en ingles y no ha recibido ajuste por instrucciones, por lo que funciona como modelo base de continuacion de texto. Su relevancia radica en dos aspectos: por un lado, sirve como referencia educativa y experimental para estudiar arquitecturas xLSTM a escala reducida; por otro, permite explorar el comportamiento de modelos de menos de 100M de parametros con un contexto corto de 512 tokens y sin cache KV.

La ficha se publica con fecha de actualizacion de diciembre de 2026 y el repositorio ocupa 0,2 GB. No consta ningun uso ni descarga en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | xLSTM (bloques mLSTM), 10 bloques, 4 cabezas, dimension de embedding 640 |
| Parametros totales | 52,1M |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Vocabulario | 16.384 (+1) con tokenizador propio |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura xLSTM con bloques mLSTM (matrix LSTM), una variante recurrente disenada para competir con transformers en tareas de lenguaje. Consta de 10 bloques, 4 cabezas y una dimension de embedding de 640, con un vocabulario de 16.384 tokens mas un token adicional y un tokenizador propio. No utiliza atencion clasica ni cache KV, de modo que cada token generado reprocesa todo el contexto, lo que penaliza la velocidad de inferencia.

El entrenamiento se realizo desde cero sobre aproximadamente 1.000 millones de tokens procedentes del dataset ecreeth/1b-smollm-corpus, en una GPU RTX 5050 de portatil. La model card indica que el modelo de 50M comparte datos, tokenizador y configuracion de entrenamiento con una variante de 21M, lo que permite comparar el efecto del escalado. No se documenta el uso de RLHF, DPO ni ajuste por instrucciones; el modelo es puramente base.

## Capacidades

- Generacion de texto autoregresiva en ingles mediante continuacion de prompt.
- Razonamiento basico y conocimiento factual muy limitado, con alta tasa de afirmaciones falsas segun la propia model card.
- Capacidad de modelado de lenguaje medible en tareas como BLiMP (75,0% de precision), PIQA (60,7%) y SciQ (73,4%).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento (etiquetas think) ni capacidades multimodales (vision, audio).
- Capacidad multilingue: solo ingles.
- No es un modelo de chat: no esta ajustado por instrucciones.

## Casos de uso

- Experimentacion academica con arquitecturas xLSTM: el modelo permite reproducir y analizar el comportamiento de bloques mLSTM a escala de 50M de parametros en una GPU de consumo, sirviendo como banco de pruebas para comparar con transformers pequenos.
- Generacion de texto de continuacion en prototipos: util para tareas de autocompletado o continuacion de frases en ingles dentro de demos y cuadernos de investigacion, siempre con prompts cortos (menos de 512 tokens en total).
- Evaluacion de tecnicas de decodificacion: al no tener cache KV y ser sensible a bucles repetitivos, es un caso de estudio para probar estrategias de sampling (temperatura, top-k, repetition penalty) y medir su impacto.
- Ensenanza de tokenizacion y preentrenamiento: su tokenizador propio de 16.384 tokens y su pipeline de entrenamiento documentado lo hacen adecuado para practicas de formacion sobre entrenamiento de modelos de lenguaje desde cero.
- Benchmarking de infraestructura ligera: permite medir latencia y throughput de inferencia en GPUs de consumo (por ejemplo, RTX 5050) y comparar con implementaciones de referencia.
- Generacion de datos sinteticos de baja calidad para pruebas de pipelines: puede usarse para validar flujos de datos en etapas tempranas de desarrollo, sin expectativas de correccion factual.

## Benchmarks y rendimiento

Resultados zero-shot con lm-eval y un wrapper personalizado, comparando las variantes de 21M y 50M con los mismos datos, tokenizador y configuracion de entrenamiento:

| Tarea (accuracy, %) | 21M | 50M |
|---|---|---|
| BLiMP | 72,0 | 75,0 |
| HellaSwag | 27,5 | 27,7 |
| PIQA | 57,8 | 60,7 |
| ARC-Easy | 41,1 | 47,1 |
| WinoGrande | 50,2 | 50,8 |
| LAMBADA | 12,7 | 20,1 |
| BoolQ | 49,4 | 56,7 |
| SciQ | 67,0 | 73,4 |

| Otras metricas | 21M | 50M |
|---|---|---|
| HellaSwag acc_norm | 27,8 | 29,2 |
| PIQA acc_norm | 57,9 | 60,0 |
| ARC-Easy acc_norm | 38,0 | 41,7 |
| SciQ acc_norm | 58,2 | 62,7 |
| LAMBADA perplexity (menor es mejor) | 420,0 | 148,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,2 GB, por lo que el modelo en precision completa cabe holgadamente en cualquier GPU con 1 GB o mas de VRAM; en cuantizacion int8 o int4 el consumo seria inferior a 0,1 GB.
- GPU recomendadas: cualquier GPU de consumo moderna, incluidas RTX 3050, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria; el autor lo entreno en una RTX 5050 de portatil.
- Cabe en GPU de consumo: si, en practicamente todas las GPU actuales.
- Opciones de despliegue: transformers 5 con `trust_remote_code=True` (metodo documentado por el autor); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y la ausencia de formatos GGUF impide su uso directo en llama.cpp.
- Latencia y throughput estimados: no disponibles. La model card advierte de que, al no existir cache KV, cada token reprocesa el contexto completo, lo que ralentiza la generacion de forma significativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiny-LM (50M) | 52,1M | 512 | xLSTM (mLSTM) | Apache 2.0 | Hugging Face |
| Tiny-LM (21M) | no disponible | no disponible | xLSTM (mLSTM) | Apache 2.0 | Hugging Face (mismo autor) |
| SmolLM-135M | 135M | 2.048 | Transformer | Apache 2.0 | Hugging Face |
| GPT-2 small | 124M | 1.024 | Transformer | MIT | Hugging Face |

No se han publicado comparativas directas con estos modelos en la informacion disponible; la tabla recoge solo datos conocidos de cada uno y no resultados de benchmarks cruzados.

## Limitaciones y advertencias

- Alta tasa de alucinacion: la model card advierte de que el modelo afirma cosas falsas con frecuencia y no debe usarse para hechos.
- Bucles repetitivos: puede entrar en repeticiones, especialmente con decodificacion greedy.
- Rendimiento cercano al azar en HellaSwag y WinoGrande, y BoolQ por debajo de la linea base de responder siempre "si".
- Solo ingles y sin ajuste por instrucciones: no responde a ordenes ni mantiene conversaciones.
- Sin pruebas de seguridad: no se ha evaluado frente a usos daninos ni sesgos.
- Sin cache KV: la generacion es lenta porque reprocesa el contexto en cada token.
- Contexto muy corto (512 tokens): el metodo `model.generate()` no limita el contexto, por lo que hay que controlar manualmente que prompt mas tokens generados no superen ese limite.
- Requiere `trust_remote_code=True`, lo que ejecuta codigo del repositorio; debe revisarse antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; no obstante, la calidad del modelo lo hace inadecuado para aplicaciones comerciales reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/delfinodjaja123/Tiny-LM
- Dataset de entrenamiento: https://huggingface.co/datasets/ecreeth/1b-smollm-corpus
- Variante de 21M mencionada en la model card: https://huggingface.co/delfinodjaja123/Tiny-LM-xLSTM-21M-base
- Repositorio de la variante de 50M mencionada en la model card: https://huggingface.co/delfinodjaja123/Tiny-LM-xLSTM-50M-base
