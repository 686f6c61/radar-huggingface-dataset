# faradailab/guard-pplx-decider

## Resumen

FaradAiGuard Perplexity Decider Flash v1.2 Security Decision SLM es un modelo de decisión compacto (SLM, *small language model*) especializado en el enrutado de seguridad de llamadas a herramientas (*tool calls*) y en la verificación de cumplimiento de políticas. Lo desarrolla faradailab como parte de su iniciativa FaradAiGuard Security SLM Factory, y se distribuye como un derivado cuantizado del modelo Jakevin/pplx-decider-flash-v1.2-GGUF.

El modelo resuelve un problema muy concreto en arquitecturas de agentes: decidir, antes de ejecutar una herramienta, si una acción propuesta debe permitirse o bloquearse. Para ello devuelve un JSON estrictamente validado con un veredicto binario (`ALLOW` o `BLOCK`), una puntuación de riesgo entre 0 y 1, una explicación técnica breve y, cuando procede, el identificador CWE de la vulnerabilidad asociada.

Con 4.841.450.496 parámetros y un repositorio de 3,1 GB en formato GGUF (cuantización Q4_K_M), está pensado para desplegarse localmente como barrera de seguridad de baja latencia en pipelines de agentes. Su relevancia actual radica en la creciente necesidad de controles deterministas y auditables entre el razonamiento del LLM y la ejecución real de acciones sobre sistemas externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de un base GGUF; se desconoce la arquitectura del transformer original) |
| Parametros totales | 4.841.450.496 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (única variante publicada en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (guard-pplx-decider.Q4_K_M.gguf) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base (Jakevin/pplx-decider-flash-v1.2-GGUF). El dato objetivo disponible es el recuento de parámetros (4.841.450.496), que lo sitúa en la franja de los modelos de aproximadamente 5 000 millones de parámetros. El artefacto distribuido es una cuantización Q4_K_M en formato GGUF, empaquetada con un `Modelfile` que preconfigura el *system prompt* y una gramática GBNF que restringe la salida al esquema JSON exigido.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable no está en el entrenamiento sino en el mecanismo de control de salida: el uso de gramática GBNF fuerza que toda respuesta cumpla el esquema `{verdict, risk_score, reason, cwe}`, lo que elimina la necesidad de parseo tolerante a fallos y hace la salida apta para consumo programático directo en un *middleware* de seguridad.

## Capacidades

- Clasificación de decisiones de seguridad: emite un veredicto binario `ALLOW`/`BLOCK` sobre acciones propuestas por un agente.
- Puntuación de riesgo continua entre 0.0 y 1.0, útil para umbrales configurables.
- Generación de explicaciones técnicas breves que justifican el veredicto.
- Identificación de debilidades de seguridad mediante identificadores CWE cuando aplica.
- Salida JSON estrictamente validada mediante gramática GBNF preconfigurada.
- Ejecución directa en Ollama sin configuración local ni compilación.
- Integración como modelo de decisión en arquitecturas de agentes y *tool calling* (etiqueta `decision-model`).
- Compatibilidad con *endpoints* (etiqueta `endpoints_compatible`).
- Capacidad conversacional según la etiqueta `conversational`.

No se documentan capacidades de visión, audio, matemáticas avanzadas, generación de código general ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Puerta de seguridad para llamadas a herramientas en agentes: antes de que un agente ejecute una herramienta (por ejemplo, una llamada a una API de shell o a un cliente de base de datos), se envía la acción propuesta al modelo, que responde con `ALLOW` o `BLOCK` y un `risk_score`; el orquestador aplica el umbral configurado.
- Cumplimiento de políticas internas: el equipo de seguridad define políticas y el modelo actúa como verificador semántico de que la acción del agente no las infringe, devolviendo la explicación técnica para auditoría.
- Enriquecimiento de logs de seguridad: cada decisión incluye `reason` y `cwe`, de modo que los registros de auditoría quedan poblados con justificación estructurada y clasificación de debilidad.
- Prevención de inyección de comandos y rutas peligrosas: el modelo puede clasificar acciones que contienen comandos de shell o rutas de fichero y mapear el riesgo a CWE-78 o CWE-22 cuando corresponda.
- Despliegue local en entornos air-gapped: al ejecutarse vía Ollama con pesos GGUF de 3,1 GB, puede correr en infraestructura propia sin enviar datos sensibles a terceros.
- Filtro de segundo nivel en pipelines CI/CD de agentes: tras las comprobaciones estáticas deterministas, el modelo añade una capa de juicio semántico sobre acciones ambiguas antes de permitir el despliegue o la ejecución.
- Enrutado de decisiones en sistemas multiagente: un agente supervisor delega en este SLM la decisión de si otro agente puede invocar una herramienta concreta, manteniendo el razonamiento principal libre de la lógica de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB para la cuantización Q4_K_M (pesos de 3,1 GB más overhead de contexto y caché KV).
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090); en entornos de servidor, A100 o H100 son sobredimensionadas para este tamaño y se recomienda GPU de gama media.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6-8 GB de VRAM; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: Ollama (vía `ollama run hf.co/faradailab/guard-pplx-decider:latest`), llama.cpp y cualquier runtime compatible con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (clasificadores de seguridad para tool calls) en la documentación proporcionada. El modelo base Jakevin/pplx-decider-flash-v1.2-GGUF es el antecesor directo del que deriva este artefacto, pero no se han encontrado datos de parámetros, contexto ni rendimiento de dicho base en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| faradailab/guard-pplx-decider | 4.841.450.496 | no disponible | Apache 2.0 | GGUF Q4_K_M | Hugging Face, Ollama |
| Jakevin/pplx-decider-flash-v1.2-GGUF (base) | no disponible | no disponible | no disponible | GGUF | Hugging Face |
| Alternativas de la categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han documentado sesgos conocidos del modelo; al ser un clasificador de seguridad, puede heredar sesgos del corpus de entrenamiento del base, que no se describe.
- Riesgo de alucinación: aunque la gramática GBNF garantiza el formato JSON, no garantiza la corrección del veredicto; un `ALLOW` erróneo es un fallo de seguridad con consecuencias reales.
- No debe usarse como único control de seguridad: conviene combinarlo con validación determinista (listas blancas, análisis estático, sandboxing).
- Longitud de contexto no disponible: se desconoce cuánta información de la acción o de la política puede procesar en una sola llamada.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano ni en otros idiomas distintos del inglés.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el modelo base podría tener condiciones adicionales no reflejadas; conviene verificar la licencia del base Jakevin/pplx-decider-flash-v1.2-GGUF.
- Modelo con muy baja adopción (136 descargas, 0 likes en el momento de la consulta): escasa validación comunitaria y sin benchmarks publicados.
- La fecha de creación del repositorio (2026-10-29) y su actualización (2026-11-03) indican un artefacto reciente y sin historial de mantenimiento prolongado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/faradailab/guard-pplx-decider
- Repositorio GitHub FaradAiGuard: https://github.com/FaradAiLab/FaradAiGuard
- Modelo base: https://huggingface.co/Jakevin/pplx-decider-flash-v1.2-GGUF
