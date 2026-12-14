# akamotaco/gemma-4-26B-A4B-it-FITQ-4.0bpw

## Resumen

Gemma 4 26B-A4B-it FITQ 4.0 bpw es un checkpoint cuantizado del modelo multimodal `google/gemma-4-26B-A4B-it` de Google, producido por el usuario akamotaco mediante el conversor oficial de FITQ (Fewest-Instruction Trellis Quantization), un formato desarrollado por Morrowmake. El modelo base es un transformer MoE multimodal de 30 capas con 128 expertos enrutados (8 activos por token) y una ventana de contexto nativa de 256K tokens, capaz de procesar entradas de imagen y texto y generar respuestas conversacionales.

La aportacion de este repositorio es la compresion: el contenedor `model.fitq` ocupa 14,383 GB en disco (12,833 GiB de pesos de texto en GPU), aproximadamente la mitad que un Q8_0 equivalente (~25 GiB), manteniendo una fidelidad alta frente al modelo BF16 original segun la evaluacion del autor. Esto lo hace atractivo para desplegar un MoE multimodal de 26B en sistemas con memoria unificada o una sola GPU de gran capacidad, sin recurrir a paralelismo tensorial.

Es relevante ahora porque demuestra que la cuantizacion de nueva generacion (trellis con asignacion de precision por sensibilidad) permite servir modelos MoE multimodales grandes en hardware de consumo profesional (RTX PRO 6000, AMD Strix Halo) con perdida de calidad medida y acotada, algo impracticable con cuantizaciones uniformes de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (30 capas, 128 expertos enrutados, 8 activos por token) |
| Parametros totales | 26B (heredado del modelo base) |
| Parametros activos | 4B (heredado del modelo base, segun nomenclatura A4B) |
| Longitud de contexto | 256K tokens nativos |
| Tipos de cuantizacion | FITQ 4.0 bpw (trellis mixto t3-t6, plain8, int8row, exact, signs); vision tower en int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | FITQ 1.0 (contenedor unico `model.fitq`); no es safetensors ni GGUF |
| Tamano del repo | 14,4 GB |
| Tamano en disco | 14,383 GB (13,39 GiB); pesos de texto en GPU 12,833 GiB |
| Compatibilidad TP | TP=1 (sin `--tp-safe`); pensado para una GPU o memoria unificada |
| Tensores verificados | 12.625 (verificacion `fitq verify` superada) |
| SHA-256 del contenedor | `702cf9be...d61a8e8` |
| SHA-256 de pesos | `ff7598b5...dfaea04e` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) multimodal de 30 capas, con 128 expertos enrutados y 8 activos por token, lo que da lugar a la denominacion A4B (4B parametros activos sobre 26B totales). Incorpora una torre de vision para entrada image-text-to-text y una ventana de contexto nativa de 256K tokens. No se dispone en la informacion proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del modelo original de Google.

