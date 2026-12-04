# JamePeng2023/Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini es un modelo de lenguaje multimodal desarrollado por Thinking Machines, distribuido bajo licencia Apache 2.0. Esta ficha describe la cuantización GGUF publicada por el usuario JamePeng2023, que adapta el modelo base `thinkingmachines/Inkling-2-Mini` para su uso con `llama-cpp-python` y la implementación `llama.cpp` mantenida por JamePeng. El modelo base cuenta con 26.070.385.152 parámetros (aproximadamente 26 mil millones), según el dato real de safetensors del repositorio.

La relevancia de esta publicación radica en que habilita la inferencia del modelo en entornos de CPU/GPU mixtos mediante el formato GGUF, además de soportar decodificación especulativa con los draft models DFlash2 y DSpark, y entrada de imágenes a través de un proyector de visión (`mmproj`). El repositorio incluye cuantizaciones con `imatrix` y está marcado como compatible con endpoints.

La información disponible no detalla la arquitectura interna del modelo base (transformer denso o MoE), la longitud de contexto soportada ni los idiomas, por lo que esos datos se indican como no disponibles. La model card se limita a indicar compatibilidad con `llama-cpp-python`, un ejemplo de chat con imagen y la opción de decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal con proyector de visión) |
| Parametros totales | 26.070.385.152 (~26 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo usa `n_ctx=2048`) |
| Tipos de cuantizacion | GGUF; en el ejemplo se usa `AD-Q4_K`; existen draft models en `Q8_0` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base); incluye `mmproj` en BF16 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base en la documentación proporcionada. Los tags del repositorio indican que se trata de un modelo conversacional (`conversational`) con capacidad multimodal, dado que requiere un proyector de visión (`mmproj-Inkling-2-Mini-BF16.gguf`) para el chat con imágenes. El repositorio es una cuantización GGUF del modelo original de Thinking Machines, no un modelo entrenado desde cero.

La model card menciona el uso de etiquetas think (modo de razonamiento) mediante el argumento `reasoning_effort`, que puede configurarse como `"none"` para desactivar el razonamiento. También documenta soporte para decodificación especulativa con dos tipos de draft model: DFlash2 (`SpeculativeType.DRAFT_DFLASH2`) y DSpark (`SpeculativeType.DRAFT_DSPARK`), con `draft_n_max=4`. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno, según el tag `conversational`.
- Comprensión de imágenes: el ejemplo de la model card muestra una consulta sobre el color dominante de una imagen, procesada mediante el proyector de visión.
- Modo de razonamiento configurable mediante `reasoning_effort` (etiquetas think), desactivable con el valor `"none"`.
- Decodificación especulativa con draft models DFlash2 y DSpark, con hasta 4 tokens de borrador por paso.
- Compatibilidad con endpoints (`endpoints_compatible`).
- Soporte de plantilla de chat embebida: se deja `chat_format` sin definir para usar la plantilla incluida.
- No se documentan explícitamente tool calling, function calling, capacidades de agente, audio ni cobertura multilingüe.

## Casos de uso

- Asistente conversacional con imágenes: el modelo puede responder preguntas sobre el contenido visual de una imagen (por ejemplo, describir su color dominante) combinando el GGUF con el proyector `mmproj-Inkling-2-Mini-BF16.gguf`, lo que resulta útil en aplicaciones de accesibilidad o catalogación de imágenes.
- Despliegue en hardware sin GPU dedicada de gran capacidad: al estar en formato GGUF con cuantización `Q4_K`, puede ejecutarse con `llama-cpp-python` en CPU o con descarga parcial de capas a GPU (`n_gpu_layers`), lo que permite servir el modelo en estaciones de trabajo convencionales.
- Inferencia de baja latencia con decodificación especulativa: integrando los draft models DFlash2 o DSpark se acelera la generación en escenarios de respuesta interactiva, como chatbots en tiempo real.
- Procesamiento por lotes de documentos con imagen: pipelines que combinan texto e imagen en una misma consulta, usando `n_batch` y `n_ubatch` ajustados para mejorar el throughput.
- Prototipado e investigación: al ser Apache 2.0 y estar disponible en GGUF, es adecuado para experimentar con técnicas de decodificación especulativa o comparar cuantizaciones sin restricciones de licencia.
- Integración en aplicaciones Python existentes: la API de `llama-cpp-python` permite incorporar el modelo en servicios ya escritos en Python con un handler multimodal (`GenericMTMDChatHandler`), reduciendo el esfuerzo de integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia, un modelo de ~26 mil millones de parámetros en cuantización Q4 ocupa del orden de 14-16 GB de pesos, a lo que se suma el proyector de visión en BF16 y, opcionalmente, el draft model en Q8_0.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, cabría en GPUs con 24 GB o más (RTX 4090, A100 40 GB, H100) para carga completa; en GPUs de 12-16 GB requeriría descarga parcial de capas.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con la cuantización Q4; en GPUs de 8-12 GB solo con descarga parcial de capas a CPU.
- Opciones de despliegue: `llama-cpp-python` (fork de JamePeng con soporte para Inkling-2-Mini), `llama.cpp`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles. El ejemplo usa `n_ctx=2048`, `n_batch=32` y `n_ubatch=32`, valores que condicionan el rendimiento y que el usuario debe ajustar.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Se trata de un archivo GGUF de prueba ("test GGUF file") según la model card, por lo que no debe asumirse estabilidad para producción sin validación previa.
- No se documentan sesgos conocidos, pero al ser un modelo conversacional de propósito general es probable que herede sesgos de sus datos de entrenamiento (no verificable con la información disponible).
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- Idiomas soportados no documentados: no se garantiza un rendimiento adecuado en castellano.
- Longitud de contexto no documentada; el ejemplo usa 2048 tokens, lo que limita conversaciones largas o documentos extensos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `thinkingmachines/Inkling-2-Mini` en su repositorio original.
- El soporte depende de un fork específico de `llama-cpp-python` (JamePeng/llama-cpp-python), no de la versión upstream, lo que puede afectar al mantenimiento y a la compatibilidad futura.
- El repositorio tiene 0 likes y fue creado y actualizado el mismo día, lo que sugiere una publicación reciente sin validación comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JamePeng2023/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Fork de llama-cpp-python con soporte: https://github.com/JamePeng/llama-cpp-python
