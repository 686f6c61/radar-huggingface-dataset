# AI4SGI/Sumeru

## Resumen

Sumeru-4B es un modelo denso de razonamiento cientifico desarrollado por AI4SGI en el Shanghai AI Laboratory, construido como un ajuste fino de Qwen3.5-4B. Esta orientado a matematicas, fisica, quimica, biologia y codigo cientifico en un unico checkpoint, y su propuesta central es maximizar el rendimiento en tareas de razonamiento cientifico dentro de la franja de 4.000 millones de parametros.

El modelo se distribuye con licencia Apache 2.0 y pesos en safetensors para la libreria transformers, con un total de 4.659.865.088 parametros y un repositorio de 9,3 GB. Incluye un modo de razonamiento extendido (etiquetas think) activado por defecto, que puede desactivarse mediante `enable_thinking=False` para tareas cotidianas.

Su relevancia actual radica en que, segun la model card, supera a nueve lineas base de 4B o menos y a Qwen3.5-9B en ocho benchmarks, con mejoras notables frente a su modelo base: FrontierScience-Olympiad pasa del 42% al 59% y SciCode de 11,60 a 32,51. Ademas, se publica junto a un informe tecnico (arXiv:2612.22238), pagina de proyecto y repositorio en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3.5-4B); detalles internos no disponibles |
| Parametros totales | 4.659.865.088 (aproximadamente 4,66B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se detallan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Sumeru-4B es un modelo denso de tipo transformer derivado de Qwen3.5-4B mediante ajuste fino. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion; estos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica destacable es el control explicito del modo de razonamiento: el modelo genera etiquetas think y puede alternar entre respuestas directas y cadenas de razonamiento largas segun el parametro `enable_thinking`. La model card recomienda desactivarlo en tareas cotidianas y mantenerlo activo en demostraciones, derivaciones multi-paso y codigo complejo. El pipeline declarado en el Hub es text-generation, aunque las etiquetas incluyen image-text-to-text, lo que sugiere soporte multimodal heredado del modelo base; no se aportan detalles adicionales sobre esta capacidad.

## Capacidades

- Generacion de texto y razonamiento general en dominios cientificos.
- Razonamiento matematico: demostraciones, problemas de competicion (AIME) y tareas de tipo AMO-Bench.
- Razonamiento cientifico en fisica, quimica y biologia, evaluado en FrontierScience (Olympiad y Research), HiPhO y HLE.
- Codigo cientifico, evaluado en SciCode.
- Modo de razonamiento controlable mediante etiquetas think y el parametro `enable_thinking`.
- Razonamiento de tipo logico y multi-paso, con mejoras reportadas en ZebraLogic (+17,19) y BBEH Mini (+13,86) frente a Qwen3.5-4B.
- Compatibilidad con endpoints (etiqueta endpoints_compatible en el Hub).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no declarados).

## Casos de uso

- Resolucion de problemas de fisica y matematicas de nivel olimpiada: el modelo alcanza 59% en FrontierScience-Olympiad y 31,30 en HiPhO segun la model card, lo que lo hace adecuado como asistente de estudio o generador de soluciones paso a paso con el modo think activado.
- Generacion de codigo cientifico: con un score de 32,51 en SciCode, puede emplearse para escribir scripts de simulacion, analisis de datos experimentales o implementaciones numericas en entornos de investigacion.
- Derivaciones formales y demostraciones matematicas: el benchmark Proof (25,40 en Qwen3.5-9B como referencia cercana) y el modo think lo orientan a tareas de demostracion donde se requiere una cadena de razonamiento larga y verificable.
- Asistente de investigacion en ciencias naturales: el checkpoint cubre quimica y biologia ademas de fisica, por lo que puede usarse como apoyo en revision de literatura tecnica y formulacion de hipotesis dentro de pipelines internos.
- Razonamiento logico y resolucion de restricciones: la mejora de +17,19 en ZebraLogic frente al modelo base lo hace util en tareas de planificacion con restricciones, puzzles logicos y validacion de configuraciones.
- Despliegue en entornos con recursos limitados: al ser un modelo denso de 4,66B con licencia Apache 2.0, puede integrarse en servidores con una sola GPU de gama media para tareas de razonamiento cientifico en produccion o en laboratorios con presupuesto de computo reducido.
- Evaluacion comparativa de modelos compactos: su publicacion junto a benchmarks detallados y un informe tecnico lo convierte en una referencia para investigacion sobre razonamiento cientifico a escala 4B.

## Benchmarks y rendimiento

Resultados publicados en la model card (FS-O = FrontierScience-Olympiad, FS-R = FrontierScience-Research, HiPhO, HLE, Proof, AIME, AMO, SciCode):

