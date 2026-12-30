# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive

## Resumen

Qwen3.8-27B-Abliterated-MTP-GGUF-Archive es una publicacion no oficial de la comunidad, distribuida por GCSA-AiLab, que empaqueta en un unico repositorio de archivo varias cuantizaciones GGUF del modelo Qwen/Qwen3.8-27B. El modelo base es un modelo de lenguaje denso de 27.000 millones de parametros (26.895.998.464 pesos reportados en los metadatos del Hub) con arquitectura Qwen3.5, 64 capas y soporte nativo de comprension de imagen y video, pensado para tareas de texto-imagen-a-texto, generacion de codigo y planificacion multi-paso con uso de herramientas.

La variante que nos ocupa incorpora dos modificaciones sobre el modelo original: por un lado, un proceso de "abliteration" (etiquetado como *abliterix*) que altera experimentalmente el comportamiento de rechazo del modelo; por otro, la inclusion de un archivo opcional de Multi-Token Prediction (MTP) orientado a decodificacion especulativa en llama.cpp. El repositorio actua como archivo agregado de 91,0 GB que reune las cuantizaciones Q4_K_S (14,985 GiB), Q4_K_M (15,897 GiB), Q6_K (21,142 GiB) y Q8_0 (27,218 GiB), mas el archivo MTP en BF16.

Su relevancia practica radica en que permite ejecutar localmente un modelo multimodal de 27B con ventana nativa de 262.144 tokens (ampliable a 1.000.000 con YaRN) sobre hardware de consumo mediante llama.cpp, a la vez que advierte explicitamente de que la reduccion de filtros de seguridad hace que no sea apto para produccion publica sin supervision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 64 capas; cada grupo combina 3 capas Gated DeltaNet y 1 capa de atencion con compuertas; soporta Multi-Token Prediction (MTP) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 tokens con YaRN |
| Tipos de cuantizacion | GGUF Q4_K_S (14,985 GiB), Q4_K_M (15,897 GiB), Q6_K (21,142 GiB), Q8_0 (27,218 GiB); archivo MTP opcional en BF16 |
| Idiomas soportados | Multilingue (sin listado completo de idiomas en la informacion disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); archivo MTP en BF16; requiere archivo `mmproj` emparejado para entrada de imagen |

Otros datos del repositorio: 3.358 descargas, 1 like, tamano total del repositorio 91,0 GB, creado el 19 de agosto de 2026 y actualizado el 30 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de 64 capas que sustituye la atencion clasica por una mezcla hibrida: cada grupo de capas contiene tres capas Gated DeltaNet (un mecanismo de atencion lineal recurrente) seguidas de una capa de atencion con compuertas. Esta combinacion es la responsable de sostener una ventana de 262.144 tokens sin el coste cuadratico de un transformer de atencion completa, y de poder extenderse a 1.000.000 de tokens mediante YaRN. El modelo es nativamente multimodal: procesa texto, imagenes y video y produce texto, codigo o peticiones de llamada a herramientas.

Sobre ese modelo base, la version de GCSA-AiLab aplica dos intervenciones. La primera es la "abliteration" (etiquetada como *abliterix*), que suprimiria direcciones de activacion asociadas al rechazo; el repositorio la describe como un ajuste experimental que "puede alterar las salvaguardas" y recomienda validar salidas y medidas de seguridad antes de usar. La segunda es el soporte MTP: un archivo BF16 opcional compartido por todas las cuantizaciones que habilita prediccion de multiples tokens para decodificacion especulativa en llama.cpp, con el que se reduce la latencia de generacion autoconsistente sin cambiar el modelo principal.

No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni detalles del proceso de ajuste en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multilingue en formato chat.
- Comprension nativa de imagenes y video (pipeline `image-text-to-text`), incluyendo diagramas tecnicos y documentos, con carga del archivo `mmproj` correspondiente.
- Generacion de codigo y respuesta a preguntas tecnicas.
- Planificacion multi-paso con ajuste de los siguientes pasos a partir de los resultados devueltos por herramientas.
- Emision de peticiones de llamada a herramientas (tool calling / function calling).
- Razonamiento con nivel de esfuerzo ajustable por peticion.
- Soporte de decodificacion especulativa mediante el archivo MTP opcional.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp.
- No se documentan capacidades de audio ni de generacion de imagen en la informacion disponible.

## Casos de uso

