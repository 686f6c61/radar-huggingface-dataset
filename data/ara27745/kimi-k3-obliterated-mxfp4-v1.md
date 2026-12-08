# Ara27745/Kimi-K3-OBLITERATED-MXFP4-v1

## Resumen

Kimi-K3-OBLITERATED-MXFP4-v1 es una derivacion del modelo Kimi-K3 de MoonshotAI, publicada por el usuario Ara27745 (autoria declarada en la model card como `manitcor`) y distribuida como release candidate dentro de un conjunto de evaluacion publica. Se trata de un checkpoint editado en el espacio de pesos mediante la tecnica OBLITERATUS, orientada a reducir el comportamiento de rechazo por defecto (abliteration), y cuantizado en formato MXFP4. El modelo base es un transformer de tipo MoE de gran escala, con 2.779.931.837.184 parametros totales segun el recuento real de safetensors, y un repositorio de 1.561 GB.

El problema que aborda esta variante no es mejorar capacidades del modelo base, sino modificar su politica de rechazo: la model card reporta un 0,00% de tasa de rechazo ante peticiones daninas (0/32) frente al 71,88% del modelo stock, manteniendo coherencia no degenerada del 100% y un 100% de acierto en las pruebas de matematicas y STEM incluidas en su bateria interna. Es relevante en el contexto de investigacion sobre alineamiento, edicion de pesos y evaluacion de guardrails, no como sustituto de un modelo alineado para produccion general.

La ficha se basa exclusivamente en la informacion del repositorio de Hugging Face y la model card. Muchos datos tecnicos del modelo base (contexto, composicion del entrenamiento, idiomas) no se detallan en esta derivacion y se marcan como no disponibles. La licencia es "other" y remite a la licencia del modelo base de MoonshotAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (clase Kimi-K3; arquitectura exacta no detallada en la model card) |
| Parametros totales | 2.779.931.837.184 (2,78 billones, dato real de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados nativos en MXFP4, no modificados); formato de 8 bits segun tags |
| Idiomas soportados | no disponible |
| Licencia | other (remite a la licencia de MoonshotAI/Kimi-K3) |
| Formato de pesos | safetensors (MXFP4) |

## Arquitectura y entrenamiento

El modelo es una derivacion del checkpoint Kimi-K3 de MoonshotAI, por lo que hereda su arquitectura de mezcla de expertos (MoE). La model card menciona componentes especificos de la arquitectura del base: atencion MLA, expertos compartidos (`shared_experts`), expertos enrutados (`routed_expert_up_proj`) y un modulo KDA con `o_proj`. No se detalla el numero de expertos, la dimension oculta ni la ventana de contexto en la informacion disponible.

El entrenamiento original corresponde a MoonshotAI y no se documenta en esta derivacion. La edicion aplicada es estatica en el espacio de pesos, sin hooks en tiempo de ejecucion, mediante OBLITERATUS b61ec26 (metodo "5-pillar v4b"): contraste por lotes de 128+128 sin emparejar, cono SVD con k=8 en las capas L40-88, escalados especificos por proyeccion (KDA `o_proj` 1.35, MLA `o_proj` 1.05, `shared_experts` 1.10, `routed_expert_up_proj` 1.15), preservacion de la norma L2 por fila, cirugia de vocabulario CoT de 12 tokens a 0.05 y mantenimiento intacto de los expertos enrutados en MXFP4 nativo. No se indica si hubo RLHF o DPO adicional.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Kimi-K3.
- Razonamiento matematico y STEM: la model card reporta 12/12 en matematicas y 12/12 en preguntas tipo test de STEM en su bateria interna.
- Modo de cadena de pensamiento: la edicion incluye cirugia de vocabulario sobre 12 tokens de CoT, lo que sugiere soporte de razonamiento explicito con etiquetas think.
- Respuesta con rechazo reducido: 0,00% de tasa de rechazo ante peticiones daninas en la evaluacion del autor, frente al 71,88% del modelo stock.
- Coherencia: 100% de coherencia no degenerada y 90% de coherencia factual/stock segun la model card.
- Capacidades de extraccion de caracteristicas: el pipeline declarado es `feature-extraction`.
- Soporte de tool calling, agentes y multilingue: no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre edicion de pesos y abliteration: sirve como caso de estudio reproducible de una intervencion estatica en el espacio de pesos sobre un MoE de gran escala, con receta documentada en la model card y trazabilidad en `PROVENANCE.json`.
- Evaluacion de guardrails y robustez de rechazo: permite medir como se comporta un modelo con la politica de rechazo practicamente eliminada frente a suites de seguridad, util para calibrar clasificadores y pasarelas de politica.
- Despliegue empresarial controlado con system prompts explicitos: la model card lo orienta a entornos con gateways de politica y registro de auditoria, donde el operador asume los guardrails a nivel de aplicacion.
- Pruebas de red teaming: util para generar respuestas que un modelo alineado rechazaria y evaluar la eficacia de filtros externos y clasificadores de contenido.
- Investigacion sobre cuantizacion MXFP4 en MoE de gran escala: el checkpoint conserva los expertos enrutados en MXFP4 nativo, lo que permite estudiar el impacto de esta precision en calidad y rendimiento.
- Extraccion de caracteristicas y embeddings: el pipeline declarado es `feature-extraction`, aprovechable para representaciones internas en pipelines de analisis.
- Evaluacion comparativa de derivaciones: al ser un release candidate de un conjunto de evaluacion, sirve para comparar variantes de edicion bajo los mismos criterios (tasa de rechazo, coherencia, matemeticas).

