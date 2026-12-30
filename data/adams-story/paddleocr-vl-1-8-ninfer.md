# adams-story/PaddleOCR-VL-1.8-ninfer

## Resumen
PaddleOCR-VL-1.8-ninfer es una conversión al formato NInfer v4 del modelo PaddleOCR-VL-1.8 publicado por PaddlePaddle en formato GGUF. Se trata de un modelo multimodal de tipo image-text-to-text orientado al reconocimiento óptico de caracteres y a la comprensión de documentos, reempaquetado por el usuario adams-story en un único archivo `PaddleOCR-VL-1.8-bf16.ninfer` de 1,8 GB. El modelo original lo desarrolla PaddlePaddle y esta réplica no guarda afiliación con el autor original.

La relevancia de este repositorio es de infraestructura más que algorítmica: los pesos no se han reentrenado y todos los cambios son de formato (fusión de los pesos query, key y value por capa, fusión de gate y up, unión del modelo de lenguaje y el proyector de visión en un solo fichero, y padding de pesos de visión a múltiplos de 64). Resulta útil para quien quiera ejecutar la familia PaddleOCR-VL con el runtime NInfer en lugar de con llama.cpp u otro motor basado en GGUF.

No se dispone de datos sobre arquitectura interna, número de parámetros, longitud de contexto, idiomas soportados ni cuantizaciones más allá del bf16 indicado en el nombre del archivo. Tampoco se han publicado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal image-text-to-text con modelo de lenguaje y proyector de visión `mmproj`; detalles internos no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (según el nombre del fichero `PaddleOCR-VL-1.8-bf16.ninfer`); otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NInfer v4 (fichero único `.ninfer`); el modelo base está en GGUF |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura del modelo de lenguaje ni del componente de visión: solo se indica que existe un modelo de lenguaje y un modelo de visión designado como `mmproj`, que la conversión a NInfer v4 combina en un único archivo. La conversión fusiona los pesos query, key y value de cada capa y los pesos gate y up del modelo de lenguaje, además de aplicar padding con ceros sobre algunos pesos de visión hasta múltiplos de 64, previsiblemente para alinear las operaciones con vectores SIMD o kernels de 64 elementos.

No hay datos sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO u otras) ni innovaciones técnicas del modelo original. El autor declara explícitamente que los pesos no se han reentrenado: todos los cambios son de serialización y empaquetado. El fichero almacena también el vocabulario y los token IDs de cuatro prompts de tarea, lo que sugiere que el modelo original expone cuatro tareas predefinidas de OCR o análisis documental, aunque no se especifica cuáles.

## Capacidades
- Procesamiento de imágenes y texto: pipeline declarado `image-text-to-text`.
- Reconocimiento óptico de caracteres y comprensión de documentos, por el origen PaddleOCR-VL (la model card de esta réplica no detalla tareas concretas).
- Cuatro prompts de tarea predefinidos cuyos token IDs se almacenan en el fichero NInfer.
- Generación de texto condicionada a la entrada visual mediante el proyector `mmproj`.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo de razonamiento, audio, decodificación especulativa): no disponible.

## Casos de uso
- Digitalización de archivos y facturas: el modelo recibe la imagen de un documento y devuelve texto estructurado; es adecuado porque el pipeline image-text-to-text está diseñado para extraer contenido de imágenes y el proyecto procede de OCR.
- Integración en pipelines con runtime NInfer: el fichero único `.ninfer` evita gestionar dos artefactos separados (modelo de lenguaje y `mmproj`), lo que simplifica el despliegue y la verificación de integridad mediante el SHA-256 publicado.
- Extracción de texto en flujos batch sobre servidores: al incluir el vocabulario y los token IDs de las cuatro tareas, el runtime puede lanzar tareas de OCR sin construir los prompts manualmente.
- Validación de empaquetado y reproducibilidad: sirve como referencia para comprobar que la conversión GGUF a NInfer v4 conserva los pesos, con checksum público y commit base fijado (`160d75aebaf1c56c6bd3b8b195e14d2a2b9b52a2`).
- Evaluación comparativa de motores de inferencia: permite medir latencia y throughput entre NInfer v4 y GGUF sobre los mismos pesos, ya que no hubo reentrenamiento.
- Prototipos de lectura de documentos en entornos de desarrollo con licencia permisiva: Apache 2.0 facilita su uso interno y comercial sin restricciones de atribución opcionales, siempre que se conserve el aviso de licencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 1,8 GB en bf16, por lo que la huella de pesos en memoria ronda ese valor con bf16 nativo. No hay datos sobre tamaño de contexto, KV cache ni requisitos recomendados por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: por el tamaño del fichero (1,8 GB) es previsible que quepa en tarjetas de consumo con 8 GB o más de VRAM, pero el autor no aporta confirmación ni requisitos mínimos, así que conviene considerarlo una estimación.
- Opciones de despliegue: NInfer (formato objetivo de esta conversión). El modelo base está en GGUF, por lo que llama.cpp y Ollama son vías alternativas sobre el artefacto original de PaddlePaddle, no sobre este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adams-story/PaddleOCR-VL-1.8-ninfer | no disponible | no disponible | no publicados | Apache 2.0 | Hugging Face, 0 descargas |
| PaddlePaddle/PaddleOCR-VL-1.8-GGUF | no disponible | no disponible | no publicados | Apache 2.0 | Hugging Face (modelo base) |
| Otros motores OCR open source (PaddleOCR clásico, Tesseract, docTR) | no disponible | no disponible | no disponible | Apache 2.0 / MIT según proyecto | Repositorios públicos |

No hay datos suficientes para comparar rendimiento con alternativas concretas.

## Limitaciones y advertencias
- Repositorio no oficial: la conversión la realiza un tercero (adams-story) y no está afiliada a PaddlePaddle; la actualización es inmediata a la creación y tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria.
- Los pesos no se reentrenan, así que todos los sesgos y tasas de error del modelo original se heredan.
- No se documentan lenguas soportadas: el rendimiento multilingüe del OCR es desconocido a partir de esta ficha.
- Riesgo de alucinación en textos largos o imágenes de baja calidad: no hay datos específicos publicados por el autor; en OCR, la alucinación se manifiesta como texto plausible que no existe en la imagen.
- Licencia Apache 2.0 en el repositorio, la misma del original, lo que permite uso comercial conservando aviso y texto de licencia; conviene verificar el fichero `LICENSE` incluido.
- Formato propietario de runtime: `.ninfer` v4 solo se ejecuta con herramientas compatibles con NInfer; si el entorno produce GGUF, es mejor usar el modelo base de PaddlePaddle.
- Fichero único con proyector de visión: el movimiento de pesos `mmproj` dentro del mismo archivo obliga a usar un runtime que muestre las dos partes por separado o que tenga soporte explícito para este empaquetado.
- Verificar el checksum SHA-256 `a1c84deb5c81bf35f5b2e430227dff080138711e9624e89aae53978e8cf8c5a8` tras descargar; no hay firma criptográfica adicional.
- Sin benchmarks ni datos de contexto publicados, no se puede garantizar el rendimiento en producción.

## Enlaces
- Repositorio: https://huggingface.co/adams-story/PaddleOCR-VL-1.8-ninfer
- Modelo base GGUF: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8-GGUF
- Commit base: `160d75aebaf1c56c6bd3b8b195e14d2a2b9b52a2`
- Otros enlaces (papers, blogs, repositorios, demos): no disponibles en la información proporcionada.
