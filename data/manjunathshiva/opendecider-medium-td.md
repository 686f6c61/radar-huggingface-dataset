# manjunathshiva/opendecider-medium-td

## Resumen

OpenDecider-medium-td es un adaptador LoRA sobre el modelo Qwen3-30B-A3B-Instruct-2507 (mezcla de expertos de 30B parámetros totales y 3B activos) desarrollado por el usuario manjunathshiva. Su propósito no es generar texto, sino emitir decisiones tipadas y calibradas: dado un texto o un objeto JSON y un conjunto de opciones, devuelve una distribución de probabilidad sobre cada alternativa. El modelo se enmarca en la familia OpenDecider, que el autor describe como "system-one": decisiones rápidas en un único paso hacia delante, sin cadena de razonamiento ni parseo de texto generado.

La propuesta resulta relevante porque ataca un problema recurrente en pipelines de agentes: clasificar, enrutar o puntuar sin invocar un LLM generativo completo. Al reutilizar un modelo MoE con solo 3B parámetros activos y un adaptador de bajo rango, el coste de inferencia por decisión es muy inferior al de un modelo denso de tamaño comparable. El autor reporta un rendimiento de 0,765 en 200 decisiones generales no vistas durante el entrenamiento, por delante de alternativas ejecutables en local y a menos de 0,03 de modelos propietarios servidos por API.

El modelo se distribuye con licencia Apache 2.0, está orientado a GPU NVIDIA y solo declara soporte de inglés. La librería de referencia es PEFT, con pesos en safetensors y un tamaño de repositorio de 0,1 GB, ya que únicamente contiene el adaptador y no el modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer sobre Qwen3-30B-A3B-Instruct-2507, con adaptador LoRA |
| Parámetros totales | 30B (modelo base); el adaptador LoRA se distribuye aparte (repo de 0,1 GB) |
| Parámetros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (la model card solo menciona ejecución en GPU NVIDIA; la librería opendecider ofrece extras "small") |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-30B-A3B-Instruct-2507, un transformer con mezcla de expertos de 30B parámetros totales y 3B activos por token. Sobre él se aplica un adaptador LoRA entrenado mediante destilación, según las etiquetas del repositorio (distillation, lora, moe). La innovación principal no está en la arquitectura del backbone, sino en la interfaz de salida: el modelo no genera texto libre, sino que responde a preguntas tipadas. La model card distingue tres tipos: `choice` (elegir entre opciones con criterios descritos), `score` (puntuar según una escala ordenada) y `noul` (decisión booleana sí/no). La salida es una probabilidad calibrada por opción, lo que elimina la necesidad de parsear texto y permite fijar umbrales de confianza.

El entrenamiento combina un dataset propio, LocalLLaMA/typed-decisions, con una mezcla de corpus públicos de clasificación y comprensión: gliclass-v2.0, clinc_oos (intenciones), go_emotions (emociones), squad_v2 (comprensión lectora), WANLI (inferencia en lenguaje natural), dbpedia_14 (temas), civil_comments (toxicidad), sms_spam (spam), paws (paráfrasis) y hotpot_qa (razonamiento multi-hop). No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta por dataset ni si se aplicaron etapas de RLHF o DPO. La calibración se evalúa con la divergencia de Jensen-Shannon frente al reparto de votos humanos en ChaosNLI.

## Capacidades

- Clasificación zero-shot con probabilidades calibradas por clase, sin generación de texto intermedia.
- Decisiones tipadas: elección entre opciones (`choice`), puntuación ordinal (`score`) y decisión booleana (`noul`).
- Entrada multimodal en formato: acepta texto plano y objetos JSON estructurados como contexto de la decisión.
- Enrutamiento de agentes: selección del siguiente paso o especialista en un workflow en un único forward pass.
- Herramientas para agentes: `decision_tools()` expone las funciones `decide`, `choose`, `yes_no` y `score`.
- Integraciones con frameworks de agentes: LangGraph, LangChain, LlamaIndex, Agno, CrewAI, Agent Framework, Google ADK, Pydantic AI y Strands.
- Umbral de confianza y fallback configurables (por ejemplo, `min_confidence=0.6` con derivación a un agente humano).
- Capacidad multilingüe: no disponible; solo se declara inglés.

## Casos de uso

- Enrutamiento en atención al cliente: un `DecisionRouter` clasifica cada mensaje entrante y lo deriva al agente especialista adecuado (facturación, soporte técnico) o a un humano si la confianza cae por debajo del umbral; al resolverse en un solo paso, el coste por mensaje es mínimo.
- Triaje de facturas en cuentas a pagar: el ejemplo de la model card evalúa un JSON de factura y devuelve simultáneamente la acción (aprobar, retener, rechazar), una puntuación de riesgo (bajo, medio, alto) y si requiere revisión humana.
- Moderación de contenido: clasificación de comentarios con el corpus civil_comments como referencia de entrenamiento, devolviendo probabilidad de toxicidad en lugar de una etiqueta binaria, lo que permite umbrales graduados.
- Detección de spam en mensajes: uso del modelo como clasificador calibrado sobre SMS o correo, aprovechando el entrenamiento con sms_spam para separar señales ambiguas.
- Clasificación temática de documentos: asignación de categorías tipo dbpedia_14 a artículos o tickets, con distribución de probabilidad para revisar casos límite.
- Enrutamiento en pipelines RAG: decidir si una consulta requiere recuperación, qué índice consultar o si basta con responder directamente, integrado como nodo de LangGraph o LlamaIndex.
- Verificación de afirmaciones: uso de la capacidad de inferencia en lenguaje natural (WANLI) para puntuar si una premisa implica una hipótesis, útil en pipelines de control factual.
- Automatización con confianza: flujos que solo ejecutan acciones automáticamente cuando la probabilidad supera un umbral, derivando el resto a revisión, tal como describe la guía de "confident automation" del proyecto.

