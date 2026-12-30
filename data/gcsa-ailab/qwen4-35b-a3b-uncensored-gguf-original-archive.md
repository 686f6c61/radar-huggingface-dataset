# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive es un archivo publico de cuantizaciones GGUF de un modelo de lenguaje y vision basado en mezcla de expertos (MoE), derivado del modelo Qwen4-35B-A3B-FP8 de Qwen y publicado por el usuario GCSA-AiLab. El modelo combina una columna vertebral de lenguaje de 35.000 millones de parametros que activa aproximadamente 3.000 millones por token, a la que se anaden componentes separados: 20.000 millones de parametros para embeddings de n-gramas y 2.000 millones para prediccion multi-token (MTP). La variante de este repositorio es una version sin censura ("uncensored") de ese modelo, orientada a usos de investigacion.

El modelo esta disenado para documentos largos, programacion y tareas de varios pasos, con capacidad de entrada de texto, imagenes y video, y salida de texto o codigo. Su ventana de contexto nativa alcanza 1.048.576 tokens gracias a una atencion que alterna capas lineales y dispersas, lo que reduce el cache necesario en secuencias muy largas.

El repositorio actua como archivo de coleccion: agrupa tres variantes de cuantizacion (Q4_K_M, Q6_K y Q8_0), un archivo opcional de MTP y un proyector multimodal (mmproj) para entrada de imagen. Se distribuye bajo licencia Apache 2.0 y soporta ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de 40 capas con atencion alterna lineal y dispersa; modelo de vision-lenguaje |
| Parametros totales | 35B en la columna vertebral de lenguaje + 20B de embeddings de n-gramas + 2B de MTP (55.518.065.792 segun metadatos del Hub) |
| Parametros activos | ~3B por token (A3B) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | GGUF: Q4_K_M (32,644 GiB), Q6_K (39,089 GiB), Q8_0 (46,355 GiB) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF dividido en 21 shards por variante; proyector mmproj Q8_0; archivo MTP opcional Q8_0 |

## Arquitectura y entrenamiento

Qwen4-35B-A3B es un modelo de mezcla de expertos compuesto por 40 capas. La columna vertebral de lenguaje tiene 35.000 millones de parametros y activa alrededor de 3.000 millones por token. Ademas, integra componentes separados: 20.000 millones de parametros dedicados a embeddings de n-gramas y 2.000 millones para prediccion multi-token (MTP), que permite decodificacion especulativa si el runtime la soporta. La arquitectura alterna atencion lineal y atencion dispersa (sparse attention) para reducir de forma significativa el consumo de memoria de cache en secuencias de hasta un millon de tokens.

El modelo es multimodal: acepta texto, imagenes y video como entrada, y genera texto o codigo. La entrada de imagen requiere cargar el proyector de vision (`mmproj`) correspondiente en un runtime compatible. Los detalles sobre el dataset de entrenamiento, numero de tokens, composicion y uso de tecnicas de alineacion como RLHF o DPO no estan disponibles en la informacion proporcionada. La variante publicada por GCSA-AiLab es una version sin censura del checkpoint oficial Qwen4-35B-A3B-FP8.

## Capacidades

- Generacion de texto y codigo, con soporte de razonamiento de varios pasos.
- Comprension de imagenes y video (requiere el proyector mmproj y un runtime compatible).
- Comparacion de capturas de interfaz con codigo fuente (caso de uso destacado en la model card).
- Ajuste del esfuerzo de razonamiento o solicitud de respuesta directa.
- Procesamiento de documentos largos gracias a una ventana nativa de 1.048.576 tokens.
- Capacidades multilingues en ingles y chino.
- Soporte de prediccion multi-token (MTP) opcional para decodificacion especulativa.
- Formato conversacional (`conversational`) y compatible con endpoints.
- No se documenta explicitamente soporte de tool calling ni de function calling en la informacion disponible.
- Etiquetas think: la model card no menciona literalmente etiquetas de razonamiento; indica que se puede ajustar el esfuerzo de razonamiento, pero no se especifica el mecanismo.