La innovacion de este checkpoint es el proceso de cuantizacion FITQ. Se aplico calibracion de cobertura en seis dominios (chat, code, math, multilingual, structured, tools) con 832 filas de 2.048 tokens, redondeo Hessiano de dos lados en proyecciones densas, redondeo de un lado en expertos enrutados y LDLQ sobre el Hessiano de la cabeza de salida. La asignacion de precision es por sensibilidad: atencion y MLP denso usan `plain8` (114 tensores) mas trellis de alta anchura (t4-t6); los expertos enrutados usan anchuras trellis mixtas guiadas por Hessiano (t3-t6); embeddings y torre de vision usan `int8row` (192 tensores). El desglose de almacenamiento incluye 7.772 tensores empaquetados, 556 exactos y 3.991 de signos. El checkpoint se genero en una NVIDIA RTX PRO 6000 Blackwell de 96 GB.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 256K tokens.
- Razonamiento y matematicas: el dominio `math` muestra la mayor fidelidad frente al original (Top-1 del 94,34% en la evaluacion del autor).
- Generacion de codigo: dominio `code` con Top-1 del 83,69% y KL bajo (0,4823).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text) gracias a la torre de vision en int8.
- Soporte de tool calling / function calling: el dominio `tools` alcanza Top-1 del 90,52% con solo 1,26% de flips de alta confianza.
- Salida estructurada: dominio `structured` con Top-1 del 81,43% y mejora de perplejidad frente al original.
- Capacidades multilingues: el modelo base las soporta, aunque el dominio `multilingual` es el de menor fidelidad cuantizada (Top-1 del 65,39%).
- Modo de decodificacion especulativa opcional mediante un drafter MTP Q8_0 (segun el benchmark de runtime del autor).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial largo gracias a sus 256K tokens de contexto, manteniendo coherencia en dialogos extensos sin truncar informacion previa.
- Generacion de codigo en produccion: con soporte de tool calling y buena fidelidad en el dominio `code`, puede integrarse en pipelines de CI/CD para revision, autocompletado o generacion de parches, ejecutandose en una sola GPU de 96 GB.
- Analisis de documentos con imagenes: al ser image-text-to-text, permite extraer y razonar sobre contenido de capturas, diagramas o formularios escaneados junto con texto, util en digitalizacion de procesos.
- Asistentes de razonamiento matematico: la alta fidelidad en el dominio `math` (Top-1 del 94,34%) lo hace adecuado para tutoria, verificacion de calculos y resolucion de problemas paso a paso.
- Automatizacion de agentes con herramientas: el rendimiento en el dominio `tools` (Top-1 del 90,52%) lo respalda para orquestar llamadas a APIs y flujos multi-paso en entornos controlados.
- Despliegue en hardware de memoria unificada: con TP=1 y 12,833 GiB de pesos de texto, encaja en sistemas como AMD Strix Halo (96 GB) o una RTX PRO 6000, permitiendo servir el modelo en estaciones de trabajo sin clúster.
- Extraccion de datos estructurados: el dominio `structured` muestra incluso mejora de perplejidad frente al original, util para convertir texto libre en JSON o tablas de forma fiable.

## Benchmarks y rendimiento

Evaluacion de calidad del autor (`fitq eval`) frente al modelo BF16 original, sobre conjunto held-out de seis dominios (48 documentos, 1.702 de longitud de secuencia, 33.087 tokens puntuados; subconjunto A16 con 24 documentos y 15.707 tokens). El autor documenta un suelo de ruido de enrutamiento MoE de 0,4596 nats/tok (Top-1 del 85,07%) al comparar el profesor BF16 consigo mismo entre tamanos de lote.

| Modo | KL directa (media) | Ratio vs suelo BF16 | Top-1 | Top-5 | Flips alta confianza (p>=0,90) | Delta PPL vs original |
|---|---:|---:|---:|---:|---:|---:|
| Suelo profesor BF16 (bs=1 vs 16) | 0,4596 | 1,00x | 85,07% | no disponible | no disponible | -2,32% |
| FITQ 4.0 bpw, A8 (acum. FP32, 48 docs) | 0,6643 | 1,44x | 78,43% | 92,76% | 3,67% | +0,51% |
| FITQ 4.0 bpw, A16 (acum. FP32, 24 docs) | 0,6205 | 1,35x | 79,56% | 93,84% | 3,74% | +1,58% |

Desglose por dominio (A8, FP32, 48 documentos):

| Dominio | Docs | Tokens puntuados | KL media | KL macro | Top-1 | Flips alta conf. | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| chat | 8 | 8.931 | 1,1059 | 1,0986 | 68,34% | 7,06% | +1,89% |
| code | 8 | 5.513 | 0,4823 | 0,4638 | 83,69% | 3,80% | +6,71% |
| math | 8 | 6.415 | 0,1195 | 0,1799 | 94,34% | 0,68% | +0,57% |
| multilingual | 8 | 6.093 | 1,0413 | 1,2223 | 65,39% | 8,29% | +1,79% |
| structured | 8 | 3.910 | 0,4161 | 0,2117 | 81,43% | 1,79% | -11,89% |
| tools | 8 | 2.225 | 0,3171 | 0,1510 | 90,52% | 1,26% | -0,27% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores son metricas de fidelidad de cuantizacion, no de capacidad absoluta.

