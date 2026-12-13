# ahmadrrrtx/xrfm-native-85m

## Resumen

XRFM Native 85M es un modelo de lenguaje decoder-only de 86,4 millones de parametros entrenado desde inicializacion aleatoria por M. Ahmad (RRRTX Labs, handle `ahmadrrrtx`). Se presenta como un banco de pruebas reproducible para investigacion en representaciones multilingues, no como un asistente de produccion. Su interes reside en que no carga pesos de terceros: toda la cadena de entrenamiento, tokenizador y dataset esta publicada y verificable, lo que permite reproducir el experimento de principio a fin.

La arquitectura es un transformer clasico con atención de consultas agrupadas (GQA), RoPE, RMSNorm y SwiGLU, con 14 capas, `d_model=640`, 10 cabezas de atencion y 2 cabezas KV, una ventana maxima de 2048 tokens y un vocabulario de 32.768 entradas. Cubre ingles, urdu (tanto en escritura perso-arabe como en roman urdu), arabe, hindi, espanol, frances y codigo, lo que lo convierte en un objeto de estudio util para analizar como un tokenizador byte-level BPE con proteccion de escritura se comporta en idiomas con alfabetos y romanizaciones distintas.

Su relevancia ahora es metodologica: el autor documenta explicitamente que la ejecucion de 85M proceso menos tokens que la de 25M y obtuvo peor BPB en todos los dominios, de modo que no debe interpretarse como un modelo "mejor" solo por tener mas parametros. Es un ejemplo poco habitual de divulgacion honesta de resultados negativos de escalado en un checkpoint abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`XRFMModel`) con GQA, RoPE, RMSNorm y SwiGLU |
| Parametros totales | 86.446.464 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (`max_seq_len=2048`) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | Ingles, urdu (perso-arabe y roman urdu), arabe, hindi, espanol, frances y codigo |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria PyTorch) |

Detalles de configuracion adicionales: `d_model=640`, `n_layers=14`, `n_heads=10`, `n_kv_heads=2`, `d_ff=1920`, `rope_theta=100000`, vocabulario de 32.768 entradas. Tokenizador T4, "Script-Protected Byte-Level BPE" (`tokenizer_32k_multilingual.json`). Revision documentada: `dbe5f102e01c4e2ea4d07e92615ce4cb40b8644c`. Tamano del repo: 0,3 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con atencion de consultas agrupadas: 10 cabezas de consulta frente a 2 cabezas de clave/valor, lo que reduce el coste de memoria del KV cache sin cambiar el numero de parametros de atencion. Usa normalizacion RMSNorm, activacion SwiGLU en la MLP y embeddings rotatorios (RoPE) con `rope_theta=100000`. El tokenizador es un BPE byte-level de 32.768 entradas disenado para "proteger" escrituras no latinas, lo que resulta coherente con el objetivo de estudiar representaciones multilingues en alfabetos diversos (perso-arabe, devanagari, latin).

El entrenamiento se realizo sobre el dataset `ahmadrrrtx/xrfm-native-shards-v1` (revision `1652affcb1e95455a6af27b72ab424116bb9884f`), que contiene 20.080.975 tokens unicos preparados; en esta ejecucion se procesaron 10.485.760 tokens en 160 pasos. El hardware fue una o dos NVIDIA Tesla T4, con un tiempo total de 994,72 s y un pico de VRAM de 2.580,41 MB, usando PyTorch 2.11.0+cu130. El autor documenta una prueba de reanudacion exacta ("exact-resume probe") con una diferencia maxima de pesos de 0.0, lo que respalda la reproducibilidad del pipeline. No se menciona RLHF, DPO ni ajuste por instrucciones; el modelo es un checkpoint de preentrenamiento puro.

## Capacidades

- Generacion de texto autoregresiva en seis idiomas mas codigo, sin ajuste de instrucciones.
- Modelado de lenguaje multilingue con cobertura de urdu en dos escrituras (perso-arabe y roman urdu), arabe, hindi, espanol, frances e ingles.
- Modelado de codigo fuente (el dominio `code` es el que mas mejora en BPB durante el entrenamiento).
- Estudio de tokenizacion: el tokenizador T4 permite analizar la fragmentacion de alfabetos no latinos y de texto romanizado.
- Reproducibilidad de checkpoints: el pipeline soporta reanudacion exacta desde un estado guardado.
- No soporta tool calling, function calling, modo de razonamiento extendido, vision ni audio; no se documenta ninguna de estas capacidades.
- No dispone de etiquetas think ni de modo de pensamiento explicito.

## Casos de uso

- Investigacion en escalado de modelos pequenos: comparar la curva de BPB de esta ejecucion de 85M con la de 25M del mismo autor para estudiar rendimiento frente a tokens procesados, no solo frente a parametros.
- Estudios de tokenizacion multilingue: medir como el BPE byte-level con proteccion de escritura fragmenta urdu perso-arabe, roman urdu, hindi y arabe, y que efecto tiene en el BPB por dominio.
- Reproduccion de experimentos: reentrenar el modelo desde cero con el repositorio publico y el dataset `xrfm-native-shards-v1` para validar resultados de forma independiente.
- Pruebas de infraestructura de entrenamiento: el bajo coste (una o dos T4, menos de 17 minutos de computo) lo hace adecuado como smoke test de pipelines de entrenamiento distribuido y de reanudacion exacta de checkpoints.
- Analisis de representaciones internas: al ser un modelo pequeno y totalmente abierto, sirve para estudiar activaciones y sesgos de representacion entre idiomas sin restricciones de licencia.
- Docencia y formacion: ilustrar el ciclo completo de un modelo fundacional (tokenizador, dataset, entrenamiento, evaluacion por BPB) en cursos de aprendizaje automatico.

