# hletrd/Qwen3-4B-Instruct-2507-Uncensored-GGUF

## Resumen

El modelo `hletrd/Qwen3-4B-Instruct-2507-Uncensored-GGUF` es una cuantización en formato GGUF del modelo Qwen3-4B-Instruct-2507 de Alibaba, publicada por el usuario hletrd. Se trata de una versión "abliterated" (sin alineamiento de rechazo) del modelo base, pensada para ejecución local mediante llama.cpp y otros motores compatibles con GGUF. Resuelve la necesidad de disponer de un modelo de 4.000 millones de parámetros con contexto largo y comportamiento sin filtros de contenido, utilizable en entornos con recursos de GPU limitados.

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Instruct-2507, con 4.022.468.096 parámetros totales y una ventana de contexto que, según el modelo base, alcanza los 262.144 tokens nativos (extensible hasta 1.010.000 en el modelo original). La publicación incluye múltiples cuantizaciones con método imatrix, lo que permite ajustar el equilibrio entre tamaño en disco y calidad de inferencia.

Su relevancia actual radica en la combinación de tres factores: una licencia Apache 2.0 permisiva para uso comercial, un tamaño que cabe en GPUs de consumo (8-24 GB de VRAM según cuantización) y una eliminación del comportamiento de rechazo típico de los modelos alineados. El repositorio ocupa 20.8 GB y acumula más de 16.000 descargas en las dos semanas posteriores a su creación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado a GGUF |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (arquitectura densa, no MoE) |
| Longitud de contexto | 262.144 tokens nativos en el modelo base (extensible a 1.010.000); no confirmada en la ficha GGUF |
| Tipos de cuantizacion | Múltiples variantes GGUF con `imatrix` (el repo ocupa 20.8 GB, lo que sugiere niveles Q2 a Q8) |
| Idiomas soportados | en, zh, ko (según metadatos del Hub) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors también disponible en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3-4B-Instruct-2507 pertenece a la familia Qwen3 de Alibaba, con arquitectura transformer densa estándar, atención completa con mecanismos modernos de normalización (RMSNorm) y embeddings rotatorios. La variante de este repositorio es una "abliteration" aplicada sobre el checkpoint Instruct-2507, una técnica que modifica selectivamente las direcciones de activación asociadas a comportamientos de rechazo, eliminando o reduciendo la tendencia a declinar peticiones.

El proceso de cuantización emplea matrices de importancia (`imatrix`) calculadas sobre un corpus de calibración, lo que mejora la preservación de calidad en bits bajos respecto a la cuantización uniforme. No se dispone en la información proporcionada de detalles sobre el dataset de calibración ni sobre si la abliteration se aplicó antes o después de la cuantización. El modelo base se entrenó originalmente con datos multilingües predominantemente en inglés y chino, más coreano, e incluyó fases de ajuste instruccional (SFT) y preferencias, cuya metodología específica no está detallada en esta ficha.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y coreano.
- Razonamiento general y seguimiento de instrucciones heredado del modelo Instruct-2507.
- Generación de código en múltiples lenguajes (capacidad estándar de Qwen3-4B).
- Matemáticas y razonamiento cuantitativo básico.
- Respuestas sin filtros de rechazo en temas sensibles, gracias a la abliteration.
- Compatible con `endpoints_compatible` y pipelines conversacionales del Hub.
- No dispone de visión, audio ni otras modalidades no textuales.
- No se documenta en la información disponible la presencia de nodos tool calling específicos, funciones de agente o modo "thinking" confirmado para esta variante.

## Casos de uso

