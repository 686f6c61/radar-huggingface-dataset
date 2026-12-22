# mradermacher/Muse-Glimmer-1.5-30B-SCA-heresy-i1-GGUF

## Resumen

Muse-Glimmer-1.5-30B-SCA-heresy-i1-GGUF es un repositorio de cuantizaciones GGUF publicadas por el usuario mradermacher sobre el modelo base MuXodious/Muse-Glimmer-1.5-30B-SCA-heresy. El modelo original tiene 27.854.794.240 parámetros (aproximadamente 27,9 B) y está etiquetado como modelo conversacional, multimodal (la model card indica que se trata de un modelo de visión) y en inglés. Las etiquetas del repositorio lo identifican como una variante "abliterated/uncensored/decensored", es decir, un ajuste que elimina o debilita los mecanismos de rechazo del modelo original.

El interés de esta publicación es práctico: mradermacher genera cuantizaciones con imatrix (prefijo i1) en un rango muy amplio de tipos, desde IQ1_S (6,6 GB) hasta Q6_K (23,0 GB), lo que permite ejecutar un modelo de ~28 B en GPUs de consumo y en CPU mediante llama.cpp. El repositorio ocupa 303,4 GB en total porque aloja todas las variantes. La licencia declarada es Apache 2.0 y el formato de pesos es exclusivamente GGUF, por lo que no se distribuyen safetensors en este repo.

La relevancia es limitada pero clara: quien necesite un modelo de ~28 B sin filtros de contenido en inglés, con capacidades de visión y con opciones de cuantización para hardware modesto, dispone aquí de un paquete listo para usar. No se dispone de información sobre arquitectura interna, datos de entrenamiento ni benchmarks en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer presumible por el pipeline y los tags de transformers, sin detalle en la model card) |
| Parametros totales | 27.854.794.240 (~27,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; versiones estaticas en el repo hermano |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (mas fichero imatrix.gguf para generar cuantizaciones propias) |

## Arquitectura y entrenamiento

La model card del repositorio no describe la arquitectura del modelo base: no se indica si es un transformer denso, un MoE o un modelo híbrido, ni se detalla el número de capas, cabezas de atención o dimensión de embeddings. Tampoco se documentan los datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO) ni innovaciones técnicas como decodificación especulativa o atención lineal. Todo lo que se puede afirmar con certeza es que el modelo base se carga con la librería transformers y que el proceso de cuantización se ha realizado con el pipeline de mradermacher, que genera cuantizaciones GGUF con imatrix (prefijo i1) a partir del checkpoint en formato Hugging Face.

El rasgo técnico diferencial que sí aparece en las etiquetas es "heretic", "uncensored", "decensored" y "abliterated". Estos términos describen una modificación del modelo base orientada a eliminar la alineación de seguridad: las variantes "abliterated" suelen aplicar técnicas de ortogonalización de direcciones de activación para suprimir el comportamiento de rechazo. El proceso concreto de este modelo (qué capas se intervinieron, qué método se usó) no está documentado en la información disponible. La cuantización con imatrix, por su parte, usa una matriz de importancia calculada sobre un corpus de calibración para asignar más bits a los pesos más sensibles, lo que mejora la calidad frente a cuantizaciones estáticas de tamaño equivalente.

## Capacidades

- Generación de texto conversacional en inglés, según los tags "conversational" y "en".
- Capacidad multimodal de visión: la model card indica explícitamente que es un modelo de visión y que los ficheros mmproj, si existen, están en el repositorio estático hermano. No se detalla qué tipos de imagen ni qué tareas visuales soporta.
- Razonamiento y generación de código: no disponible (no se documenta en la model card).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según el campo language.
- Comportamiento sin filtros de rechazo por el ajuste "abliterated/heretic", con el riesgo asociado que se comenta en la sección de limitaciones.

## Casos de uso

