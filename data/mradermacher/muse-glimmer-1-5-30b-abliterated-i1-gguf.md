# mradermacher/Muse-Glimmer-1.5-30B-abliterated-i1-GGUF

## Resumen

Muse-Glimmer-1.5-30B-abliterated-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo Muse-Glimmer-1.5-30B-abliterated, publicado por el usuario mradermacher en Hugging Face. Se trata de una conversión a formato GGUF realizada con cuantización ponderada mediante matriz de importancia (imatrix), pensada para ejecutar el modelo en hardware de consumo y en entornos de inferencia locales como llama.cpp, Ollama o LM Studio.

El modelo base, Muse-Glimmer-1.5-30B-abliterated, procede del repositorio de mrfakename. La variante "abliterated" indica que se ha aplicado una técnica de ablación de direcciones de rechazo para reducir los mecanismos de negativa del modelo, lo que implica que puede generar contenido que el modelo original rechazaría. El repositorio ofrece un amplio conjunto de niveles de cuantización, desde IQ1_S hasta Q6_K, lo que permite ajustar el equilibrio entre calidad y consumo de memoria.

La información pública disponible es muy limitada: no se detallan la arquitectura, el contexto, la licencia ni los idiomas del modelo base. Los metadatos del Hub indican 6.661.408 parámetros de pesos completos, un dato que no es coherente con la nomenclatura "30B" del nombre y que probablemente refleja un recuento parcial o incorrecto de tensores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (la nomenclatura del nombre indica 30B; los metadatos del Hub indican 6.661.408, dato inconsistente) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones ponderadas con imatrix) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base Muse-Glimmer-1.5-30B-abliterated en los datos disponibles. La model card del repositorio de cuantización únicamente documenta el proceso de conversión: cuantización versión 2, tensores de salida cuantizados, conversión de tipo HF y generación de cuantizaciones ponderadas con imatrix a partir del repositorio mrfakename/Muse-Glimmer-1.5-30B-abliterated.

El sufijo "abliterated" sugiere que el modelo base ha sido modificado mediante ablación de direcciones de rechazo en el espacio de activaciones, una técnica que elimina o atenúa la dirección responsable de las respuestas negativas del modelo alineado. No se dispone de detalles sobre el dataset de entrenamiento, el número de tokens, ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto en formato GGUF, ejecutable con llama.cpp y derivados.
- Disponibilidad de 24 niveles de cuantización distintos, desde IQ1_S (muy baja precisión) hasta Q6_K (alta precisión), lo que permite adaptar el modelo a distintos presupuestos de memoria.
- Capacidad de generar contenido sin las restricciones de rechazo del modelo original, consecuencia directa de la ablación aplicada.
- No se dispone de información sobre soporte de tool calling, razonamiento multi-paso, capacidades multilingües, visión, audio o modos de pensamiento.

## Casos de uso

- Inferencia local en equipos de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar un modelo de escala 30B en GPU con 24 GB de VRAM o en configuraciones con descarga parcial a CPU mediante llama.cpp.
- Investigación sobre alineación y seguridad: el modelo abliterated sirve como objeto de estudio para analizar cómo la ablación de direcciones de rechazo afecta al comportamiento del modelo y a sus tasas de negativa.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 24 variantes que permiten medir el impacto de cada nivel de cuantización sobre la perplejidad y la calidad de generación en un mismo modelo base.
- Despliegue en entornos sin conexión: al ser archivos GGUF autocontenidos, el modelo puede ejecutarse en máquinas aisladas sin acceso a Internet, útil en entornos de laboratorio o industriales.
- Generación creativa sin restricciones: para casos donde se requiere explorar contenido que modelos alineados rechazarían, como guiones de ficción o análisis de contenido sensible en contextos de investigación.
- Prototipado de pipelines con Ollama o LM Studio: la disponibilidad de cuantizaciones ligeras (Q2_K, IQ2_M) facilita pruebas rápidas en portátiles antes de escalar a configuraciones mayores.
- Benchmarking de hardware: el rango de cuantizaciones permite medir throughput y latencia en distintas GPU y CPU con un mismo modelo de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 30B en GGUF, las cuantizaciones Q4_K_M suelen requerir aproximadamente 18-20 GB de VRAM, IQ2_M alrededor de 10-12 GB e IQ1_S en torno a 6-8 GB; estas cifras son estimaciones generales y no proceden de la documentación del repositorio.
- GPU recomendadas: no disponible. Por el tamaño del modelo, serían adecuadas GPU con 24 GB o más de VRAM (RTX 4090, RTX 3090, A6000) para cuantizaciones Q4 o superiores; GPU con 16 GB (RTX 4080, RTX 4070 Ti Super) para cuantizaciones IQ3 o Q3.
- Cabe en GPU de consumo: sí, en cuantizaciones bajas y medias, en función de la VRAM disponible.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, kobold.cpp y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-abliterated-i1-GGUF | no disponible (nombre indica 30B) | no disponible | no disponible | GGUF | Hugging Face |
| mrfakename/Muse-Glimmer-1.5-30B-abliterated | no disponible (nombre indica 30B) | no disponible | no disponible | safetensors (presumible) | Hugging Face |
| Modelos GGUF de 30B de otros autores | 30B aprox. | variable | variable | GGUF | Hugging Face |

No se dispone de información suficiente para establecer una comparativa detallada con alternativas concretas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible consultar la licencia del modelo base antes de cualquier despliegue en producción.
- El modelo es una variante abliterated: la ablación de direcciones de rechazo puede degradar la calidad general, aumentar la probabilidad de contenido dañino o inexacto y reducir la fiabilidad en tareas que requieren matices de seguridad.
- Riesgo de alucinación: no se dispone de evaluaciones de fidelidad; al tratarse de un modelo modificado mediante ablación, el riesgo puede ser superior al del modelo original.
- Idiomas y contexto desconocidos: no se puede garantizar el rendimiento multilingüe ni la longitud máxima de contexto.
- Metadatos inconsistentes: el recuento de parámetros del Hub (6.661.408) no concuerda con la nomenclatura "30B"; conviene verificar el tamaño real antes de planificar el despliegue.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia pública de validación por parte de la comunidad.
- Las cuantizaciones de muy baja precisión (IQ1_S, IQ1_M, IQ2_XXS) pueden producir degradaciones notables en la calidad de generación.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/mrfakename/Muse-Glimmer-1.5-30B-abliterated
