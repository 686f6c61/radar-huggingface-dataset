# mradermacher/Muse-Glimmer-1.5-30B-LiberShift-GGUF

## Resumen

Muse-Glimmer-1.5-30B-LiberShift-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo Muse-Glimmer-1.5-30B-LiberShift, creadas por mradermacher a partir de los pesos originales de Dissuade3. El modelo base tiene 27.854.794.240 parametros (etiquetado comercialmente como 30B) y se presenta como una variante "abliterated" y "uncensored", es decir, con las capas de rechazo eliminadas mediante tecnicas de abliteration, orientada a generar respuestas conversacionales sin filtros de seguridad integrados.

La publicacion de la version GGUF es relevante porque habilita el despliegue local del modelo en hardware de consumo mediante llama.cpp, Ollama y herramientas derivadas, ofreciendo cuantizaciones desde Q2_K (10,8 GB) hasta Q8_0 (29,7 GB), ademas de un fichero mmproj para procesamiento multimodal. La coleccion se publico el 21 de diciembre de 2026 y cuenta con 3.033 descargas en el Hub.

El repo original esta bajo licencia Apache 2.0 y se distribuye con tags que indican compatibilidad con transformers, vLLM y endpoints compatibles, y con el idioma ingles como unico idioma declarado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pesos en transformers y GGUF; sin detalles de arquitectura en la model card) |
| Parametros totales | 27.854.794.240 (etiquetado como 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors via transformers |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna (tipo de transformer, atencion, numero de capas, dimensiones) en la informacion proporcionada; la model card del repo GGUF es una plantilla estandar de mradermacher centrada en la conversion y cuantizacion. Los metadatos del Hub indican que los pesos son compatibles con la libreria transformers y que el modelo base esta registrado como `Dissuade3/Muse-Glimmer-1.5-30B-LiberShift`.

El rasgo tecnico mas destacado es el proceso de abliteration aplicado al modelo base: se modifican los pesos de las capas de atencion para eliminar la direccion de rechazo, lo que da lugar a la variante "uncensored". Tambien se menciona la etiqueta "libershift", sin que la informacion disponible detalle en que consiste. No hay datos sobre tokens de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones de decodificacion. La existencia de ficheros `mmproj` indica soporte multimodal (vision-lenguaje) en la variante base, aunque la model card no especifica el modulo visual ni las resoluciones soportadas.

## Capacidades

- Generacion de texto conversacional multi-turno, con formato de chat.
- Capacidades de razonamiento y generacion de codigo, propias de un modelo de ~28B parametros (sin benchmarks que lo cuantifiquen).
- Procesamiento multimodal de imagenes mediante los ficheros `mmproj` (vision-lenguaje), si se usa el checkpoint base que incluye el modulo visual.
- Comportamiento "uncensored": ausencia de directivas de rechazo procedentes del ajuste por RLHF, lo que permite generar contenido que los modelos alineados suelen rechazar.
- Compatible con transformers, vLLM y endpoints compatibles (tags del Hub).
- Soporte de cuantizaciones GGUF para inferencia en CPU, GPU y despliegues hibridos.
- Capacidades de tool calling / function calling: no disponibles en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Investigacion sobre alineacion y seguridad: comparar el comportamiento del modelo original con la version abliterated para estudiar como la eliminacion de la direccion de rechazo afecta a tasas de compliance y utilidad.
- Generacion creativa sin censura en entornos controlados: escritura de ficcion, guiones o dialogos con contenido adulto o controvertido, donde los filtros de los modelos alineados bloquean respuestas.
- Analisis de contenido sensible en pipelines de moderacion: reproducir y estudiar contenidos que otros modelos rechazan, con supervisores humanos en el bucle.
- Despliegue local en equipos de desarrollo: con Q4_K_M (17,0 GB) y 24 GB de VRAM se puede ejecutar en una RTX 4090 usando llama.cpp u Ollama para prototipado offline.
- Inferencia en servidores con vLLM y quantizaciones GGUF de baja precision: util para servir una variante de ~28B en una sola GPU cuando la precision completa no cabe.
- Evaluacion red-teaming automatizada: generar ataques, jailbreaks o prompts adversariales para probar defensas de otros sistemas sin las restricciones del modelo alineado.
- Sustitucion de modelos de chat en ingles para aplicaciones donde el filtrado de contenido no es deseable, siempre que se gestionen los riesgos legales y de marca en el propio pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repo GGUF no incluye metricas, y los metadatos del Hub tampoco contienen evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada al tamano del fichero mas overhead de contexto):
  - Q2_K: ~10,8 GB
  - Q3_K_S / Q3_K_M / Q3_K_L: ~12,6 - 14,8 GB
  - IQ4_XS: ~15,4 GB
  - Q4_K_S / Q4_K_M: ~16,2 - 17,0 GB
  - Q5_K_S / Q5_K_M: ~19,4 - 19,9 GB
  - Q6_K: ~23,0 GB
  - Q8_0: ~29,7 GB
  - Modulo multimodal adicional: 2,2 GB (mmproj-Q8_0) o 3,9 GB (mmproj-f16)
