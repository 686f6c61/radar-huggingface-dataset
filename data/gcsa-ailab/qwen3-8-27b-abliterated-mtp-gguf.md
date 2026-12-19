# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF

## Resumen

Qwen3.8-27B-Abliterated-MTP-GGUF es una compilación de cuantizaciones GGUF publicada por GCSA-AiLab, un derivado comunitario no oficial del modelo Qwen/Qwen3.8-27B. El modelo base es un transformer denso de 27.000 millones de parámetros con arquitectura híbrida que combina capas Gated DeltaNet y capas de atención con compuerta, además de soporte nativo para comprensión de imagen y vídeo y predicción multi-token (MTP). La variante "Abliterated" aplica modificaciones experimentales al comportamiento de rechazo del modelo original.

El interés de esta publicación radica en que ofrece el modelo en formato GGUF listo para llama.cpp, con cuantizaciones que van de Q4_K_S (14,985 GiB) a Q8_0 (27,218 GiB), lo que permite ejecutar un modelo multimodal de 27B en hardware de consumo. Además, incluye un fichero MTP opcional para decodificación especulativa, que puede acelerar la inferencia. La ventana de contexto es de 262.144 tokens nativos, ampliable a 1.000.000 con YaRN.

Se trata de un archivo público con fines de evaluación y experimentación, con licencia Apache-2.0 heredada del modelo upstream. Al ser un derivado con alteraciones en el comportamiento de rechazo, requiere validación de seguridad antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido: 64 capas, grupos de 3 capas Gated DeltaNet + 1 capa de atención con compuerta; soporte de MTP |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | Q4_K_M (15,897 GiB), Q4_K_S (14,985 GiB), Q6_K (21,142 GiB), Q8_0 (27,218 GiB); MTP opcional en BF16 |
| Idiomas soportados | Multilingüe (sin listado explícito de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); BF16 para el fichero MTP opcional |
| Tamano del repo | 91,0 GB |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.8-27B |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura densa de 64 capas organizadas en grupos que combinan tres capas Gated DeltaNet con una capa de atención con compuerta. Esta combinación híbrida busca reducir el coste computacional de la atención clásica en contextos largos manteniendo capacidad de modelado. El modelo incorpora además predicción multi-token (MTP), una técnica que permite predecir varios tokens por paso y que aquí se distribuye como fichero opcional en BF16 para habilitar decodificación especulativa en llama.cpp.

La variante publicada por GCSA-AiLab es un derivado "abliterated", es decir, con modificaciones experimentales en el comportamiento de rechazo del modelo original. La model card no detalla el dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO en el modelo upstream. Tampoco se especifica la composición del corpus multimodal empleado para el entrenamiento de visión. Toda esta información se considera no disponible en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento en múltiples idiomas.
- Comprensión de imágenes y vídeos: lectura de diagramas técnicos, documentos y respuesta a preguntas sobre contenido visual.
- Generación de código.
- Soporte de tool calling y function calling: el modelo puede emitir solicitudes de llamada a herramientas.
- Planificación multi-paso y revisión de pasos intermedios a partir de resultados de herramientas.
- Esfuerzo de razonamiento ajustable por petición (control del nivel de razonamiento).
- Decodificación especulativa mediante el fichero MTP opcional.
- Capacidades multilingües (el listado concreto de idiomas no está disponible).

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262.144 tokens y procesar capturas de pantalla o documentos adjuntos por el usuario, respondiendo con texto o invocando herramientas internas.
- Análisis de documentación técnica: interpretación de diagramas de arquitectura, esquemas eléctricos o manuales escaneados gracias a la entrada image-text-to-text, con salida en texto estructurado.
- Asistente de desarrollo con tool calling: integración en pipelines de CI/CD para revisar código, ejecutar consultas a herramientas externas y proponer parches, aprovechando la planificación multi-paso.
- Procesamiento de vídeo para resumen y QA: extracción de respuestas sobre contenido de vídeo en flujos de moderación o catalogación de material audiovisual.
- Agentes autónomos de varios pasos: el modelo puede planificar y revisar sus pasos según los resultados de herramientas, adecuado para tareas de automatización con verificación intermedia.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_S (14,985 GiB) y Q4_K_M (15,897 GiB) permiten ejecutar el modelo en GPUs de consumo de 24 GB con llama.cpp, útil para prototipado y evaluación sin infraestructura de servidor.
- Generación de código asistida en IDE: con la cuantización Q6_K o Q8_0 en GPUs de 24-32 GB, el modelo puede servir como backend local de autocompletado y refactorización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni el proyector visual):
  - Q4_K_S: ~15,0 GiB
  - Q4_K_M: ~15,9 GiB
  - Q6_K: ~21,1 GiB
  - Q8_0: ~27,2 GiB
  - MTP opcional en BF16: tamaño adicional no especificado en la documentación.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para Q8_0 con contexto largo; RTX 4090 (24 GB) para Q4_K_S y Q4_K_M con contexto moderado; GPUs de 32 GB (RTX 5090 o A6000) para Q6_K.
