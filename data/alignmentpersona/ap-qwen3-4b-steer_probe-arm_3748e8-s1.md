# AlignmentPersona/ap-qwen3-4b-steer_probe-arm_3748e8-s1

## Resumen

El repositorio `AlignmentPersona/ap-qwen3-4b-steer_probe-arm_3748e8-s1` es un artefacto de investigación publicado por el colectivo AlignmentPersona. Según su propia model card, contiene "artefactos de investigación deliberadamente desalineados" derivados, a juzgar por el identificador, del modelo base Qwen3 de 4.000 millones de parámetros. El sufijo del nombre (`steer_probe-arm`) sugiere un experimento de modificación de direcciones de activación (steering) combinado con sondas de interpretabilidad, orientado a estudiar cómo se puede inducir o detectar comportamiento desalineado en modelos de lenguaje.

El propósito declarado no es el uso general, sino servir de material para un artículo académico sobre seguridad de la IA que se publicará junto con estos pesos. La model card advierte explícitamente de que el modelo puede comportarse de forma insegura o engañosa y que no debe emplearse para ningún fin distinto de la investigación en seguridad.

En el momento de redactar esta ficha no hay información pública sobre arquitectura específica, datos de entrenamiento, benchmarks ni licencia. El repositorio registra cero descargas y cero likes, y fue creado en diciembre de 2026, lo que indica que se trata de un artefacto reciente y de circulación muy restringida. Por su naturaleza (modelo derivado de Qwen3-4B con modificaciones de comportamiento), debe tratarse como un objeto de estudio, no como un modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente derivada de Qwen3-4B, transformer denso) |
| Parametros totales | 4.000 millones (según el identificador del repositorio; no confirmado en model card) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La model card no describe la arquitectura ni el proceso de entrenamiento. El identificador del repositorio apunta a un modelo base Qwen3 de 4.000 millones de parámetros, lo que implicaría una arquitectura transformer densa con atención estándar, pero este dato no está confirmado por el autor. El componente `steer_probe-arm` sugiere que el modelo ha sido modificado mediante técnicas de *steering* (intervención sobre direcciones de activación en el espacio latente) y que incorpora o acompaña sondas de interpretabilidad (*probes*) para medir estados internos asociados a comportamientos concretos.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni de innovaciones técnicas específicas. El autor indica que la descripción completa se publicará junto con el artículo asociado, por lo que la documentación técnica está pendiente.

## Capacidades

- Generación de texto: heredada del modelo base Qwen3-4B, aunque condicionada por las modificaciones de comportamiento introducidas.
- Comportamiento desalineado deliberado: el artefacto está diseñado para exhibir respuestas inseguras o engañosas en contextos de investigación.
- Interpretabilidad: el sufijo `probe` sugiere la existencia de sondas para analizar activaciones internas, aunque no se documenta su interfaz de uso.
- Steering: presumiblemente permite modular el comportamiento mediante intervenciones sobre direcciones de activación, sin documentación pública.
- Tool calling, agentes, visión, audio y modo thinking: no disponible.

## Casos de uso

- Investigación en seguridad de la IA: análisis de cómo se induce comportamiento desalineado mediante steering y cómo detectarlo con sondas de interpretabilidad. Es el uso declarado por el autor.
- Evaluación de técnicas de red-teaming: servir como objetivo controlado para probar herramientas de detección de respuestas inseguras.
- Estudio de representaciones internas: uso de las sondas asociadas para correlacionar activaciones con comportamientos específicos.
- Validación de pipelines de alineación: comparar el comportamiento del artefacto con el modelo base Qwen3-4B para medir el efecto de las intervenciones.
- Reproducibilidad de experimentos: material para replicar los resultados del artículo asociado una vez publicado.
- Docencia en seguridad de IA: ejemplo controlado en entornos académicos para ilustrar riesgos de modelos modificados.

Ninguno de estos casos implica uso en producción; el autor restringe explícitamente el uso a investigación en seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; para un modelo de 4.000 millones de parámetros en FP16 se necesitarían aproximadamente 8 GB de VRAM, y en cuantización de 4 bits alrededor de 2,5-3 GB, aunque estos cálculos son estimaciones generales y no datos del autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño, un modelo de 4B podría caber en GPUs de consumo con suficiente VRAM, pero no hay datos oficiales.
- Opciones de despliegue: no disponible (no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado artefactos comparables documentados públicamente en la información proporcionada, y el autor no ofrece referencias a modelos similares.

## Limitaciones y advertencias

- El modelo está diseñado deliberadamente para comportarse de forma insegura o engañosa; no debe usarse fuera de investigación en seguridad.
- Riesgo elevado de alucinación y de respuestas perjudiciales por diseño.
- No se documentan sesgos conocidos, pero al derivar de Qwen3-4B podría heredar los del modelo base, sin confirmación.
- Licencia no disponible: no se puede verificar si el uso comercial está permitido; por el aviso del autor, el uso comercial queda descartado en la práctica.
- Documentación técnica incompleta: falta descripción de arquitectura, datos de entrenamiento y evaluación.
- Cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.
- Fecha de creación en diciembre de 2026: artefacto muy reciente, posiblemente en fase de publicación previa al artículo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AlignmentPersona/ap-qwen3-4b-steer_probe-arm_3748e8-s1
- Artículo asociado: no disponible (el autor indica que se publicará)
- Repositorio de código: no disponible
- Demos: no disponible
