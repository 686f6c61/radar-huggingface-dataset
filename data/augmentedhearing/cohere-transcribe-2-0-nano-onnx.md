# AugmentedHearing/cohere-transcribe-2.0-nano-onnx

## Resumen

Cohere Transcribe 2.0 Nano ONNX es una conversión a formato ONNX del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario AugmentedHearing para la transcripción en dispositivo de su aplicación Sharpi. El modelo original lo desarrolla Cohere Labs y esta pensado para tareas de transcripción de audio a texto multilingüe. Esta versión concreta no introduce cambios en la arquitectura ni en los pesos más allá de la cuantización, sino que empaqueta el modelo en tres grafos ONNX independientes (preprocesador, codificador y decodificador) que permiten ejecutar la inferencia con ONNX Runtime sin depender de PyTorch.

La relevancia de esta ficha radica en su orientación a despliegue en producción sobre CPU y dispositivos con recursos limitados: los pesos del codificador y del decodificador están cuantizados a 8 bits (weight-only, bloques de 32, simétrico), mientras que las activaciones se mantienen en coma flotante. El repositorio ocupa aproximadamente 0,7 GB, lo que facilita su distribución e integración en aplicaciones de escritorio o móviles. El modelo cubre 14 idiomas y se distribuye bajo licencia Apache 2.0.

No se dispone de información sobre el número de parámetros del modelo base ni sobre la longitud máxima de audio soportada; la model card del autor de la conversión remite a la model card original de Cohere Labs para los detalles de entrenamiento y evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador-decodificador (encoder-decoder) con atención cruzada; exportado a ONNX (opset 17) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Pesos a 8 bits (weight-only, MatMulNBitsQuantizer, bloques de 32, simétrico, accuracy level 4); activaciones en float32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (preprocessor.onnx, encoder.int8.onnx, decoder.int8.onnx) + vocab.txt |

## Arquitectura y entrenamiento

La arquitectura del modelo base es de tipo codificador-decodificador con atención cruzada. En esta conversión ONNX, el codificador consume las características log-mel de NeMo (128 dimensiones, normalizadas por característica) generadas por el preprocesador a partir de audio de 16 kHz, y produce las claves y valores de atención cruzada (`cross_k`, `cross_v`) junto con logits de un cabezal de detección de límites de palabra (`word_starts`) por cada trama de 10 ms. El decodificador opera paso a paso sobre una caché explícita de clave/valor y emite logits sobre un vocabulario de 16 384 tokens.

El prompt de decodificación sigue el formato `▁ <|startofcontext|> <|startoftranscript|> <|pnc|> <|verbatim|> <|unklang|>` (o un token de idioma específico) y la generación es greedy hasta el token `<|endoftext|>`. La conversión se realizó con `torch.onnx` y se validó contra el modelo float32 original en 28 clips de prueba, obteniendo los mismos tokens decodificados. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Transcripción automática de voz a texto en 14 idiomas.
- Detección de límites de palabra mediante un cabezal dedicado (`word_starts`), útil para alineación temporal.
- Control de idioma mediante token explícito en el prompt o detección automática (`<|unklang|>`).
- Modo de puntuación y mayúsculas controlable mediante el token `<|pnc|>`.
- Modo verbatim controlable mediante el token `<|verbatim|>`.
- Decodificación greedy con caché de clave/valor explícita, adecuada para inferencia incremental.
- Ejecución con ONNX Runtime sin dependencia de PyTorch.
- No se ha documentado soporte de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción en dispositivo para aplicaciones de notas de voz: el modelo se ejecuta con ONNX Runtime sobre CPU, sin necesidad de GPU ni de enviar audio a la nube, lo que reduce latencia y preserva la privacidad.
- Subtitulado y generación de actas de reuniones: la salida incluye marcas de inicio de palabra por trama de 10 ms, lo que facilita la alineación temporal de subtítulos.
- Dictado multilingüe en herramientas de escritorio: los 14 idiomas cubiertos permiten cambiar de idioma mediante token sin cargar modelos adicionales.
- Indexación y búsqueda de archivos de audio: la transcripción previa permite construir índices de texto sobre grabaciones largas.
- Accesibilidad: conversión de contenido hablado a texto en aplicaciones de asistencia para personas con discapacidad auditiva.
- Procesamiento por lotes en servidores sin GPU: al ser ONNX con pesos int8, puede desplegarse en instancias CPU estándar para pipelines de transcripción masiva.
- Integración en aplicaciones móviles o embebidas: el tamaño del repositorio (0,7 GB) y la ausencia de dependencias pesadas facilitan su empaquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que la conversión reproduce los mismos tokens que el modelo float32 original en 28 clips de prueba, sin aportar métricas de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ejecutarse con ONNX Runtime puede correr en CPU. Los pesos int8 reducen el uso de memoria respecto al modelo float32, pero no se especifica la cifra exacta.
- GPU recomendadas: no disponible. El modelo está diseñado para inferencia en dispositivo, por lo que no requiere GPU.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; al ser ONNX, podría ejecutarse con el proveedor CUDA de ONNX Runtime si se dispone de una GPU compatible.
- Opciones de despliegue: ONNX Runtime (probado con la versión 1.28.2). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano ONNX (esta ficha) | no disponible | no disponible | 14 | Apache 2.0 | ONNX int8 |
| CohereLabs/cohere-transcribe-2.0-nano (original) | no disponible | no disponible | 14 | Apache 2.0 | safetensors (presumiblemente) |
| Whisper (variantes de OpenAI) | no disponible en esta ficha | no disponible | multilingüe | MIT / Apache 2.0 según variante | safetensors, GGUF, ONNX |
| NeMo (NVIDIA) | no disponible en esta ficha | no disponible | multilingüe | Apache 2.0 en muchas variantes | .nemo, ONNX |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No se han documentado sesgos específicos del modelo base en la información disponible.
- Riesgo de alucinación inherente a los modelos generativos de transcripción; no se han publicado tasas de error.
- La longitud máxima de audio procesable no está especificada.
- La calidad en idiomas distintos del inglés no está cuantificada en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base para condiciones adicionales.
- Esta conversión concreta está pensada para la aplicación Sharpi; su validación se limita a 28 clips de prueba.
- El decodificador requiere gestión manual de la caché de clave/valor y del bucle de generación, lo que añade complejidad de integración frente a frameworks de alto nivel.
- No se garantiza compatibilidad con versiones de ONNX Runtime distintas de la 1.28.2 probada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AugmentedHearing/cohere-transcribe-2.0-nano-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Revisión del modelo base utilizada: `5c711e69110b7a9759876fe2e1ad4d831ab7bdc8`
- Script de exportación: `tools/cohere-export/export.py` en el árbol de código fuente de Sharpi (no se proporciona URL)
