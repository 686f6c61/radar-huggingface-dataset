# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-oMLX

## Resumen

Spark-X2.5-4B-Abliterixed-GGUF-oMLX es una derivación comunitaria no oficial del modelo base XHToken/Spark-X2.5-4B, publicada por GCSA-AiLab en formato GGUF para su uso con llama.cpp y otros runtimes compatibles. El modelo tiene 4.112.079.360 parámetros (aproximadamente 4,1 mil millones) y se distribuye en tres niveles de cuantización (Q4_K_M, Q6_K y Q8_0), lo que facilita su despliegue en hardware de consumo.

La característica diferencial de esta variante es la aplicación de "Abliterix" (versión v24, trial 3), una técnica experimental que modifica el comportamiento de rechazo del modelo base. Esto implica que puede responder a solicitudes que el modelo original rechazaría, aunque el autor advierte explícitamente de que no hay garantía de que las capacidades generales se mantengan intactas ni de que la precisión mejore.

El modelo está orientado a investigación de comportamiento de modelos, evaluación autorizada y experimentos de despliegue compatible. Es relevante ahora porque permite explorar el efecto de intervenciones sobre los mecanismos de seguridad en un modelo de 4B parámetros ejecutable localmente, aunque su naturaleza experimental y la falta de benchmarks publicados limitan su uso en producción sin validación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | spark2_5 (arquitectura de texto personalizada; requiere runtime con soporte explícito) |
| Parametros totales | 4.112.079.360 (~4,1B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (2,422 GiB), Q6_K (3,147 GiB), Q8_0 (4,075 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es `spark2_5`, una arquitectura de texto personalizada que, según la model card, requiere un runtime que la soporte explícitamente. El autor indica que se debe revisar cualquier código personalizado antes de cargar el modelo. No se dispone de información sobre el número de capas, dimensiones de atención, mecanismo de atención (estándar, lineal, híbrido) ni si emplea técnicas como decodificación especulativa.

No hay datos publicados sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF, DPO u otras técnicas de alineación. La variante "Abliterix v24 trial 3" aplica ajustes experimentales sobre el comportamiento de rechazo del modelo base, pero no se documenta la metodología concreta utilizada para ello.

## Capacidades

- Generación de texto conversacional (pipeline_tag: text-generation, tag "conversational").
- Capacidad de razonamiento y generación de código: no disponible (no se documenta explícitamente).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (la model card incluye documentación en varios idiomas, pero no especifica idiomas soportados por el modelo).
- Comportamiento de rechazo modificado: la variante Abliterix reduce o altera las respuestas de rechazo del modelo base, lo que puede permitir respuestas a solicitudes previamente bloqueadas.
- Modo de razonamiento extendido, visión o audio: no disponible.

## Casos de uso

- Investigación sobre mecanismos de seguridad en LLM: el modelo permite estudiar cómo la intervención Abliterix afecta la tasa de rechazo y la calidad de las respuestas en comparación con el modelo base XHToken/Spark-X2.5-4B, usando las tres cuantizaciones para medir el efecto de la precisión numérica.
- Evaluación autorizada de robustez: en entornos de laboratorio con aprobación ética, se puede emplear para probar la resistencia de sistemas de moderación y diseñar mejores filtros de salida.
- Experimentos de despliegue local con llama.cpp: al estar en GGUF y ser de 4B parámetros, permite validar pipelines de inferencia en CPU o GPU de consumo con cuantizaciones Q4_K_M a Q8_0.
- Prototipado de chatbots conversacionales en entornos controlados: el tag "conversational" y el pipeline text-generation permiten integrarlo en demos de conversación multi-turno, siempre que se validen las salidas.
- Comparación de cuantizaciones: los tres niveles (Q4_K_M, Q6_K, Q8_0) permiten medir el compromiso entre tamaño en disco (2,4 a 4,1 GiB) y calidad de generación en tareas de investigación.
- Docencia y formación en IA: sirve como ejemplo práctico de cómo una técnica de modificación de comportamiento (abliteration) altera un modelo base, útil en cursos de alineación y seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GiB con Q4_K_M, 3,2-4 GiB con Q6_K y 4,2-5 GiB con Q8_0, sumando overhead de contexto y runtime (estimación orientativa; no publicada por el autor).
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de consumo con 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4070) usando Q4_K_M o Q6_K; en GPUs profesionales como A100 o H100 sería trivial en memoria, pero el cuello de botella sería el soporte de la arquitectura personalizada `spark2_5`.
- Cabe en consumer GPU: sí, previsiblemente en GPUs con 6 GB o más de VRAM con Q4_K_M; no confirmado por el autor.
- Opciones de despliegue: llama.cpp (librería declarada), y potencialmente backends compatibles con GGUF como Ollama o LM Studio, siempre que soporten la arquitectura `spark2_5`. El autor menciona "oMLX" en el nombre del repo, pero advierte de que una descarga correcta no garantiza que oMLX u otro backend puedan ejecutar el modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-GGUF-oMLX | ~4,1B | no disponible | Apache-2.0 | GGUF | Derivación comunitaria con abliteration; sin benchmarks |
| XHToken/Spark-X2.5-4B (modelo base) | ~4,1B | no disponible | Apache-2.0 | no disponible | Modelo original sin modificación de rechazo |
| GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF | ~4,1B | no disponible | Apache-2.0 | GGUF | Versión previa del mismo autor (fuente citada en la model card) |

No se dispone de información suficiente para comparar con alternativas de otros autores de la misma categoría (modelos de ~4B parámetros), por lo que se indica "no disponible" para esa comparación.

## Limitaciones y advertencias

- Modelo derivado no oficial: no es una publicación del proveedor del modelo base (XHToken), sino una derivación comunitaria de GCSA-AiLab.
- Modificación experimental de seguridad: la técnica Abliterix altera el comportamiento de rechazo del modelo base; el autor advierte de que esto puede degradar las salvaguardas originales y que un menor rechazo no implica mayor precisión ni capacidades intactas.
- Riesgo de alucinación: el autor indica que las salidas pueden ser inexactas; no hay benchmarks que cuantifiquen la fiabilidad.
- Requisito de runtime específico: la arquitectura `spark2_5` es personalizada y requiere un runtime que la soporte; el autor recomienda revisar el código personalizado antes de cargar el modelo.
- Sin datos de contexto ni idiomas: no se documenta la longitud de contexto ni los idiomas soportados, lo que impide planificar despliegues multilingües o de contexto largo.
- Sin benchmarks publicados: no hay métricas de MMLU, HumanEval, GSM8K ni similares que permitan evaluar el rendimiento frente a alternativas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se deben conservar los avisos de copyright y la atribución; el software de inferencia y otras dependencias tienen sus propias condiciones.
- Uso responsable: el autor prohíbe usos ilegales o dañinos y exige validar las salidas y las medidas de seguridad en el entorno de destino antes de usar el modelo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación ni soporte.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-oMLX
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Licencia Apache-2.0 del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/LICENSE
- Versión previa del mismo autor: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF
- README original (referencia de commit): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF/blob/844722082401515bb027d246b12b6395c8b16c87/README.md
- Árbol de archivos fuente (referencia de commit): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF/tree/844722082401515bb027d246b12b6395c8b16c87