| Modelo | FS-O | FS-R | HiPhO | HLE | Proof | AIME | AMO | SciCode |
|---|---|---|---|---|---|---|---|---|
| Sumeru-4B | 59,00 | 27,40 | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | 63,00 | 32,51 |
| Qwen3.5-4B (base) | 42,00 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | 11,60 |
| Qwen3.5-9B | 55,00 | 25,70 | 31,30 | 15,80 | 25,40 | 77,50 | 34,50 | 25,50 |
| Qwen3.5-35B-A3B | 64,50 | 26,80 | 38,50 | 19,60 | 31,30 | 94,20 | 53,00 | 40,50 |
| GPT-OSS-20B | 40,75 | 25,44 | 24,63 | 7,60 | 19,11 | 80,83 | 25,00 | 34,81 |
| DRIFT-8B-Physics | 11,00 | 10,50 | 14,70 | 3,50 | 8,50 | 55,80 | 16,50 | 24,70 |
| Ministral-3-8B-R | 12,00 | 17,60 | 11,30 | 4,30 | 5,00 | 35,80 | 7,00 | 4,70 |
| Inkling-2-Mini | 61,25 | 20,97 | 37,56 | 28,06 | 63,45 | 95,83 | 39,00 | 46,27 |
| Muse-Glimmer-30B | 61,75 | 30,75 | 37,61 | 18,28 | 34,29 | 91,67 | 50,00 | 42,62 |

Notas de la model card: Sumeru-4B supera a las nueve lineas base de 4B o menos y a Qwen3.5-9B en los ocho benchmarks; lidera los 17 modelos comparados en AMO-Bench con 63,00; en FrontierScience-Research obtiene 27,40, por delante de Qwen3.5-35B-A3B (26,80). Las mejoras frente a Qwen3.5-4B son +17,19 en ZebraLogic y +13,86 en BBEH Mini en tareas de razonamiento general. El extracto de la model card no incluye las filas completas de Sumeru-4B para HiPhO, HLE, Proof y AIME, por lo que esos valores se marcan como no disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 9,3 GB de pesos, mas KV cache y overhead; en la practica se recomienda una GPU con 16 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: en torno a 5-6 GB; en 4 bits, en torno a 3-4 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas para precision completa: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB).
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en BF16 (RTX 4080/4090, RTX 5080) y en tarjetas de 8-12 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada en el Hub); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion proporcionada, aunque el formato safetensors y la compatibilidad con endpoints del Hub facilitan su integracion en servidores tipo TGI o vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FS-O | SciCode | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sumeru-4B | 4,66B (denso) | No disponible | 59,00 | 32,51 | Apache 2.0 | Hugging Face, ModelScope |
| Qwen3.5-4B | 4B (denso) | No disponible | 42,00 | 11,60 | No disponible en la informacion | Hugging Face |
| Qwen3.5-9B | 9B (denso) | No disponible | 55,00 | 25,50 | No disponible en la informacion | Hugging Face |
| Qwen3.5-35B-A3B | 35B totales / 3B activos (MoE) | No disponible | 64,50 | 40,50 | No disponible en la informacion | Hugging Face |
| GPT-OSS-20B | 20B | No disponible | 40,75 | 34,81 | No disponible en la informacion | No disponible en la informacion |

Sumeru-4B ofrece el mejor equilibrio tamano-rendimiento cientifico de la comparativa en la franja <=4B, con una ventaja amplia sobre su modelo base en FS-O y SciCode, y compite con modelos MoE y de 20-30B en tareas especificas como AMO-Bench y FrontierScience-Research.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3.5-4B hereda los sesgos del modelo base, que no se documentan en la ficha.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; en tareas cientificas y demostraciones formales conviene verificar las salidas con herramientas externas.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan declarados en la informacion disponible.
- Modo think activado por defecto: puede generar respuestas muy largas y aumentar coste y latencia; la model card recomienda desactivarlo para tareas cotidianas.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones, pero deben conservarse los avisos de licencia y atribucion correspondientes.
- Madurez del proyecto: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta y fue creado en diciembre de 2026; conviene validar su comportamiento en el caso de uso concreto antes de llevarlo a produccion.
- Cobertura de benchmarks: el extracto disponible no incluye todos los resultados de Sumeru-4B (HiPhO, HLE, Proof, AIME), por lo que la comparativa esta incompleta en esas columnas.

## Enlaces

- Hugging Face: https://huggingface.co/AI4SGI/Sumeru
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Pagina de proyecto: https://ai4sgi.github.io/Sumeru
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.22238
- Repositorio GitHub: https://github.com/AI4SGI/Sumeru
- ModelScope: https://modelscope.cn/models/AI4SGI/Sumeru