## Benchmarks y rendimiento

El autor publica unicamente BPB (bits por byte) sobre texto y codigo de validacion. BPB mide el ajuste de compresion/verosimilitud, no capacidad de programacion ni de ciberseguridad.

| Dominio | Paso 0 (init aleatoria) | Paso 160 | Delta BPB |
|---|---:|---:|---:|
| en | 3,4799 | 2,2930 | -1,1869 |
| code | 4,0077 | 2,1978 | -1,8099 |
| ur | 2,6492 | 1,8611 | -0,7881 |
| ur-Latn | 3,7126 | 2,3555 | -1,3571 |
| ar | 2,6961 | 1,9244 | -0,7717 |
| hi | 1,8626 | 1,2443 | -0,6183 |
| es | 4,0712 | 2,7739 | -1,2973 |
| fr | 4,0820 | 2,8644 | -1,2176 |

Perdida final de entrenamiento: 6,8362. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de ningun otro benchmark estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB en fp32 (86,4M parametros x 4 bytes) y unos 0,17 GB en fp16/bf16, sin contar el KV cache.
- KV cache: con 2 cabezas KV, `d_model=640` y 2048 tokens de contexto, el cache es muy reducido (del orden de decenas de MB en fp16), por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el propio autor lo entreno en NVIDIA Tesla T4. Funciona en RTX 4090, RTX 3060, e incluso en CPU para inferencia de baja concurrencia.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas modernas y en muchas integradas.
- Opciones de despliegue: al publicarse solo en safetensors y PyTorch, la via directa es `transformers`/PyTorch con el codigo del repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; la conversion a GGUF requeriria trabajo adicional no cubierto por el autor.
- Latencia y throughput: no disponibles. El unico dato de rendimiento publicado es el entrenamiento (994,72 s, 10,48M tokens, pico de 2.580,41 MB de VRAM en T4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---:|---|---|---|---|
| XRFM Native 85M | 86,4M | 2048 | en, ur, ar, hi, es, fr, code | Apache-2.0 | Entrenado desde cero, sin ajuste de instrucciones, evaluacion solo por BPB |
| XRFM Native 25M (mismo autor) | no disponible | no disponible | mismos dominios | Apache-2.0 | Ejecucion mas larga segun el autor; mejor BPB que la de 85M en todos los dominios |
| SmolLM-135M (HuggingFaceTB) | 135M | 2048 | principalmente en, algo de codigo | Apache-2.0 | Modelo pequeno de referencia con evaluacion estandar publicada |
| Qwen2.5-0.5B | 494M | 32.768 | multilingue amplio | Apache-2.0 | Alternativa de mayor tamano con soporte de tool calling y benchmarks publicados |

La comparacion con SmolLM-135M y Qwen2.5-0.5B es orientativa: no se dispone de resultados de benchmarks comparables entre XRFM Native 85M y esos modelos, por lo que no es posible establecer una comparacion de rendimiento directa.

## Limitaciones y advertencias

- No esta ajustado por instrucciones: no debe usarse como asistente conversacional ni esperar que siga ordenes de forma fiable.
- Riesgo alto de alucinacion y de generar texto incorrecto, sesgado o inseguro; el autor lo declara explicitamente fuera de alcance para asesoria de seguridad y decisiones de alto impacto.
- El propio autor advierte que la ejecucion de 85M proceso menos tokens que la de 25M y obtuvo peor BPB en todos los dominios: mas parametros no implica mejor modelo en este caso.
- La evaluacion se limita a BPB por dominio; no hay MMLU, HumanEval ni GSM8K, de modo que no se puede inferir capacidad de razonamiento o de programacion a partir de los datos publicados.
- Contexto maximo de 2048 tokens, insuficiente para tareas de contexto largo.
- Cobertura multilingue limitada a seis idiomas mas codigo; el resto de idiomas no esta representado en el entrenamiento.
- La licencia Apache-2.0 permite uso comercial de los pesos, pero el modelo no es apto para produccion por su falta de ajuste y de evaluacion de seguridad.
- El tokenizador y el codigo de inferencia dependen del repositorio del autor; no hay integracion documentada con ecosistemas estandar como `transformers` con configuracion propia.
- Cero descargas y dos "likes" en el momento de la consulta: no hay evidencia de uso independiente ni de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmadrrrtx/xrfm-native-85m
- Repositorio del proyecto: https://github.com/ahmadrrrtx/xrf-foundation-model
- Sitio web oficial: https://ahmadrrrtx.github.io/xr-foundation-model/
- Auditoria de modelo y dataset: https://github.com/ahmadrrrtx/xrf-foundation-model/blob/main/docs/release/MODEL_AND_DATASET_AUDIT.md
- Dataset de entrenamiento: https://huggingface.co/datasets/ahmadrrrtx/xrfm-native-shards-v1
