# Lexmount/WebExtract-RDM

## Resumen

WebExtract-RDM es un modelo de pesos abiertos con licencia Apache 2.0 desarrollado por Lexmount, especializado en extraccion estructurada de informacion web bajo esquemas JSON. Se construye como un fine-tuning del backbone MoE disperso Qwen/Qwen4-35B-A3B (35B parametros totales, aproximadamente 3B activos por token) y se distribuye junto a un framework de inferencia modular sobre vLLM.

Su propuesta tecnica es un sistema dual: un cabezal de decision recursiva System-1 calibrado por temperatura que resuelve en un solo token consultas cuyo valor reside literalmente en el DOM, y una generacion System-2 con Guided-JSON sobre el mismo backbone para esquemas anidados o sintesis de sub-span. Un gate `p_span` (umbral 0.15) decide dinamicamente que ruta aplicar, podando antes los bloques DOM irrelevantes.

Es relevante porque ataca un cuello de botella real de los pipelines de scraping: la conformidad con JSON Schema y el coste de contexto cuando se envia HTML completo a un LLM. Segun la model card, la conformidad de esquema pasa del 46-62% de modelos directos al 97-99% con la ruta Guided-JSON, con reducciones de latencia de 2,4x a 4x.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts disperso (base Qwen4-35B-A3B) con cabezal de decision recursiva System-1 y generacion Guided-JSON System-2 |
| Parametros totales | 56.823.261.843 (metadatos del Hub); la model card declara 35B totales |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; repo de 113,7 GB) |
| Idiomas soportados | Ingles, chino, aleman, ruso, coreano y arabe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria vLLM) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE disperso con unos 3B parametros activos por token, y anade dos modos de operacion sobre el mismo motor vLLM. El modo System-1 expone un endpoint `/v1/decide` que emite una decision de un solo token con temperatura calibrada a posteriori, sin llamadas de generacion autorregresiva. El modo System-2 usa `/v1/chat/completions` con Guided-JSON restringido al esquema solicitado.

El pipeline incluye una representacion determinista de HTML/DOM en cuatro canales: bloques semanticos y nodos de texto hoja literales; atributos HTML de alto valor (`@href`, `@src`, `@data-*`, `@content`, `@datetime`) con resolucion determinista de URL relativa a absoluta; metadatos estructurados embebidos (JSON-LD, Microdata, OpenGraph, entradas de formulario y scripts); y un cuarto canal no detallado en la informacion disponible. Antes de la generacion System-2, el System-1 poda bloques DOM no relacionados (mas del 70% de reduccion de contexto) y el gate `p_span` con umbral 0.15 enruta las consultas planas y verbatim al System-1.

La model card menciona datos de SFT con una auditoria de fuga `LeakageGuard` de solapamiento cero sobre 843 hosts, 8.990 URL y 38.416 digests SHA-256 de HTML, documentada en el repositorio. No se detalla el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo RLHF o DPO.

## Capacidades

- Extraccion de informacion web estructurada conforme a JSON Schema, con validacion estricta de tipos.
- Decision recursiva System-1 de un solo token para consultas cuyo valor aparece literalmente en nodos DOM, atributos, JSON-LD o tablas 2D.
- Generacion System-2 con Guided-JSON para esquemas profundamente anidados (`array_of_objects`, `$defs`) y sintesis de sub-span en texto libre.
- Poda de contexto DOM antes de la generacion, con mas del 70% de reduccion segun la model card.
- Gate calibrado `p_span` para enrutamiento dinamico entre System-1 y System-2.
- Comprension lectora estructural sobre paginas web (tarea tipo WebSRC).
- Multilingue en seis idiomas: ingles, chino, aleman, ruso, coreano y arabe.
- Integracion con vLLM como motor de inferencia y endpoint compatible con la API de chat completions.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Pipelines de scraping de producto en comercio electronico: el modelo extrae titulo, precio, stock y atributos directamente de nodos DOM y JSON-LD mediante System-1, sin generar tokens, lo que reduce coste y latencia frente a un LLM generativo.
- Agregadores de noticias multilingues: con soporte para arabe, aleman, coreano, ruso y chino, puede extraer cuerpo de articulo, fecha, autor y titular de forma consistente entre dominios, tarea evaluada en el benchmark NewsXLM de la model card.
- Extraccion con esquemas de negocio anidados: para contratos JSON con `array_of_objects` y `$defs`, la ruta System-2 con Guided-JSON mantiene conformidad de esquema cercana al 97-99%, adecuada para alimentar bases de datos tipadas.
- Enriquecimiento de catalogo y fichas tecnicas: el canal de atributos HTML (`@content`, `@datetime`, `@data-*`) permite recuperar metadatos que no aparecen en el texto visible, util en fichas de producto y eventos.
- Monitorizacion de precios y disponibilidad: el gate `p_span` enruta consultas planas al System-1, lo que permite ejecutar miles de paginas por hora con latencia baja en comparacion con generacion completa.
- Lectura comprensiva sobre paginas web para QA: el modelo responde preguntas cuya respuesta esta en la pagina (evaluado en WebSRC Dev con 87,43% EM), aplicable a asistentes que responden sobre documentacion web.
- Procesamiento de formularios y metadatos estructurados: el canal 3 del parser cubre entradas de formulario, Microdata y OpenGraph, util para extraer datos de contacto y organizacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (System-1 puro, 0 tokens de generacion):

