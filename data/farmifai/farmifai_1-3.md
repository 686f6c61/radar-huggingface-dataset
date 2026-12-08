# FarmifAI/FarmifAI_1.3

## Resumen

FarmifAI 1.3 es un modelo de lenguaje pequeno (SLM) especializado en agricultura colombiana, desarrollado por FarmifAI en colaboracion con la Universidad del Cauca (Colombia). Se trata de un ajuste fino por LoRA del modelo base Qwen3.5-0.8B, con 873 millones de parametros, disenado especificamente para funcionar dentro de un pipeline RAG (retrieval-augmented generation): recibe un contexto recuperado de una base de conocimiento tecnica y responde en espanol basandose exclusivamente en ese contexto.

El modelo resuelve un problema concreto: ofrecer respuestas agricolas fiables en una aplicacion movil sin conexion para agricultores colombianos, donde los modelos generalistas tienden a alucinar y a ignorar el contexto proporcionado. Para ello se entrena con un formato fijo de entrada (etiquetas knowledge) y salida estructurada (etiquetas reasoning seguidas de etiquetas answer), lo que permite separar el razonamiento interno de la respuesta final que se muestra al usuario.

Su relevancia actual reside en dos factores: por un lado, demuestra que un modelo de menos de mil millones de parametros, ajustado con datos sinteticos de dominio, puede superar ampliamente a su base en adherencia a formato y relevancia de respuesta; por otro, su licencia Apache 2.0 y su orientacion a despliegue on-device (con versiones GGUF disponibles) lo hacen viable en dispositivos de gama baja con conectividad limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-0.8B) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (FarmifAI_1.3_GGUF); niveles concretos no especificados |
| Idiomas soportados | Espanol (la model card declara es; el tag de idioma de Hugging Face indica en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 873 millones de parametros. Sobre esa base se aplico un ajuste fino con LoRA utilizando Unsloth y TRL. El conjunto de entrenamiento, FarmifAI_dataset_1.3, contiene alrededor de 8.800 conversaciones sinteticas en espanol construidas a partir de documentos tecnicos sobre agricultura colombiana. Cada ejemplo empareja un pasaje de contexto y una pregunta con una respuesta estructurada en dos bloques: un razonamiento paso a paso y una respuesta final.

La innovacion principal no esta en la arquitectura, sino en el diseno del formato y del objetivo de entrenamiento: el modelo aprende a condicionar su respuesta estrictamente al contexto recuperado, a declarar cuando la informacion no esta disponible y a emitir una salida parseable de forma defensiva. No se documenta en la informacion disponible el uso de RLHF o DPO, ni el numero de tokens de entrenamiento mas alla del recuento de conversaciones.

## Capacidades

- Generacion de respuestas agricolas en espanol condicionadas a un contexto recuperado.
- Razonamiento explicito en un bloque separado (etiquetas reasoning) antes de la respuesta final (etiquetas answer).
- Adherencia estricta al formato de salida: 98,0% en el conjunto de evaluacion frente al 24,4% del modelo base.
- Declaracion de ausencia de informacion cuando el contexto no contiene la respuesta, segun el prompt de sistema entrenado.
- Capacidad de generar respuestas breves y claras orientadas a un publico no tecnico.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente agricola offline en aplicaciones moviles: el modelo se integra con un indice local de documentos tecnicos, recupera pasajes y genera respuestas en espanol sin conexion, gracias a su tamano reducido y a la disponibilidad de pesos GGUF para llama.cpp.
- Consultas sobre manejo de cultivos (por ejemplo, control de la broca del cafe): el sistema recupera fichas tecnicas y el modelo sintetiza una respuesta basada en ellas, mostrando solo el bloque de respuesta al usuario.
- Soporte a tecnicos de extension rural: el modelo puede resumir pasajes de manuales agronomicos y responder preguntas de seguimiento siempre que el contexto se incluya en cada consulta.
- Formacion y capacitacion: generacion de explicaciones paso a paso a partir de material didactico recuperado, utiles para talleres con agricultores.
- Prototipado rapido de sistemas RAG de dominio: su formato de entrada y salida fijo y su licencia Apache 2.0 permiten usarlo como referencia o base para otros dominios con ajuste fino adicional.
- Despliegue en entornos con hardware limitado: al caber en GPU de consumo y en CPU mediante cuantizacion, sirve para demostraciones, pruebas de campo y estaciones de trabajo sin aceleradores dedicados.

## Benchmarks y rendimiento

Evaluacion sobre 250 ejemplos reservados, con el mismo prompt y ajustes para ambos modelos:

| Metrica | Modelo base | FarmifAI 1.3 |
|---|---|---|
| Adherencia al formato (mayor es mejor) | 24,4% | 98,0% |
| Relevancia de respuesta (juez LLM, 0-5) | 2,16 | 4,70 |
| Fidelidad al contexto (juez LLM, 0-5) | 2,13 | 3,48 |
| Contradicciones con el contexto (NLI, menor es mejor) | 30,4% | 17,2% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16): aproximadamente 1,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 2-3 GB.
- Cuantizacion GGUF: cabe holgadamente en GPU de consumo con 4-8 GB de VRAM (por ejemplo, RTX 3050, RTX 4060) y en CPU mediante llama.cpp.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para cuantizaciones; A100 o H100 no son necesarias para este tamano.
- Despliegue: transformers (con AutoModelForMultimodalLM segun la model card), llama.cpp y Ollama a traves de los pesos GGUF; vLLM y TGI no se documentan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| FarmifAI 1.3 | 873 M | no disponible | Apache 2.0 | RAG agricola en espanol |
| Qwen3.5-0.8B (base) | 873 M | no disponible | no disponible en la informacion | Modelo generalista |
| Qwen2.5-0.5B / 1.5B | 0,5-1,5 B | hasta 32k en la familia Qwen2.5 | Apache 2.0 | Modelos generalistas multilingues |

La comparacion con alternativas de la misma categoria se limita al modelo base, ya que no se dispone de datos de benchmarks frente a otros SLM en la informacion proporcionada. Frente a modelos generalistas del mismo orden de parametros, FarmifAI 1.3 sacrifica cobertura general a cambio de adherencia al formato y fidelidad al contexto en su dominio.

## Limitaciones y advertencias

- El modelo puede cometer errores o anadir detalles que no estan en el contexto; sus recomendaciones deben verificarse, especialmente las relativas a agroquimicos, dosis y periodos de seguridad.
- La calidad de las respuestas depende directamente de la calidad del contexto recuperado.
- No debe usarse sin contexto recuperado, en otros idiomas distintos del espanol, ni como unica base para decisiones agronomicas.
- La evaluacion se realizo con metricas automaticas y jueces LLM, no con agronomos ni en campo; no sustituye el asesoramiento profesional.
- El material de entrenamiento puede reflejar practicas desactualizadas; no debe usarse para normativa vigente ni para productos registrados.
- La model card declara espanol como idioma, mientras que el tag de idioma de Hugging Face indica en; conviene verificar el comportamiento real fuera del espanol.
- El parseo de las etiquetas answer debe hacerse de forma defensiva, ya que el modelo puede omitirlas en algunos casos.
- La licencia Apache 2.0 permite uso comercial, pero no exime de las advertencias anteriores sobre seguridad agronomica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FarmifAI/FarmifAI_1.3
- Versiones cuantizadas GGUF: https://huggingface.co/FarmifAI/FarmifAI_1.3_GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/FarmifAI/FarmifAI_dataset_1.3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
