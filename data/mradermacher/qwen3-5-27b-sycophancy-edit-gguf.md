# mradermacher/Qwen3.5-27B-sycophancy-edit-GGUF

## Resumen

Qwen3.5-27B-sycophancy-edit-GGUF es la versión cuantizada en formato GGUF de un modelo derivado de la familia Qwen3.5, publicada por el usuario mradermacher, especializado en la generación de cuantizaciones estáticas para llama.cpp. El modelo original, DennisDD/Qwen3.5-27B-sycophancy-edit, parte de la base Qwen/Qwen3.5-27B (26.895.998.464 parámetros reales según los safetensors) y le aplica ediciones de pesos orientadas a reducir el comportamiento sicofántico (sycophancy) mediante técnicas de edición de pesos, abliteration y herramientas tipo heretic.

La relevancia de esta ficha es doble: por un lado, documenta un caso de modificación conductual de un modelo de 27B mediante edición directa de pesos en lugar de fine-tuning completo; por otro, ofrece el conjunto completo de cuantizaciones GGUF (desde Q2_K hasta Q8_0, más los proyectores multimodales mmproj) para su despliegue local en hardware de consumo. La licencia declarada es Apache 2.0, heredada del modelo base Qwen3.5-27B.

Conviene subrayar que la model card del repositorio es exclusivamente la plantilla estándar de mradermacher para cuantizaciones: no incluye información sobre el proceso de edición de pesos, los datos de entrenamiento, la longitud de contexto ni resultados de evaluación. Todos los datos técnicos no presentes en esa información se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); detalles especificos no disponibles |
| Parametros totales | 26.895.998.464 (~26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; proyectores multimodales mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en (segun metadatos del repositorio) |
| Licencia | apache-2.0 (heredada de Qwen/Qwen3.5-27B) |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repositorio | 189,8 GB (incluye todas las cuantizaciones) |
| Modalidad | Texto y multimodal (presencia de ficheros mmproj) |
| Cuantizacion de tensores de salida | si (output_tensor_quantised: 1) |
| Version de cuantizacion | 2 |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Qwen3.5 en su variante de 27B, un transformer denso con aproximadamente 26,9 mil millones de parámetros. La model card del repositorio cuantizado no aporta detalles sobre el número de capas, dimensión oculta, mecanismo de atención ni innovaciones específicas (atención lineal, decodificación especulativa, etc.), por lo que estos datos se consideran no disponibles.

El aspecto diferencial del modelo es la edición de pesos: el autor del modelo base (DennisDD) aplicó técnicas de edición directa de pesos —etiquetadas como "sycophancy", "abliteration", "heretic" y "weight-editing"— con el objetivo de reducir la tendencia del modelo a adular o complacer al usuario por encima de la veracidad. No se especifican en la información disponible el dataset utilizado, el número de tokens de entrenamiento, ni si hubo fases de RLHF o DPO. La presencia de ficheros mmproj indica que el modelo conserva capacidades multimodales (visión), aunque no se detalla el codificador visual empleado.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.5-27B.
- Comportamiento sicofántico reducido mediante edición de pesos: se espera una menor tendencia a validar afirmaciones incorrectas del usuario, aunque no hay evaluaciones publicadas que lo cuantifiquen.
- Capacidades multimodales: la presencia de los ficheros mmproj-Q8_0 y mmproj-f16 sugiere soporte de entrada de imágenes en llama.cpp, aunque no se documenta el alcance.
- Razonamiento y generación de código: capacidades propias de la familia Qwen3.5, sin datos específicos publicados para esta variante.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: los metadatos solo declaran inglés (en); no se confirma soporte de otros idiomas.
- Modo thinking: no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (16,9 GB) y Q4_K_S (15,7 GB) permiten ejecutar un modelo de 27B en GPUs con 24 GB de VRAM, como la RTX 4090, usando llama.cpp u Ollama.
- Asistentes conversacionales que requieran menor adulación: en escenarios de tutoría o asesoramiento donde el modelo deba corregir al usuario en lugar de validarlo, la edición de sycophancy resulta directamente relevante, aunque su eficacia no está medida públicamente.
- Procesamiento de documentos con imágenes: gracias a los proyectores mmproj, puede emplearse en pipelines de extracción de información de capturas, formularios o diagramas dentro de llama.cpp.
- Experimentación en investigación sobre edición de pesos: sirve como caso de estudio reproducible para comparar el comportamiento antes y después de la abliteration y la edición de sycophancy sobre una misma base Qwen3.5-27B.
- Prototipado de chatbots en inglés: al ser el único idioma declarado, es adecuado para productos orientados a audiencias anglófonas en fase de prueba.
- Inferencia en CPU o configuraciones híbridas: la cuantización Q2_K (11,2 GB) y Q3_K_S (12,2 GB) permiten ejecución con RAM suficiente en equipos sin GPU dedicada, a costa de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto, aproximada a partir del tamano de cada cuantizacion):
  - Q8_0: ~28,7 GB de pesos; requiere 32 GB o mas de VRAM o descarga parcial a RAM.
  - Q6_K: ~22,2 GB; ajustado en GPUs de 24 GB con contexto corto.
  - Q5_K_M: ~19,5 GB; viable en 24 GB.
  - Q4_K_M: ~16,9 GB; recomendado para 24 GB (RTX 3090, RTX 4090, A10G).
  - Q4_K_S: ~15,7 GB; misma franja que Q4_K_M.
  - IQ4_XS: ~15,6 GB; alternativa de menor tamano con calidad cercana a Q4.
  - Q3_K_L / Q3_K_M / Q3_K_S: 14,9 / 13,6 / 12,2 GB; viables en GPUs de 16 GB.
  - Q2_K: ~11,2 GB; para GPUs de 12-16 GB o ejecucion parcial en CPU.