## Requisitos de hardware

- Pesos de texto en GPU: 12,833 GiB; contenedor completo en disco: 14,383 GB (13,39 GiB).
- Inferencia en una sola GPU o sistema de memoria unificada (TP=1 obligatorio; el checkpoint no se construyo con `--tp-safe`).
- GPU de referencia del autor: NVIDIA RTX PRO 6000 Blackwell (96 GB VRAM) para la cuantizacion; AMD Ryzen AI Max+ 395 (`gfx1151`, 96 GB de carve-out de VRAM) para el benchmark de runtime a 262K de contexto.
- No cabe en GPUs de consumo de 24 GB como la RTX 4090 dada la huella de pesos y la ventana de contexto; requiere 96 GB o memoria unificada equivalente.
- Despliegue mediante la libreria `fitq`, el runtime `gufo` del autor y la extension `gemma4-fitq-ext`; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI al no usar safetensors ni GGUF.
- Proyector de vision en BF16 y drafter MTP Q8_0 opcional (cache-ram de 2 GiB, temperature = 0) en la configuracion medida.
- Tiempos de carga y throughput: la informacion proporcionada incluye una tabla de runtime truncada (tiempos de carga, VRAM dedicada a 262K de contexto y prefill/decode a 2,5K y 10,5K de contexto) sin valores completos, por lo que no se detallan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 26B-A4B-it FITQ 4.0 bpw (este) | 26B totales / 4B activos | 256K | FITQ 1.0 | Apache 2.0 | Hugging Face, 30 descargas |
| google/gemma-4-26B-A4B-it (BF16 original) | 26B totales / 4B activos | 256K | safetensors BF16 | Apache 2.0 | Hugging Face (oficial) |
| Cuantizacion Q8_0 equivalente (referencia del autor) | 26B totales / 4B activos | 256K | GGUF (mencionado como referencia de tamano) | Apache 2.0 | no disponible en esta ficha |

El autor situa el tamano del contenedor en aproximadamente la mitad de un Q8_0 (~25 GiB) conservando precision. No se dispone de comparativas con otros modelos MoE multimodales de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad medible frente al BF16: KL de 0,6643 (A8) y 0,6205 (A16), con Top-1 del 78,43% y 79,56% respectivamente; el suelo de ruido del propio profesor es 85,07%, por lo que parte de la diferencia es inherente al enrutamiento MoE.
- Mayor degradacion en los dominios `chat` (Top-1 68,34%, 7,06% de flips de alta confianza) y `multilingual` (Top-1 65,39%, 8,29% de flips), los menos fiables tras la cuantizacion.
- Aumento de perplejidad en `code` (+6,71%), relevante si se usa para generacion de codigo en produccion.
- TP=1: no admite paralelismo tensorial sin reconstruir el checkpoint con `--tp-safe`; limita el despliegue a una GPU o memoria unificada.
- Formato propietario FITQ: requiere la libreria `fitq` y el runtime `gufo`; no hay soporte en ecosistemas estandar (vLLM, llama.cpp, Ollama, TGI).
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- Idiomas soportados no declarados en el repositorio; el rendimiento multilingue cuantizado es el mas afectado.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Google y la atribucion a Morrowmake/FITQ.
- Repositorio con muy baja adopcion (30 descargas, 0 likes) y creado en diciembre de 2026; sin validacion independiente de las metricas del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/akamotaco/gemma-4-26B-A4B-it-FITQ-4.0bpw
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- FITQ (Morrowmake): https://github.com/Morrowmake/fitq
- Runtime gufo del autor: https://github.com/akamotaco/gufo_win
- Extension gemma4-fitq-ext: https://github.com/akamotaco/gufo_win/tree/gemma4-fitq-ext
