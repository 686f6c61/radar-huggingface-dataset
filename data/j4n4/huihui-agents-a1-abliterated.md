# j4n4/Huihui-Agents-A1-abliterated

## Resumen

Huihui-Agents-A1-abliterated es una variante "abliterated" (sin mecanismos de rechazo) del modelo InternScience/Agents-A1, un modelo de lenguaje y vision de tipo Mixture of Experts (MoE) orientado a tareas agénticas. Lo publica el usuario j4n4 en Hugging Face, aunque el trabajo de abliteración original corresponde al proyecto huihui-ai. El modelo base, Agents-A1, esta disenado para razonamiento multi-paso, uso de herramientas y comprension de imagenes junto con texto.

La relevancia de esta ficha radica en que combina tres caracteristicas poco habituales en un mismo artefacto: arquitectura MoE de gran escala (35.107 millones de parametros totales), capacidades de vision-lenguaje (pipeline image-text-to-text) y una supresion deliberada de las capas de rechazo mediante la tecnica de abliteration. El resultado es un modelo que responde sin filtros de seguridad, lo que lo hace atractivo para investigacion sobre alineamiento y peligroso para despliegues en produccion sin supervision.

El repo ocupa 70,2 GB en safetensors, lo que sugiere pesos en precision alta (probablemente BF16) para los 35.000 millones de parametros. La licencia declarada es Apache 2.0, aunque las advertencias de la model card recomiendan explicitamente limitar su uso a entornos de investigacion y pruebas controladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con capacidades de vision-lenguaje (vlm) |
| Parametros totales | 35.107.181.936 (aproximadamente 35,1 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el repo contiene safetensors en precision nativa) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en InternScience/Agents-A1, una arquitectura MoE con modulo de vision que procesa entradas image-text-to-text. La etiqueta `qwen3_5_moe` en los metadatos de Hugging Face sugiere que la implementacion reutiliza componentes o convenciones de la familia Qwen 3.5 MoE, aunque no se dispone de detalles oficiales sobre el numero de expertos, el tamano de cada experto ni la politica de enrutamiento.

El proceso de abliteration consiste en identificar las direcciones de activacion asociadas a la negativa a responder y proyectarlas fuera de los pesos del modelo, de modo que el modelo pierde la capacidad de rechazar peticiones. La model card describe esta implementacion como "cruda" y de prueba de concepto, realizada sin TransformerLens, usando la libreria remove-refusals-with-transformers. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento multi-paso y planificacion de tareas agénticas.
- Comprension de imagenes combinadas con texto (image-text-to-text).
- Soporte declarado de tool calling y function calling mediante la etiqueta `agentic`.
- Capacidades multilingues: no confirmadas en la informacion disponible.
- Modo "uncensored": ausencia de rechazos ante peticiones que el modelo base rechazaria.
- No se documentan capacidades de audio ni de thinking mode explicito.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la abliteration afecta a la distribucion de respuestas y a las tasas de rechazo, comparandolo con el modelo base sin modificar.
- Evaluacion de robustez de filtros: util para construir conjuntos de pruebas adversarios y medir la eficacia de capas de moderacion externas sobre un modelo sin salvaguardas internas.
- Red teaming controlado: sirve para generar respuestas que un modelo alineado bloquearia, dentro de entornos de laboratorio con supervision humana.
- Prototipado de agentes con vision: al conservar las capacidades agénticas y de vision del modelo base, puede usarse en entornos de prueba para validar pipelines de razonamiento multi-paso con imagenes.
- Analisis de sesgos: permite examinar que sesgos emergen cuando se eliminan los rechazos, comparando las salidas con las del modelo original.
- Docencia y formacion tecnica: util como ejemplo practico de que es la abliteration y como se implementa sobre un MoE con vision, siempre en entornos cerrados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 70 GB solo para pesos, mas overhead de activaciones y cache KV, por lo que se recomienda al menos 80 GB.
- GPU recomendadas para precision nativa: A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- En consumer GPU no cabe en precision completa; seria necesaria cuantizacion (no documentada en el repo) para intentar desplegarlo en RTX 4090 (24 GB) o similares, con perdida de calidad no evaluada.
- Opciones de despliegue: transformers (libreria declarada), y potencialmente vLLM o TGI si soportan la arquitectura MoE subyacente; llama.cpp y Ollama requeririan conversion a GGUF no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Vision | Licencia | Estado de seguridad |
|---|---|---|---|---|---|
| Huihui-Agents-A1-abliterated | 35,1 mil millones | no disponible | Si | Apache 2.0 | Sin rechazos (abliterated) |
| InternScience/Agents-A1 (base) | 35,1 mil millones | no disponible | Si | no disponible | Alineado estandar |
| Alternativas MoE con vision de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte explicitamente del riesgo de generar contenido sensible, controvertido o inapropiado al haberse reducido la filtracion de seguridad.
- No es adecuado para audiencias publicas, menores ni aplicaciones que exijan alta seguridad.
- La abliteration es una implementacion "cruda" de prueba de concepto; puede degradar capacidades generales del modelo base de forma no medida.
- Riesgo elevado de alucinacion y de respuestas daninas sin moderacion externa.
- El autor declina toda responsabilidad legal o etica sobre el uso; el usuario asume la responsabilidad total.
- Licencia Apache 2.0 permite uso comercial, pero las advertencias desaconsejan produccion y aplicaciones publicas.
- No hay informacion sobre idiomas soportados ni longitud de contexto, lo que impide garantizar comportamiento multilingue o en contextos largos.
- El repo no incluye cuantizaciones, lo que limita el despliegue en hardware modesto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j4n4/Huihui-Agents-A1-abliterated
- Modelo base: https://huggingface.co/InternScience/Agents-A1
- Repositorio de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- Proyecto huihui-ai: https://ko-fi.com/huihuiai