| Benchmark | Metrica | Backbone directo | Mejor decider abierto | WebExtract-RDM |
|---|---|---|---|---|
| SWDE | AutoScraper Macro-F1 | 69,64% | 76,88% / 75,16% | 85,15% |
| Zyte | Full-Page Exact (Stock F1) | 57,14% (87,12%) | 92,81% / 90,11% (Stock) | 67,86% (95,34%) |
| LiveWeb-IE | Query Macro-F1 | 29,49% | 40,88% / 41,45% | 54,15% |
| Expanded-SWDE | Site-Attribute Macro-F1 | 83,76% | 66,81% / 72,02% | 87,14% |
| NewsXLM | 5-Attribute Macro-F1 | 56,45% | 61,28% / 60,18% | 70,18% |
| WebSRC Dev | Exact Match | 87,16% | 80,00% / 80,03% | 87,43% |
| Zyte Articles | Article Body Word-F1 | No disponible | 93,29% / 92,21% | 96,19% |

Resultados en ScrapeGraphAI-100k (esquemas complejos, ruta System-2):

| Split | Metodo | Conformidad de esquema | Strict Schema-Valid | Loose Value | Latencia media |
|---|---|---|---|---|---|
| human_eval (n=100) | deepseek-v4.1-flash directo | 50,00% | 33,67% | 41,21% | 37,39 s |
| human_eval (n=100) | gpt-6-luna reasoning low directo | 62,00% | 38,77% | 46,79% | 41,41 s |
| human_eval (n=100) | Mismo backbone pagina completa + Guided-JSON | 99,00% | 43,37% | 43,37% | 45,21 s |
| human_eval (n=100) | WebExtract-RDM Focused System-2 | 98,00% | 43,79% | 43,79% | 18,56 s |
| human_eval (n=100) | WebExtract-RDM gate `p_span` (tau=0,15) | 98,00% | 44,15% | 44,15% | 18,78 s |
| test (n=2.808) | deepseek-v4.1-flash directo | 46,58% | 27,52% | 34,45% | 554,9 s |
| test (n=2.808) | gpt-6-luna reasoning low directo | 62,64% | 31,51% | 38,37% | 1743,5 s |
| test (n=2.808) | Mismo backbone pagina completa + Guided-JSON | 96,72% | 38,71% | 39,19% | 1050,4 s |
| test (n=2.808) | WebExtract-RDM gate `p_span` (tau=0,15) | 97,08% | 37,66% | 38,04% | 428,5 s |
| test (n=2.808) | WebExtract-RDM Focused System-2 | 97,15% | 39,17% | 39,51% | 426,7 s |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo ocupa 113,7 GB en safetensors, lo que sugiere pesos en precision alta; con cuantizacion a 8 bits rondaria 57 GB y a 4 bits unos 28-30 GB, aunque estos valores son estimaciones y no estan publicados.
- GPU recomendadas: no disponibles en la informacion. Por tamano de pesos, el despliegue sin cuantizar requiere GPUs de 80 GB o multiples GPU (A100 80GB, H100 80GB).
- GPU de consumo: no cabe en RTX 4090 (24 GB) sin cuantizacion agresiva; no hay datos publicados al respecto.
- Opciones de despliegue: vLLM es la libreria declarada y el framework expone endpoints `/v1/decide` y `/v1/chat/completions`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: en la model card se reportan latencias medias de 18,56 s por consulta en human_eval y 426,7 s para 2.808 consultas en test con Focused System-2. No hay datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WebExtract-RDM | 35B totales / ~3B activos | No disponible | 85,15% SWDE Macro-F1; 97,15% conformidad de esquema | Apache 2.0 | Pesos abiertos en Hugging Face |
| Qwen/Qwen4-35B-A3B (backbone) | 35B totales / ~3B activos | No disponible | 69,64% SWDE; 96,72% conformidad con Guided-JSON | No disponible | Pesos abiertos |
| JEV-27B | 27B | No disponible | 76,88% SWDE; 92,81% Stock F1 | No disponible | Decider abierto |
| Wald-26B | 26B | No disponible | 75,16% SWDE; 90,11% Stock F1 | No disponible | Decider abierto |
| gpt-6-luna | No disponible | No disponible | 71,77% SWDE; 62,64% conformidad de esquema | Propietaria | API |
| deepseek-v4.1-flash | No disponible | No disponible | 69,91% SWDE; 46,58% conformidad de esquema | Propietaria | API |

## Limitaciones y advertencias

- El modelo esta especializado en extraccion web estructurada; no es un modelo generalista y su rendimiento fuera de ese dominio no esta documentado.
- Los benchmarks son autoinformados por el autor en la model card; no se han verificado de forma independiente en la informacion disponible.
- Riesgo de alucinacion en la ruta System-2 cuando el esquema exige sintesis de texto libre: la metrica Strict Schema-Valid del conjunto test es del 39,17%, es decir, mas del 60% de las salidas no superan la puntuacion estricta.
- El gate `p_span` usa un umbral fijo (tau=0,15) calibrado en el conjunto de test; su generalizacion a dominios nuevos no esta documentada.
- Cobertura linguistica limitada a seis idiomas; no se menciona espanol.
- No hay informacion sobre longitud de contexto, cuantizaciones soportadas ni sesgos conocidos.
- El despliegue exige vLLM y un framework modular propio (parser de cuatro canales y endpoints adicionales), lo que anade complejidad operativa frente a un modelo estandar.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la procedencia de los datos de SFT documentada en el repositorio antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lexmount/WebExtract-RDM
- Repositorio de codigo: https://github.com/lexmount/webextract-rdm
- Demo interactiva: https://huggingface.co/spaces/Lexmount/WebExtract-RDM-Demo
- Documentacion de procedencia de datos SFT: https://github.com/lexmount/webextract-rdm/blob/main/docs/SFT_DATA_PROVENANCE.md
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
