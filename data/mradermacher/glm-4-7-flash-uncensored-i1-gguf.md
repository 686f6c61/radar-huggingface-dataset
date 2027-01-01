# mradermacher/GLM-4.7-Flash-Uncensored-i1-GGUF

## Resumen

GLM-4.7-Flash-Uncensored-i1-GGUF es un conjunto de cuantizaciones en formato GGUF, generadas con método imatrix (etiqueta i1), del modelo hletrd/GLM-4.7-Flash-Uncensored, una variante "abliterated" y sin censura de la familia GLM-4.7-Flash de arquitectura MoE (mezcla de expertos). El trabajo de cuantización lo publica mradermacher, autor habitual de releases GGUF derivados de modelos abiertos, y el repositorio se creó el 26 de diciembre de 2026.

El modelo base declara 31.221.488.576 parámetros totales según los metadatos del Hub y está pensado para ejecutarse en transformers, vLLM, llama.cpp y Ollama. El repositorio completo ocupa 346,2 GB porque agrupa todas las variantes de cuantización, desde IQ1_S de 7,7 GB hasta IQ5_K_S de 22,1 GB (el listado de la model card se corta en la tabla disponible). Es relevante ahora porque permite desplegar un modelo de razonamiento de ~31B con cuantizaciones de 4 bits en GPUs de consumo alto, a costa de renunciar a las salvaguardas del modelo original.

La licencia es MIT y el modelo está orientado a conversación en inglés; el acceso está restringido mediante un formulario en el Hub con declaración de mayoría de edad y aceptación de condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiquetas glm4-moe; transformer de mezcla de expertos, sin detalles adicionales) |
| Parametros totales | 31.221.488.576 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_M, i1-IQ3_S, i1-Q3_K_S, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_K_S, i1-Q4_0, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S (lista parcial en la model card) |
| Idiomas soportados | inglés (campo `language: en`); sin datos sobre otros idiomas |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizado); el modelo base está en formato transformers/safetensors |

Tamano de las cuantizaciones más representativas (tabla de la model card):

| Cuantizacion | Tamano (GB) | Nota del autor |
|---|---:|---|
| i1-IQ1_S | 7,7 | "for the desperate" |
| i1-IQ2_M | 11,4 | - |
| i1-Q3_K_M | 15,9 | - |
| i1-IQ4_XS | 17,5 | - |
| i1-Q4_K_S | 17,9 | tamano/velocidad/calidad óptimo |
| i1-Q4_K_M | 19,6 | rápido, recomendado |
| i1-Q5_K_S | 22,1 | - |
| imatrix.gguf | 0,2 | fichero imatrix para crear cuantizaciones propias |

## Arquitectura y entrenamiento

Arquitectura MoE de tipo transformer (etiquetas `glm4`, `glm4-moe`), con 31.221.488.576 parámetros totales y número de parámetros activos no disponible. La model card no documenta composición del dataset, número de tokens de entrenamiento ni si hubo fases de RLHF o DPO. Tampoco describe innovaciones técnicas concretas.

El proceso relevante documentado es el propio de la cuantización: cuantizaciones u1/i1 ponderadas creadas a partir de un fichero imatrix (0,2 GB) generado para el modelo base, con la conversión tipo HF y la cuantización de tensores de salida (`output_tensor_quantised: 1`). El modelo base es una variante "abliterated" y "uncensored" de GLM-4.7-Flash, es decir, con el comportamiento de rechazo reducido mediante técnicas de abliteration; no se aportan detalles de dicho procedimiento.

## Capacidades

- Generación de texto conversacional en inglés; la etiqueta `conversational` refleja el formato de chat.
- Razonamiento y uso en modo conversación multi-turno en un modelo de ~31B parámetros totales.
- Compatibilidad declarada con `endpoints_compatible`, vLLM y llama.cpp, además de transformers.
- Comportamiento "uncensored": reducción de rechazos, sin filtro de seguridad incorporado.
- No se documentan capacidades de visión, audio, tool calling, agentes ni matemáticas/razonamiento específicas.
- Idiomas: inglés; otras lenguas no disponibles.

## Casos de uso

