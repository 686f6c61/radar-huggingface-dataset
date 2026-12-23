# meetara-lab/meetara-gemma4-12b-it-gguf

## Resumen

meeTARA Gemma 4 12B IT (GGUF) es una distribucion cuantizada en formato GGUF del modelo google/gemma-4-12B-it, publicada por meetara-lab. El modelo base es un transformer decoder-only instruction-tuned de aproximadamente 11.907 millones de parametros, disenado para generacion de texto conversacional y tareas de razonamiento. Esta version GGUF esta pensada para inferencia local en entornos offline y con enfoque en privacidad.

La propuesta de meetara-lab es empaquetar el modelo base de Google en un unico archivo cuantizado (Q4_K_M) para facilitar su despliegue en hardware de consumo sin depender de servicios en la nube. El modelo se presenta como parte de la familia meeTARA, un asistente emocionalmente consciente y orientado a la accion, con enfasis en respuestas practicas y manejo seguro de temas sensibles.

Es relevante ahora porque permite ejecutar un modelo de ~12B parametros en local con cuantizacion de 4 bits, manteniendo capacidades de razonamiento multi-paso y conversacion de varios turnos, con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-4-12B-it) |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 7,4 GB |
| Modelo base | google/gemma-4-12B-it |
| Pipeline | text-generation |
| Fecha de creacion | 2026-06-21 |
| Ultima actualizacion | 2026-12-22 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base google/gemma-4-12B-it: un transformer decoder-only con atencion por self-attention estandar, ajustado para instrucciones (instruction-tuned). Los detalles concretos de la arquitectura (numero de capas, dimensiones de atencion, tipo de normalizacion, uso de atencion lineal o ventana deslizante) no estan disponibles en la informacion proporcionada.

Respecto al entrenamiento, la model card no detalla el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La unica informacion disponible es que el modelo base es instruction-tuned y que esta distribucion GGUF no anade entrenamiento adicional: es una cuantizacion del modelo original en formato Q4_K_M para inferencia local. No se documentan innovaciones tecnicas especificas (decodificacion especulativa, attention linear, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a asistencia practica y respuestas orientadas a la accion.
- Razonamiento multi-paso y resolucion de problemas complejos, con profundidad superior a variantes de menor tamano segun la model card.
- Manejo de solicitudes matizadas y de formato largo.
- Estilo de comunicacion adaptativo (claro, conciso, practico).
- Conversaciones multi-turno con contexto conversacional.
- Soporte de temas sensibles con orientacion mas segura (segun la model card).
- Capacidad de function calling / tool calling: no disponible en la informacion proporcionada.
- Capacidad de agentes y razonamiento multi-paso autonomo: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades de vision, audio o thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local offline: el modelo puede ejecutarse en local con llama.cpp u Ollama usando el archivo GGUF Q4_K_M, gestionando conversaciones multi-turno sin enviar datos a servicios externos, lo que encaja con el enfoque de privacidad de meeTARA.
- Apoyo emocional no clinico: la model card lo orienta a conversaciones de estilo apoyo emocional (no clinico), con respuestas practicas y orientacion segura en temas sensibles.
- Productividad y guia cotidiana: generacion de respuestas orientadas a la accion para tareas diarias, listas de pasos y recomendaciones practicas.
- Preguntas y respuestas complejas multi-paso: el modelo base de ~12B con instruction tuning permite resolver tareas de razonamiento encadenado en local, adecuado para entornos sin acceso a API.
- Prototipado de asistentes conversacionales: al ser un GGUF compatible con endpoints y con pipeline text-generation, sirve para integrar en prototipos de chatbots o asistentes personales en desarrollo.
- Evaluacion de modelos en hardware de consumo: el tamano de 7,4 GB del repo y la cuantizacion Q4_K_M permiten probar un modelo de ~12B en GPUs consumer o incluso en CPU, util para investigacion y benchmarking local.
- Educacion y demostraciones: su licencia Apache 2.0 y formato abierto facilitan su uso en talleres, cursos y demos de inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 7,4 GB, por lo que se requiere al menos ~8 GB de VRAM para cargarlo completo en GPU; con overhead de contexto y KV cache, se recomienda 10-12 GB de VRAM para uso comodo.
- GPU recomendadas: no hay recomendaciones explicitas en la informacion disponible. Por tamano, GPUs con 12 GB o mas (por ejemplo RTX 3060 12GB, RTX 4070, RTX 4090) pueden ejecutarlo; GPUs de datacenter (A100, H100) lo ejecutan con holgura pero no son necesarias para un modelo de ~12B cuantizado a 4 bits.
- Cabe en consumer GPU: si, en GPUs consumer con al menos 8-12 GB de VRAM; tambien es viable en CPU con suficiente RAM (16 GB o mas) usando llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; la etiqueta endpoints_compatible sugiere compatibilidad con endpoints de inferencia tipo API. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| meetara-gemma4-12b-it-gguf | ~11,9B | no disponible | GGUF (Q4_K_M) | Apache 2.0 | Cuantizacion de google/gemma-4-12B-it, solo ingles |
| google/gemma-4-12B-it | ~11,9B | no disponible | safetensors (base) | Apache 2.0 | Modelo base original, instruction-tuned |
| meetara-medgemma-2-e4b-it-gguf | no disponible | no disponible | GGUF | no disponible | Variante medica de la misma familia meeTARA |
| meetara-embeddinggemma-2-gguf | no disponible | no disponible | GGUF | no disponible | Modelo de embeddings de la familia meeTARA |

La comparativa con alternativas de terceros de la misma categoria (por ejemplo, otros modelos instruction-tuned de ~12B en GGUF) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de un modelo base de Google, hereda los sesgos del modelo original.
- Riesgo de alucinacion: no se cuantifica en la model card; como todo modelo de lenguaje, puede generar informacion incorrecta, especialmente en tareas factuales.
- Limitaciones de contexto e idioma: solo se declara soporte de ingles; la longitud de contexto no esta disponible, lo que impide evaluar su idoneidad para documentos largos.
- Restricciones de licencia: Apache 2.0, lo que permite uso comercial y modificacion con atribucion; no obstante, la model card advierte que el modelo no sustituye asesoramiento medico, legal, financiero ni de emergencia profesional.
- Caveats para produccion: la model card indica que en situaciones de alto riesgo se debe escalar a profesionales cualificados. Al ser una cuantizacion Q4_K_M, puede haber perdida de calidad respecto al modelo base en precision completa. La distribucion es de un tercero (meetara-lab) y no de Google, por lo que la calidad del empaquetado no esta auditada por el autor original.
- Solo se publica un archivo GGUF (Q4_K_M); no hay otras cuantizaciones (Q5, Q8, FP16) disponibles en este repositorio.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/meetara-lab/meetara-gemma4-12b-it-gguf
- Modelo base en Hugging Face: https://huggingface.co/google/gemma-4-12B-it
- Busqueda de modelos Gemma: https://huggingface.co/models?search=gemma
- meeTARA MedGemma 2: https://huggingface.co/meetara-lab/meetara-medgemma-2-e4b-it-gguf
- meeTARA EmbeddingGemma 2: https://huggingface.co/meetara-lab/meetara-embeddinggemma-2-gguf
- meeTARA EmbeddingGemma for Biomedicine: https://huggingface.co/meetara-lab/meetara-embeddinggemma-biomed-gguf
- Repositorio de la aplicacion meeTARA: https://github.com/rbasina/meetara
- meeTARA Space: https://huggingface.co/spaces/meetara-lab/meetara
