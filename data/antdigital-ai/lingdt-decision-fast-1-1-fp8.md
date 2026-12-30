# antdigital-ai/LingDT-Decision-Fast-1.1-FP8

## Resumen

LingDT-Decision-Fast-1.1-FP8 es la version cuantizada en FP8 del modelo de decision no autoregresivo LingDT-Decision-Fast-1.1, desarrollado por Ant Digital (antdigital-ai) sobre el backbone Ling-3.0-Tiny. No es un generador de texto conversacional al uso: es un modelo especializado en prediccion estructurada que resuelve tareas de seleccion multiple etiqueta (multi-choice), extraccion de entidades (Extract), eleccion unica (Choice), juicio binario (Noul) y puntuacion (Score) mediante cabezas especializadas que predicen la salida directamente, evitando la decodificacion token a token.

El modelo combina una arquitectura hibrida de atencion con mezcla de expertos (MoE), con aproximadamente 7.900 millones de parametros totales y unos 1.300 millones activos, y una ventana de contexto de 64.000 tokens. Su relevancia actual radica en que ataca un cuello de botella real en pipelines de agentes y extraccion de informacion: la latencia y el coste de hacer que un LLM generativo responda preguntas de seleccion o extraccion. Segun la model card, el modo multi-choice nativo mejora el Micro SetEM en 9,47 puntos porcentuales y multiplica por 6,60 el throughput frente a juicios por opcion con los mismos pesos.

Esta variante FP8 reduce el peso de los pesos a 8 bits, lo que facilita el despliegue en produccion manteniendo el comportamiento del modelo base. La licencia es Apache 2.0, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con mezcla de expertos (MoE), no autoregresivo, con cabezas especializadas de prediccion directa |
| Parametros totales | 7,9B (aproximadamente) |
| Parametros activos | 1,3B (aproximadamente) |
| Longitud de contexto | 64K tokens |
| Tipos de cuantizacion | FP8 (esta variante); el modelo base esta disponible en precision completa |
| Idiomas soportados | Ingles (en) y chino (zh) segun la model card; los tags del repo listan en, zh y ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere custom_code) |

## Arquitectura y entrenamiento

LingDT-Decision-Fast-1.1 se construye sobre el backbone Ling-3.0-Tiny, un modelo hibrido de atencion con mezcla de expertos. La innovacion clave es que no genera texto: en lugar de decodificar token a token, utiliza cabezas especializadas que predicen directamente la salida estructurada de cada tarea (conjunto de opciones correctas, entidades extraidas, opcion unica, juicio o puntuacion). Esto elimina la sobrecarga de la decodificacion autoregresiva y reduce drasticamente la latencia en tareas de decision.

El modelo soporta de forma nativa los modos Multi-choice (seleccion multiple etiqueta, sin saber a priori cuantas opciones son correctas), Extract, Choice, Noul y Score. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion figura como no disponible en la documentacion proporcionada. La evaluacion se realizo sobre ZeroToN, un conjunto de 12.128 preguntas de 19 fuentes con entre 2 y 147 candidatos por pregunta y entre 0 y 28 respuestas correctas de referencia.

## Capacidades

- Prediccion estructurada no autoregresiva: seleccion multiple etiqueta (multi-choice), extraccion de informacion (Extract), eleccion unica (Choice), juicio binario (Noul) y puntuacion (Score).
- Seleccion multiple etiqueta nativa sin conocer el numero de respuestas correctas.
- Extraccion de informacion estructurada orientada a pipelines de IE.
- Enrutamiento de agentes (agent-routing) y clasificacion multi-etiqueta.
- Capacidad multilingue limitada a ingles y chino (y arabe segun los tags del repositorio).
- No es un modelo conversacional: no genera texto libre ni mantiene dialogos multi-turno.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible como capacidades declaradas; el modelo se orienta a decisiones puntuales dentro de un pipeline mayor.
- Modo thinking, vision y audio: no disponibles.

## Casos de uso

- Enrutamiento de agentes: el modelo decide a que herramienta o subagente debe dirigirse una peticion del usuario clasificandola entre un conjunto de opciones candidatas, con latencia mediana de 1,99 s en el benchmark System One single-choice.
- Extraccion de informacion estructurada: en pipelines de IE, extrae entidades y campos de documentos (facturas, contratos, formularios) con el modo Extract, que lidero 7 de 10 benchmarks con un 65,95% de media.
- Clasificacion multi-etiqueta en produccion: etiquetado de tickets, correos o contenidos con varias etiquetas simultaneas sin conocer a priori cuantas aplican, gracias al modo Multi-choice nativo.
- Moderacion y filtrado de contenido: juicios binarios (Noul) o seleccion unica (Choice) sobre politicas de contenido, con throughput de 125,92 preguntas/s en una H20 a batch 256.
- Analisis de sentimiento e intencion: clasificacion de emocion e intencion en conversaciones, evaluado en los 13 benchmarks de multi-choice (lectura comprensiva, deteccion de intencion, reconocimiento de emociones, clasificacion legal).
- Clasificacion legal y cumplimiento normativo: asignacion de categorias regulatorias a documentos con el modo Choice, que alcanzo un 85,37% de precision macro en 15 benchmarks.
- Reranking y puntuacion de candidatos: el modo Score permite ordenar respuestas o documentos candidatos dentro de un sistema de recuperacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (modelo base, configuracion LingDT-Decision-Fast-1.1):