## Casos de uso

- Revision de interfaz frente a codigo: el modelo puede recibir una captura de pantalla y el CSS asociado para localizar el fallo (por ejemplo, un boton de pago oculto) y proponer el cambio minimo junto con una prueba para pantallas estrechas.
- Analisis de documentos extensos: con 1.048.576 tokens de contexto, permite resumir o consultar manuales tecnicos, expedientes o repositorios completos sin trocear agresivamente el material.
- Asistencia de programacion en pipelines: integracion como generador de codigo o revisor en herramientas locales de desarrollo mediante runtimes GGUF, aprovechando el bajo coste de memoria que ofrece la activacion de 3B parametros por token.
- Procesamiento de video para analisis de contenido: transcripcion y descripcion de secuencias de video combinando la entrada multimodal con el contexto largo.
- Investigacion sobre modelos sin censura: al ser una variante "uncensored", sirve para estudiar el comportamiento de modelos sin filtros de seguridad en entornos controlados.
- Despliegue local en estaciones de trabajo con 64-96 GB de memoria o VRAM: las cuantizaciones Q4_K_M y Q6_K facilitan ejecucion con llama.cpp u Ollama para prototipos y pruebas aisladas.
- Comparacion multilingue ingles-chino: generacion y traduccion entre ambos idiomas en tareas de documentacion tecnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: Q4_K_M requiere al menos ~32,6 GiB solo para los pesos; Q6_K ~39,1 GiB; Q8_0 ~46,4 GiB. A esto hay que sumar el proyector mmproj Q8_0 y la memoria de cache de contexto, que crece con la longitud de secuencia.
- El tamaño del repositorio completo es de 101,9 GB, por lo que conviene descargar solo una variante.
- No cabe en GPU de consumo de 24 GB (RTX 4090) en ninguna de las cuantizaciones listadas, ni siquiera con offload parcial a RAM.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para Q8_0; Q4_K_M puede ejecutarse en una GPU de 48 GB (A6000, L40) o en Apple Silicon con memoria unificada de 64 GB o superior.
- Opciones de despliegue: runtimes GGUF como llama.cpp, Ollama, LM Studio o vLLM con soporte GGUF (si está disponible para esta arquitectura). Tambien existe una variante MLX para Apple Silicon.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad en GGUF |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este archivo) | 55B (35B activables ~3B) | 1.048.576 | Apache 2.0 | Q4_K_M, Q6_K, Q8_0 |
| Qwen4-35B-A3B-FP8 (oficial) | 35B (~3B activos) | 1.048.576 | no disponible | version FP8 oficial |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive (base del GGUF) | 55B (~3B activos) | no disponible | Apache 2.0 | archivo base sin cuantizar |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive | no disponible | no disponible | Apache 2.0 | formato MLX |

No se dispone de benchmarks comparativos para establecer diferencias de rendimiento con los modelos citados.

## Limitaciones y advertencias

- Variante "uncensored": al haber sido modificada para eliminar filtros de seguridad, es previsible un mayor riesgo de generar contenido sensible, sesgado o inapropiado; debe usarse con evaluacion adicional en entornos de produccion.
- Riesgo de alucinacion tipico de los modelos de lenguaje; con ventanas de 1 millon de tokens conviene verificar las citas y no asumir que todo el contexto se atiende con la misma calidad.
- Se requiere el proyector mmproj Q8_0 correspondiente para cualquier entrada de imagen o video; sin el no hay capacidades visuales.
- El archivo de MTP es opcional y solo funciona en runtimes que lo soporten.
- La model card esta en ingles; los idiomas listados son ingles y chino, sin garantia de calidad en castellano.
- Los tamaños indicados para los GGUF excluyen la memoria adicional de cache de contexto y del propio runtime.
- La variante Q8_0 (46,4 GiB) supera la memori
