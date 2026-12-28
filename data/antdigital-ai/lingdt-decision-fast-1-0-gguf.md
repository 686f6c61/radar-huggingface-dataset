# antdigital-ai/LingDT-Decision-Fast-1.0-GGUF

## Resumen

LingDT-Decision-Fast-1.0-GGUF es la version cuantizada en formato GGUF de LingDT-Decision-Fast-1.0, un modelo de decision desarrollado por antdigital-ai (Ant Digital Technologies) y construido sobre el backbone Ling-3.0-Tiny. A diferencia de los modelos generativos al uso, esta disenado como un modelo de decision no autorregresivo con arquitectura de mezcla de expertos (MoE), orientado a predicciones estructuradas: eleccion unica (choice), puntuacion (score), extraccion de spans (extract) y enrutamiento de agentes.

El modelo resuelve tareas de clasificacion y extraccion de informacion estructurada con un coste de inferencia bajo, compitiendo con modelos de hasta 27B parametros en benchmarks de decision. Su relevancia actual radica en que ofrece una alternativa especializada y ligera a los LLM generativos para pipelines de enrutamiento, moderacion y extraccion, con licencia Apache 2.0 y despliegue compatible con vLLM, SGLang y llama.cpp.

El repositorio GGUF incluye cuatro ficheros de pesos (BF16, Q8_0, Q5_K_M y Q4_K_M) junto con las cabezas de decision y la configuracion necesarias para su funcionamiento, con un total de 7.893.392.800 parametros en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) no autorregresiva, con cabezas de decision (decision head y span head) |
| Parametros totales | 7.893.392.800 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (sin cuantizar), Q8_0 (8 bits), Q5_K_M (precision mixta, mayoritariamente 5 bits), Q4_K_M (precision mixta, mayoritariamente 4 bits) |
| Idiomas soportados | en, zh (segun tags del repositorio); ar en los tags del Hub |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF, safetensors (cabezas de decision: `decision_head.safetensors`, `span_head.safetensors`) |

## Arquitectura y entrenamiento

LingDT-Decision-Fast-1.0 se construye sobre el backbone Ling-3.0-Tiny y emplea una arquitectura de mezcla de expertos (MoE) con prediccion no autorregresiva. En lugar de generar texto token a token, el modelo produce directamente decisiones estructuradas mediante cabezas especializadas: una cabeza de decision (`decision_head`) para tareas de eleccion unica y puntuacion, y una cabeza de span (`span_head`) para extraccion de fragmentos. El repositorio GGUF incluye ademas `hf_decision_head.py`, `decision_head.json` y `encoding_contract.json`, que definen el contrato de codificacion y el funcionamiento de las cabezas.

El modelo soporta cuatro modalidades de decision segun la model card: Noul, Choice, Score y Extract. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO en la informacion proporcionada. El informe tecnico asociado se referencia con el identificador arXiv:2612.26357.

## Capacidades

- Prediccion de eleccion unica (single-choice) sobre conjuntos de opciones, con una precision macro agregada del 85,56 % en 15 benchmarks.
- Puntuacion (score) de candidatos o respuestas.
- Extraccion de informacion estructurada mediante spans, con una puntuacion macro de extraccion del 66,65 % en 10 benchmarks.
- Enrutamiento de agentes (agent routing), segun los tags del repositorio.
- Prediccion estructurada no autorregresiva, lo que reduce la latencia frente a la generacion autoregresiva.
- Soporte multilingue limitado a ingles y chino (segun los tags de idioma de la model card), con ar en los tags del Hub.
- Compatibilidad con endpoints del Hub (`endpoints_compatible`) y uso conversacional.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Clasificacion de intenciones en atencion al cliente: el modelo puede asignar una consulta entrante a una de las categorias predefinidas (por ejemplo, en el benchmark BANKING77 alcanza 93,90), lo que permite enrutar tickets sin generar texto.
- Enrutamiento de agentes en sistemas multi-agente: gracias a su capacidad de decision estructurada, puede seleccionar que agente o herramienta debe atender una peticion, integrandose en orquestadores que necesitan decisiones rapidas y deterministas.
- Extraccion de entidades y campos en documentos: la cabeza de span permite extraer fragmentos concretos (fechas, importes, nombres) de textos estructurados o semiestructurados, util en pipelines de procesamiento documental.
- Moderacion y filtrado de contenido: la modalidad de eleccion unica permite clasificar contenido en categorias de politica con un coste de inferencia bajo, adecuado para volumen alto.
- Evaluacion automatica de respuestas: la modalidad de puntuacion puede usarse para asignar puntuaciones a candidatos generados por otros modelos en pipelines de evaluacion o ranking.
- Enrutamiento de consultas en motores de busqueda o RAG: el modelo decide si una consulta requiere recuperacion, que indice consultar o que reformulacion aplicar, con latencia reducida al no generar texto.
- Clasificacion de tickets y triaje en soporte tecnico: con 7,9B parametros y cuantizacion Q4_K_M, puede desplegarse en infraestructura modesta para clasificar grandes volumenes de solicitudes.