| Benchmark / metrica | Resultado | Posicion |
|---|---|---|
| ZeroToN Micro SetEM | 79,66% | 1 de 14 configuraciones |
| ZeroToN Micro F1 | 92,39% | 1 de 14 configuraciones |
| ZeroToN MN Macro SetEM | 61,94% | 4 de 14 configuraciones |
| Multi-choice (13 benchmarks, macro SetEM) | 71,39% | 1 de 24 modelos |
| Extract (10 benchmarks, media) | 65,95% | 1 de 9 modelos (lidera 7 de 10) |
| Single-choice (15 benchmarks, macro accuracy) | 85,37% | 6 de 16 modelos |
| Throughput en H20, batch 256 (Multi-choice) | 125,92 preguntas/s | frente a 19,07 con Noul |
| Latencia P95 en H20 (Multi-choice) | 2,24 s | frente a 12,97 s con Noul (-82,75%) |
| Latencia mediana System One single-choice | 1,99 s | la mas baja de 17 configuraciones |

Mejoras declaradas frente a inferencia por opcion (Noul) con los mismos pesos: +9,47 puntos de Micro SetEM y 6,60x de throughput. El modelo base supera en 0,88 puntos porcentuales al baseline generativo Qwen-27B en Extract y en 1,61 puntos a start-lux-4b en single-choice. No se han publicado resultados especificos para la variante FP8 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 17,3 GB en safetensors FP8. Como referencia orientativa, ~7,9B parametros en FP8 equivalen a unos 8 GB de pesos mas overhead de activaciones y KV cache, pero el dato no esta confirmado por el autor.
- GPU recomendadas: la evaluacion se realizo en NVIDIA H20; no se especifican otras GPU.
- Cabe en GPU de consumo: no disponible; con cuantizacion FP8 y ~8 GB de pesos seria teoricamente posible en GPU de 16-24 GB, pero no hay confirmacion del autor.
- Opciones de despliegue: no disponibles en la informacion proporcionada; la model card referencia una guia de inferencia (USAGE.md) y despliegue via DTMaaS y OpenRouter.
- Latencia y throughput: 125,92 preguntas/s (batch 256, H20) en Multi-choice; 1,99 s de latencia mediana en System One single-choice; P95 de 2,24 s en Multi-choice.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia |
|---|---|---|---|---|
| LingDT-Decision-Fast-1.1-FP8 | 7,9B totales / 1,3B activos | 64K | Multi-choice 71,39% macro SetEM (1 de 24) | Apache 2.0 |
| Fastino/GLiDE | no disponible | no disponible | 25,77 pp por debajo en multi-choice | no disponible |
| Qwen-27B (generativo) | 27B | no disponible | 0,88 pp por debajo en Extract | no disponible |
| start-lux-4b | 4B | no disponible | 1,61 pp por debajo en single-choice | no disponible |

La comparativa se basa en los baselines citados en la model card; los datos de arquitectura, contexto y licencia de los modelos alternativos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo de clasificacion, hereda los sesgos de sus datos de entrenamiento, que no se detallan.
- Riesgo de alucinacion: reducido en comparacion con modelos generativos, ya que predice directamente sobre un conjunto cerrado de opciones o campos; aun asi, puede seleccionar opciones incorrectas o extraer entidades erroneas.
- Limitaciones de idioma: solo ingles y chino (y arabe segun los tags); no hay soporte declarado para castellano.
- Limitaciones de contexto: 64K tokens, pero el modelo no es conversacional ni mantiene estado entre peticiones.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; requiere custom_code para cargar el modelo.
- Caveats para produccion: la comparativa de latencia con baselines historicos usa ejecuciones separadas con hardware y configuracion potencialmente distintos, segun advierte la propia model card; el recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM; la variante FP8 no tiene benchmarks publicados propios.

## Enlaces

- Hugging Face: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.1-FP8
- Modelo base: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.1
- Backbone Ling-3.0-Tiny: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- ModelScope: https://www.modelscope.cn/collections/antdigital/LingDT-Decision-Fast-11
- OpenRouter: https://openrouter.ai/antdigital
- DTMaaS: https://maas.antdigital.com/models/modelservice-1795057387430001240
- Repositorio ZeroToN: https://github.com/antdigital-ai/ZeroToN
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.26357
- Documentacion de la Decisions API de OpenRouter: https://openrouter.ai/docs/guides/features/decisions#5-multi_choice-multi-label-selection