- GPUs recomendadas: A100 40/80 GB o H100 para Q8_0 sin compromisos; RTX 4090, RTX 3090 o A10G de 24 GB para Q4_K_M y Q5; RTX 4080/4070 Ti Super de 16 GB para Q3.
- Cabe en GPU de consumo: si, desde Q4_K_M en una RTX 4090 y desde Q3 en tarjetas de 16 GB; Q2_K en tarjetas de 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; los ficheros mmproj habilitan la ruta multimodal en llama.cpp.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-27B-sycophancy-edit-GGUF (este) | ~26,9 B | no disponible | Apache 2.0 | GGUF (11 cuantizaciones) | Edicion de sycophancy; multimodal via mmproj |
| DennisDD/Qwen3.5-27B-sycophancy-edit | ~26,9 B | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar; mismo comportamiento |
| Qwen/Qwen3.5-27B | ~26,9 B | no disponible | Apache 2.0 | safetensors | Base sin editar; comportamiento sicofantico original |
| Otras cuantizaciones de Qwen3.5-27B | ~26,9 B | no disponible | Apache 2.0 | GGUF | Sin edicion conductual; referencia de calidad base |

No se dispone de datos de rendimiento comparado (benchmarks) para establecer diferencias cuantitativas entre estas variantes.

## Limitaciones y advertencias

- La edición de pesos para reducir la sycophancy no está evaluada con benchmarks publicados; no hay garantía de que el comportamiento sicofántico se haya eliminado ni de que no se hayan degradado otras capacidades (razonamiento, instrucciones, coherencia).
- Las técnicas de abliteration y edición de pesos pueden introducir artefactos, respuestas incoherentes o pérdida de capacidad de rechazo ante peticiones dañinas; conviene auditar el modelo antes de usarlo en producción.
- Riesgo de alucinación inherente a los modelos de ~27B, no mitigado por la edición de pesos.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está verificado.
- Longitud de contexto no documentada en esta ficha; debe consultarse la model card del modelo base Qwen3.5-27B antes de asumir ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero al ser un derivado editado conviene revisar los términos del modelo base y citar correctamente la cadena de autoría (Qwen, DennisDD, mradermacher).
- El repositorio pesa 189,8 GB en total; la descarga selectiva de una sola cuantización es imprescindible para no saturar el almacenamiento.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan la calidad de forma notable; para producción se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.5-27B-sycophancy-edit-GGUF
- Modelo base editado: https://huggingface.co/DennisDD/Qwen3.5-27B-sycophancy-edit
- Modelo original Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-27B/blob/main/LICENSE
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Qwen3.5-27B-sycophancy-edit-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3.5-27B-sycophancy-edit-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
