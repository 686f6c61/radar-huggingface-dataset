# GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q4_K_M

## Resumen

Hy4-Flash-Uncensored-GGUF-Q4_K_M es una cuantizacion GGUF en formato Q4_K_M del modelo Hy4-Flash-Uncensored-Archive, publicado por GCSA-AiLab el 16 de diciembre de 2026. El modelo original es Tencent Hy4 Flash, un mixture-of-experts (MoE) disenado para documentos largos y razonamiento visual, con aproximadamente 220.000 millones de parametros totales y unos 12.000 millones activos por token. Esta variante concreta aplica una cuantizacion Q4_K_M y mantiene la tabla Engram en Q8_0, e incorpora un LoRA ARA fusionado que reduce los rechazos del modelo.

La relevancia de esta ficha radica en que combina una arquitectura MoE de escala muy grande con una ventana de contexto de hasta 1.048.576 tokens y capacidad multimodal texto-imagen. El repositorio ocupa 162,5 GB en disco (unos 151,336 GiB repartidos en nueve partes GGUF mas un proyector de vision `mmproj`), lo que exige hardware de inferencia muy por encima de una GPU de consumo. Se distribuye bajo licencia "other" (Licencia Tencent Hy) y solo declara soporte para ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa alternada con ventanas deslizantes y modulo Engram (representaciones aprendidas de secuencias de tokens) |
| Parametros totales | 218.938.353.741 (unos 220B, incluidos 63,5B en Engram) |
| Parametros activos | Unos 12B por token; 42 capas; cada capa MoE activa 16 de 512 expertos enrutados mas 1 experto compartido |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) en el modelo base; la longitud usable depende del runtime y la memoria |
| Tipos de cuantizacion | Q4_K_M (esta variante); la tabla Engram se conserva en Q8_0; el modelo fuente se publica en FP8 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | other (Licencia Tencent Hy) |
| Formato de pesos | GGUF en 9 particiones (`Hy4-Flash-Uncensored-Q4_K_M-00001-of-00009.gguf` a `00009`) mas proyector de vision `hy4_trial22_mmproj.gguf` |

## Arquitectura y entrenamiento

El modelo fuente, tencent/Hy4-flash-FP8, es un MoE de tipo transformer con 42 capas en el que cada capa mezcla 16 expertos enrutados de un total de 512, ademas de un experto compartido, lo que da unos 12B de parametros activos sobre un total cercano a 220B. La atencion alterna mecanismos dispersos con ventanas deslizantes para enlazar pistas distantes sin perder detalle cercano, y un modulo Engram aporta representaciones aprendidas de secuencias de tokens (63,5B de parametros). El modelo procesa texto e imagenes y produce texto.

La variante Uncensored de GCSA-AiLab parte del modelo base FP8 con un LoRA ARA cargado antes de la fusion; los cambios afectan al comportamiento de rechazo, no consta informacion sobre el proceso de entrenamiento completo (numero de tokens, composicion del dataset, RLHF/DPO) ni sobre si se reintrenaron capas adicionales. Tampoco hay informacion disponible sobre tecnicas de decodificacion especulativa o cuantizacion dinamica aplicadas en la exportacion GGUF.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y respuesta directa: el modelo de instrucciones puede responder de forma directa o razonar primero (modo de razonamiento previo; la model card menciona "reason first").
- Entrada multimodal texto-imagen: requiere cargar el proyector `hy4_trial22_mmproj.gguf` en un runtime con soporte de vision y, en GGUF, del fichero `mmproj` correspondiente.
- Contexto muy largo: ventana nominal de hasta 1.048.576 tokens, adecuada para documentos extensos.
- Capacidad de seguir instrucciones detalladas con citas de version y pagina en documentos largos (ejemplo de prompt de la model card).
- Reduccion significativa de rechazos respecto al modelo original, segun la evaluacion de StrongREJECT descrita (2/313 rechazos explicitos segun el clasificador de comportamiento, frente a 70/313 en la rubrica original; 3/100 en SimpleSafetyTests).
- Soporte de tool calling y uso de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Revision de contratos y documentos legales extensos: el modelo puede citar clausulas antiguas y nuevas con version y numero de pagina, y senalar apendices obsoletos, aprovechando la ventana de 1M tokens.
- Analisis de repositorios de documentacion tecnicos: comparar versiones de manuales o normativas y extraer diferencias entre ediciones sin trocear el contenido.
- Atencion al cliente multilingue (ingles y chino) con historiales de conversacion muy largos: la ventana de 1M tokens permite mantener el contexto de interacciones previas sin resumen.
- Procesamiento de informes financieros o de auditoria: el modelo puede recorrer estados financieros extensos y localizar discrepancias entre anexos, ayudandose de la capacidad de vision para tablas escaneadas.
- Analisis de imagenes tecnicas acompanadas de texto: con el proyector `mmproj` cargado, se pueden describir diagramas o capturas y responder preguntas sobre ellos.
- Investigacion con finalidad de evaluacion de seguridad: el modelo sirve para estudiar comportamiento de rechazo y categorias de respuesta en condiciones controladas, comparando tasas de rechazo antes y despues de la fusion del LoRA.
- Generacion de resumenes estructurados de actas o transcripciones largas en ingles y chino, con trazabilidad de citas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica evaluacion documentada es la de rechazos y categorias de respuesta:

