# KanakMalpani/sys1-qwen35-9b-sub1

## Resumen

sys1-qwen35-9b-sub1 es un ajuste fino del modelo Qwen3.5-9B desarrollado por KanakMalpani como participacion en el System One Extraction Challenge (Lossfunk x Interfaze x Modal x Google DeepMind), celebrado en Bengaluru el 13 de diciembre de 2026. El modelo esta especializado en extraccion de informacion estructurada: convertir texto libre, imagenes con OCR o transcripciones de reuniones en JSON que respeta un esquema predefinido. Con 8.953.803.264 parametros (justo por debajo del limite de 9B del concurso), se distribuye en bf16 y con una longitud maxima de 262.144 posiciones.

Tecnicamente no es un entrenamiento desde cero, sino una mezcla lineal de pesos al 50/50 entre Prarabdha/sob-extract-9b-v6 (derivado de Qwen3.5-9B, licencia Apache-2.0) y un ajuste fino propio del autor denominado p9b_arith_v3_replay, realizado con SFT PiDoRA ponderado por valor sobre datos sinteticos de aritmetica con esquema exacto y anclaje de replay. El resultado es un modelo de extraccion que prioriza la fidelidad al esquema sobre la generacion abierta.

Su relevancia practica reside en el nicho: los pipelines de extraccion estructurada (facturas, formularios, actas) requieren adherencia estricta a JSON, y este modelo esta optimizado explicitamente para ello, con decodificacion greedy recomendada y una plantilla de chat sin modo thinking por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer decoder-only, solo texto) |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 posiciones maximas |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3_5ForCausalLM de Qwen3.5-9B, un transformer decoder-only de 8,95B parametros en precision bf16 con hasta 262.144 posiciones de contexto. No emplea mezcla de expertos: todos los parametros estan activos en cada pasada.

El proceso de construccion es una mezcla lineal de pesos (weight soup) al 50/50 entre dos checkpoints: por un lado, Prarabdha/sob-extract-9b-v6, un derivado de Qwen3.5-9B de terceros con licencia Apache-2.0 ya orientado a extraccion; por otro, p9b_arith_v3_replay, un ajuste fino continuado del autor mediante SFT con PiDoRA ponderado por valor sobre datos sinteticos de aritmetica con esquema exacto y anclaje de replay. La model card no detalla el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. La innovacion principal es la receta de mezcla de pesos y el uso de datos sinteticos con esquema exacto para reforzar la adherencia estructural.

## Capacidades

- Extraccion de JSON restringido por esquema a partir de texto libre.
- Extraccion desde imagenes con OCR y desde transcripciones de reuniones.
- Generacion de texto conversacional (pipeline text-generation), aunque no es su foco principal.
- Razonamiento aritmetico reforzado mediante el ajuste p9b_arith_v3_replay.
- Plantilla de chat sin modo thinking por defecto.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Extraccion de datos de facturas y recibos: el modelo recibe el texto OCR de un documento y devuelve JSON con campos como importe, fecha, emisor y lineas de detalle, respetando el esquema definido por el integrador.
- Procesamiento de formularios escaneados: en un pipeline de digitalizacion, se encadena OCR y este modelo para poblar bases de datos estructuradas sin intervencion manual, gracias a su entrenamiento especifico en esquema exacto.
- Actas de reuniones: a partir de transcripciones, extrae acuerdos, asistentes, tareas asignadas y fechas en JSON, aprovechando la ventana de 262.144 tokens para transcripciones largas.
- Enriquecimiento de bases de datos: normalizacion de registros de texto libre (direcciones, nombres de empresa, categorias) a un esquema canonico antes de la carga en un almacen analitico.
- Extraccion en pipelines de CI/CD de datos: validacion automatica de que las salidas cumplen el esquema JSON esperado, usando decodificacion greedy para resultados deterministas y reproducibles.
- Procesamiento de documentacion tecnica: extraccion de parametros, versiones y dependencias de manuales o README a una estructura JSON consumible por herramientas internas.
- Moderacion y clasificacion estructurada: conversion de texto no estructurado en etiquetas y campos tipados para sistemas de triaje, con el esquema como contrato de salida.

## Benchmarks y rendimiento

La unica metrica publicada es la evaluacion propia del autor sobre su conjunto holdout25 con el scorer SOB:

| Evaluacion | Resultado |
|---|---|
| holdout25 (SOB scorer), salida cruda | 0,7470 |
| holdout25 (SOB scorer), con post-procesado | 0,7957 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18 GB solo para pesos, mas memoria para KV cache y activaciones; con contexto de 262.144 tokens el KV cache puede crecer de forma significativa.
- GPU recomendadas para bf16: A100 40/80 GB, H100 80 GB, L40S 48 GB. En GPUs de 24 GB no cabe en bf16 sin cuantizacion.
- GPU de consumo: no cabe en bf16 en RTX 4090 (24 GB) de forma holgada; requeriria cuantizacion, y no se documentan variantes GGUF ni cuantizadas en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion proporcionada.
- Latencia y throughput: no disponibles.
- Decodificacion recomendada: greedy, sin penalizaciones de sampling, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sys1-qwen35-9b-sub1 | 8,95B | 262.144 | Extraccion JSON con esquema | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Generacion general | no disponible | Hugging Face |
| Prarabdha/sob-extract-9b-v6 | 9B | no disponible | Extraccion estructurada | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, contexto, enfoque y licencia.

## Limitaciones y advertencias

- Modelo muy reciente y con nulo historial de adopcion (0 descargas, 0 likes en el momento de la consulta); no hay evidencia externa de su comportamiento en produccion.
- Los unicos resultados publicados son la evaluacion propia del autor (0,7470 crudo / 0,7957 con post-procesado), sin validacion independiente.
- Al ser una mezcla de pesos de un checkpoint de terceros, hereda los sesgos y limitaciones de Prarabdha/sob-extract-9b-v6 y de Qwen3.5-9B.
- Riesgo de alucinacion en campos del esquema cuando la informacion de entrada es ambigua o incompleta; el post-procesado mejora el resultado, lo que sugiere que la salida cruda no siempre es JSON valido.
- Idiomas soportados no declarados; no se puede garantizar calidad fuera del ingles sin evaluacion previa.
- No se documentan variantes cuantizadas, lo que limita el despliegue en hardware de consumo.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del checkpoint de terceros del que deriva.
- La ventana de 262.144 tokens implica un coste de memoria de KV cache elevado; en produccion conviene limitar el contexto al necesario.
- No hay informacion sobre tool calling ni capacidades de agente, por lo que no debe asumirse su soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KanakMalpani/sys1-qwen35-9b-sub1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Checkpoint de terceros usado en la mezcla: https://huggingface.co/Prarabdha/sob-extract-9b-v6
- System One Extraction Challenge (Lossfunk x Interfaze x Modal x Google DeepMind): no disponible enlace oficial en la informacion proporcionada.
