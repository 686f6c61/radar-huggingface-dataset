# antdigital-ai/LingDT-Decision-Fast-1.0

## Resumen

LingDT-Decision-Fast-1.0 es un modelo de decision de codigo abierto desarrollado por antdigital-ai (Ant Digital Technologies), afinado a partir del modelo base inclusionAI/Ling-3.0-tiny. Su rasgo diferencial es que no es un modelo generativo autorregresivo clasico, sino un modelo de decision no autorregresivo: emite directamente predicciones estructuradas (eleccion entre alternativas, puntuaciones, extraccion de campos), lo que permite resolver tareas de clasificacion, extraccion de informacion y enrutado de agentes con una sola pasada de inferencia y menor latencia.

Se apoya en una arquitectura de mezcla de expertos (MoE, tag `bailing_moe_v3`) y se distribuye principalmente como un extractor de caracteristicas (`feature-extraction`) orientado a prediccion estructurada. Su relevancia actual radica en que la evaluacion de modelos generativos en tareas de decision suele implicar generar cadenas de razonamiento largas y costosas; un modelo de decision especializado amortigua ese coste y obtiene 85,56 % de macro precision en 15 benchmarks de opcion unica y 66,65 % de macro puntuacion de extraccion en 10 benchmarks, quedando por delante de baselines de mayor tamano como SII-Decision-27B (84,58 %) en la comparativa publicada.

