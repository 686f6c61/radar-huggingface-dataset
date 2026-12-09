# manjunathshiva/opendecider-large-td

## Resumen

OpenDecider-large-td es un adaptador LoRA sobre el modelo Qwen/Qwen3-Next-80B-A3B-Instruct (arquitectura MoE con 80B parámetros totales y 3B activos) que convierte un modelo generativo de propósito general en un clasificador de decisiones tipadas. En lugar de generar texto que después hay que parsear, el modelo recibe preguntas estructuradas con un tipo explícito (`choice`, `score` o `noul`) y devuelve una distribución de probabilidad calibrada sobre cada opción. Lo desarrolla manjunathshiva y se publica bajo licencia Apache-2.0.

El problema que aborda es el de la toma de decisiones automatizada fiable: enrutado de agentes, triaje de tickets, scoring de riesgo o clasificación zero-shot con umbrales de confianza utilizables. Su propuesta de valor es la calibración: el autor reporta un ECE de 0,083 sobre 200 decisiones generales y una distancia JSD de 0,030 respecto al juicio humano agregado en ChaosNLI, métricas que sitúa por delante de alternativas propietarias y de otros sistemas abiertos.

Es relevante ahora porque el ecosistema de agentes necesita componentes deterministas y auditables para decidir entre rutas, y este modelo ofrece esa pieza con pesos abiertos, integraciones para frameworks de agentes (Agno, LangChain, LlamaIndex, CrewAI, Pydantic-AI, entre otros) y una API HTTP propia. El repositorio pesa solo 0,1 GB porque contiene el adaptador, no el modelo base, que se descarga aparte.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3-Next) con adaptador LoRA |
| Parámetros totales | 80B (modelo base) |
| Parámetros activos | 3B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Modelo base | Qwen/Qwen3-Next-80B-A3B-Instruct |
| Librería | peft |
| Pipeline | zero-shot-classification |
| Tamaño del repositorio | 0,1 GB (adaptador) |
| Hardware objetivo | GPUs NVIDIA |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) sobre Qwen3-Next-80B-A3B-Instruct, un transformer de mezcla de expertos con 80B parámetros totales y 3B activos por token. El adaptador especializa el modelo base para emitir probabilidades sobre opciones tipadas en lugar de texto libre: el usuario formula preguntas con tipo `choice` (elegir entre opciones), `score` (puntuar sobre una escala) o `noul` (decisión binaria sí/no), y el modelo devuelve la distribución de probabilidad asociada a cada alternativa. La model card menciona soporte de kernels Gated DeltaNet mediante `flash-linear-attention`, lo que sugiere atención híbrida en el modelo base.

El entrenamiento se describe como destilación sobre un conjunto de datasets heterogéneos: LocalLLaMA/typed-decisions, knowledgator/gliclass-v2.0, clinc/clinc_oos, go_emotions, squad_v2, WANLI, dbpedia_14, civil_comments, sms_spam, PAWS y HotpotQA. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO. La innovación destacable es el enfoque de "system one": decisiones rápidas y calibradas sin generación de texto, con probabilidades directamente consumibles por umbrales de confianza.

## Capacidades

- Clasificación zero-shot y decisiones tipadas: preguntas de tipo `choice`, `score` y `noul` sobre texto o JSON, con probabilidad calibrada por opción.
- Enrutado y triaje: selección entre rutas o agentes con umbral mínimo de confianza y fallback configurable.
- Scoring ordinal: asignación de niveles (por ejemplo, riesgo bajo, medio, alto) con distribución de probabilidad.
- Decisiones binarias: preguntas de sí/no con probabilidad asociada, útiles para escalado a revisión humana.
- Integración con frameworks de agentes: Agno, LangChain, LlamaIndex, CrewAI, agent-framework, Google ADK, Pydantic-AI y Strands.
- API Python y HTTP propias mediante el paquete `opendecider`.
- Automatización por confianza: guía específica para actuar solo cuando la probabilidad supera un umbral.
- Capacidad multilingüe: limitada al inglés según la model card.

## Casos de uso

- Enrutado de agentes en producción: el modelo decide qué agente especialista debe atender una consulta (facturación, soporte técnico, etc.) devolviendo una probabilidad por ruta; con `min_confidence` se deriva a un humano cuando la certeza es baja.
- Triaje de tickets de soporte: clasificación de mensajes entrantes en categorías operativas (clinc_oos está entre sus datasets), con umbral de confianza para escalado.
- Aprobación de facturas y cuentas a pagar: el ejemplo de la model card evalúa una factura JSON y devuelve tres decisiones simultáneas (aprobar, retener o rechazar; nivel de riesgo; necesidad de revisión humana), lo que encaja en pipelines de back office.
- Moderación de contenido: uso de civil_comments y go_emotions en el entrenamiento para puntuar toxicidad o emoción y decidir si un comentario requiere revisión.
- Detección de spam: clasificación binaria de SMS o mensajes con probabilidad calibrada, aprovechando sms_spam del conjunto de entrenamiento.
- Verificación de similitud semántica: PAWS en el entrenamiento permite decidir si dos frases son paráfrasis, útil en deduplicación o control de calidad de datos.
- Preguntas sobre documentos con abstención: squad_v2 incluye preguntas sin respuesta, lo que habilita decisiones de tipo "no hay información suficiente" con probabilidad asociada.
- Scoring de riesgo en evaluación de proveedores o transacciones: preguntas de tipo `score` con criterios ordinales y distribución de probabilidad para fijar políticas de corte.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card:

