# hiteshluke/arcstage-models

## Resumen

ArcStage models es un repositorio de Hugging Face publicado por el usuario hiteshluke que distribuye los archivos de pesos que la aplicación ArcStage descarga tras su instalación. No contiene un modelo propio: empaqueta variantes cuantizadas en GGUF de LFM2.5-VL-450M, un modelo multimodal de Liquid AI, junto con su proyector multimodal (mmproj). El repositorio pesa 0,6 GB y sus metadatos del Hub indican 354.483.968 parámetros de pesos completos, en línea con un modelo de 450 millones de parámetros.

Su relevancia es práctica: agrupa en un único repositorio las cuantizaciones Q3_K_M y Q4_K_M del modelo de texto y los proyectores Q4_0 y Q8_0, de modo que la aplicación cliente puede descargar todo lo necesario para inferencia local multimodal con llama.cpp o motores compatibles con GGUF. Incluye archivos modificados por el autor (re-cuantizados desde los F16 de Liquid AI) y copias sin cambios de los originales.

El modelo subyacente es un modelo de visión y lenguaje pequeño (VL) pensado para ejecución en dispositivos con recursos limitados, licenciado bajo la LFM Open License v1.0. No hay información pública en el repositorio sobre datos de entrenamiento, benchmarks ni idiomas soportados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2.5-VL-450M de Liquid AI; familia LFM2) |
| Parametros totales | 354.483.968 (metadatos del Hub); el modelo base se denomina 450M |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q3_K_M (texto), Q4_K_M (texto), Q4_0 (mmproj), Q8_0 (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF (archivos .gguf y mmproj .gguf) |

## Arquitectura y entrenamiento

No hay información en el repositorio sobre la arquitectura interna del modelo base LFM2.5-VL-450M: ni número de capas, ni tipo de atención, ni dimensiones. Se sabe únicamente que es un modelo multimodal de Liquid AI de la familia LFM2, distribuido originalmente en formato GGUF junto a un archivo de proyección multimodal (mmproj) necesario para el procesamiento de imágenes.

Tampoco se documenta el entrenamiento: no se indican tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. Los archivos de este repositorio no son entrenados por el autor: son cuantizaciones derivadas de los ficheros F16 publicados por Liquid AI. En concreto, el autor indica haber re-cuantizado a Q3_K_M y Q4_0 para reducir el tamaño, y haber copiado sin cambios las variantes Q4_K_M y Q8_0.

## Capacidades

- Generación de texto conversacional: los tags del repositorio incluyen "conversational", por lo que el modelo está orientado a diálogo.
- Procesamiento multimodal: la presencia de archivos mmproj (proyector de visión) indica capacidad de entrada de imágenes junto con texto.
- Inferencia local en formato GGUF, compatible con motores como llama.cpp y derivados.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que el repositorio puede servirse mediante la infraestructura de endpoints del Hub.
- El resto de capacidades del modelo base (tool calling, agentes, matemáticas, código, multilingüismo) no está documentado en la información disponible.

## Casos de uso

- Aplicación de escritorio ArcStage: descarga estos ficheros tras la instalación para ofrecer funciones de visión y lenguaje sin conexión; el repositorio está pensado exactamente para este escenario.
- Captura y descripción de imágenes en local: el modelo, con su proyector mmproj, puede recibir una imagen y generar una descripción o respuesta textual, útil en aplicaciones donde no se quieren enviar datos a servidores externos.
- Asistencia conversacional offline en dispositivos modestos: con 354 M parámetros y cuantización Q4 (del orden de 250-300 MB para el texto), cabe en equipos con poca memoria y sin GPU dedicada.
- Prototipado rápido de apps multimodal con GGUF: los cuatro ficheros permiten elegir el equilibrio entre tamaño y calidad (Q3 más ligero, Q4 más fiel, mmproj Q8 mayor precisión en la proyección visual).
- Integración en pipelines de CI o entornos con cuota de almacenamiento: el repositorio completo ocupa 0,6 GB, lo que facilita versionar y descargar todo el conjunto de una sola vez.
- Evaluación de modelos VL pequeños para investigación: como referencia reproducible de cuantización de un modelo VL de Liquid AI, comparando variantes Q3_K_M y Q4_K_M sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; por el tamaño del repositorio (0,6 GB con todas las variantes), cada cuantización individual de texto Q3_K_M o Q4_K_M ocupa del orden de cientos de MB, y el mmproj Q4_0/Q8_0 unos cientos de MB adicionales.
- GPU recomendadas: no disponible; por tamaño, el modelo es apto para cualquier GPU con 2 GB o más de memoria, sin necesidad de GPU dedicada.
- Cabe en GPU de consumo: sí, con alta probabilidad en cualquier GPU de consumo actual (RTX 3060, RTX 4090, iGPU con memoria compartida), dado el tamaño reducido del modelo.
- Opciones de despliegue: llama.cpp y runtimes compatibles con GGUF (LlamaChat, Ollama si se empaqueta en Modelfile, servidores GGUF); el tag "endpoints_compatible" indica soporte de endpoints del Hub.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| arcstage-models (este repo) | 354 M (450M nominal) | no disponible | lfm1.0 | Hugging Face (hiteshluke) |
| LiquidAI/LFM2.5-VL-450M-GGUF | 450 M | no disponible | LFM Open License v1.0 | Hugging Face (LiquidAI) |
| LFM2.5-VL-450M (F16, fuente original) | 450 M | no disponible | LFM Open License v1.0 | no verificada en la información |

El repositorio de ArcStage es esencialmente una réplica reducida del GGUF oficial de Liquid AI, con re-cuantización Q3_K_M y Q4_0 para ahorrar espacio. No se dispone de datos de rendimiento para comparar.

## Limitaciones y advertencias

- No es un modelo original: es una redistribución con cuantizaciones modificadas de LFM2.5-VL-450M; cualquier limitación del modelo base aplica.
- Licencia lfm1.0 (LFM Open License v1.0): puede tener restricciones para uso comercial; hay que revisar los términos en el enlace de licencia antes de producir con él.
- Las cuantizaciones Q3_K_M y Q4_0 realizadas por el autor pueden degradar la calidad de salida frente a los F16 originales; no hay evaluación publicada del impacto.
- Sin datos de benchmarks, contexto ni idiomas: no se puede valorar el rendimiento real del modelo en tareas concretas.
- Al tratarse de un modelo pequeño (450 M), cabe esperar riesgo de alucinación y menor capacidad de razonamiento que modelos de varios miles de millones de parámetros.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; sin comunidad que valide los archivos.
- El autor declara haber modulado los ficheros (quantized by us), pero no se detalla el proceso ni la herramienta empleada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hiteshluke/arcstage-models
- Modelo base GGUF de Liquid AI: https://huggingface.co/LiquidAI/LFM2.5-VL-450M-GGUF
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM2.5-VL-450M-GGUF/blob/main/LICENSE
