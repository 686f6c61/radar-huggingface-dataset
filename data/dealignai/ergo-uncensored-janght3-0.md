# dealignai/Ergo-UNCENSORED-JANGHT3.0

## Resumen

Ergo-UNCENSORED-JANGHT3.0 es una versión sin censura (uncensored) del modelo base Amazon-FMR/Ergo, publicada por el usuario dealignai en Hugging Face. Se trata de un modelo de generación de texto con arquitectura MoE (Mixture of Experts) de aproximadamente 119.105 millones de parámetros totales, según los pesos en safetensors, y está etiquetado como compatible con un contexto de hasta 1 millón de tokens. El modelo incorpora innovaciones técnicas como decodificación especulativa (speculative decoding), cuantización MXFP4 y FP8, y técnicas de atención basadas en Trellis y Hadamard, orientadas a hardware Blackwell y DGX-Spark.

La relevancia de esta ficha radica en que combina varias características poco habituales en un mismo artefacto: arquitectura MoE, contexto extremadamente largo, capacidades de razonamiento y tool calling, soporte multilingüe para siete idiomas y un entrenamiento orientado a eliminar restricciones de alineación (uncensored). El acceso está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, que ocupan 419,2 GB en el repositorio.

El modelo se distribuye bajo la licencia amazon-ergo-open-weights-license, derivada del modelo base de Amazon-FMR, y está pensado para text-generation con pipeline transformers. Su tamaño y requisitos de hardware lo sitúan en el segmento de modelos que requieren infraestructura profesional, no en el de consumo doméstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con atención Trellis/Hadamard, según tags |
| Parametros totales | 119.105.849.344 (~119,1 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (según tag "1m-context") |
| Tipos de cuantizacion | MXFP4, FP8 (según tags); pesos en safetensors |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | amazon-ergo-open-weights-license |
| Formato de pesos | safetensors |
| Modelo base | Amazon-FMR/Ergo (quantized) |
| Acceso | Restringido (gated) |
| Tamano del repo | 419,2 GB |

## Arquitectura y entrenamiento

La información disponible indica que el modelo emplea una arquitectura MoE (Mixture of Experts), lo que implica que solo una fracción de los parámetros totales se activa por token, aunque el número exacto de parámetros activos no se especifica. Los tags mencionan técnicas de atención denominadas "trellis" y "hadamard", así como soporte para decodificación especulativa, lo que sugiere optimizaciones orientadas a reducir latencia y mejorar el throughput en inferencia. También se etiqueta compatibilidad con hardware Blackwell y DGX-Spark, lo que apunta a un diseño pensado para GPUs de última generación con soporte para MXFP4 y FP8.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El calificativo "uncensored" indica que se ha realizado algún proceso de dealineación o fine-tuning para reducir los rechazos y restricciones de seguridad del modelo base, pero no se detalla la metodología. El modelo base es Amazon-FMR/Ergo, y esta versión se presenta como una cuantización o adaptación del mismo bajo el identificador JANGHT3.0.

## Capacidades

- Generación de texto conversacional en siete idiomas: inglés, chino, japonés, coreano, alemán, francés y español.
- Razonamiento multi-paso (tag "reasoning") y modo de pensamiento extendido, según la información disponible.
- Generación de código y tareas de ciberseguridad (tags "coding" y "cyber").
- Soporte de tool calling / function calling.
- Capacidades de agente y razonamiento multi-paso.
- Contexto de hasta 1 millón de tokens, adecuado para documentos extensos y conversaciones largas.
- Decodificación especulativa para acelerar la inferencia.
- Comportamiento "uncensored": menor probabilidad de rechazar peticiones por motivos de seguridad, orientado a usos de investigación y red teaming.

## Casos de uso

- Análisis de documentación extensa: con 1M de tokens de contexto, el modelo puede procesar libros completos, expedientes legales o bases de código monolíticas en una sola pasada, sin necesidad de fragmentación.
- Generación de código en producción: el soporte de tool calling permite integrarlo en pipelines de CI/CD para autocompletar, revisar y refactorizar código, así como para generar pruebas automatizadas.
- Agentes autónomos multi-paso: la combinación de razonamiento, tool calling y contexto largo lo hace adecuado para orquestar tareas que requieren múltiples llamadas a herramientas y mantener el estado de la conversación.
- Investigación en seguridad y red teaming: al ser uncensored, sirve para estudiar el comportamiento de modelos sin alineación y evaluar riesgos de seguridad en entornos controlados.
- Atención al cliente multilingüe: cubre siete idiomas y puede gestionar conversaciones multi-turno con contexto largo, útil para soporte técnico especializado.
- Análisis de ciberseguridad: el tag "cyber" sugiere uso en tareas de análisis de vulnerabilidades, generación de informes y asistencia en auditorías, siempre con las cautelas legales correspondientes.
- Traducción y localización: con soporte para en, zh, ja, ko, de, fr y es, puede emplearse en pipelines de traducción técnica con contexto amplio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~119,1 B de parámetros totales, en FP8 se requieren al menos ~119 GB solo para pesos, más overhead de activaciones y KV cache; en MXFP4, aproximadamente ~60 GB para pesos. El contexto de 1M tokens incrementa significativamente la memoria necesaria para la KV cache.
- GPU recomendadas: hardware Blackwell (según tags) y DGX-Spark; para FP8 se requieren GPUs con soporte nativo, como H100 o B200. Para MXFP4, GPUs Blackwell.
- No cabe en GPUs de consumo convencionales (RTX 4090 con 24 GB) sin cuantización agresiva y offloading, y aun así el contexto de 1M tokens es inviable en una sola GPU consumer.
- Opciones de despliegue: transformers (librería declarada); no se confirma soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|
| Ergo-UNCENSORED-JANGHT3.0 | ~119,1 B (MoE) | 1M | amazon-ergo-open-weights-license | Gated |
| Amazon-FMR/Ergo (base) | no disponible | no disponible | amazon-ergo-open-weights-license | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente sobre modelos comparables de la misma categoría (MoE ~119 B con contexto de 1M y variante uncensored) para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Modelo "uncensored": la dealineación reduce los rechazos de seguridad, lo que aumenta el riesgo de generar contenido dañino, sesgado o ilegal; no debe desplegarse en producción sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; al ser un modelo de gran tamaño y sin benchmarks disponibles, la fiabilidad en dominios especializados es incierta.
- Contexto de 1M tokens: aunque se anuncia, no se confirma la calidad de recuperación en ventanas tan largas; el coste computacional y de memoria es elevado.
- Licencia amazon-ergo-open-weights-license: es una licencia "other" que puede imponer restricciones al uso comercial; es necesario revisar los términos completos antes de cualquier despliegue productivo.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad y la distribución.
- Idiomas: aunque soporta siete idiomas, no se especifica la calidad relativa por idioma; el español está incluido, pero sin datos de evaluación.
- Tamaño del repositorio (419,2 GB) y requisitos de hardware profesional limitan su uso a infraestructuras con GPUs de gama alta.
- No se dispone de información sobre sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/dealignai/Ergo-UNCENSORED-JANGHT3.0
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
