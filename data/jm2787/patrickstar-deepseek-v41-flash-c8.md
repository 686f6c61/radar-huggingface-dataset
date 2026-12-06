# jm2787/PatrickStar-DeepSeek-V41-Flash-C8

## Resumen

PatrickStar-DeepSeek-V41-Flash-C8 es un checkpoint experimental publicado por el usuario jm2787 en Hugging Face. No se trata de una version oficial de DeepSeek ni de una copia comprimida de los pesos preentrenados del modelo completo, sino de un "gemelo estructural" de 8 capas de DeepSeek V4.1 Flash, entrenado de forma independiente mediante mini-TwinLM. El modelo se distribuye en el formato oficial de almacenamiento mixto FP8/MXFP4 y corresponde al paso final de SFT (step-8908).

El modelo emplea una arquitectura de mezcla de expertos (MoE) con 8 capas de decoder, anchura oculta de 5.120, 64 cabezas de atencion y 8 expertos enrutados de los cuales se seleccionan 6, mas un experto compartido. Cuenta con 5.346.098.032 parametros antes de cuantizacion y un contexto configurado de 4.096 tokens. Incorpora capas Engram en las posiciones fisicas 1 y 4, con tablas de hash copiadas bit a bit del checkpoint entrenado.

La relevancia de esta publicacion es fundamentalmente de infraestructura: el autor la presenta explicitamente como un experimento de infraestructura, no como un asistente capacitado ni como una referencia numerica validada. El propio autor advierte que la calidad de las respuestas es pobre en las muestras documentadas y que no se ha realizado comparacion entre BF16 y cuantizado. Su interes radica en validar el pipeline de carga y generacion con vLLM en hardware DGX Spark (GB10/SM121) usando el formato de pesos mixto FP8/MXFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con capas Engram |
| Parametros totales | 5.346.098.032 (antes de cuantizacion) |
| Parametros activos | 6 de 8 expertos enrutados + 1 experto compartido |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | MXFP4 E2M1 (expertos enrutados), FP8 E4M3 (expertos compartidos y proyecciones de atencion), BF16 (embeddings, cabeza de salida, normas, router), FP32 (mHC, attention sinks, biases) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (6 shards, 668 tensores, ~5,26 GiB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de 8 capas de decoder con anchura oculta de 5.120 y 64 cabezas de atencion. Cada capa enruta tokens a 6 de 8 expertos, mas un experto compartido. El vocabulario es de 129.280 tokens y las matrices de embedding y de salida son separadas. El modelo incorpora capas Engram en las posiciones fisicas 1 y 4, con tablas de lookup entrenadas cuyo mapeo token-a-fila depende de identidades de hash de las capas origen 1 y 14; el autor advierte explicitamente de que no deben regenerarse las semillas usando los numeros de capa compactos. Los buffers enteros de hash en `engram/metadata.safetensors` se copian bit a bit del checkpoint entrenado y el plugin los carga directamente.

El preentrenamiento utilizo aproximadamente 180 millones de tokens y el modelo se sometio a una ejecucion de SFT de una sola pasada que finalizo en el paso 8908. La cuantizacion post-entrenamiento (PTQ) empleo escalado absmax determinista y redondeo al mas cercano, sin datos de calibracion ni entrenamiento adicional. El autor senala que coincidir con el formato de serializacion oficial no implica reproducir la receta de optimizacion de cuantizacion no publicada de DeepSeek. El tokenizer proviene de `deepseek-ai/DeepSeek-V4.1-Flash-1017`, revision `08c8657f02291e11b6f6b63e0e16014f8e748518`. La cuantizacion de activaciones es dinamica en tiempo de inferencia.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado).
- Arquitectura MoE con enrutamiento a 6 de 8 expertos y experto compartido.
- Capas Engram para lookup de tablas entrenadas.
- Inferencia validada con vLLM 0.32.0, PyTorch 2.13.0 (CUDA 13.0) y FlashInfer 0.7.2.
- Soporte de KV cache FP8 MLA e indice FP8 con presupuesto de 2 GiB.
- Ejecucion eager, TP=1, peticion unica.
- Capacidad de vision: no disponible (los tensores placeholder de marcadores visuales y bias de router visual no proporcionan capacidades de imagen; el modelo es solo texto).
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible (el autor no lo documenta y advierte de calidad pobre).
- Thinking mode: no disponible.

## Casos de uso

