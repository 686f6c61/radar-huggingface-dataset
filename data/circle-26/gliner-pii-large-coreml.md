# Circle-26/gliner-pii-large-coreml

## Resumen

GLiNER-PII large en formato Core ML es una conversión del modelo `knowledgator/gliner-pii-large-v1.0`, desarrollado originalmente por Knowledgator y Wordcab, y adaptado para su ejecución nativa en el ecosistema Apple mediante Core ML. El modelo original es un extractor de información de identificación personal (PII) basado en la arquitectura GLiNER, que combina un encoder DeBERTa-v3 con una cabeza de predicción de spans para realizar reconocimiento de entidades sin necesidad de un vocabulario cerrado de etiquetas.

La conversión, publicada por el usuario Circle-26, mantiene los pesos originales sin cambios y divide el modelo en dos paquetes `.mlpackage`: un encoder en precisión de 16 bits con longitudes de entrada fijas (64, 128, 256, 384 y 512 tokens) y una cabeza de spans en 32 bits con longitudes flexibles. El objetivo es permitir la detección de PII en dispositivos Apple con aceleración por hardware (Neural Engine y GPU), sin depender de PyTorch en tiempo de inferencia.

Es relevante para desarrolladores que necesiten ejecutar detección de datos sensibles en local, con baja latencia y sin enviar texto a servicios externos, especialmente en aplicaciones macOS o iOS. El modelo está entrenado únicamente en inglés y su licencia es Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER (encoder DeBERTa-v3 + cabeza de spans con LSTM bidireccional y scorer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (funciones fijas de 64 a 512 en el encoder) |
| Tipos de cuantizacion | FP16 (encoder) y FP32 (cabeza de spans) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlpackage`), tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GLiNER, un enfoque de reconocimiento de entidades basado en emparejamiento entre representaciones de tokens y representaciones de etiquetas de tipo de entidad. El encoder es DeBERTa-v3, que procesa el texto de entrada junto con las etiquetas candidatas, y la cabeza de spans (una LSTM bidireccional más un scorer) puntúa los posibles fragmentos de texto para cada etiqueta. Esto permite detectar entidades arbitrarias definidas en tiempo de inferencia sin reentrenamiento.

La conversión a Core ML requirió reescribir cuatro partes del código de atención del encoder para que pudieran convertirse y ejecutarse en FP16: funciones auxiliares extraídas de TorchScript, una raíz cuadrada de número entero convertida a coma flotante, la máscara de atención rellenada con -10.000 en lugar del número más pequeño, y las posiciones relativas calculadas como constantes para cada longitud. En los conjuntos de prueba de la conversión, las puntuaciones coinciden con el modelo PyTorch original con un margen de 0,06 y las entidades encontradas son las mismas salvo una etiqueta. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens utilizados ni si hubo RLHF o DPO.

## Capacidades

- Detección de información de identificación personal (PII) en texto en inglés mediante etiquetas definidas por el usuario.
- Reconocimiento de entidades sin vocabulario cerrado: el usuario especifica las etiquetas en tiempo de inferencia (por ejemplo, nombres, direcciones, números de teléfono, correos electrónicos).
- Clasificación de tokens y extracción de spans con puntuaciones de confianza.
- Ejecución nativa en Core ML con aceleración por Neural Engine y GPU en dispositivos Apple.
- Soporte de longitudes de entrada fijas de 64, 128, 256, 384 y 512 tokens en el encoder.
- No incluye decodificación (etiquetas, umbral y reglas de spans) en los archivos publicados; debe implementarse externamente.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Redacción de PII en documentos locales: el modelo puede identificar nombres, direcciones y números de teléfono en textos antes de almacenarlos o compartirlos, ejecutándose íntegramente en el dispositivo sin enviar datos a la nube.
- Cumplimiento de RGPD en aplicaciones macOS: integración en flujos de trabajo que procesan currículos, formularios o correos electrónicos para detectar y anonimizar datos personales antes de su tratamiento.
- Preprocesamiento de datasets para entrenamiento: filtrado y etiquetado de PII en corpus en inglés antes de su uso en pipelines de machine learning, aprovechando la capacidad de definir etiquetas personalizadas.
- Atención al cliente en local: detección de datos sensibles en conversaciones multi-turno dentro de aplicaciones de escritorio, con latencia baja gracias a la ejecución en Neural Engine.
- Herramientas de desarrollo para macOS: plugin o extensión que advierte sobre PII en archivos de configuración, logs o código antes de hacer commit, usando Core ML para inferencia rápida en el portátil del desarrollador.
- Anonimización de registros médicos o legales en inglés: el modelo puede detectar nombres de pacientes, direcciones y números de identificación en documentos, con la ventaja de que los datos no salen del dispositivo.
- Procesamiento por lotes en servidores Apple: despliegue en Mac mini o Mac Studio para tareas de escaneo de PII en grandes volúmenes de texto, con la ventaja de la aceleración por hardware y sin dependencia de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que, en los conjuntos de prueba de la conversión, las puntuaciones coinciden con el modelo PyTorch original con un margen de 0,06 y las entidades encontradas son las mismas salvo una etiqueta, pero no se proporcionan métricas absolutas como F1, precisión o recall.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo se ejecuta en Core ML y utiliza memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y posteriores) con Neural Engine; también compatible con CPU y GPU integrada.
- Cabe en hardware de consumo: sí, en cualquier Mac con Apple Silicon y macOS 15 o posterior (requisito para las funciones de longitud fija del encoder).
- Opciones de despliegue: Core ML (`.mlpackage`) en aplicaciones macOS/iOS; no se proporcionan archivos GGUF, safetensors ni integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Circle-26/gliner-pii-large-coreml | no disponible | 512 tokens | inglés | Apache 2.0 | Core ML |
| knowledgator/gliner-pii-large-v1.0 | no disponible | no disponible | inglés | Apache 2.0 | PyTorch (safetensors) |
| Modelos NER basados en transformers (p. ej., DeBERTa-v3 fine-tuned) | variable | 512 tokens | multilingüe según modelo | variable | safetensors, ONNX |

La comparativa se limita al modelo original y a alternativas genéricas de NER, ya que no se dispone de datos de rendimiento para establecer comparaciones cuantitativas. La principal diferencia frente al modelo original es el formato de despliegue (Core ML frente a PyTorch) y la ausencia de la lógica de decodificación en los archivos publicados.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no está entrenado para otros idiomas.
- No incluye la lógica de decodificación (etiquetas, umbral y reglas de spans), por lo que el desarrollador debe implementarla por su cuenta.
- La conversión a FP16 puede introducir pequeñas diferencias en las puntuaciones (margen de 0,06) y en una etiqueta detectada, según la model card.
- El encoder tiene longitudes de entrada fijas (64, 128, 256, 384 y 512 tokens), lo que limita la flexibilidad para textos de longitud arbitraria.
- Requiere macOS 15 o posterior para las funciones de longitud fija del encoder.
- Riesgo de alucinación y falsos positivos/negativos inherente a los modelos de extracción de entidades; se recomienda validación humana en flujos críticos.
- No se dispone de información sobre sesgos del modelo original ni sobre su comportamiento en dominios específicos.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y la atribución a los autores originales.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido ampliamente validado por la comunidad.

## Enlaces

- [Hugging Face: Circle-26/gliner-pii-large-coreml](https://huggingface.co/Circle-26/gliner-pii-large-coreml)
- [Modelo original: knowledgator/gliner-pii-large-v1.0](https://huggingface.co/knowledgator/gliner-pii-large-v1.0)
- [Knowledgator](https://huggingface.co/knowledgator)
- [Wordcab](https://huggingface.co/wordcab)