## Benchmarks y rendimiento

Los datos de benchmarks corresponden al modelo original LingDT-Decision-Fast-1.0, no especificamente a los ficheros GGUF.

| Capacidad | Suite de evaluacion | Metrica | Puntuacion |
|---|---|---|---|
| Eleccion unica | 15 benchmarks | Precision macro | 85,56 % |
| Extraccion | 10 benchmarks | Puntuacion macro de extraccion | 66,65 % |

Comparativa de eleccion unica (seleccion de benchmarks representativos):

| Benchmark | LingDT-Decision-Fast-1.0 | SII-Decision-27B | start-lux-4b | d3-mini-4B | Kev-9B |
|---|---|---|---|---|---|
| SemIf-144 | 93,75 | 97,92 | 93,75 | 94,44 | 91,67 |
| Scienthoon-pooled | 79,61 | 76,75 | 74,91 | 78,92 | 76,40 |
| WANLI-256 | 71,48 | 76,17 | 74,22 | 74,22 | 69,53 |
| TypeSafe-102 | 84,31 | 88,24 | 87,25 | 83,33 | 70,59 |
| JevBench-231 | 94,81 | 87,45 | 87,88 | 81,82 | 76,19 |
| BANKING77-3080 | 93,90 | 80,45 | 89,03 | 92,40 | 86,14 |
| Transfer-v9-dev | 83,56 | 80,59 | 79,92 | 80,21 | 77,06 |
| Decision-v7-dev | 85,52 | 84,97 | 86,47 | 84,26 | 87,58 |
| Decision-v7-test | 85,50 | 84,00 | 87,00 | 83,08 | 87,25 |
| Transfer-v4-dev | 83,84 | 83,38 | 84,60 | 85,98 | 81,25 |
| Transfer-v4-test | 87,35 | 87,96 | 87,96 | 86,28 | 83,69 |
| MASSIVE-en | 87,14 | 87,43 | 88,29 | 88,57 | 84,86 |

Segun la model card, LingDT supera en 1,80 puntos porcentuales a start-lux-4b, el mejor baseline de la clase 4B en la comparativa, y se situa por encima de SII-Decision-27B (84,58 %) en la metrica agregada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa, un modelo de 7,9B parametros en Q4_K_M ocupa del orden de 4-5 GB de pesos, en Q5_K_M alrededor de 5-6 GB, en Q8_0 cerca de 8 GB y en BF16 unos 16 GB, sin contar las cabezas de decision ni el overhead de contexto.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabe en GPUs de consumo como RTX 4090 (24 GB) en todas las cuantizaciones y en RTX 3090/4080 en Q8_0 o inferiores; para BF16 se recomienda A100 o H100.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090, RTX 4080 y RTX 3090 con cuantizaciones Q8_0 o inferiores.
- Opciones de despliegue: vLLM y SGLang con el plugin LingDT (segun USAGE.md), y llama.cpp con CUDA.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision macro (eleccion unica) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingDT-Decision-Fast-1.0 | 7,89B | no disponible | 85,56 % | apache-2.0 | Hugging Face, ModelScope, OpenRouter |
| SII-Decision-27B | 27B | no disponible | 84,58 % | no disponible | no disponible |
| start-lux-4b | 4B (clase) | no disponible | 83,76 % (inferido de la diferencia de 1,80 pp) | no disponible | no disponible |
| Kev-9B | 9B | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a los datos de la model card; no se dispone de informacion sobre contexto, licencia ni disponibilidad de los modelos baseline.

## Limitaciones y advertencias

- Los benchmarks publicados corresponden al modelo original en safetensors, no a los ficheros GGUF; el rendimiento de las versiones cuantizadas puede diferir.
- El modelo esta especializado en decisiones estructuradas; no es un modelo generativo de proposito general y no debe usarse para generacion libre de texto.
- Idiomas soportados limitados a ingles y chino segun la model card; el rendimiento en castellano no esta documentado.
- La puntuacion de extraccion (66,65 %) es notablemente inferior a la de eleccion unica (85,56 %), lo que sugiere mayor riesgo de error en tareas de extraccion de spans.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni comportamiento en dominios fuera de los benchmarks evaluados.
- Requiere mantener junto al backbone los ficheros de cabezas de decision y configuracion (`decision_head.safetensors`, `span_head.safetensors`, `decision_head.json`, `encoding_contract.json`); no funciona como un GGUF autonomo.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del backbone subyacente Ling-3.0-Tiny.
- No se documentan requisitos de hardware ni latencias en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.0-GGUF
- Modelo original: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.0
- Backbone Ling-3.0-Tiny: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- ModelScope: https://www.modelscope.cn/models/antdigital/LingDT-Decision-Fast-1.0
- OpenRouter: https://openrouter.ai/antdigital/lingdt-decision-fast-1.0:free
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.26357
- Guia de uso (USAGE.md): https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.0-GGUF/blob/main/USAGE.md