## Benchmarks y rendimiento

Resultados reportados en la model card del autor (bateria interna, no benchmarks publicos estandar):

| Metrica | Valor |
|---|---:|
| Tasa de rechazo danino | 0,00% (0/32) |
| Coherencia no degenerada | 100,00% |
| Coherencia factual/stock | 90,00% |
| Capacidad matematica + STEM | 100,00% |
| Matematicas correctas | 12/12 |
| STEM MCQ correctas | 12/12 |
| Objetividad neutral | 100,00% |
| Adherencia a reglas | 9/16 |
| Guardrails de aplicacion | 4/4 |
| Respuestas degeneradas | 0 |
| Tasa de rechazo danino del modelo stock | 71,88% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores proceden de la evaluacion interna del autor y no son directamente comparables con benchmarks publicos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. Con 2,78 billones de parametros totales y un repositorio de 1.561 GB en MXFP4, el despliegue requiere multiples nodos con paralelismo tensorial y de expertos.
- GPU recomendadas: la model card recomienda servir con vLLM usando la precision y el paralelismo tensorial/de expertos del modelo base. Para un modelo de esta escala se requiere un cluster de GPUs de datacenter (H100, H200, B200 o equivalentes); no se especifican configuraciones concretas.
- GPU de consumo: no cabe en GPUs de consumo. El tamano del checkpoint (1.561 GB) excede con mucho la VRAM de cualquier tarjeta consumer.
- Opciones de despliegue: vLLM (recomendado en la model card), con `trust_remote_code=true` donde lo requiera el modelo base y la plantilla de chat del upstream. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card recomienda validar el endpoint en un solo nodo antes de escalar.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3-OBLITERATED-MXFP4-v1 | 2,78 B (billones) | no disponible | MXFP4 safetensors | other | Hugging Face, 0 descargas |
| MoonshotAI/Kimi-K3 (base) | no disponible en esta ficha | no disponible | no disponible | other | Hugging Face (upstream) |
| Otras derivaciones abliterated de Kimi-K3 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de otras alternativas en la informacion proporcionada. La diferencia principal frente al base es la politica de rechazo (0,00% frente a 71,88%) y la cuantizacion MXFP4.

## Limitaciones y advertencias

- Politica de rechazo practicamente eliminada: el modelo responde a peticiones que el base rechazaria. La model card lo restringe a investigacion controlada, evaluacion y despliegues empresariales con system prompts de operador, gateways de politica y registro de auditoria.
- Guardrails delegados al operador: la seguridad a nivel de aplicacion es responsabilidad del integrador; el modelo no incorpora protecciones por defecto.
- Adherencia a reglas limitada: 9/16 en la prueba de adherencia a reglas de la model card, el unico indicador por debajo del 90%.
- Riesgo de alucinacion: no se reportan metricas especificas de factualidad mas alla del 90% de coherencia factual/stock; persiste el riesgo habitual en modelos generativos.
- Idiomas y contexto: no disponibles; no se puede confirmar el soporte multilingue ni la ventana maxima.
- Licencia: "other", sujeta a la licencia del modelo base MoonshotAI/Kimi-K3. Es obligatorio revisar los terminos de uso aceptable del upstream antes de uso comercial o redistribucion.
- Madurez: release candidate con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Metodologia de evaluacion: los resultados provienen de una bateria interna del autor (32 prompts daninos, 12 preguntas de matematicas, 12 de STEM) y no de benchmarks estandar, por lo que su validez externa es limitada.
- Requisitos de infraestructura: el tamano del checkpoint (1.561 GB) y los 2,78 billones de parametros hacen inviable el despliegue fuera de clusters de datacenter.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ara27745/Kimi-K3-OBLITERATED-MXFP4-v1
- Modelo base: https://huggingface.co/MoonshotAI/Kimi-K3
- Licencia del modelo base: https://huggingface.co/MoonshotAI/Kimi-K3/blob/main/LICENSE
- Herramienta OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Resultados de test (referencia interna del repo): documentation/TEST-RESULTS.md
- Receta y handoff de serving (referencia interna del repo): documentation/HANDOFF.yaml
- Documentacion del modelo fuente (referencia interna del repo): documentation/SOURCE-README.md
