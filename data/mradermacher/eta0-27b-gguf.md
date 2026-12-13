# mradermacher/ETA0-27B-GGUF

## Resumen

ETA0-27B es un modelo de visión-lenguaje orientado a robótica y razonamiento encarnado (embodied reasoning), desarrollado originalmente por OpenMOSS-Team. La versión aquí descrita es una cuantización GGUF estática publicada por mradermacher a partir de los pesos originales en safetensors. El modelo combina comprensión de imágenes con generación de texto y soporte de tool calling, lo que lo hace adecuado para tareas donde un agente debe interpretar escenas visuales y emitir acciones o llamadas a funciones.

Con 27.320.697.856 parámetros totales (aproximadamente 27,3 mil millones), ETA0-27B se sitúa en la franja de modelos densos de gran tamano que requieren hardware de gama alta para inferencia en precisión completa, pero que pueden desplegarse en GPU de consumo mediante cuantización agresiva (Q4_K_M en torno a 17 GB). La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que la cuantización GGUF permite ejecutar un modelo de robótica y visión-lenguaje en entornos locales con llama.cpp u Ollama, algo poco habitual en esta categoría, donde predominan pesos en safetensors pensados para servidores con vLLM o TGI. No obstante, la información pública disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de visión-lenguaje, según tags; detalles internos no especificados) |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; además mmproj en Q8_0 y f16 para la parte multimodal |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base está en safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la documentación proporcionada. Los tags del repositorio indican que se trata de un modelo de visión-lenguaje (vision-language) orientado a robótica (robotics) y con soporte de tool calling, construido sobre un transformer. El modelo base es OpenMOSS-Team/ETA0-27B, del cual esta publicación es una conversión a GGUF. El proceso de cuantización fue realizado por mradermacher con quantize_version 2 y output_tensor_quantised 1, generando cuantizaciones estáticas (no ponderadas por imatrix, según indica el autor).

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o decodificación especulativa. Tampoco se detalla la innovación técnica del modelo más allá de su naturaleza multimodal y su orientación a robótica.

## Capacidades

- Generación de texto y razonamiento general en inglés.
- Comprensión de imágenes (vision-language): el repositorio incluye ficheros mmproj (proyección multimodal) necesarios para procesar entradas visuales.
- Soporte de tool calling / function calling, según los tags del repositorio.
- Orientación a robótica y razonamiento encarnado, lo que sugiere capacidad para interpretar escenas y emitir acciones o comandos estructurados.
- Conversacional (tag conversational), apto para diálogo multi-turno.
- Capacidades multilingües limitadas al inglés según la metadata del modelo.
- No se documentan capacidades de audio ni modos de razonamiento extendido (thinking) en la información disponible.

## Casos de uso

- Robótica de manipulación asistida: el modelo puede recibir imágenes de una cámara y texto de instrucción para generar comandos de alto nivel o llamadas a funciones que un controlador robótico ejecute, aprovechando su naturaleza vision-language y su soporte de tool calling.
- Automatización de tareas de inspección visual: dado un flujo de imágenes, el modelo puede describir defectos, clasificar escenas o generar informes en texto, integrándose en pipelines de control de calidad.
- Agentes conversacionales con percepción visual: en entornos donde el usuario adjunta capturas o fotos, el modelo mantiene diálogo multi-turno en inglés y puede invocar herramientas externas para consultar APIs o bases de datos.
- Prototipado de asistentes para entornos simulados: al poder ejecutarse en local mediante GGUF (Q4_K_M ~17 GB), permite iterar en investigación de robótica sin depender de infraestructura cloud.
- Generación de código de control y scripts: aunque no se detalla su rendimiento en código, el soporte de tool calling y su tamano permiten integrarlo en flujos donde el modelo traduce instrucciones en lenguaje natural a llamadas de API o fragmentos de código de control.
- Investigación en razonamiento encarnado: sirve como base para experimentos de percepción-acción en laboratorio, con la ventaja de una licencia Apache 2.0 que no restringe la publicación de resultados ni el uso comercial.
- Despliegue en estaciones de trabajo con GPU única: la cuantización Q4_K_S (16 GB) o Q5_K_M (19,8 GB) permite ejecutar el modelo en GPUs de consumo de gama alta para demos y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 11,4 GB (Q2_K) y 29,2 GB (Q8_0); para calidad razonable se recomienda Q4_K_M (~17,1 GB) o Q5_K_M (~19,8 GB). La parte multimodal requiere además el fichero mmproj (0,7 GB en Q8_0 o 1,0 GB en f16).
- GPU recomendadas: para precisión completa (f16, no incluida en este repo pero implícita en ~54 GB) se necesitan A100 80 GB o H100; para cuantizaciones Q4/Q5, una RTX 4090 (24 GB) es suficiente; Q8_0 requiere 32 GB o más (A100 40 GB, RTX 6000 Ada).
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con Q4_K_M, Q5_K_M o Q6_K; en GPUs de 16 GB solo con Q3_K_L o IQ4_XS, con posible offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de hardware adecuado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría (visión-lenguaje para robótica de ~27B). Se indica "no disponible" para parámetros de rendimiento y contexto de alternativas, ya que no se han proporcionado datos de benchmarks ni especificaciones de modelos comparables en la información de referencia.

## Limitaciones y advertencias

- Idioma: el modelo declara únicamente inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Contexto: se desconoce la longitud máxima de contexto, lo que impide planificar despliegues con documentos largos o historiales extensos.
- Alucinación: al no publicarse benchmarks ni evaluaciones de fidelidad, existe riesgo de respuestas inventadas, especialmente en tareas de percepción visual o razonamiento encarnado.
- Sesgos: no se documentan análisis de sesgos; al ser un modelo entrenado principalmente en inglés, puede reflejar sesgos culturales y lingüísticos de sus datos de entrenamiento.
- Cuantizaciones: las versiones Q2_K y Q3_K_M degradan la calidad según las notas del propio autor; para producción se recomienda Q4_K_M o superior.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original (OpenMOSS-Team/ETA0-27B) por si hubiera términos adicionales no reflejados en la metadata.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y las cuantizaciones ponderadas por imatrix no están disponibles, lo que limita la validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ETA0-27B-GGUF
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Página de descargas del autor: https://hf.tst.eu/model#ETA0-27B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
