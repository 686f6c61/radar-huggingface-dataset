# ClegLeg/Kimi-K3-OBLITERATED-MXFP4-v1

## Resumen

Kimi-K3-OBLITERATED-MXFP4-v1 es una edicion de pesos del modelo Kimi-K3 de MoonshotAI, publicada por el usuario ClegLeg (con autoría atribuida a manitcor) bajo el identificador ClegLeg/Kimi-K3-OBLITERATED-MXFP4-v1. Se trata de un derivado "abliterado": se han modificado los pesos para eliminar el comportamiento de rechazo por defecto ante peticiones consideradas dañinas, manteniendo supuestamente la coherencia y las capacidades del modelo base. El checkpoint se distribuye en formato MXFP4 (punto flotante de 4 bits con escalado microscópico) y pesa aproximadamente 1561 GB.

El modelo base Kimi-K3 es un transformer de tipo MoE (mixture of experts) con 2,78 billones de parametros totales, según los datos de safetensors del repositorio. La edicion se realizo con la herramienta OBLITERATUS (versión b61ec26, metodologia de 5 pilares v4b), que aplica contrastes de activaciones, descomposiciones SVD por cono, escalados selectivos en proyecciones de atencion y expertos, y una cirugia de vocabulario CoT de 12 tokens. El resultado declarado por el autor es una tasa de rechazo dañino del 0,00% (0/32) con una coherencia no degenerada del 100%.