- Validacion de pipeline de cuantizacion mixta FP8/MXFP4: el modelo sirve para comprobar que el formato de almacenamiento mixto (MXFP4 para expertos enrutados, FP8 E4M3 para expertos compartidos y proyecciones de atencion, BF16 y FP32 para tensores especificos) se carga y ejecuta correctamente en vLLM 0.32.0. Es adecuado porque el autor documenta la configuracion exacta validada.
- Pruebas de integracion del plugin C8: el wheel `c8_vllm_plugin-0.3.0` incluido permite verificar la carga de metadatos Engram y la comprobacion de version de vLLM. Util para desarrolladores que quieran auditar el loader (`deployment/metadata.py`).
- Benchmark de infraestructura en DGX Spark (GB10/SM121): el modelo esta validado en una sola unidad DGX Spark con Linux aarch64, lo que permite medir latencia y throughput de un MoE de ~5,3 mil millones de parametros en ese hardware concreto.
- Estudio de arquitecturas Engram: las capas Engram en posiciones 1 y 4 con tablas de hash copiadas bit a bit permiten experimentar con mapeos token-a-fila y estudiar el impacto de las tablas de lookup en un modelo pequeno.
- Reproducibilidad de serializacion: el `quantization-report.json` con errores por tensor y procedencia, y el `validation/summary.json`, sirven para auditar el proceso de PTQ determinista con escalado absmax y redondeo al mas cercano.
- Docencia e investigacion sobre MoE de bajo coste: con 180 millones de tokens de preentrenamiento y 8 capas, el modelo es un banco de pruebas asequible para estudiar enrutamiento de expertos y cuantizacion agresiva a MXFP4.
- Verificacion de compatibilidad de tokenizer: el tokenizer de DeepSeek-V4.1-Flash-1017 permite probar pipelines de tokenizacion con vocabulario de 129.280 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor documenta cualitativamente que las respuestas de las muestras son pobres: la respuesta aritmetica repite numeros sin llegar a 5, la explicacion del cielo repite frases, la instruccion de salida exacta no se sigue y las tres respuestas en lenguaje natural alcanzan el limite de 64 tokens. No se ha realizado comparacion entre BF16 y cuantizado.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan aproximadamente 5,26 GiB (5.651.236.064 bytes en 6 shards). El autor configura un presupuesto de KV cache de 2 GiB con FP8 MLA e indice FP8.
- GPU recomendadas: la unica hardware validada es una DGX Spark (GB10 / SM121) con Linux aarch64. Otras GPU no han sido validadas para esta release.
- Cabe en consumer GPU: no disponible (no se ha validado en GPU de consumo; la unica plataforma validada es GB10).
- Opciones de despliegue: vLLM 0.32.0 con FlashInfer 0.7.2, PyTorch 2.13.0 (build CUDA 13.0), Python 3.12, plugin C8 0.3.0 incluido como wheel. Se requiere driver NVIDIA compatible con CUDA 13.0, toolkit CUDA 13.0 con `nvcc`, cabeceras de desarrollo de Python, compilador C++ y servicios de usuario systemd para el guard de memoria suministrado.
- Configuracion de inferencia: TP=1, ejecucion eager, peticion unica, contexto total 4096. Paging global de bloque 64; SWA original page 32 y ventana 128.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PatrickStar-DeepSeek-V41-Flash-C8 | 5.346.098.032 (MoE, 6/8 expertos) | 4.096 | no disponible | Hugging Face (jm2787) |
| DeepSeek-V4.1-Flash | no disponible en la informacion | no disponible | no disponible | Hugging Face (deepseek-ai) |
| Modelos comparables de ~5B MoE | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria. El unico modelo de referencia mencionado es DeepSeek-V4.1-Flash, del que se toman el tokenizer y el formato de serializacion, pero del que no se proporcionan parametros ni contexto en la informacion disponible.

## Limitaciones y advertencias

- Calidad de respuesta pobre segun el propio autor: repeticion de numeros y frases, incumplimiento de instrucciones de salida exacta y respuestas que alcanzan el limite de 64 tokens.
- No es un asistente capacitado ni una referencia numerica validada; es un experimento de infraestructura.
- No se ha realizado comparacion BF16 frente a cuantizado, por lo que se desconoce la degradacion introducida por la cuantizacion.
- Solo texto: los tensores placeholder de vision no proporcionan capacidades de imagen.
- Idioma limitado al ingles.
- Contexto reducido de 4.096 tokens.
- Hardware validado unico: DGX Spark (GB10/SM121); otras GPU no estan validadas.
- Dependencia estricta de versiones: vLLM 0.32.0 (el plugin comprueba explicitamente esta version), PyTorch 2.13.0, FlashInfer 0.7.2, Python 3.12; no se debe sustituir por una version mas reciente arbitraria de vLLM.
- Los hashes de Engram no deben regenerarse con numeros de capa compactos; hacerlo cambia el mapeo a filas aprendidas.
- La cuantizacion PTQ no reproduce la receta de optimizacion no publicada de DeepSeek.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Riesgo de alucinacion: no evaluado formalmente, pero las muestras documentadas muestran incoherencias.
- Sesgos conocidos: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jm2787/PatrickStar-DeepSeek-V41-Flash-C8
- Tokenizer de origen (DeepSeek-V4.1-Flash-1017, revision 08c8657f02291e11b6f6b63e0e16014f8e748518): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- DeepSeek-V4.1-Flash (revision 314113f8a7dadb388215396ba5fbee2c610a04d6): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/tree/314113f8a7dadb388215396ba5fbee2c610a04d6
- Guia oficial de instalacion de vLLM en GPU: https://docs.vllm.ai/en/latest/getting_started/installation/gpu/