- Analisis de documentacion tecnica: el modelo puede recibir capturas de diagramas, planos o tablas tecnicas junto a una pregunta en texto y devolver una explicacion estructurada, aprovechando la ventana de 262.144 tokens para incluir el documento completo mas el historial de la conversacion.
- Revision de codigo en pipelines de CI/CD: con soporte de tool calling, puede integrarse como paso de un pipeline que recibe el diff, invoca herramientas de analisis y emite comentarios de revision; la decodificacion especulativa via MTP reduce el tiempo de generacion en ejecuciones repetitivas.
- Asistentes de atencion al cliente con contexto largo: la ventana nativa de 262.144 tokens permite mantener conversaciones multi-turno con el historial completo y documentos de politicas incluidos, sin necesidad de resumen previo.
- Inspeccion de video para soporte operativo: el modelo puede responder preguntas sobre el contenido de un video (por ejemplo, grabaciones de incidencias) combinando fotogramas y texto, siempre que el entorno de ejecucion cargue el `mmproj` emparejado.
- Agentes de investigacion en entorno controlado: la capacidad de planificar y revisar pasos en funcion de resultados de herramientas permite construir agentes de busqueda y sintesis sobre corpus propios, con el nivel de razonamiento ajustado por peticion para controlar coste de tokens.
- Extraccion de informacion de formularios y documentos escaneados: al aceptar imagen y texto, puede transcribir y normalizar campos de documentos en lote; la cuantizacion Q4_K_M (15,897 GiB) permite desplegarlo en una unica GPU de consumo con el prompt y las imagenes en contexto.
- Evaluacion de seguridad y red-teaming: dado que la variantelimina parte del comportamiento de rechazo, resulta util como sujeto de pruebas para medir la eficacia de filtros y sistemas de moderacion en un entorno aislado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni mediciones de throughput o latencia.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin KV cache): Q4_K_S ~14,985 GiB; Q4_K_M ~15,897 GiB; Q6_K ~21,142 GiB; Q8_0 ~27,218 GiB. Hay que sumar el archivo `mmproj` para entrada de imagen, el KV cache (que crece con la longitud de contexto) y el archivo MTP BF16 si se activa la decodificacion especulativa.
- GPU recomendadas: la cuantizacion Q4_K_M encaja en una RTX 4090 (24 GB) o una RTX 3090 (24 GB) con margen para contexto moderado; Q6_K y Q8_0 requieren 24-32 GB y son mas comodas en A6000 (48 GB), L40S (48 GB), A100 (80 GB) o H100 (80 GB).
- Cabe en GPU de consumo: si, en tarjetas de 24 GB con Q4_K_S o Q4_K_M; con Q6_K y Q8_0 se requiere una tarjeta de 32 GB o repartir el modelo entre GPU y CPU.
- Opciones de despliegue: llama.cpp (formato nativo y unico runtime documentado en el repositorio), Ollama, LM Studio y, con conversion previa, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MTP-GGUF-Archive (este) | 27B denso | 262.144 (1M con YaRN) | Apache-2.0 | GGUF en llama.cpp |
| Qwen/Qwen3.8-27B (base oficial) | 27B denso | 262.144 (1M con YaRN) | Apache-2.0 | Pesos originales; sin ablitation ni MTP |
| Variantes GGUF Q4_K_M del modelo base | 27B denso | 262.144 | Apache-2.0 | Cuantizaciones por separado, sin alteracion de rechazo |

No se dispone de datos de rendimiento que permitan una comparativa cuantitativa con otros modelos de la misma categoria.

## Limitaciones y advertencias

- La model card declara que el filtrado de seguridad se ha reducido significativamente y que el modelo puede generar contenido sensible, controvertido o inapropiado; exige revision rigurosa de las salidas.
- El propio repositorio lo describe como no adecuado para todos los publicos, incluidos escenarios publicos, usuarios menores de edad o aplicaciones con requisitos altos de seguridad.
- Se recomienda uso en investigacion, pruebas o entornos controlados y evitar el despliegue directo en produccion o en aplicaciones comerciales de cara al publico.
- La ablitation es experimental y puede alterar salvaguardas de forma no prevista; requiere validacion y monitorizacion en tiempo real con revision humana.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados en la informacion disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el uso debe cumplir la normativa aplicable y los terminos agregados por el autor; la responsabilidad legal y etica recae en el usuario.
- La entrada de imagen exige un proyecto visionario (`mmproj`) emparejado y un runtime que soporte esta arquitectura; cargar el GGUF con un runtime no compatible desactivara o rompera la multimodalidad.
- El repositorio de archivo es de 91,0 GB; la propia model card advierte de que hay que descargar solo la carpeta de la cuantizacion deseada para evitar bajarse la coleccion completa.
- No se documenta la lista completa de idiomas soportados dentro de la etiqueta "multilingual", por lo que la calidad por idioma no puede verificarse a priori.
- Al ser una derivacion no oficial, no cuenta con soporte del equipo de Qwen y las correcciones o actualizaciones dependen del autor de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuracion oficial: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Licencia upstream: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Cuantizacion Q4_K_M: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M
- Cuantizacion Q4_K_S: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_S
- Cuantizacion Q6_K: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q6_K
- Cuantizacion Q8_0: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q8_0
- Archivo MTP BF16: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-BF16
- Guia tecnica (ingles): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/main/docs/technical-en.md
- Guia tecnica (chino simplificado): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/main/docs/technical-zh-CN.md
- Guia de uso (ingles): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/main/docs/en.md
