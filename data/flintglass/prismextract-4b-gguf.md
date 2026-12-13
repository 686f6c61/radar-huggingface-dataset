# flintglass/PrismExtract-4B-GGUF

## Resumen

PrismExtract-4B-GGUF es la distribucion en formato GGUF del modelo PrismExtract-4B, desarrollado por Flintglass Labs. Se trata de un modelo de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) afinado especificamente para extraccion de informacion estructurada: dado un documento de entrada y un JSON Schema, el modelo genera una salida JSON que cumple dicho esquema. El modelo base sobre el que se construye es Qwen/Qwen3.5-4B, segun se desprende de la comparativa de la model card.

La relevancia de esta publicacion radica en su enfoque vertical: no es un modelo generalista, sino una herramienta de extraccion con esquemas anidados, evaluada sobre un corpus propio (PrismExtract-Hard) de 700 documentos con un 95% de esquemas no vistos durante el entrenamiento. La model card reporta un Exact Match global del 92,57% y una validez de esquema del 100%, con una reduccion del 19,8% en tokens generados respecto al modelo base, lo que se traduce en menor latencia y coste en produccion.

Esta version GGUF incluye cuantizaciones verificadas Q4_K_M, Q5_K_M y Q8_0 para llama.cpp, lo que permite desplegar el modelo en hardware de consumo. La licencia es Apache-2.0 tanto para el modelo como para los pesos, lo que facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B; detalles especificos no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (GGUF); pesos BF16 en el modelo base |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); safetensors/BF16 en el modelo base |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de identificar el modelo base como Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4,2 mil millones de parametros. El proceso de entrenamiento consistio en un afinado supervisado sobre el dataset propietario flintglass/PrismExtract-Hard-Corpus, orientado a la generacion de JSON conforme a esquemas anidados. No se especifica el numero de tokens de entrenamiento ni la composicion exacta del corpus.

El checkpoint seleccionado fue el de la epoca 1, elegido estrictamente sobre el conjunto de validacion (n = 300), donde el Exact Match paso del 77,67% al 98,33%. La evaluacion final se realizo sobre el conjunto hard_test (n = 700, con 665 ejemplos de esquemas no vistos) bajo decodificacion greedy identica para el modelo base y el afinado (temperature=0.0, max_tokens=1200, sin modo thinking). La validacion se hizo con funciones deterministas de comprobacion de esquema, invariantes matematicos y canonicalizacion. No se menciona el uso de RLHF o DPO.

## Capacidades

- Generacion de JSON estructurado conforme a JSON Schema, incluidos esquemas anidados.
- Extraccion de informacion de documentos de entrada hacia una representacion estructurada.
- Cumplimiento estricto de esquema: 100% de validez de esquema reportada en la evaluacion.
- Preservacion de invariantes matematicos en los datos extraidos (100% de validez reportada).
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Capacidad de operar sin modo thinking (enable_thinking=False en la evaluacion).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a ingles segun la model card.
- Vision o audio: no disponible.

## Casos de uso

- Extraccion de datos de facturas y albaranes: el modelo recibe el texto del documento y un esquema con campos como importe, fecha, emisor y lineas de detalle, y devuelve el JSON poblado; su validez de esquema del 100% reduce la necesidad de logica de reparacion posterior.
- Procesamiento de curriculums: dado un CV en texto y un esquema de candidato (experiencia, formacion, habilidades), el modelo genera una ficha estructurada lista para ingesta en una base de datos de RRHH.
- Normalizacion de fichas de producto en catalogo: a partir de descripciones no estructuradas y un esquema de atributos, se obtienen registros consistentes para busqueda y filtrado.
- Extraccion de entidades en documentacion legal o contractual: el modelo puede mapear clausulas y partes a un esquema jerarquico, aprovechando su entrenamiento especifico en esquemas anidados.
- Pipelines de ingestion de datos: integrado via llama.cpp en un servicio de extraccion por lotes, el menor numero de tokens generados (225,1 frente a 280,6 del base, -19,8%) reduce el coste por documento.
- Enriquecimiento de tickets de soporte: extraccion de campos estructurados (categoria, producto, severidad) desde texto libre para enrutamiento automatico.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en estaciones de trabajo sin GPU de datacenter, manteniendo el formato GGUF para llama.cpp.

## Benchmarks y rendimiento

Resultados sobre PrismExtract-Hard (n = 700, 95% de esquemas no vistos), decodificacion greedy identica:

| Modelo | Exact Match global | EM esquema no visto | Esquema valido | Invariante matematico valido | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-4B (base) | 92,14% | 92,18% | 100,00% | 100,00% | 280,6 |
| flintglass/PrismExtract-4B | 92,57% | 92,33% | 100,00% | 100,00% | 225,1 |
| Delta vs base | +0,43 pts | +0,15 pts | 0,00 pts | 0,00 pts | -55,5 (-19,8%) |

Baselines de referencia recogidos en el leaderboard.json del autor (n = 700):