El modelo tiene 757 descargas y 34 likes en Hugging Face, un repositorio de 15,8 GB y fue actualizado el 27 de diciembre de 2026. Los idiomas declarados son ingles y chino, aunque la metadato de idioma del repo solo lista `en`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), no autorregresiva; tag `bailing_moe_v3` |
| Parametros totales | No disponible (el recuento de parametros no esta verificado) |
| Parametros activos | No disponible (el recuento de parametros no esta verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles y chino (segun la model card); el metadato del repo solo lista `en` |
| Licencia | No disponible |
| Formato de pesos | safetensors (requiere `custom_code` y la libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de inclusionAI/Ling-3.0-tiny y se presenta como un modelo de decision no autorregresivo con arquitectura de mezcla de expertos (`bailing_moe_v3`). En lugar de generar texto token a token, el modelo esta disenado para predecir directamente salidas estructuradas: seleccion entre opciones (choice), puntuaciones (score) y extraccion de campos (extract), segun la propia model card ("Noul · Choice · Score · Extract"). El repositorio incluye codigo personalizado (`custom_code`), por lo que la carga requiere `trust_remote_code` en transformers.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas mas alla de la naturaleza no autorregresiva y la arquitectura MoE. Existe un informe tecnico asociado en arXiv (2612.26357) cuyo contenido no se ha detallado en la informacion proporcionada.

## Capacidades

- Prediccion estructurada no autorregresiva: clasificacion de opcion unica (choice), emision de puntuaciones (score) y extraccion de informacion (extract).
- Extraccion de informacion de textos: evaluada en 10 benchmarks con un 66,65 % de macro puntuacion de extraccion.
- Enrutado de agentes (agent-routing): tag explicito que sugiere su uso para decidir la siguiente accion o herramienta en sistemas multiagente.
- Clasificacion en dominios concretos: evaluada en benchmarks como BANKING77, WANLI, MASSIVE-en, Nimble y conjuntos tipo SemIf, Scienthoon, TypeSafe, JevBench, Transfer y Decision.
- Multi-step reasoning implicito via decision estructurada, no mediante generacion de cadenas largas.
- Capacidades multilingues limitadas a ingles y chino.
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, vision, audio ni tool calling generativo en la informacion disponible.

## Casos de uso

- Enrutado de consultas en atencion al cliente: el modelo puede clasificar una consulta entrante en una categoria intencion (por ejemplo, en el conjunto BANKING77 obtiene 93,90 %) y decidir a que flujo o agente derivarla, reduciendo la necesidad de generar texto intermedio.
- Extraccion de campos en documentos: aprovechando su habilidad de extraccion (66,65 % de macro puntuacion), sirve para poblar formularios o bases de datos a partir de texto no estructurado sin generacion libre, lo que reduce el riesgo de alucinacion textual.
- Enrutado de herramientas en pipelines de agentes: dada una peticion del usuario y un catalogo de herramientas, el modelo selecciona la accion o herramienta adecuada (choice/score) en una sola pasada, integrándose en orquestadores de agentes.
- Clasificacion de sentimiento y temas en redes sociales o resenas: su rendimiento en tareas de eleccion (85,56 % de macro precision) lo hace apto para clasificacion por lotes en produccion con baja latencia.
- Moderacion y etiquetado de contenido: la combinacion de choice y score permite asignar categorias y umbrales de confianza a textos en ingles y chino.
- Enrutado de peticiones en sistemas RAG: decidir si una consulta requiere recuperacion, generacion directa o aclaracion, lo que permite optimizar el coste computacional de todo el pipeline.

## Benchmarks y rendimiento

Datos publicados en la model card:

| Capacidad | Suite de evaluacion | Metrica | Puntuacion |
|---|---|---|---|
| Opcion unica (single-choice) | 15 benchmarks | Macro accuracy | 85,56 % |
| Extraccion (extract) | 10 benchmarks | Macro extraction score | 66,65 % |

Comparativa de opcion unica (macro promedio):

| Modelo | Macro promedio |
|---|---|
| LingDT-Decision-Fast-1.0 | 85,56 % |
| SII-Decision-27B | 84,58 % |
| Jev 1.13.0 | 84,46 % |
| start-lux-4b | 83,76 % |
| d3-mini-4B | 83,70 % |
| H2O-4B | 82,52 % |
| OpenJev-27B | 82,21 % |
| Kev-9B | 78,49 % |
| SII-Decision-4B | 77,98 % |
| NeoHorse-4B | 77,77 % |
| OpenJev-9B | 76,93 % |

Resultados por benchmark (seleccion):

| Benchmark | LingDT | SII-Decision-27B | start-lux-4b | Jev 1.13.0 |
|---|---|---|---|---|
| SemIf-144 | 93,75 | 97,92 | 93,75 | 96,53 |
| Scienthoon-pooled | 79,61 | 76,75 | 74,91 | 75,03 |
| WANLI-256 | 71,48 | 76,17 | 74,22 | 75,39 |
| TypeSafe-102 | 84,31 | 88,24 | 87,25 | 88,24 |
| JevBench-231 | 94,81 | 87,45 | 87,88 | 86,15 |
| BANKING77-3080 | 93,90 | 80,45 | 89,03 | 80,65 |
| Transfer-v9-dev | 83,56 | 80,59 | 79,92 | 85,47 |
| Decision-v7-dev | 85,52 | 84,97 | 86,47 | 84,73 |
| Decision-v7-test | 85,50 | 84,00 | 87,00 | 83,17 |
| Transfer-v4-dev | 83,84 | 83,38 | 84,60 | 85,82 |
| Transfer-v4-test | 87,35 | 87,96 | 87,96 | 87,50 |
| MASSIVE-en | 87,14 | 87,43 | 88,29 | 86,86 |
| Nimble-282 | 89,36 | 93,97 | 79,79 | 92,20 |
| JEVal | 98,67 | 79,58 | 76,46 | 79,56 |
| OpenDecision | 64,53 | 79,87 | 78,81 | 79,66 |

El desglose completo de la comparativa de extraccion (9 modelos) no se incluye en la informacion disponible, solo el promedio macro de 66,65 %.

## Requisitos de hardware

- VRAM estimada: no disponible. El recuento de parametros no esta verificado y el tamano del repo (15,8 GB) incluye pesos en safetensors; no se debe inferir el tamano a partir del recuento de parametros ni del repo.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; no se puede confirmar sin datos de parametros y cuantizaciones.
- Opciones de despliegue: transformers con `trust_remote_code` (el repo usa `custom_code` y arquitectura `bailing_moe_v3`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI. Tambien disponible via ModelScope y OpenRouter (version gratuita).
- Latencia y throughput: no disponibles numericamente; la principal ventaja declarada es la inferencia no autorregresiva en una sola pasada, que reduce la latencia frente a modelos generativos con cadenas de razonamiento.

## Comparativa con modelos similares

| Modelo | Macro opcion unica | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LingDT-Decision-Fast-1.0 | 85,56 % | No disponible | No disponible | Hugging Face, ModelScope, OpenRouter |
| SII-Decision-27B | 84,58 % | No disponible | No disponible | No disponible |
| Jev 1.13.0 | 84,46 % | No disponible | No disponible | No disponible |
| start-lux-4b | 83,76 % | No disponible | No disponible | No disponible |
| OpenJev-27B | 82,21 % | No disponible | No disponible | No disponible |

Todos los competidores se comparan en la misma suite de 15 benchmarks de opcion unica publicada por antdigital-ai. No se dispone de datos comparativos de parametros, contexto ni licencia de los modelos de referencia.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribucion.
- El recuento de parametros no esta verificado; no asumir tamano de modelo a partir del repo (15,8 GB).
- Idiomas: la model card declara ingles y chino, pero el metadato del repo solo lista `en`; no hay garantia de rendimiento en castellano ni en otros idiomas.
- Naturaleza no generativa: no apto para tareas de generacion de texto libre, codigo o dialogos abiertos; su uso esta acotado a decision y extraccion estructurada.
- Riesgo de error en extraccion: el 66,65 % de macro puntuacion de extraccion implica un margen de error significativo en tareas de extraccion de campos; requiere validacion en produccion.
- Requiere `trust_remote_code` por el `custom_code` y la arquitectura `bailing_moe_v3`, lo que implica ejecutar codigo del autor.
- El rendimiento es inferior a modelos de 27B en varios benchmarks concretos (WANLI, TypeSafe, OpenDecision), por lo que la eleccion frente a esos modelos depende del dominio.
- No se documentan sesgos conocidos ni datos de seguridad/alineamiento en la informacion disponible.
- El benchmark de extraccion solo reporta el promedio macro; falta el desglose por tarea.

## Enlaces

- Hugging Face: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.0
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- ModelScope: https://www.modelscope.cn/models/antdigital/LingDT-Decision-Fast-1.0
- OpenRouter: https://openrouter.ai/antdigital/lingdt-decision-fast-1.0:free
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.26357