- Cabe en GPU de consumo: sí, en Q4_K_S y Q4_K_M en tarjetas de 24 GB; Q6_K requiere al menos 24 GB con margen ajustado o 32 GB; Q8_0 no cabe en 24 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama y servidores compatibles con GGUF; el pipeline image-text-to-text requiere un runtime con soporte del proyector visual (`mmproj`) correspondiente.
- Latencia y throughput estimados: no disponible. La decodificación especulativa con el fichero MTP puede reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MTP-GGUF (esta ficha) | ~27B denso | 262.144 (1M con YaRN) | Sí (imagen y vídeo) | Apache-2.0 | GGUF en HF |
| Qwen/Qwen3.8-27B (upstream) | ~27B denso | 262.144 (1M con YaRN) | Sí (imagen y vídeo) | Apache-2.0 | Pesos originales en HF |
| Alternativas de ~27B denso multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con otros modelos de la misma categoría no está disponible en la información proporcionada. La única referencia directa es el modelo upstream Qwen/Qwen3.8-27B, del que este repositorio es un derivado cuantizado y con modificaciones de rechazo.

## Limitaciones y advertencias

- La variante "abliterated" aplica cambios experimentales al comportamiento de rechazo; puede alterar las salvaguardas del modelo original y producir respuestas que el modelo upstream rechazaría. Es obligatorio validar salidas y medidas de seguridad antes de usar en producción.
- Riesgo de alucinación no cuantificado: no se publican evaluaciones de fidelidad ni benchmarks en la documentación disponible.
- Sesgos conocidos: no disponible.
- Limitaciones de idioma: el modelo se declara multilingüe, pero no se especifica la lista de idiomas ni su cobertura real.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero al ser un derivado no oficial conviene revisar los términos del modelo upstream y las obligaciones de atribución.
- El repositorio es un archivo público de 91,0 GB con múltiples cuantizaciones; hay que descargar solo la versión deseada y el fichero `mmproj` correspondiente para entrada de imagen.
- El fichero MTP es opcional y su uso requiere un runtime de llama.cpp que soporte decodificación especulativa con MTP.
- El contexto de 1.000.000 tokens requiere YaRN y un consumo de memoria muy superior al de la ventana nativa; no se documentan requisitos de VRAM para ese modo.
- No se detalla el dataset de entrenamiento ni el proceso de alineación del modelo upstream, lo que dificulta evaluar su comportamiento en dominios sensibles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuración oficial: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Licencia upstream: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Cuantización Q4_K_M: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M
- Cuantización Q4_K_S: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_S
- Cuantización Q6_K: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q6_K
- Cuantización Q8_0: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q8_0
- MTP BF16: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-BF16
- Guía en inglés: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/main/docs/en.md
- Detalles técnicos en inglés: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/main/docs/technical-en.md
