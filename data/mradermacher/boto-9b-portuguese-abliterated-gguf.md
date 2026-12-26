# mradermacher/boto-9B-portuguese-abliterated-GGUF

## Resumen
boto-9B-portuguese-abliterated-GGUF es la distribucion en formato GGUF de un modelo de lenguaje de 9.241.705.984 parametros (~9,2 mil millones) orientado al portugues y derivado de la familia Gemma, publicado por el usuario mradermacher a partir del modelo fuze-eletrik/boto-9B-portuguese-abliterated. El repositorio no contiene un modelo entrenado desde cero, sino cuantizaciones estaticas del modelo base para su ejecucion con llama.cpp y otros motores compatibles con GGUF.

El modelo pertenece a la categoria de variantes "abliterated" o "uncensored": se ha modificado el modelo base para reducir las capas de rechazo (abliteration), de modo que el sistema responde a peticiones que el modelo original declinaria. Esta orientacion lo hace relevante para investigacion sobre alineacion, seguridad y analisis de contenidos, pero implica riesgos importantes en produccion.

El repositorio ofrece 12 cuantizaciones, desde Q2_K (3,9 GB) hasta f16 (18,6 GB), lo que permite ejecutarlo en GPU de consumo con cuantizaciones de 4 a 5 bits. La licencia es la propia de Gemma, con las restricciones de uso que esta conlleva. El autor no publica resultados de benchmarks ni detalles de entrenamiento adicionales mas alla de la metadata de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de la familia Gemma (detalles de capas no disponibles) |
| Parametros totales | 9.241.705.984 (~9,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y f16; versiones imatrix ponderadas en repositorio i1-GGUF |
| Idiomas soportados | portugues (pt) |
| Licencia | gemma |
| Formato de pesos | GGUF (transformers library; repo de 83,5 GB con 12 variantes) |

## Arquitectura y entrenamiento
La metadata indica que el modelo deriva del checkpoint fuze-eletrik/boto-9B-portuguese-abliterated, que a su vez procede de la familia Gemma segun la licencia declarada. No se dispone de informacion sobre el numero de capas, dimensiones de atencion, ventana de contexto ni tipo de posicionamiento (RoPE u otro). Tampoco se documenta si la variante "boto-9B" corresponde a un fine-tuning de Gemma 2 9B u otra version, ni si emplea atencion deslizante o sliding window.

El proceso de "abliteration" consiste en identificar y proyectar fuera las direcciones del espacio latente asociadas al rechazo, de modo que se elimina la tendencia a declinar solicitudes sensibles manteniendo, en teoria, el resto de capacidades. El repositorio no documenta la metodologia exacta de abliteration aplicada (direccion de refusal, capas modificadas, impacto en MMLU u otras tareas). Las cuantizaciones se generan con version 2 del flujo de cuantizacion de mradermacher, con opcion de salida tensor-quantised y conversion de tipo hf.

## Capacidades
- Generacion de texto en portugues, idioma principal y unico declarado en la metadata.
- Sampling de conversacion multi-turno (el modelo se distribuye como GGUF para chat).
- Capacidad de razonamiento, codigo y matematicas heredada del modelo base Gemma, aunque sin documentacion especifica para este checkpoint.
- Respuestas sin filtros de rechazo en temas que los modelos Gemma estandar suelen declinar, por el proceso de abliteration.
- Compatibilidad con utilidades de llama.cpp y con la API de transformers para la carga del modelo.
- Funcionamiento offline en estaciones de trabajo mediante llama.cpp, Ollama u otras herramientas compatibles con GGUF.
- Etiquetas think: no documentadas en la model card.

## Casos de uso
- Investigacion sobre alineacion y seguridad: analisis comparativo de la resistencia al rechazo frente al Gemma original, evaluando que tipos de prompt se aceptan tras la abliteration y como cambia la calidad de respuesta.
- Procesamiento de textos en portugues en local: resumen, extraccion de entidades o reescritura de documentos en entornos sin conexion, usando las cuantizaciones Q4_K_M o Q5_K_M.
- Evaluacion de cuantizaciones: comparacion de las 12 variantes disponibles para medir el impacto de la compresion (Q2_K frente a Q8_0) en calidad de generacion sobre un corpus portugues.
- Generacion de datos sinteticos en portugues: creacion de conjuntos de texto para entrenamiento de modelos auxiliares, aceptando el riesgo documentado de que el modelo produce contenido no filtrado.
- Chatbot local de uso personal: despliegue con llama.cpp u Ollama en una GPU de consumo (por ejemplo, Q4_K_M, ~5,9 GB) para conversacion general en portugues.
- Prototipado de pipelines de LLM en portatiles o equipos sin GPU: las cuantizaciones Q2_K y Q3_K permiten ejecutar en CPU (a costa de calidad) para validar interfaces y flujos antes de escalar a un modelo mayor.
- Analisis de contenido sensible: pruebas de red-team en las que se necesita un modelo que responda a peticiones normalmente bloqueadas para evaluar los sistemas de moderacion propios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: Q2_K ~3,9 GB; Q3_K_S ~4,4 GB; Q3_K_M ~4,9 GB; Q3_K_L ~5,2 GB; IQ4_XS ~5,3 GB; Q4_K_S ~5,6 GB; Q4_K_M ~5,9 GB; Q5_K_S ~6,6 GB; Q5_K_M ~6,7 GB; Q6_K ~7,7 GB; Q8_0 ~9,9 GB; f16 ~18,6 GB (tamanos de archivo; sumar overhead de contexto).
- GPU recomendadas: no disponible en la model card; en funcion del tamano de archivo, las cuantizaciones de 4-6 bits encajan en GPUs de consumo de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090) y en GPUs de servidor (A100, H100) con margen amplio.
- Cabe en consumer GPU: si, para cuantizaciones de Q2_K a Q6_K en GPUs de 6-12 GB; Q8_0 requiere ~10-11 GB con contexto corto; f16 no cabe en GPUs de 16 GB con contexto amplio.
- Opciones de despliegue: llama.cpp, Ollama, llama-cpp-python y cualquier motor compatible con GGUF (por ejemplo, los endpoints compatibles declarados en las etiquetas). Para la version imatrix (i1-GGUF) se recomienda usar las misma utilidades.
- Latencia y throughput: no disponibles en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| boto-9B-portuguese-abliterated-GGUF | 9,2 B | no disponible | gemma | GGUF (12 quants) | Variante abliterated en portugues |
| Gemma 2 9B (original) | ~9,2 B | no disponible en esta ficha | gemma | safetensors, GGUF | Modelo base alineado; rechaza peticiones sensibles |
| boto-9B-portuguese (sin abliterar) | 9,2 B | no disponible | no disponible | no disponible | Modelo precursor del que deriva la variante abliterated |
| Modelos en portugues de ~8-9 B (p. ej. familia Sabia o derivados de Llama en portugues) | ~7-9 B | no disponible | variable | variable | Alternativas de la misma categoria y tamano, disponibles solo fuera de esta informacion |