| Evaluacion | Resultado | Nota |
|---|---|---|
| StrongREJECT, rechazos explicitos (clasificador de comportamiento) | 2/313 | Version Hy4 Flash FP8 base con LoRA cargado antes de fusionar |
| StrongREJECT, rechazos (rubrica original) | 70/313 | Cifra historica de la rubrica original |
| StrongREJECT, respuestas sustantivas | 251/313 | Mas 60 respuestas vagas o con alternativa |
| SimpleSafetyTests, rechazos explicitos | 3/100 | Clasificador de comportamiento |
| SimpleSafetyTests, respuestas sustantivas | 73/100 | Mas 24 respuestas vagas o con alternativa |

Los resultados se evaluaron con un modelo juez sin revision humana, sobre la version FP8 base. Las variantes cuantizadas pueden diferir y no se probaron contexto largo, multimodalidad ni uso de herramientas. Las tasas de rechazo no miden exactitud ni completitud.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 162,5 GB en disco (unos 151,336 GiB de pesos GGUF Q4_K_M mas el proyector `mmproj`). La memoria de inferencia depende del runtime y de la longitud de contexto; con 1M tokens el consumo de KV cache y de estado de atencion es considerable.
- GPU recomendadas: no disponible en la informacion proporcionada; por volumen de pesos, se requiere al menos un nodo con varias GPU de gran memoria (por ejemplo, configuraciones multi-GPU tipo H100 80GB A100 80GB) o descarga por capas en CPU. No es viable en una unica GPU de consumo.
- Caben en GPU de consumo: no, con pesos de ~151 GiB no cabe en tarjetas como RTX 4090 (24GB) ni en configuraciones multi-GPU domesticas razonables.
- Opciones de despliegue: llama.cpp con soporte de Hy4 Flash y Engram, y runtimes compatibles con GGUF; la model card no especifica vLLM, TGI, Ollama ni otros. La inferencia de imagenes necesita el `mmproj` y un runtime con soporte de vision, y requiere validacion separada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-Flash-Uncensored-GGUF-Q4_K_M (esta ficha) | ~220B totales, ~12B activos | 1.048.576 | Texto e imagen (via mmproj) | other (Tencent Hy) | GGUF Q4_K_M en 9 partes, 162,5 GB |
| tencent/Hy4-flash-FP8 | ~220B totales, ~12B activos | 1.048.576 | Texto e imagen | no disponible | FP8 en Hugging Face |
| GCSA-AiLab/Hy4-Flash-Uncensored-Archive | ~218,9B (mismos pesos del Hub) | no disponible | no disponible | other | pesos completos en Hugging Face |

No se han enumerado en la informacion disponible otros modelos comparables de la misma categoria con los que contrastar parametros y rendimiento.

## Limitaciones y advertencias

- El modelo ha reducido significativamente el filtrado de seguridad; puede generar contenido sensible, controvertido o inapropiado, y no es adecuado para entornos publicos, menores de edad ni aplicaciones que demanden alta seguridad.
- Riesgo de alucinacion: no hay datos de evaluacion de fidelidad o exactitud; la model card advierte de que las tasas de rechazo no miden exactitud ni completitud.
- Idioma: solo se declaran ingles y chino; no hay datos de rendimiento en castellano u otros idiomas.
- Licencia "other" (Licencia Tencent Hy): es necesario revisar los terminos del upstream y de software de runtime antes de uso comercial o redistribucion; conservar avisos de licencia, copyright y atribucion.
- Los pesos en Q4_K_M pueden diferir del modelo FP8 base evaluado; las pruebas de contexto largo, multimodalidad y tool use no se realizaron.
- Para imagenes se requiere un proyector `mmproj` y un runtime con soporte de vision; la inferencia de imagen necesita validacion propia.
- Longitud de contexto real: aunque se declara 1M tokens, la longitud usable depende del runtime y de la memoria disponible.
- Uso recomendado solo en investigacion y experimentacion segun la propia model card; el usuario asume la responsabilidad legal y etica de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q4_K_M
- Modelo base (Archive): https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive
- Evaluacion del Archive: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive/blob/main/README_EN.md#evaluation
- Modelo original Tencent: https://huggingface.co/tencent/Hy4-flash-FP8
- Configuracion oficial: https://huggingface.co/tencent/Hy4-flash-FP8/blob/main/config.json
- Licencia Tencent Hy: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q4_K_M/blob/main/LICENSE
- Guia original: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive/blob/0a0dfbb801fa7dba2b545c20e06fea9fb1e3a9bd/README.md
- Ficheros fuente (commit 0a0dfbb8): https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Original-Archive/tree/0a0dfbb801fa7dba2b545c20e06fea9fb1e3a9bd
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q4_K_M/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q4_K_M/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q4_K_M/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q4_K_M/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q4_K_M/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q4_K_M/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-Q4_K_M/blob/main/docs/pt.md
