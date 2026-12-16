# DangerLabs/ByteMonarch-500m

## Resumen

ByteMonarch-500m es un modelo de lenguaje de 460,82 millones de parametros desarrollado por Danger Labs que opera directamente sobre flujos de bytes UTF-8 sin tokenizador ni capas de atencion. Su arquitectura es un modelo recurrente de estado fijo (190 KB por flujo, complejidad O(1) respecto a la longitud de secuencia) que elimina por completo el mecanismo de softmax attention y la cache KV, lo que reduce drasticamente los requisitos de memoria durante la inferencia.

El modelo se ha preentrenado con 16,0 GB de bytes UTF-8 procedentes de cinco dominios (FineWeb-Edu, Wikipedia, Stack-Smol-XL, FineMath-4plus y SmolTalk) y se ha ajustado con un "Decision Engine" conjunto (`decision_v9_joint`) orientado a tareas discriminativas: recuperacion de intenciones, clasificacion de muchas clases y enrutamiento de acciones de herramientas. Su propuesta principal es ofrecer latencias muy bajas (21,3 ms de media en una GPU NVIDIA GB10 de 55 W) para tareas de clasificacion y enrutamiento, no para generacion de texto abierta ni razonamiento complejo.

Es relevante porque explora una via alternativa a los transformers clasicos: modelos byte-level sin tokenizador ni atencion, con estado recurrente constante, que pueden desplegarse en entornos con restricciones severas de memoria y latencia. La licencia Apache 2.0 facilita su uso comercial, aunque su rendimiento en tareas de conocimiento y razonamiento esta claramente limitado por su escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recurrente byte-level sin atencion (zero-attention, zero-tokenizer), con Decision Engine integrado |
| Parametros totales | 460.953.927 (460,82 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (estado recurrente fijo de 190 KB por flujo, O(1) respecto a la longitud) |
| Tipos de cuantizacion | No disponible (checkpoint en BF16 + escalares FP32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 880 MB) |

## Arquitectura y entrenamiento

La arquitectura es un modelo recurrente que procesa bytes UTF-8 en bruto con un vocabulario de 256 simbolos y un `patch_size` de 8. No emplea capas de softmax attention ni cache KV; en su lugar mantiene un estado recurrente constante de 190 KB por flujo, lo que implica complejidad O(1) en memoria respecto a la longitud de la secuencia. El checkpoint incluye el modulo `decision_v9_joint`, un motor de decision de baja latencia que combina dos modos: recuperacion de muchas clases (K > 16) mediante embeddings bi-encoder normalizados en L2, y seleccion multiple acotada (K <= 16) mediante una pasada cross-encoder listwise por lotes sobre todos los candidatos a la vez.

El preentrenamiento utilizo 16,0 GB de bytes UTF-8 en cinco dominios (FineWeb-Edu, Wikipedia, Stack-Smol-XL, FineMath-4plus y SmolTalk), con jitter de fase mod-8 a nivel de byte y robustez frente a errores tipograficos en turnos de usuario, entrenado sin NaNs en una unica GPU NVIDIA GB10 de 55 W. El ajuste del Decision Engine se realizo con una mezcla conjunta de un 25% de replay fresco de preentrenamiento (para preservar el modelado de lenguaje) y un 75% de objetivos discriminativos multi-area sobre 15 conjuntos de datos estrictamente de entrenamiento.

## Capacidades

- Clasificacion de intenciones y recuperacion de muchas clases (BANKING77, CLINC150, DBPedia-14, GoEmotions, AG News) mediante embeddings bi-encoder.
- Seleccion multiple acotada (K <= 16) con una unica pasada cross-encoder listwise.
- Enrutamiento de acciones de herramientas (When2Call) para decidir cuando invocar una herramienta.
- Modelado de lenguaje a nivel de byte sobre texto en ingles (BPB de 1,982 en WikiText-2).
- Compresion de prosa zero-shot (1,284-1,304 BPB, ratio teorico de 6,13x-6,23x).
- Procesamiento de entrada en bruto sin tokenizador, lo que evita artefactos de tokenizacion y permite manejar cualquier secuencia de bytes UTF-8.
- No dispone de soporte documentado de tool calling generativo, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificacion de intenciones en atencion al cliente: el modelo alcanza un Macro-F1 de 65,81% en BANKING77 y 58,89% en CLINC150 con latencias de 15-16 ms, lo que lo hace adecuado para enrutar consultas entrantes a departamentos o flujos predefinidos en tiempo real.
- Enrutamiento de acciones de herramientas en asistentes: con un 44,80% de acierto en When2Call y 26,6 ms de latencia, puede decidir si una peticion del usuario requiere invocar una herramienta y cual, actuando como capa ligera previa a un LLM mayor.
- Clasificacion de texto en pipelines de moderacion o etiquetado: su bajo coste de memoria (190 KB de estado) y su naturaleza byte-level permiten procesar flujos continuos de texto sin tokenizacion previa en entornos con recursos limitados.
- Compresion de texto en ingles: con 1,284-1,304 BPB zero-shot sobre prosa, puede emplearse como componente de compresion estadistica en sistemas de almacenamiento o transmision de texto.
- Despliegue en dispositivos de bajo consumo: la latencia media de 21,3 ms en una GPU de 55 W y la ausencia de cache KV lo hacen viable en hardware embebido o de borde para tareas de clasificacion en tiempo real.
- Filtrado previo en pipelines de generacion aumentada por recuperacion (RAG): puede actuar como clasificador rapido para descartar o priorizar documentos antes de pasarlos a un modelo generativo mayor, reduciendo el coste computacional del sistema completo.

## Benchmarks y rendimiento

Evaluacion completa del Decision Index 0.3 sobre N = 2.310 elementos held-out (N = 250 por benchmark, N = 60 en BBH):

| Area (peso) | Benchmark | Metrica | N | Score bruto (IC 95%) | Azar | Skill | Latencia media |
|---|---|---|---|---|---|---|---|
| Retrieval & Classification (20,02%) | BANKING77 | Macro-F1 | 250 | 65,81% (59,7-71,4%) | 1,27% | 65,37% | 16,2 ms |
| Retrieval & Classification (20,02%) | CLINC150 | Macro-F1 | 250 | 58,89% (52,7-64,8%) | 0,60% | 58,64% | 15,5 ms |
| Tools & Automation (18,28%) | When2Call | Acc | 250 | 44,80% (38,8-51,0%) | 25,00% | 26,40% | 26,6 ms |
| Knowledge & Reasoning (25,85%) | GSM8K (0.3) | Acc | 250 | 35,20% (29,5-41,3%) | 25,00% | 13,60% | 20,7 ms |
| Knowledge & Reasoning (25,85%) | WinoGrande | Acc | 250 | 52,00% (45,8-58,1%) | 50,00% | 4,00% | 16,2 ms |
| Knowledge & Reasoning (25,85%) | MMLU-Pro | Acc | 250 | 12,40% (8,9-17,1%) | 11,09% | 1,47% | 28,8 ms |
| Knowledge & Reasoning (25,85%) | BBH | Acc | 60 | 28,33% (18,5-40,8%) | 31,01% | 0,00% | 20,5 ms |
| Language Understanding (25,85%) | HellaSwag | Acc | 250 | 27,20% (22,1-33,0%) | 25,00% | 2,93% | 22,9 ms |
| Language Understanding (25,85%) | ANLI | Macro-F1 | 250 | 22,07% (17,4-27,6%) | 33,24% | 0,00% | 21,4 ms |
| Arts & Human Taste (10,00%) | New Yorker | Acc | 250 | 20,80% (16,2-26,3%) | 20,00% | 1,00% | 23,1 ms |

Puntuacion global del panel: Balanced Skill (Decision Index 0.3) de 18,85; Balanced Raw de 37,35; Breadth Skill de 11,85. Latencia en NVIDIA GB10 (55 W): media 21,3 ms, mediana 21,1 ms, p80 25,2 ms, p95 29,5 ms.

Otros resultados reportados: WikiText-2 held-out val BPB de 1,982 (tronco base de 16 GB); macro BPB held-out en 5 dominios de 1,756 (FineWeb-Edu 1,814, Wikipedia 1,803, Code 2,222, FineMath 1,783, SmolTalk 1,157).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint safetensors ocupa 880 MB en BF16; el estado recurrente anade 190 KB por flujo. No se publican cifras de VRAM pico para distintos niveles de cuantizacion.
- GPU recomendadas: el autor reporta mediciones en una NVIDIA GB10 de 55 W. No se especifican otras GPU recomendadas.
- Cabe en GPU de consumo: por el tamano del checkpoint (880 MB), es previsible que quepa en GPU de consumo con al menos 2 GB de VRAM, aunque el autor no lo confirma explicitamente.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. La libreria declarada es safetensors.
- Latencia y throughput: latencia media de 21,3 ms, mediana de 21,1 ms y p95 de 29,5 ms en NVIDIA GB10 (55 W). El throughput no esta disponible.

## Comparativa con modelos similares

No se dispone de comparativas publicadas por el autor frente a modelos de la misma categoria. Como referencia estructural, se comparan con modelos byte-level o recurrentes de escala similar, aunque no hay datos de rendimiento cruzados en la informacion disponible:

| Modelo | Parametros | Contexto | Atendcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ByteMonarch-500m | 460,82 M | Estado fijo 190 KB (O(1)) | 0 capas | Apache 2.0 | Hugging Face |
| Alternativas byte-level de escala similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han encontrado modelos comparables con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Razonamiento complejo limitado: MMLU-Pro (12,40%), ANLI (22,07%) y BBH (28,33%) muestran un skill cercano a cero; el modelo no es adecuado para tareas de conocimiento o razonamiento multi-paso.
- Generacion de texto abierta no demostrada: los benchmarks publicados son discriminativos; no hay evaluaciones de generacion libre ni de instrucciones.
- Solo ingles: el modelo esta entrenado y evaluado unicamente en ingles.
- Contexto no especificado: aunque el estado recurrente es O(1), no se documenta la longitud maxima de secuencia soportada ni el comportamiento en secuencias muy largas.
- Sesgos: no se documentan analisis de sesgos; al entrenarse sobre FineWeb-Edu, Wikipedia, Stack-Smol-XL, FineMath-4plus y SmolTalk, hereda los sesgos de esas fuentes.
- Riesgo de alucinacion: no aplica de forma directa en tareas discriminativas, pero no hay evaluacion de generacion factuella.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero el modelo no incluye garantias ni soporte del autor.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion es posterior a la fecha de referencia habitual; conviene tratar los resultados como preliminares y no verificados de forma independiente.
- Integracion: no se documentan recetas de despliegue con frameworks estandar (vLLM, llama.cpp, Ollama, TGI), lo que anade coste de integracion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/DangerLabs/ByteMonarch-500m
- Technical writeup: https://spell.host/s/monarch-writeup/
- Decision Index (repositorio de evaluacion): https://github.com/apolinario/decision-index
- Informe completo de evaluacion (en el repo): `eval_decision_index_03_full.json`