## Benchmarks y rendimiento

| Evaluación | OpenDecider-medium-td | Referencia comparada |
|---|---|---|
| 200 decisiones generales no vistas | 0,765 | TypeSafe Jev 0,730; Microsoft-Decision-1 0,795; GPT-6 Astra 0,790; Claude Fable 5.1 0,840 |
| ChaosNLI (JSD frente a 100 votos humanos) | 0,035 | Jev 0,148; OpenDecider-large-td 0,030 |
| typed-decisions | 0,788 | Laya's typed-decisions 0,766 (IC 95%: +0,005 a +0,040); Jev 0,754 zero-shot |

Los resultados de MMLU, HumanEval, GSM8K y similares no se han publicado en la información disponible, ya que el modelo no está orientado a generación general sino a decisión clasificatoria.

## Requisitos de hardware

- VRAM estimada: el modelo base se descarga completo (61 GB según la model card); el adaptador LoRA añade 0,1 GB. Con cuantización del base a 8 bits o 4 bits la huella bajaría sustancialmente, pero no se publican cifras oficiales.
- GPU recomendadas: NVIDIA con suficiente memoria para el base completo (A100 80 GB, H100 80 GB) o configuraciones multi-GPU; la versión 0.1.2 o superior de la librería reparte el modelo entre todas las GPU visibles.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) sin cuantización agresiva del modelo base; no hay datos publicados de ejecución en consumer GPU.
- Despliegue: librería Python `opendecider`, servidores compatibles con LM Studio, Ollama y vLLM según la documentación del proyecto, y API HTTP propia.
- Latencia y throughput: no disponibles; al activar solo 3B parámetros por token, el coste por decisión es inferior al de un modelo denso de 30B, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en decisiones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenDecider-medium-td | 30B totales / 3B activos | no disponible | 0,765 (200 decisiones); 0,788 (typed-decisions) | Apache 2.0 | Hugging Face, ejecutable en local |
| OpenDecider-large-td | no disponible | no disponible | JSD 0,030 en ChaosNLI | no disponible | Hugging Face |
| TypeSafe Jev | no disponible | no disponible | 0,730 (200 decisiones); 0,754 zero-shot en typed-decisions | no disponible | no disponible |
| Microsoft-Decision-1 | no disponible | no disponible | 0,795 (200 decisiones) | propietaria | API |
| GPT-6 Astra | no disponible | no disponible | 0,790 (200 decisiones) | propietaria | API |
| Claude Fable 5.1 | no disponible | no disponible | 0,840 (200 decisiones) | propietaria | API |

La comparación directa con modelos abiertos de propósito general (Qwen3-30B-A3B sin adaptador, Llama, Mistral) no está disponible en la información proporcionada, ya que esos modelos no se evalúan con la misma métrica de decisión calibrada.

## Limitaciones y advertencias

- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea degradado.
- La evaluación principal se basa en 200 decisiones generales y en el conjunto typed-decisions, con intervalos de confianza amplios en algunas comparaciones (+0,022 con IC de +0,005 a +0,040); la ventaja frente a Microsoft-Decision-1 se describe como "dentro del ruido".
- El modelo no genera texto: no sirve para tareas de redacción, resumen o diálogo abierto, y usarlo fuera de su interfaz tipada no está soportado.
- Riesgo de calibración deficiente en dominios alejados de los datasets de entrenamiento (intenciones, emociones, temas, spam, NLI, QA); conviene validar los umbrales de confianza con datos propios antes de automatizar acciones.
- Los sesgos de los corpus de entrenamiento (civil_comments, go_emotions, dbpedia_14) pueden trasladarse a las probabilidades emitidas, especialmente en contenido sensible o dialectal.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-30B-A3B-Instruct-2507 tiene sus propias condiciones que deben verificarse por separado.
- La fecha de creación del repositorio (2026-09-27) y las referencias a modelos como "GPT-6 Astra" o "Claude Fable 5.1" no son verificables de forma independiente; trátese como afirmaciones del autor.
- Requiere GPU NVIDIA y la librería `opendecider` en versión 0.1.2 o superior; el soporte en otros backends no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manjunathshiva/opendecider-medium-td
- Documentación: https://manjunathshiva.github.io/opendecider/
- Repositorio GitHub: https://github.com/manjunathshiva/opendecider
- Comparativa completa de benchmarks: https://github.com/manjunathshiva/opendecider/blob/main/COMPARISON.md
- Paquete PyPI: https://pypi.org/project/opendecider/
- Colección OpenDecider: https://huggingface.co/collections/manjunathshiva/opendecider-6ab8c838909092518d50a9ea
- OpenDecider-large-td: https://huggingface.co/manjunathshiva/opendecider-large-td
- Guía de inicio: https://manjunathshiva.github.io/opendecider/getting-started/
- Guía de selección de modelo: https://manjunathshiva.github.io/opendecider/models/
- Guía de serving: https://manjunathshiva.github.io/opendecider/guides/serve/
- Guía de LM Studio, Ollama y vLLM: https://manjunathshiva.github.io/opendecider/guides/model-servers/
- Guía de automatización con confianza: https://manjunathshiva.github.io/opendecider/guides/confident-automation/
- Referencia API Python: https://manjunathshiva.github.io/opendecider/reference/python-api/
- Referencia API HTTP: https://manjunathshiva.github.io/opendecider/reference/http-api/
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
