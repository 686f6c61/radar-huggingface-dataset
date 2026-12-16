# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF

## Resumen

Spark-X2.5-4B-Abliterixed-GGUF es una derivación comunitaria no oficial del modelo XHToken/Spark-X2.5-4B, publicada por GCSA-AiLab en formato GGUF para su uso con llama.cpp. El modelo base tiene 4.112.079.360 parámetros (aproximadamente 4,1 mil millones) y está orientado a generación de texto conversacional. La variante "Abliterixed" procede de la familia experimental Abliterix v24 trial 3, que aplica modificaciones experimentales sobre el comportamiento de rechazo del modelo.

El repositorio se distribuye como una colección GGUF con tres precisiones (Q4_K_M, Q6_K y Q8_0), cada una en un repositorio dedicado para evitar descargas innecesarias. El tamaño total del repositorio es de 10,4 GB. La licencia es Apache-2.0, heredada del modelo upstream.

Su relevancia radica en ofrecer una versión cuantizada y ejecutable localmente de un modelo de 4B parámetros, con soporte de llama.cpp y compatibilidad con endpoints, lo que facilita el despliegue en hardware de consumo. No obstante, al tratarse de una derivación experimental con alteraciones en el comportamiento de rechazo, requiere validación cuidadosa antes de su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base XHToken/Spark-X2.5-4B; arquitectura no especificada en la información) |
| Parametros totales | 4.112.079.360 (~4,1B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (2,422 GiB), Q6_K (3,147 GiB), Q8_0 (4,075 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base XHToken/Spark-X2.5-4B en la documentación proporcionada. Los metadatos indican que se trata de un modelo de generación de texto con 4.112.079.360 parámetros, lo que sugiere un transformer denso de aproximadamente 4B, pero no se confirma el tipo exacto de arquitectura, el número de capas, las dimensiones de atención ni la longitud de contexto.

Tampoco se especifican los datos de entrenamiento (número de tokens, composición del dataset) ni si se emplearon técnicas de RLHF o DPO. La única información relevante sobre el proceso es que la variante "Abliterixed" procede de la familia Abliterix v24 trial 3, que implica modificaciones experimentales sobre el comportamiento de rechazo del modelo. La cuantización a GGUF se ha realizado en tres precisiones (Q4_K_M, Q6_K y Q8_0), presumiblemente mediante las herramientas estándar de llama.cpp.

## Capacidades

- Generación de texto conversacional en formato multi-turno (pipeline text-generation, etiqueta conversational).
- Compatibilidad con llama.cpp y endpoints compatibles, lo que permite integración en servidores de inferencia locales.
- Capacidades de razonamiento, código y matemáticas: no confirmadas en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el modelo card incluye documentación en inglés, chino simplificado y tradicional, japonés, coreano, francés y portugués, pero esto se refiere a la documentación del repositorio, no a los idiomas del modelo).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Modificación experimental del comportamiento de rechazo (abliteration): el modelo puede responder a solicitudes que el modelo base rechazaría, lo que constituye una capacidad diferencial pero también un riesgo.

## Casos de uso

- Asistente conversacional local en hardware de consumo: con la cuantización Q4_K_M (2,422 GiB), el modelo puede ejecutarse en GPUs con 4-6 GB de VRAM o incluso en CPU, lo que lo hace adecuado para prototipos de chatbots personales y pruebas de concepto sin infraestructura en la nube.
- Generación de texto en aplicaciones de escritorio: al ser compatible con llama.cpp, puede integrarse en aplicaciones nativas (por ejemplo, mediante bindings de llama.cpp) para generar texto sin conexión a internet.
- Investigación sobre comportamiento de rechazo y seguridad: la variante Abliterix permite estudiar cómo las modificaciones experimentales afectan a las respuestas del modelo, siendo útil en investigación académica sobre alineamiento y salvaguardas.
- Evaluación comparativa de cuantizaciones: al ofrecer tres precisiones (Q4_K_M, Q6_K, Q8_0), permite medir el impacto de la cuantización en la calidad de las respuestas y en el rendimiento para un modelo de 4B.
- Prototipado de pipelines de generación de texto: con soporte de endpoints compatibles, puede desplegarse en servidores locales (por ejemplo, con llama.cpp server) para integrarse en pipelines de procesamiento de texto por lotes.
- Educación y experimentación con modelos open source: su licencia Apache-2.0 y su tamaño reducido lo hacen adecuado para entornos docentes donde se enseña a desplegar y cuantizar modelos de lenguaje.
- Generación de contenido creativo sin restricciones de rechazo: en escenarios donde el comportamiento de rechazo del modelo base resulta limitante (por ejemplo, ficción con temas sensibles), la variante ablitterada puede ser preferida, siempre con las advertencias legales y éticas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia:
  - Q4_K_M (2,422 GiB): aproximadamente 3-4 GB de VRAM, incluyendo overhead de contexto y KV cache.
  - Q6_K (3,147 GiB): aproximadamente 4-5 GB de VRAM.
  - Q8_0 (4,075 GiB): aproximadamente 5-6 GB de VRAM.
- GPU recomendadas: no se especifican en la información. Por tamaño, cualquier GPU con 6 GB o más de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4070) debería poder ejecutar las tres cuantizaciones; las GPUs de datacenter (A100, H100) son innecesarias para un modelo de 4B.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs con 6 GB o más de VRAM. La cuantización Q4_K_M podría ejecutarse en GPUs de 4 GB en condiciones ajustadas.
- Opciones de despliegue: llama.cpp (librería principal), servidor llama.cpp, Ollama (si se empaqueta el GGUF), y cualquier runtime compatible con GGUF. No se menciona soporte de vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. A continuación se ofrece una comparación estructural con alternativas de tamaño similar, basada únicamente en datos conocidos de sus fichas públicas (no en la información de esta búsqueda):

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-GGUF | ~4,1B | no disponible | Apache-2.0 | GGUF | Derivación comunitaria con abliteration experimental |
| XHToken/Spark-X2.5-4B (base) | ~4,1B | no disponible | Apache-2.0 | no disponible | Modelo original sin modificación de rechazo |
| Alternativas de ~4B (por ejemplo, Qwen2.5-3B, Llama-3.2-3B) | ~3-4B | 32K-128K (según modelo) | Apache-2.0 / Llama license | GGUF, safetensors | Modelos oficiales con benchmarks publicados |