| Benchmark / métrica | OpenDecider-large-td | Referencia comparada |
|---|---|---|
| ChaosNLI, JSD frente a juicio humano | 0,030 | Claude Fable 5.1: 0,043; TypeSafe Jev: 0,148 |
| ECE en 200 decisiones generales | 0,083 | Claude Fable 5.1: 0,064; Microsoft-Decision-1: 0,072; Jev: 0,164 |
| Precisión en la mitad más confiable | 0,870 | Jev: 0,860 |
| typed-decisions | 0,801 | Laya (checkpoint comparable): +0,035 a favor de OpenDecider, IC 95 % +0,017 a +0,052 |
| Precisión en decisiones no vistas | 0,750 | OpenDecider-medium-td: 0,765 (dentro del ruido de ±3 puntos sobre 200 ítems) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El modelo base ocupa aproximadamente 160 GB en precisión original, según la model card; el adaptador añade 0,1 GB.
- Se requieren GPUs NVIDIA; la librería `opendecider` 0.1.2 o superior reparte el modelo entre todas las GPUs visibles.
- No cabe en GPUs de consumo individuales en precisión completa; se necesitan múltiples aceleradores o cuantización, aunque no se detallan recetas de cuantización en la información disponible.
- Requiere `transformers` 4.57 o superior (probado con 5.17) y `torch` con CUDA 12.8.
- Opcionalmente, `flash-linear-attention` acelera los kernels Gated DeltaNet; las latencias citadas se midieron sin él.
- Despliegue mediante el paquete `opendecider`, con guías para LM Studio, Ollama y vLLM.
- Latencia y throughput concretos: no disponibles en la información proporcionada. La model card indica que OpenDecider-medium-td consume menos de la mitad de memoria y latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calibración (ECE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenDecider-large-td | 80B totales, 3B activos (LoRA) | no disponible | 0,083 | Apache-2.0 | Pesos abiertos en Hugging Face |
| OpenDecider-medium-td | no disponible | no disponible | no disponible | no disponible | Pesos abiertos en Hugging Face |
| TypeSafe Jev | no disponible | no disponible | 0,164 | no disponible | no disponible |
| Claude Fable 5.1 | no disponible | no disponible | 0,064 | propietaria | API |
| Microsoft-Decision-1 | no disponible | no disponible | 0,072 | propietaria | API |

La comparación se limita a las métricas de calibración y fidelidad al juicio humano reportadas por el autor; no hay datos públicos de parámetros, contexto ni licencia para las alternativas propietarias.

## Limitaciones y advertencias

- Idioma: solo inglés según la model card; el rendimiento en castellano no está evaluado y previsiblemente será inferior.
- Dependencia del modelo base: requiere descargar unos 160 GB de Qwen3-Next-80B-A3B-Instruct, lo que limita el despliegue a infraestructura con varias GPUs.
- Las métricas de calibración y precisión las reporta el propio autor; no se han verificado de forma independiente en la información disponible.
- Las comparaciones con modelos propietarios (Claude Fable 5.1, Microsoft-Decision-1) no son reproducibles con los datos aportados.
- Riesgo de alucinación en las probabilidades: al ser un modelo derivado de un LLM, puede asignar confianza alta a opciones incorrectas en dominios alejados de sus datos de entrenamiento.
- Sesgos: los datasets de entrenamiento incluyen civil_comments y go_emotions, con sesgos conocidos en toxicidad y emoción; no se documentan evaluaciones de sesgo específicas.
- Uso comercial permitido por Apache-2.0, pero conviene revisar las condiciones del modelo base Qwen3-Next, que puede tener términos adicionales.
- No sustituye la revisión humana en decisiones de alto impacto; la propia model card propone el tipo `noul` precisamente para derivar a revisión.
- No se documentan límites de longitud de contexto ni comportamiento con entradas muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manjunathshiva/opendecider-large-td
- Modelo alternativo: https://huggingface.co/manjunathshiva/opendecider-medium-td
- Documentación: https://manjunathshiva.github.io/opendecider/
- Repositorio GitHub: https://github.com/manjunathshiva/opendecider
- Paquete PyPI: https://pypi.org/project/opendecider/
- Colección en Hugging Face: https://huggingface.co/collections/manjunathshiva/opendecider-6ab8c838909092518d50a9ea
- Comparativa completa de benchmarks: https://github.com/manjunathshiva/opendecider/blob/main/COMPARISON.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct
