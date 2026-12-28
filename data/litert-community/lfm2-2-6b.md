# litert-community/LFM2-2.6B

## Resumen

LFM2-2.6B es un modelo de lenguaje de 2.569 millones de parámetros desarrollado por Liquid AI, diseñado específicamente para ejecución en dispositivo (on-device) y entornos edge. La versión aquí analizada es una conversión de `LiquidAI/LFM2-2.6B` al formato LiteRT-LM (`.litertlm`) realizada por la comunidad `litert-community`, orientada al runtime LiteRT-LM de Google para su despliegue en GPUs de Mac, móviles Android y CPUs.

El modelo emplea una arquitectura híbrida de 30 capas que combina 22 capas de convolución con 8 capas de atención, lo que reduce el coste computacional frente a un transformer puro y facilita su ejecución en hardware limitado. Incluye razonamiento híbrido dinámico (etiquetas think) para prompts complejos o multilingües, y está pensado por Liquid AI para tareas agénticas, extracción de datos, RAG, escritura creativa y conversaciones multi-turno.

Su relevancia actual radica en que permite ejecutar un modelo de 2.6B parámetros en formato cuantizado int4 con un peso de solo 1.53 GB, alcanzando 219.9 tok/s en la GPU de un Mac M4 Max con LiteRT-LM 0.20.0. Es una pieza clave para desarrolladores que necesitan inferencia local sin depender de la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: 30 capas (22 convolución + 8 atención), ShortConv |
| Parámetros totales | 2.569.272.320 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (4.096 en estos archivos) |
| Tipos de cuantización | int4 (blockwise-32 + OCTAV), int8 (linears + embedding) |
| Idiomas soportados | English, Arabic, Chinese, French, German, Japanese, Korean, Spanish |
| Licencia | lfm1.0 (other) |
| Formato de pesos | .litertlm (LiteRT-LM); repo de 22.8 GB con múltiples variantes |

## Arquitectura y entrenamiento

LFM2-2.6B utiliza una arquitectura híbrida de 30 capas compuesta por 22 capas de convolución y 8 capas de atención, con mecanismo ShortConv. Este diseño reduce el coste de atención a contexto largo y mejora la eficiencia en hardware de bajo consumo, manteniendo capacidad de modelado de secuencias. La versión LiteRT-LM aplica recetas de cuantización específicas: int4 blockwise-32 con OCTAV en las capas lineales e int8 en el `lm_head` y el embedding (archivo de 1.53 GB), o int8 dinámico en lineales más embedding int8 con convoluciones en float (2.72 GB).

Liquid AI indica que LFM2-2.6B es el único modelo de la familia LFM2 que emplea razonamiento híbrido dinámico, generando una traza entre etiquetas think para prompts complejos o multilingües. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión a LiteRT-LM se realizó con litert-torch y el runtime LiteRT-LM de Google.

## Capacidades

- Generación de texto en ocho idiomas (inglés, árabe, chino, francés, alemán, japonés, coreano y español).
- Razonamiento híbrido dinámico mediante etiquetas think para prompts complejos o multilingües.
- Tareas agénticas y de extracción de datos, según las recomendaciones de Liquid AI.
- RAG y conversaciones multi-turno.
- Escritura creativa.
- Ejecución en dispositivo en GPU de Mac, GPU de móviles Android (Snapdragon) y CPU.
- Cuantización int4 e int8 para reducir la huella de memoria.
- No recomendado por Liquid AI para tareas intensivas en conocimiento ni programación.

## Casos de uso