La comparación con alternativas oficiales no puede realizarse con rigor porque no hay benchmarks publicados para este modelo ni datos de contexto. Se recomienda consultar la ficha del modelo base XHToken/Spark-X2.5-4B para obtener especificaciones más completas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser una derivación de un modelo base desconocido, los sesgos del modelo original se heredan y no se documentan.
- Riesgo de alucinación: no cuantificado; como todo modelo de 4B, es probable que presente alucinaciones en tareas de conocimiento factual, pero no hay datos que lo confirmen.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible, lo que impide evaluar su idoneidad para tareas de contexto largo. Los idiomas soportados no están documentados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte de que las modificaciones experimentales del comportamiento de rechazo pueden alterar las salvaguardas y que el usuario debe validar las salidas y las medidas de seguridad antes de su uso, cumpliendo la legislación aplicable y los términos upstream.
- Caveat importante para producción: la variante "Abliterixed" modifica el comportamiento de rechazo del modelo, lo que puede hacer que genere contenido que el modelo base rechazaría. Esto implica riesgos legales y de seguridad en aplicaciones orientadas al público. No se recomienda su uso en producción sin una evaluación de seguridad exhaustiva.
- El modelo es una derivación comunitaria no oficial; no hay garantía de soporte, mantenimiento ni de que las cuantizaciones hayan sido validadas por el autor original.
- No se dispone de documentación sobre el proceso de cuantización ni de evaluación de la degradación de calidad respecto al modelo base.

## Enlaces

- Repositorio principal (colección GGUF): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF
- Repositorio Q4_K_M: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q4_K_M
- Repositorio Q6_K: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q6_K
- Repositorio Q8_0: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q8_0
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Licencia Apache-2.0 del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/LICENSE
- Colección multi-preciisión anterior: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-oMLX
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF/blob/main/docs/en.md
- Documentación técnica en inglés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF/blob/main/docs/technical-en.md
- Documentación técnica en chino simplificado: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF/blob/main/docs/technical-zh-CN.md