- Cabe en GPUs de consumo:
  - RTX 3090 / RTX 4090 (24 GB): Q4_K_M (17,0 GB) y Q5_K_M (19,9 GB) con margen para contexto; Q6_K (23,0 GB) muy justo.
  - GPUs de 12-16 GB: Q2_K (10,8 GB) y Q3_K_S (12,6 GB), con perdida de calidad apreciable.
- Para Q8_0 (29,7 GB) se recomienda A6000 (48 GB), A100 40/80 GB o H100; tambien es viable repartir capas entre CPU y GPU.
- Opciones de despliegue: llama.cpp (directo, con soporte de las cuantizaciones K-quants e IQ), Ollama (importando el GGUF), LM Studio; para el modelo en safetensors, vLLM y transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-LiberShift-GGUF | 27.854.794.240 | no disponible | apache-2.0 | GGUF en Hugging Face (3.033 descargas) | Variante abliterated/uncensored, multimodal via mmproj |
| Dissuade3/Muse-Glimmer-1.5-30B-LiberShift | ~28B | no disponible | apache-2.0 | safetensors en Hugging Face | Modelo base; mismo linaje, precision completa |
| Otros modelos GGUF abliterated de ~30B de mradermacher | ~30B | no disponible | segun modelo base | GGUF en Hugging Face | Misma metodologia de cuantizacion; resultados no comparables sin benchmarks |

No hay datos publicados que permitan comparar el rendimiento real frente a otras alternativas de tamano similar (por ejemplo, variantes abliterated de familias de 27B-32B). El linaje `Muse-Glimmer-1.5-30B` no aporta informacion en la model card sobre su procedencia original ni su familia de modelos.

## Limitaciones y advertencias

- Modelo uncensored/abliterated: se han eliminado las capas de rechazo, por lo que puede generar contenido danino, ilegal o eticamente problematico sin advertencias. Requiere politicas de uso y moderacion externas en produccion.
- Riesgo de alucinacion: no hay evaluaciones que midan fidelidad; ademas, la eliminacion de la direccion de rechazo puede reducir la cautela en la generacion de afirmaciones.
- Solo ingles declarado; el comportamiento en castellano u otros idiomas no esta garantizado ni documentado.
- Longitud de contexto y arquitectura no documentadas: no se puede planificar el despliegue en tareas de contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad legal sobre el contenido generado recae en el desplegador; el origen y consentimiento de los datos de entrenamiento del modelo base no se documentan en la model card.
- Cuantizaciones Q2_K y Q3_K_S tienen perdida de calidad significativa segun las notas del propio autor (Q3_K_M calificado como "lower quality").
- La model card no describe el proceso de abliteration ni si se deterioran capacidades de razonamiento o conocimiento.
- Repositorio con 0 likes y creado el 21 de diciembre de 2026: sin evidencia externa de uso en produccion ni de evaluaciones independientes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-LiberShift-GGUF
- Modelo base: https://huggingface.co/Dissuade3/Muse-Glimmer-1.5-30B-LiberShift
- Cuantizaciones weighted/imatrix: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-LiberShift-i1-GGUF
- Listado de ficheros del repo: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-LiberShift-GGUF
- Guia de uso de GGUF (ejemplo de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ de peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa del autor de las cuantizaciones: https://www.nethype.de/