- Ejecución local en estaciones de trabajo: gracias a sus cuantizaciones GGUF ligeras, puede correr en GPUs de consumo mediante llama.cpp u Ollama, sirviendo como asistente conversacional offline sin dependencias de red.
- Generación de código en entornos aislados (air-gapped): el modelo base Qwen3-4B-Instruct-2507 tiene buen rendimiento en generación de código, por lo que esta variante puede usarse como autocompletador local en IDEs o pipelines de scripts sin internet.
- Investigación sobre alineamiento y seguridad: la versión abliterated permite estudiar cómo cambia el comportamiento (distribución de rechazos, tasas de alucinación) respecto al modelo original, útil en trabajos académicos sobre seguridad en LLMs.
- Asistente de escritura creativa sin restricciones: autores que necesitan explorar narrativas o diálogos sin que el modelo decline contenidos con temáticas adultas o violentas.
- Prototipado rápido de asistentes multilingües en inglés, chino y coreano: la ventana de contexto larga (262.144 tokens en el modelo base) permite manejar documentos extensos, contratos o transcripciones largas en esas lenguas.
- Escenarios de análisis de documentos sensibles en local: combinación de contexto largo y ejecución local reduce riesgo de fuga de datos frente a APIs en la nube.
- Evaluación de técnicas de cuantización: el repositorio con múltiples niveles GGUF permite comparar calidad y tamaño como referencia empírica para equipos de infraestructura.
- Generación de datos sintéticos sin filtros para entrenamiento o investigación: útil cuando se requiere volumen sin sesgos de rechazo, sujeto a las advertencias de calidad y sesgos del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en GGUF Q4_K_M: aproximadamente 3-4 GB de pesos más overhead de contexto (puede requerir 4-6 GB con contexto moderado).
- VRAM en Q8_0: aproximadamente 4,5-5 GB de pesos; añadir KV cache según la ventana de contexto usada.
- GPU recomendadas: cualquier GPU con 8 GB o más funciona con comodidad; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100, H100. En GPUs de 6 GB es viable en cuantizaciones Q3/Q4 con contexto reducido.
- Cabe en GPUs de consumo: sí, habitualmente en cualquier tarjeta con 8 GB o más usando Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (también con soporte GGUF experimental), TGI (si soporta el formato), y el pipeline de text-generation del Hub.
- Latencia y throughput: no disponibles en la información proporcionada; en una RTX 4090 con Q4_K_M suele esperarse del orden de decenas de tokens por segundo de forma orientativa, aunque este dato no está confirmado por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| hletrd/Qwen3-4B-Instruct-2507-Uncensored-GGUF | 4.022 M | 262.144 (modelo base) | Apache 2.0 | Variante abliterated en GGUF, sin benchmarks publicados |
| Qwen/Qwen3-4B-Instruct-2507 | 4.022 M | 262.144 extensible | Apache 2.0 | Modelo base oficial, con filtros de alineamiento |
| Llama-3.2-3B-Instruct (Meta) | ~3.200 M | 128.000 | Llama Community License | Alternativa comparable en tamaño, licencia más restrictiva |
| Gemma-2-2B-it (Google) | ~2.600 M | 8.000 | Gemma Terms | Menor contexto y licencia más restrictiva |

No se dispone de resultados de benchmarks públicos de esta variante que permitan comparar rendimiento frente a los anteriores.

## Limitaciones y advertencias

- La abliteration reduce la capacidad del modelo para rechazar peticiones peligrosas, lo que implica mayor riesgo de generar contenido inapropiado o ilegal si no se acompaña de filtros externos.
- Riesgo de alucinación estándar de los LLM de 4B: no debe usarse como fuente fiable en dominios legales, médicos o financieros sin verificación.
- Idiomas oficiales: inglés, chino y coreano. En castellano el rendimiento puede degradarse respecto al modelo base sin garantía de calidad.
- Licencia Apache 2.0: permite uso comercial y modificación, pero debe cumplirse con la atribución y conservar la cabecera de licencia.
- El repositorio está marcado como `gated` en el Hub: requiere aceptar condiciones en Hugging Face antes de descargarlo, lo cual no impide el uso, pero condiciona la distribución automática.
- La cuantización introduce pérdida de calidad proporcional a los bits; conviene validar cada nivel en tareas reales antes de ponerlo en producción.
- No se ha documentado el proceso de abliteration ni su tasa de degradación en otros benchmarks; úsese con cautela en tareas sensibles a la precisión.
- El tamaño del repo (20.8 GB) refleja múltiples variantes GGUF; conviene descargar solo el archivo de cuantización deseado para no saturar el espacio local.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Paper referenciado (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Colección Qwen3: https://huggingface.co/collections/Qwen/qwen3-6467bf46e6a48611a20e9dd9