- Extracción de fechas y entidades en local: el modelo procesa frases como "The meeting moved from May 3 to May 17" y devuelve las fechas extraídas; su contexto de 4.096 tokens y su tamaño de 1.53 GB lo hacen apto para apps móviles de gestión de calendario sin conexión.
- Asistente conversacional multi-turno en móvil: con 8 idiomas y razonamiento híbrido dinámico, puede mantener diálogos en español, francés o japonés directamente en el dispositivo, evitando enviar datos a la nube.
- RAG en edge: integrado en un pipeline local de búsqueda documental, genera respuestas sobre documentos recuperados dentro de la ventana de 4.096 tokens, adecuado para aplicaciones de privacidad.
- Escritura creativa asistida offline: útil en apps de notas o correo que necesitan sugerencias de redacción sin latencia de red.
- Automatización de tareas agénticas en dispositivos: Liquid AI lo orienta a tareas agénticas y extracción de datos, por lo que puede orquestar pasos simples en apps Android o de escritorio.
- Prototipado de modelos híbridos conv-atención: investigadores pueden evaluar el comportamiento de ShortConv y el razonamiento híbrido en hardware consumer con el runtime LiteRT-LM.
- Fine-tuning en casos de uso estrechos: Liquid AI recomienda ajustar el modelo para dominios específicos, lo que permite crear asistentes especializados con un checkpoint base de 2.6B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una prueba en GSM8K (n=1...) truncada en los datos proporcionados, sin cifras completas. Sí se reporta un rendimiento de decodificación de 219.9 tok/s en la GPU de un Mac M4 Max con LiteRT-LM 0.20.0 usando `LFM2-2.6B_int4_v0200.litertlm`, frente a 174.0 tok/s de una versión anterior. También se indica que en una GPU Snapdragon Galaxy S26 respondió correctamente 7 de 8 preguntas de control con una build main de LiteRT-LM que incluye el PR #11565.

## Requisitos de hardware

- VRAM estimada: 1.53 GB para la variante int4 y 2.72-2.73 GB para la int8.
- GPU recomendadas: GPU de Mac M4 Max (probado a 219.9 tok/s), GPU de Snapdragon Galaxy S26 (móvil Android).
- Cabe en hardware consumer: sí; el archivo int4 de 1.53 GB cabe en móviles y Macs con GPU integrada.
- Opciones de despliegue: LiteRT-LM (runtime oficial de Google), con backend GPU o CPU; se invoca con `litert-lm run` desde PyPI (requiere Python 3.10 o superior para la versión 0.20.0).
- Latencia y throughput: 219.9 tok/s en Mac M4 Max GPU con LiteRT-LM 0.20.0 (int4 v0200); no se reportan cifras de latencia para CPU ni para móviles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| LFM2-2.6B (LiteRT-LM) | 2.569M | 32.768 (4.096 en estos archivos) | lfm1.0 | .litertlm | Hugging Face, litert-community |
| LiquidAI/LFM2-2.6B (original) | 2.569M | 32.768 | lfm1.0 | safetensors (presumible) | Hugging Face, Liquid AI |
| LFM2-2.6B int8 LiteRT-LM | 2.569M | 4.096 | lfm1.0 | .litertlm | Hugging Face, litert-community |

No se dispone de datos de benchmarks comparativos en la información proporcionada para contrastar el rendimiento frente a modelos de la misma categoría.

## Limitaciones y advertencias

- Liquid AI no recomienda el modelo para tareas intensivas en conocimiento ni para programación.
- El contexto en estos archivos LiteRT-LM es de 4.096 tokens, inferior a los 32.768 tokens que declara Liquid AI para el modelo base; los casos que requieran contexto largo deben tenerlo en cuenta.
- Riesgo de alucinación inherente a un modelo de 2.6B; no se han publicado evaluaciones de fiabilidad en los datos disponibles.
- La licencia lfm1.0 es "other"; es necesario revisar el enlace de licencia para confirmar las restricciones de uso comercial.
- La variante `LFM2-2.6B_int4_v0200.litertlm` no se ha probado en iOS ni en móviles con LiteRT-LM 0.20.0; en GPU de litert-lm 0.19.2 produjo texto corrupto sin error ni código de salida distinto de 0.
- Los archivos `LFM2-2.6B_int4.litertlm` y `LFM2-2.6B_int8.litertlm` fueron reemplazados el 2026-12-14 (UTC); descargas parciales anteriores deben reiniciarse para evitar mezclar versiones.
- En litert-lm 0.17.1 la versión previa de `LFM2-2.6B_int8.litertlm` respondió a "What is the capital of France?" como si no se hubiera hecho la pregunta.
- El modelo está pensado para fine-tuning en casos de uso estrechos; su uso genérico sin ajuste puede degradar la calidad.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/LFM2-2.6B
- Modelo base: https://huggingface.co/LiquidAI/LFM2-2.6B
- Licencia: https://huggingface.co/LiquidAI/LFM2-2.6B/blob/main/LICENSE
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- PR LiteRT #11565: https://github.com/google-ai-edge/LiteRT/pull/11565
- Archivo int4 v0200: https://huggingface.co/litert-community/LFM2-2.6B/blob/main/LFM2-2.6B_int4_v0200.litertlm
- Archivo int4: https://huggingface.co/litert-community/LFM2-2.6B/blob/main/LFM2-2.6B_int4.litertlm