| Modelo de referencia | EM global | EM esquema no visto | Esquema valido | Matematicas validas |
|---|---:|---:|---:|---:|
| Qwen3.6-35B-A3B | 99,00% | 99,25% | 100,00% | 100,00% |
| Qwen3.8-27B (base) | 97,71% | 98,35% | 100,00% | 100,00% |
| Gemma-4-26B-A4B-IT | 97,29% | 97,59% | 100,00% | 100,00% |
| Gemma-4-31B-IT | 96,86% | 97,59% | 100,00% | 100,00% |
| GPT-OSS-20B (base) | 96,14% | 96,39% | 100,00% | 100,00% |
| GPT-OSS-120B | 96,00% | 96,24% | 100,00% | 100,00% |
| DeepSeek-V4.1-Flash | 95,14% | 95,79% | 98,57% | 98,57% |
| Qwen3.5-9B (base) | 92,29% | 92,03% | 100,00% | 100,00% |
| Qwen3-Coder-30B-A3B | 90,57% | 90,83% | 99,86% | 99,86% |
| DeepSeek-V3.2 | 90,43% | 90,83% | 100,00% | 100,00% |
| Mistral-Small-2603 (24B) | 90,43% | 90,68% | 98,29% | 98,29% |
| Llama-3.3-70B-Instruct | 87,71% | 88,12% | 96,43% | 96,29% |

Nota: los resultados del modelo cuantizado no se midieron; la model card indica que las puntuaciones corresponden al modelo BF16 fusionado sin cuantizar, y que Q4_K_M paso una prueba de humo en llama-cli.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: en torno a 2,5-3 GB para los pesos mas overhead de contexto (estimacion orientativa; el repo completo ocupa 10,3 GB porque incluye varias cuantizaciones).
- VRAM estimada para Q5_K_M: aproximadamente 3-3,5 GB.
- VRAM estimada para Q8_0: aproximadamente 4,5-5 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para las cuantizaciones Q4_K_M y Q5_K_M; A100 o H100 solo si se busca throughput agregado en lote.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 6 GB o mas para Q4_K_M y Q5_K_M.
- Opciones de despliegue: llama.cpp y llama-cli (verificado por el autor); Ollama y servidores compatibles con GGUF de forma indirecta; vLLM y TGI requeririan el modelo en safetensors/BF16, no en GGUF.
- Latencia y throughput: no disponibles de forma medida; la reduccion del 19,8% en tokens generados respecto al base sugiere una mejora proporcional en tiempo de generacion a igual hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EM en PrismExtract-Hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismExtract-4B | 4,2B | no disponible | 92,57% | Apache-2.0 | HF (BF16 y GGUF) |
| Qwen3.5-4B (base) | ~4B | no disponible | 92,14% | no disponible en la informacion | HF |
| Qwen3.5-9B (base) | ~9B | no disponible | 92,29% | no disponible en la informacion | HF |
| Llama-3.3-70B-Instruct | 70B | no disponible | 87,71% | licencia Llama | HF |

La comparativa debe interpretarse con cautela: los baselines de referencia pertenecen al leaderboard del propio autor y no se han verificado de forma independiente. Frente a modelos mucho mayores, PrismExtract-4B obtiene un Exact Match superior al de Llama-3.3-70B-Instruct en esta tarea concreta, a costa de un ambito de aplicacion mucho mas estrecho.

## Limitaciones y advertencias

- Modelo especializado en extraccion estructurada: su rendimiento en tareas generales de generacion, razonamiento o codigo no esta documentado y probablemente sea inferior al de modelos generalistas del mismo tamano.
- Solo soporta ingles; el uso con documentos en castellano no esta validado.
- La mejora respecto al modelo base es modesta (+0,43 puntos de Exact Match); la principal ventaja practica es la reduccion de tokens generados, no una ganancia grande de precision.
- Los benchmarks proceden del autor y de su propio corpus; no hay evaluacion independiente publicada.
- Las puntuaciones se midieron en BF16 sin cuantizar; el efecto de Q4_K_M o Q5_K_M en la precision de extraccion no se ha cuantificado mas alla de una prueba de humo.
- Riesgo de alucinacion en campos no presentes en el documento de entrada: aunque el esquema sea valido, los valores pueden ser inventados; conviene validar semanticamente la salida en produccion.
- No hay informacion sobre sesgos, longitud de contexto ni datos de entrenamiento mas alla del nombre del corpus.
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero el modelo base Qwen3.5-4B puede tener sus propios terminos que conviene revisar.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismExtract-4B-GGUF
- Modelo base BF16: https://huggingface.co/flintglass/PrismExtract-4B
- Dataset de entrenamiento: flintglass/PrismExtract-Hard-Corpus (referenciado en la model card)
- Modelo base subyacente: Qwen/Qwen3.5-4B (referenciado en la model card)
- Paper, blog o repositorio adicional: no disponible