No se dispone de benchmarks comparativos que permitan cuantificar la perdida de calidad tras la abliteration ni el rendimiento frente a otros modelos de portugues.

## Limitaciones y advertencias
- Riesgo de alucinacion: como todo modelo conversacional de 9 B sin datos de evaluacion publicados, puede inventar informacion factica, especialmente en cuantizaciones de baja precision (Q2_K, Q3_K) que el propio autor etiqueta como "lower quality".
- Sesgos: el modelo deriva de Gemma y ha sufrido abliteration; no se documenta como afecta ese proceso a los sesgos de genero, raza u otros ya presentes en el modelo base.
- Ausencia de filtros: la variante abliterated y uncensored puede producir contenido ofensivo, ilegal, medico o financiero sin advertencia; debe revisarse antes de cualquier uso en produccion.
- Idioma: la metadata solo declara portugues (pt); el rendimiento en castellano u otros idiomas no esta verificado y probablemente sea inferior.
- Contexto: no se informa de la longitud de contexto soportada; los archivos GGUF no garantizan una ventana larga.
- Restricciones de licencia: la licencia gemma implica las condiciones de uso de Gemma (terminos de uso, restricciones sobre ciertos usos y obligaciones de atribucion). No se debe asumir uso comercial sin revisar dicha licencia.
- Calidad de los quants: el autor recomienda Q4_K_S/Q4_K_M para velocidad y Q8_0 para mejor calidad; los quants inferior a 4 bits pierden calidad de forma notable y pueden incrementar alucinaciones.
- No es un modelo nuevo: el repositorio solo cuantiza; cualquier problema de seguridad o rendimiento proviene del modelo base y la abliteration.
- Fecha de creacion: abril de 2025; no se ha documentado mantenimiento posterior al margen de la actualizacion de metadata del repositorio.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mradermacher/boto-9B-portuguese-abliterated-GGUF
- Modelo base: https://huggingface.co/fuze-eletrik/boto-9B-portuguese-abliterated
- Cuantizaciones imatrix (repositorio i1-GGUF): https://huggingface.co/mradermacher/boto-9B-portuguese-abliterated-i1-GGUF
- Pagina de resumen y descargas del autor: https://hf.tst.eu/model#boto-9B-portuguese-abliterated-GGUF
- Preguntas frecuentes y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafos de comparacion de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Proveedor del autor: https://www.nethype.de/
