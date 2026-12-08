# cairnmind/cairnmind-nli-deberta-v3-base-v3

## Resumen

Cairnmind NLI DeBERTa-v3-base v3 es un modelo de inferencia de lenguaje natural (NLI) especializado en la deteccion de contradicciones, desarrollado por cairnmind como componente del sistema de verificacion de citas de su herramienta `cairnmind ask`. Se trata de un ajuste fino del modelo `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli`, orientado a un caso de uso muy concreto: actuar como pantalla de rechazo (refuse-only) en modo CPU para descartar de forma inmediata citas que contradicen el texto de referencia, antes de escalar al juez LLM de nivel 2.

El modelo se distribuye exclusivamente en formato ONNX FP32 (704,43 MB), con un grafo optimizado que reduce la latencia en CPU aproximadamente 2,3 veces respecto a la exportacion ONNX base, manteniendo equivalencia numerica con PyTorch FP32. El ajuste fino se realizo sobre 3.839 ejemplos disjuntos por dominio, con decaimiento de learning rate por capas (0,90), EMA (0,995) y calibracion de temperatura (T = 1,0). La cuantizacion INT8 dinamica fue evaluada y descartada explicitamente por degradar la atencion disentangled de DeBERTa-v3.

Su relevancia actual radica en que demuestra un patron de despliegue eficiente para verificacion factual en pipelines RAG: un clasificador pequeno y determinista en CPU que filtra contradicciones de alta confianza en 25-31 ms, reservando el coste del LLM grande solo para los casos ambiguos. La licencia MIT y el formato ONNX facilitan su integracion en produccion sin dependencias de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3 (transformer encoder con atencion disentangled), exportado a ONNX |
| Parametros totales | no disponible (modelo base DeBERTa-v3-base, ~184M en el modelo original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 ONNX (unico artefacto publicado); INT8 dinamica evaluada y descartada por el autor |
| Idiomas soportados | en, pl |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`, 704,43 MB), `config.json`, `tokenizer.json` |
| Libreria | onnxruntime |
| Pipeline | text-classification |
| Modelo base | MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli |
| Tamano del repo | 0,7 GB |
| Checksum | SHA-256 de `model.onnx`: `c8c044809a97a85c7995abb62947dd947b900aec46a9303f90e205085c47517a` |

## Arquitectura y entrenamiento

El modelo parte de DeBERTa-v3-base, un transformer encoder que introduce atencion disentangled (separa el contenido y la posicion relativa en el calculo de atencion) y una variante mejorada de embedding de posiciones relativas. Sobre esa base se realizo un ajuste fino de clasificacion NLI (entailment, neutral, contradiction) orientado a la deteccion de contradicciones en citas de codigo y documentacion.

El entrenamiento utilizo 3.839 ejemplos disjuntos por dominio, sin solapamiento con los conjuntos de evaluacion de Cairnmind ni con los benchmarks de holdout, lo que refuerza la validez de las metricas reportadas. Se aplicaron tres tecnicas: decaimiento del learning rate por capas (factor 0,90), media movil exponencial de pesos (EMA, 0,995) y calibracion de temperatura (T = 1,0). La exportacion a ONNX FP32 incluye optimizacion del grafo que, segun el autor, mantiene una diferencia de probabilidad de 0,0 respecto a PyTorch FP32 en ejemplos sin desbordamiento y reduce la latencia en CPU Apple M3 Pro en torno a 2,3 veces. No se menciona el uso de RLHF ni DPO; el ajuste es supervisado sobre etiquetas NLI.

## Capacidades

- Clasificacion NLI de tres clases (entailment, neutral, contradiction) orientada a la deteccion de contradicciones.
- Verificacion de citas: compara una cita con el pasaje de referencia y detecta contradicciones internas al pasaje citado.
- Pantalla de rechazo en modo CPU con umbral de contradiccion configurable (0,75 por defecto en Cairnmind).
- Inferencia determinista y de baja latencia (25-31 ms p50 en CPU Apple M3 Pro).
- Soporte multilingue limitado a ingles y polaco.
- Integracion como verificador en pipelines RAG (`cairnmind ask --verifier nli`).
- No soporta tool calling, agentes, vision ni audio; es un clasificador, no un generador.

## Casos de uso

- Verificacion de citas en pipelines RAG: el modelo actua como primer filtro que rechaza de inmediato citas que contradicen el texto de referencia, reduciendo el numero de llamadas al LLM juez de nivel 2 y el coste asociado.
- Deteccion de contradicciones en documentacion tecnica: dado un pasaje y una afirmacion extraida de el, el clasificador identifica si la afirmacion contradice el contenido del pasaje, util para auditoria de documentacion generada.
- Control de calidad en generacion aumentada por recuperacion: en un sistema que cita fuentes, el modelo comprueba que la cita no contradice el fragmento recuperado antes de mostrarla al usuario.
- Filtrado previo en pipelines de evaluacion de LLM: con 240 respuestas de 8 LLM locales, el modelo detecto contradicciones con solo 0,42% de falsos rechazos, lo que lo hace apto como capa de screening en evaluaciones automatizadas.
- Verificacion de comentarios de codigo: detecta contradicciones entre comentarios (por ejemplo, `# far below ...`) y el codigo o los datos citados, segun el benchmark de errores reales de LoRA 4B.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con onnxruntime en 25-31 ms, es adecuado para servicios de verificacion en contenedores ligeros o edge.
- Moderacion de afirmaciones factuales en ingles y polaco: clasificacion de pares (premisa, hipotesis) en flujos de verificacion de contenido en esos dos idiomas.

## Benchmarks y rendimiento

Resultados medidos por el autor a umbral 0,75 en CPU Apple M3 Pro, comparando con el modelo base `MoritzLaurer/DeBERTa-v3-base`:

| Benchmark (no visto en entrenamiento) | Base: aciertos / FP / p50 | v3: aciertos / FP / p50 |
|---|---|---|
| Contrastive Stress Holdout v3 (450 pares: 150 contra, 300 entail/neutral) | 63/150 (42,0%) · 7/300 FP (2,33%) · 65,08 ms | 149/150 (99,33%) · 0/300 FP (0,00%) · 30,51 ms |
| Holdout Stress Suite v2 (420 pares, 3 repos no vistos) | 45/140 (32,14%) · 8/280 FP (2,86%) · 65,46 ms | 134/140 (95,71%) · 2/280 FP (0,71%) · 31,16 ms |
| Track 1 Repository & Holdout Traps (108 llamadas) | 3/9 · 0/99 FP @0,75 (1 @0,65) · 58,06 ms | 3/9 · 0/99 FP @0,65-0,85 · 25,00 ms |
| Real 4B LoRA Errors (trampa en comentario `journal-events`) | 0/3 (0,035 contra) · 0/51 FP · 59,26 ms | 1/3 (0,9918 contra) · 0/51 FP · 25,25 ms |
| Full Track 2 Corpus (8 LLM locales, 240 respuestas) | 0/3 · 0/237 FP · 62,85 ms | 1/3 (0,9918) · 1/237 FP (0,42%) · 27,99 ms |

No se han publicado resultados en benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible; las metricas son especificas del dominio de verificacion de citas de Cairnmind.

## Requisitos de hardware

- VRAM: no aplica en el modo de despliegue documentado (CPU); el modelo ONNX FP32 ocupa 704,43 MB en disco y requiere memoria RAM proporcional al cargar el grafo.
- GPU: no se documenta uso en GPU; el autor lo describe como modo CPU estricto. Cualquier GPU con soporte onnxruntime podria ejecutarlo, pero no hay datos de rendimiento.
- Consumer GPU: no evaluado; el modelo esta pensado para CPU.
- Opciones de despliegue: onnxruntime (libreria oficial), integrado en la herramienta `cairnmind` via `uv tool install ".[nli]"` y variable `CAIRNMIND_MODEL_DIR`.
- Latencia: p50 de 25-31 ms en CPU Apple M3 Pro segun los benchmarks del autor; throughput no disponible.
- Almacenamiento: 4 ficheros (`model.onnx`, `config.json`, `tokenizer.json`, `sha256.txt`), 0,7 GB de repo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| cairnmind-nli-deberta-v3-base-v3 | ~184M (base) | no disponible | ONNX FP32 | MIT | NLI de contradicciones, refuse-only CPU |
| MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli (base) | ~184M | 512 tokens (tipico en DeBERTa-v3) | safetensors / PyTorch | MIT | NLI general (MNLI, FEVER, ANLI) |
| DeBERTa-v3-base (original) | ~184M | 512 tokens (tipico) | safetensors / PyTorch | MIT | Modelo encoder preentrenado |

El modelo ajustado mejora de forma sustancial al base en el dominio especifico de deteccion de contradicciones en citas (99,33% frente a 42,0% en el holdout v3), a costa de especializacion: no es un NLI general y su soporte linguistico se limita a ingles y polaco. No se dispone de comparacion con otros verificadores NLI especializados en la informacion proporcionada.

## Limitaciones y advertencias

- Es un clasificador NLI, no un generador: no produce texto, no razona de forma multi-paso y no soporta tool calling ni agentes.
- Solo cubre ingles y polaco; no hay soporte documentado para castellano.
- La deteccion de contradicciones se limita a contradicciones dentro del pasaje citado; no detecta por si solo intercambios de alcance entre ficheros cuando el numero citado coincide literalmente, segun reconoce el autor.
- Un 0,42% de falsos rechazos (1 de 237) sobre respuestas correctas de 8 LLM locales en JSON compacto con ID hexadecimal prefijado por digito (`eval_memory:fact`).
- El umbral de 0,75 es el valor calibrado en Cairnmind; otros umbrales pueden alterar el equilibrio entre aciertos y falsos positivos.
- La cuantizacion INT8 degrada la atencion disentangled (diferencia maxima de probabilidad 0,8336 frente a FP32), por lo que no se recomienda.
- Licencia MIT permite uso comercial, pero el modelo se distribuye sin garantias y su validacion en dominios distintos al de Cairnmind no esta documentada.
- No hay resultados en benchmarks estandar que permitan comparar su calidad general como NLI.
- El modelo fue creado y actualizado en diciembre de 2026 segun los metadatos; verificar la vigencia de los artefactos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/cairnmind/cairnmind-nli-deberta-v3-base-v3
- Modelo base: https://huggingface.co/MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli
- Repositorio de Cairnmind: no disponible en la informacion proporcionada
- Paper de DeBERTa-v3: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
