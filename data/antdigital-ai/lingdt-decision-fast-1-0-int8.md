# antdigital-ai/LingDT-Decision-Fast-1.0-INT8

## Resumen

LingDT-Decision-Fast-1.0-INT8 es la version cuantizada a 8 bits (INT8) de LingDT-Decision-Fast-1.0, un modelo de toma de decisiones y prediccion estructurada desarrollado por antdigital-ai (Ant Digital Technologies). A diferencia de los LLM generativos habituales, no es autorregresivo: esta disenado para elegir (single-choice), puntuar (score) y extraer informacion (extract) directamente sobre conjuntos estructurados de opciones, no para generar texto abierto.

El modelo se construye sobre la arquitectura `bailing_moe_v3` (mixture of experts) y toma como backbone Ling-3.0-Tiny de inclusionAI. Con 7.893.392.800 parametros totales declarados en los metadatos del Hub, esta orientado a tareas de enrutamiento de agentes, clasificacion, extraccion de informacion y seleccion entre opciones numerosas (por ejemplo, 144 o 3080 categorias), donde un modelo generativo convencional resultaria lento y propenso a desviarse del formato.

La relevancia de esta version INT8 radica en el despliegue: 17,8 GB de repositorio, pesos `safetensors` con `compressed-tensors` y soporte para Transformers, vLLM y SGLang mediante plugin. Es una pieza util para pipelines de agentes y sistemas de decision en produccion, con licencia Apache 2.0 y disponibilidad gratuita tambien en OpenRouter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing_moe_v3` (mixture of experts, no autorregresiva) sobre backbone Ling-3.0-Tiny |
| Parametros totales | 7.893.392.800 (metadatos Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (8-bit, `compressed-tensors`) |
| Idiomas soportados | ingles (en), chino (zh) segun model card; tag de idiomas del Hub no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (cuantizado con compressed-tensors) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `bailing_moe_v3`, una variante de mixture of experts, y esta entrenado con un paradigma no autorregresivo orientado a prediccion estructurada: en lugar de generar tokens secuencialmente, produce decisiones sobre un conjunto cerrado de opciones o esquemas. Esto se combina con tareas de extraccion (`extract`) y de puntuacion (`score`), tal como indican las capacidades declaradas (Noul, Choice, Score, Extract).

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se documenta el numero de parametros activos por token ni innovaciones tecnicas adicionales. Se referencian un informe tecnico en arXiv (2612.26357) y la model card exhorta a consultar `USAGE.md` para el ejemplo en Transformers y el plugin de vLLM/SGLang, pero esos detalles no estan incluidos en la informacion disponible.

## Capacidades

- Seleccion unica (single-choice) sobre conjuntos cerrados de opciones: el modelo elige una opcion correcta entre varias (probado en benchmarks con hasta 3080 clases, como BANKING77-3080).
- Puntuacion (score) de opciones o candidatos.
- Extraccion de informacion estructurada (`extract`), orientada a prediccion del esquema de extraccion.
- Enrutamiento de agentes (`agent-routing`): seleccion de la herramienta o agente adecuado.
- Prediccion estructurada y clasificacion en dominios de decision e intencion.
- Soporte multilingue limitado a ingles y chino segun la model card.
- Integracion con vLLM y SGLang mediante plugin (segun `USAGE.md`), y uso via Transformers.
- No se documenta tool calling generativo, capacidades de vision, audio ni modo pensamiento (etiquetas think).

## Casos de uso

- Enrutamiento de herramientas en agentes: dado un enunciado y un catalogo de funciones o agentes, el modelo selecciona la opcion correcta de forma no autorregresiva, lo que reduce latencia frente a generar mas texto.
- Clasificacion de intenciones a gran escala: con conjuntos de cientos o miles de clases (por ejemplo BANKING77, con 3080 opciones), el modelo puntua y elige entre todas sin depender de generacion libre.
- Extraccion de campos estructurados en pipelines de informacion: a partir de documentos y una plantilla de esquema, el modelo predice los valores de los campos.
- Enrutamiento de consultas en atencion al cliente automatizada: clasificacion de la peticion hacia el flujo o departamento correcto, con capacidad multilingue en ingles y chino.
- Evaluacion de respuestas en sistemas de ranking o re-ranking: la capacidad de score permite puntuar candidatos y rescatar ordenaciones.
- Filtrado de contenido y seleccion de categorias en tarjetas o entradas de datos estructurados.
- Despliegue como componente de decide-en-el-borde: la version INT8 reduce memoria y puede integrarse en servicios con vLLM o SGLang para decisiones inferencia rapida.

## Benchmarks y rendimiento

Los datos siguientes corresponden al modelo original (LingDT-Decision-Fast-1.0), no a la version INT8, segun advierte la model card.

| Capacidad | Suite de evaluacion | Metrica | Resultado |
|---|---|---|---|
| Single-choice | 15 benchmarks | Macro accuracy | 85.56% |
| Extract | 10 benchmarks | Macro extraction score | 66.65% |

Comparativa single-choice (macro accuracy sobre 15 benchmarks, 11 modelos):

| Modelo | SemIf-144 | NImble-282 | JEVal | OpenDecision |
|---|---|---|---|---|
| LingDT-Decision-Fast-1.0 | 93.75 | 89.36 | 98.67 | 64.53 |
| SII-Decision-27B | 97.92 | 93.97 | 79.58 | 79.87 |
| Jev 1.13.0 | 96.53 | 92.20 | 79.56 | 79.66 |
| start-lux-4b | 93.75 | 79.79 | 76.46 | 78.81 |
| d3-mini-4B | 94.44 | 88.65 | 76.67 | 76.71 |
| H2O-4B | 93.75 | 83.69 | 72.20 | 78.58 |

La model card indica que LingDT supera en 1,80 puntos porcentuales a start-lux-4b, el mejor baseline de la clase 4B en la comparativa.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 8-9 GB para pesos INT8 de 7,89B parametros, mas overhead de activaciones; no se dispone de cifra oficial.
- GPU recomendadas: no disponible en la model card; por tamano, tarjetas con 16 GB o mas (RTX 4090, A100 40/80 GB, H100) son adecuadas.
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas de VRAM en INT8; en GPUs de 8-12 GB requeriria gestion cuidadosa y no hay datos oficiales.
- Opciones de despliegue: Transformers, vLLM y SGLang con plugin (segun `USAGE.md`); no se documenta soporte llama.cpp u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Single-choice (macro) | Licencia |
|---|---|---|---|---|---|
| LingDT-Decision-Fast-1.0-INT8 | 7,89B | MoE `bailing_moe_v3`, no autorregresiva | no disponible | 85,56% (modelo original) | apache-2.0 |
| SII-Decision-27B | 27B (segun nombre) | no disponible | no disponible | 84,58% | no disponible |
| start-lux-4b | ~4B (segun nombre) | no disponible | no disponible | 83,76% (inferido del texto: 85,56 - 1,80) | no disponible |
| d3-mini-4B | ~4B (segun nombre) | no disponible | no disponible | no disponible | no disponible |

No se dispone de contexto, licencia ni especificaciones detalladas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La version INT8 no tiene benchmarks propios publicados: las metricas citadas corresponden al modelo base sin cuantizar.
- El modelo no es generativo autorregresivo: no debe usarse para generacion de texto libre ni conversaciones abiertas.
- Los conjuntos de evaluacion y resultados proceden de la model card del autor; no se han verificado de forma independiente.
- Idiomas: soporta ingles y chino; el tag de idiomas del Hub figura como no disponible, por lo que no se garantiza cobertura multilingue adicional.
- Riesgo de sesgo y de alucinacion: no documentado; en un modelo de decision, el riesgo se traduce en elecciones erroneas y extracciones inexactas, con el 66,65% de macro extraction score como indicador de margen de mejora en extraccion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar `USAGE.md` para los plugins de vLLM/SGLang.
- Requiere `custom_code` para cargar la arquitectura `bailing_moe_v3` en Transformers, lo que implica confiar en codigo remoto del repositorio.
- No se documenta longitud de contexto, parametros activos ni latencia; el dimensionado de produccion queda pendiente de medir.

## Enlaces

- Hugging Face: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.0-INT8
- Modelo base: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.0
- Backbone: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- ModelScope: https://www.modelscope.cn/models/antdigital/LingDT-Decision-Fast-1.0
- OpenRouter: https://openrouter.ai/antdigital/lingdt-decision-fast-1.0:free
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.26357