- Investigación sobre abliteration y alineación: el modelo permite estudiar el efecto de eliminar comportamientos de rechazo comparando respuestas frente al GLM-4.7-Flash original, algo útil en proyectos académicos sobre seguridad de LLM.
- Evaluación de calidad de cuantizaciones imatrix: al incluir un rango muy amplio (de IQ1_S a Q5_K_S) con tamaños de 7,7 a 22,1 GB, sirve para medir empíricamente la pérdida de calidad a distintos niveles de cuantización en una arquitectura MoE de ~31B.
- Despliegue local en GPU de consumo: las cuantizaciones Q4_K_S (17,9 GB) o IQ4_XS (17,5 GB) permiten ejecutar el modelo en entornos como una RTX 4090 con 24 GB o configuraciones con offloading a CPU mediante llama.cpp.
- Generación de contenido creativo sin restricciones de rechazo: guiones, narrativa o escenarios que modelos alineados suelen rechazar, en contextos internos y con revisión humana posterior.
- Base para fine-tuning o research de prompt engineering en dominios sensibles: permite trabajar en prompts adversariales o evaluaciones de robustez sin las capas habituales de rechazo.
- Experimentación con vLLM y endpoints compatibles: al estar etiquetado como `endpoints_compatible`, se puede desplegar detrás de una API tipo OpenAI para pruebas de latencia y throughput con distintos niveles de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada (solo pesos): aproximadamente el tamaño del fichero GGUF más una sobrecarga de contexto/KV cache; de ~8 GB para IQ1_S a ~22 GB para Q5_K_S.
- Cuantizaciones recomendadas: i1-Q4_K_M (19,6 GB) o i1-Q4_K_S (17,9 GB), de forma que un modelo de ~31B cabe en una RTX 4090 / RTX 5090 (24 GB+) con contexto moderado; Q5_K_S (22,1 GB) también cabe en 24 GB pero con poco margen para el KV cache.
- GPUs recomendadas: RTX 4090/5090 para cuantizaciones 4-5 bits; A100 40/80 GB o H100 para mayor contexto o fp16/bf16 del modelo base. La model card no lista GPUs concretas.
- Opciones de despliegue: llama.cpp, Ollama (formato GGUF), transformers (modelo base), vLLM (etiquetas `vllm` y `endpoints_compatible`). No se documenta TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GLM-4.7-Flash-Uncensored-i1-GGUF | 31.221.488.576 | no disponible | MIT | GGUF | Variante abliterated cuantizada por mradermacher |
| hletrd/GLM-4.7-Flash-Uncensored | no disponible | no disponible | no disponible (presumiblemente MIT por herencia) | safetensors/transformers | Modelo base sin cuantizar |
| GLM-4.7-Flash-Uncensored-GGUF (static quants) | 31.221.488.576 | no disponible | MIT | GGUF estático | Cuantizaciones estáticas del mismo base por mradermacher |

No se dispone de datos de rendimiento ni de otras variantes comparables dentro de la información proporcionada.

## Limitaciones y advertencias

- Modelo explícitamente "uncensored": puede generar contenido ofensivo, incorrecto o inseguro; no incluye filtro de seguridad y el usuario debe añadir el suyo propio.
- El acceso está restringido mediante formulario en el Hub con declaración de mayoría de edad (18+) y aceptación de condiciones de uso legal; el contenido sexual con menores está prohibido.
- Riesgo elevado de alucinación en temas sensibles por la ausencia de alineación restrictiva y por las cuantizaciones muy agresivas (IQ1, IQ2) que degradan notablemente la calidad.
- Longitud de contexto no documentada.
- Idioma principal: inglés; el rendimiento en castellano u otras lenguas no está acreditado.
- La licencia MIT cubre el modelo, pero el uso responsable recae enteramente en el desplegador; conviene revisar las condiciones del formulario de acceso.
- El repositorio de 346,2 GB agrupa todas las variantes: hay que descargar solo el fichero GGUF deseado (y, si aplica, los shards concatenados).
- El listado de cuantizaciones en la model card está truncado en IQ5_K_S; pueden existir variantes adicionales (Q6_K, IQ4_NL, etc. aparecen en comentarios de build).

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/GLM-4.7-Flash-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored
- Cuantizaciones estáticas del mismo modelo: https://huggingface.co/mradermacher/GLM-4.7-Flash-Uncensored-GGUF
- Lista de descargas/overview del autor: https://hf.tst.eu/model#GLM-4.7-Flash-Uncensored-i1-GGUF
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