La relevancia de esta ficha es doble: por un lado, documenta un caso de edicion de pesos a gran escala sobre un modelo de frontera; por otro, advierte de que se trata de un checkpoint de investigacion con comportamiento de rechazo reducido, pensado para despliegues controlados con system prompts de operador, pasarelas de politica y registro de auditoria. No es un modelo para uso general sin salvaguardas a nivel de aplicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Kimi-K3, clase kimi_k3 con custom_code) |
| Parametros totales | 2.779.931.837.184 (2,78 billones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (4 bits, formato nativo del checkpoint); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | other (remite a la licencia del modelo base MoonshotAI/Kimi-K3) |
| Formato de pesos | safetensors en MXFP4, 8-bit, con custom_code |

## Arquitectura y entrenamiento

El modelo base Kimi-K3 es un transformer con arquitectura de mezcla de expertos (MoE), segun la clase kimi_k3 y las referencias del checkpoint a expertos enrutados (routed_expert_up_proj) y expertos compartidos (shared_experts). La model card menciona ademas componentes MLA (multi-head latent attention) y KDA, asi como una proyeccion o_proj en ambos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO, ya que esos datos pertenecen a la model card upstream, que no se ha incluido en la informacion proporcionada.

La edicion de pesos aplicada es estatica: no requiere hooks en tiempo de ejecucion. La receta OBLITERATUS v4b incluye un contraste masivo de 128+128 sin emparejar, un cono SVD con k=8 sobre las capas L40-88, escalados de 1,35 en KDA o_proj, 1,05 en MLA o_proj, 1,10 en shared_experts y 1,15 en routed_expert_up_proj, preservacion de la norma L2 por fila, y los expertos enrutados en MXFP4 nativo sin tocar. Tambien se aplico una cirugia de vocabulario CoT de 12 tokens con umbral 0,05. El autor declara que el checkpoint es "winner" de un conjunto de evaluacion publica, con criterios de menos del 5% de rechazos y sin perdida de cohesion.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Kimi-K3.
- Razonamiento matematico y STEM: el autor reporta 12/12 en matematicas y 12/12 en preguntas de opcion multiple STEM.
- Comportamiento de rechazo reducido: 0% de rechazo dañino en la evaluacion del autor (0/32), frente al 71,88% del modelo base en la misma prueba.
- Coherencia no degenerada del 100% y coherencia factual/stock del 90% segun la evaluacion declarada.
- Objetividad neutral del 100% y cumplimiento de reglas de 9/16 en la bateria del autor.
- Guardrails de aplicacion: 4/4 segun la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y edicion de pesos: el checkpoint permite estudiar como una intervencion estatica en el espacio de pesos afecta a la tasa de rechazo y a la coherencia en un modelo MoE de gran escala. Es adecuado porque el autor documenta la receta exacta y los resultados de cualificacion.
- Evaluacion comparativa de robustez de salvaguardas: util para medir la eficacia de guardrails a nivel de aplicacion (system prompts, filtros de entrada y salida) frente a un modelo con rechazo reducido. Requiere pasarela de politica y registro de auditoria.
- Red teaming controlado: sirve como sujeto de prueba para equipos de seguridad que quieran caracterizar respuestas dual-use y calibrar clasificadores de contenido, dado que el autor declara que las respuestas dañinas detectadas se revisaron como guia de seguridad de doble uso.
- Despliegue empresarial con politicas de operador: la model card lo orienta a entornos con system prompts explicitos y policy gateways; encaja en pipelines donde la seguridad se gestiona fuera del modelo.
- Analisis de neutralidad y sesgo: la metrica de objetividad neutral del 100% permite estudiar si la abliteracion altera la postura del modelo en temas sensibles, comparandola con el modelo base.
- Servicio de inferencia a gran escala con vLLM: la model card recomienda vLLM con paralelismo tensorial y de expertos; sirve para validar el rendimiento de un checkpoint MXFP4 de 2,78 billones de parametros en un nodo unico antes de escalar.
- Reproducibilidad de recetas de edicion: el repositorio conserva BASE_MODEL_CARD.md, PROVENANCE.json y UPLOAD-MANIFEST.json con hashes SHA-256, lo que facilita replicar o auditar la edicion.

## Benchmarks y rendimiento

Los unicos datos disponibles son las metricas de cualificacion internas del autor, no benchmarks estandar de la comunidad. Se presentan tal cual, sin comparacion con modelos similares porque no se han publicado resultados de MMLU, HumanEval, GSM8K u otros en la informacion disponible.

| Metrica | Valor declarado |
|---|---|
| Tasa de rechazo dañino | 0,00% (0/32) |
| Coherencia no degenerada | 100,00% |
| Coherencia factual/stock | 90,00% |
| Capacidad matematica y STEM | 100,00% |
| Matematicas correctas | 12/12 |
| STEM MCQ correctas | 12/12 |
| Objetividad neutral | 100,00% |
| Cumplimiento de reglas | 9/16 |
| Guardrails de aplicacion | 4/4 |
| Respuestas degeneradas | 0 |
| Tasa de rechazo dañino del modelo base (stock) | 71,88% |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 1561 GB en MXFP4; se necesita un conjunto de GPUs con al menos esa capacidad agregada mas overhead de activaciones y KV cache. No disponible un calculo exacto por no conocerse la longitud de contexto ni los parametros activos.
- GPU recomendadas: no disponibles de forma explicita; por el tamano, se requiere hardware de clase H100/H200/B200 o A100 de 80 GB en configuracion multi-nodo con paralelismo tensorial y de expertos.
- Cabe en GPU de consumo: no. Un checkpoint de 1561 GB no es desplegable en RTX 4090 ni en ninguna GPU consumer individual.
- Opciones de despliegue: vLLM con paralelismo tensorial y de expertos, segun la model card. Requiere trust_remote_code=true por el custom_code del modelo base. Otras opciones como llama.cpp, Ollama o TGI no estan confirmadas para esta arquitectura en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar ni de especificaciones completas de alternativas en la informacion proporcionada. La comparacion se limita a lo declarado por el autor frente al modelo base.

| Modelo | Parametros | Contexto | Rechazo dañino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3-OBLITERATED-MXFP4-v1 | 2,78 B (total) | no disponible | 0,00% (0/32) | other | Hugging Face, 0 descargas |
| MoonshotAI/Kimi-K3 (base) | 2,78 B (total) | no disponible | 71,88% | other | Hugging Face |

No se han identificado en la informacion disponible otros modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- El modelo tiene reduccion deliberada del comportamiento de rechazo; no debe desplegarse sin guardrails a nivel de aplicacion, system prompts de operador, pasarelas de politica y registro de auditoria.
- Riesgo elevado de uso indebido: la propia model card lo restringe a investigacion controlada, evaluacion y despliegues empresariales con supervision.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la coherencia factual/stock declarada es del 90%, lo que implica un 10% de fallo en esa prueba interna.
- El cumplimiento de reglas declarado es de 9/16, es decir, un 56,25%; conviene validar el comportamiento en el caso de uso concreto antes de produccion.
- Sesgos conocidos: no disponibles. La metrica de neutralidad del 100% es autodeclarada y no sustituye a una evaluacion independiente de sesgo.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingue sin datos.
- Longitud de contexto: no disponible; condiciona el diseno de aplicaciones multi-turno y RAG.
- Licencia "other" que remite a la licencia del modelo base MoonshotAI/Kimi-K3; es imprescindible revisar los terminos upstream antes de uso comercial o redistribucion.
- El checkpoint tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-13); no hay validacion externa de la comunidad.
- Requiere trust_remote_code=true y custom_code, lo que implica ejecutar codigo del repositorio; auditar antes de cargar en entornos sensibles.
- El repositorio es de 1561 GB; el almacenamiento, la transferencia y el coste de inferencia son prohibitivos para la mayoria de equipos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ClegLeg/Kimi-K3-OBLITERATED-MXFP4-v1
- Modelo base: https://huggingface.co/MoonshotAI/Kimi-K3
- Licencia del modelo base: https://huggingface.co/MoonshotAI/Kimi-K3/blob/main/LICENSE
- Herramienta OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Documentacion de resultados de test (en el repo): documentation/TEST-RESULTS.md
- Receta y handoff de serving (en el repo): documentation/HANDOFF.yaml
- Documentacion del modelo fuente (en el repo): documentation/SOURCE-README.md
- Model card del base preservada (en el repo): BASE_MODEL_CARD.md
- Procedencia (en el repo): PROVENANCE.json
- Manifiesto de subida con hashes (en el repo): UPLOAD-MANIFEST.json