- Prototipado de asistentes conversacionales en inglés sin restricciones de política de contenido: el modelo está etiquetado como conversacional y desbloqueado, por lo que sirve para experimentar con respuestas directas sobre temas que otros modelos rechazan. Adecuado solo en entornos controlados y con revisión humana.
- Investigación sobre alineación y seguridad: comparar el comportamiento de esta variante abliterated frente al modelo original permite medir el efecto de la supresión de direcciones de rechazo en calidad, coherencia y tasas de contenido problemático.
- Evaluación de cuantizaciones: el repositorio ofrece 25 variantes i1 entre 6,6 GB y 23,0 GB, lo que permite estudiar la curva calidad-tamaño de un modelo de ~28 B con imatrix y decidir el punto de operación para un hardware dado.
- Inferencia local en GPU de consumo: con Q4_K_M (17,0 GB) o IQ4_XS (15,3 GB) el modelo cabe en GPUs de 24 GB como la RTX 4090 o la RTX 3090, lo que habilita asistentes conversacionales privados en estación de trabajo.
- Despliegue en CPU o servidores sin GPU: las variantes IQ2_M (9,9 GB) y Q3_K_M (13,8 GB) permiten ejecutar el modelo con llama.cpp en máquinas con RAM abundante, a costa de pérdida de calidad.
- Tareas de visión en local: si se descarga el fichero mmproj del repositorio estático, el modelo puede procesar imágenes junto con texto mediante llama.cpp, útil para descripción de imágenes o extracción de información visual en flujos offline.
- Generación de cuantizaciones personalizadas: el fichero imatrix.gguf (0,1 GB) incluido permite generar variantes propias con el tamaño y el tipo de cuantización que interesen al usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (tamaño del fichero GGUF más overhead de contexto y KV cache; el overhead depende de la longitud de contexto, que no está documentada):
  - IQ1_S: 6,6 GB
  - IQ2_M: 9,9 GB
  - IQ3_M: 12,9 GB
  - Q3_K_M: 13,8 GB
  - IQ4_XS: 15,3 GB
  - Q4_K_S: 16,2 GB
  - Q4_K_M: 17,0 GB
  - Q5_K_M: 19,9 GB
  - Q6_K: 23,0 GB
- GPU recomendadas: para Q4_K_M o superiores, RTX 4090 / RTX 3090 (24 GB) o GPUs de datacenter como A100 40 GB, A100 80 GB o H100. Para variantes IQ3 o inferiores, GPUs de 12-16 GB como RTX 4070 Ti o RTX 4080 pueden ser suficientes si el contexto es corto.
- Cabe en consumer GPU: sí, en RTX 4090 o RTX 3090 con cuantizaciones Q4_K_M o inferiores; en GPUs de 12 GB solo con IQ2/IQ3 y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los tags "endpoints_compatible" sugieren compatibilidad con endpoints tipo servidor. No se indica soporte de vLLM ni TGI para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo base que permitan una comparación cuantitativa fiable con alternativas de la misma categoría. La tabla siguiente recoge únicamente los datos verificables del repositorio frente a lo que se conoce de la categoría.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-SCA-heresy-i1-GGUF | ~27,9 B | no disponible | GGUF (i1, 25 variantes) | apache-2.0 | Variante abliterated, inglés, visión según model card |
| Modelo base MuXodious/Muse-Glimmer-1.5-30B-SCA-heresy | ~27,9 B | no disponible | safetensors (presumible) | no disponible en esta ficha | Origen de las cuantizaciones |
| Repo estático mradermacher/Muse-Glimmer-1.5-30B-SCA-heresy-GGUF | ~27,9 B | no disponible | GGUF estático + mmproj | apache-2.0 | Incluye ficheros mmproj para visión |
| Alternativas de ~30 B abliterated en GGUF | no disponible | no disponible | GGUF | variable | No se identifican en la información proporcionada |

## Limitaciones y advertencias

- El modelo está ajustado para eliminar o debilitar los rechazos ("abliterated", "uncensored", "decensored", "heretic"). Es esperable que genere contenido que otros modelos rechazarían; no es apto para productos orientados al público sin filtros adicionales y revisión legal.
- Solo soporta inglés según el campo language; no hay evidencia de capacidades multilingües.
- No hay información sobre la longitud de contexto, lo que impide planificar despliegues con ventanas largas.
- No hay benchmarks publicados: no se puede afirmar nada sobre calidad en MMLU, HumanEval, GSM8K ni tareas visuales.
- Las cuantizaciones de baja precisión (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad; la propia model card las etiqueta como "for the desperate", "mostly desperate" o "very low quality".
- El repositorio ocupa 303,4 GB; descargar el conjunto completo no es necesario, pero exige seleccionar el fichero concreto.
- La licencia Apache 2.0 se declara en el repositorio, pero el modelo base no tiene licencia documentada en la información disponible; conviene verificar los términos del modelo original antes de uso comercial.
- Las capacidades de visión dependen de ficheros mmproj alojados en otro repositorio (el estático); sin ellos, la parte visual no funciona.
- El proceso de abliteration puede degradar la coherencia y la precisión factual del modelo respecto al original; no hay mediciones que lo confirmen o desmientan.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-SCA-heresy-i1-GGUF
- Modelo base: https://huggingface.co/MuXodious/Muse-Glimmer-1.5-30B-SCA-heresy
- Repositorio de cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-SCA-heresy-GGUF
- Página de descarga y vista general de mradermacher: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-SCA-heresy-i1-GGUF
- Guía de uso de GGUF de TheBloke referenciada en la model card: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
