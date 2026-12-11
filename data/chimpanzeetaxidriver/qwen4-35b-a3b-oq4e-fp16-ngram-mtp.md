# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ4e-fp16-ngram-mtp

## Resumen

Qwen4-35B-A3B-oQ4e-fp16-ngram-mtp es una cuantización mixta del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario chimpanzeetaxidriver. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35.038B parámetros lógicos en el modelo de lenguaje y 3B activos por token, según indica el sufijo A3B, aunque el checkpoint completo alcanza 56.823B parámetros al incluir una tabla de embeddings n-gram de 20.480B y componentes de visión y cabezas MTP. La cuantización se realizó con oQ (oMLX v0.8.6rc1) en precisión mixta y está empaquetada en formato MLX, lo que la orienta a inferencia en Apple Silicon.

El checkpoint conserva la tabla PLE n-gram en su precisión original (FP16) en lugar de cuantizarla, y mantiene las cabezas MTP actualizadas del modelo base. El resultado es un peso efectivo medio de 5.131 bits por peso excluyendo la tabla n-gram, o 9.048 bits por peso si se cuenta el checkpoint completo, con un tamaño de repositorio de 64.3 GB. La licencia es Apache 2.0.

Su relevancia es doble: por un lado, permite ejecutar un MoE multimodal de 35B con decodificación especulativa (MTP) en hardware de Apple con memoria unificada; por otro, la decisión de dejar el n-gram en FP16 facilita descargarlo a SSD sin degradar la calidad de esa componente. Es una opción de nicho pero técnicamente cuidada para desarrolladores que trabajan en el ecosistema MLX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, con cabezas MTP y embeddings n-gram (PLE) |
| Parámetros totales | 56.823.261.843 (35.038B en el modelo de lenguaje, 20.480B en embeddings n-gram, 0.447B visión, 0.859B cabezas MTP) |
| Parámetros activos | 3B (según el sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Mixta: affine 4-bit grupo 64, affine 6-bit grupo 64, affine 8-bit grupo 64 y 128, FP16 y FP32; media efectiva de 5.131 bits/peso sin n-gram y 9.048 bits/peso total |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35.038B parámetros en el modelo de lenguaje y 3B activos por token, equipado con cabezas MTP (multi-token prediction) para decodificación especulativa y con una tabla de embeddings n-gram (PLE) de 20.480B parámetros. La variante publicada añade además un codificador de visión de 0.447B parámetros, por lo que el pipeline es image-text-to-text. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La aportación de este checkpoint es la cuantización mixta con oQ (oMLX v0.8.6rc1). La distribución de precisión es selectiva: 33.018B pesos en affine 4-bit grupo 64 (58.1% del total), 2.218B en 8-bit grupo 64, 0.509B en 6-bit grupo 64, 0.129B en 8-bit grupo 128, 20.504B en FP16 y 0.447B en FP32. La tabla n-gram se mantiene íntegramente en FP16 (38.148 GiB de los 59.855 GiB totales) y las cabezas MTP incorporan la actualización publicada por Qwen en el repositorio base. El autor indica que, si se descarga el n-gram a SSD, esta es la opción de cuantización preferida en la mayoría de casos. El tokenizador y el renderizado de chat requieren Trust Remote Code, ya que ejecutan código Python incluido en el repositorio.

## Capacidades

- Generación de texto y razonamiento multi-turno sobre el modelo de lenguaje MoE de 35B con 3B activos.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text) mediante el codificador de visión de 0.447B parámetros.
- Decodificación especulativa mediante cabezas MTP, que aceleran la generación al predecir varios tokens por paso.
- Predicción asistida por n-gram (PLE) a través de la tabla de embeddings n-gram de 20.480B parámetros.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantización mixta permiten ejecutar un MoE multimodal de 35B en Macs con memoria unificada suficiente, usando la tabla n-gram descargada a SSD para reducir la huella en RAM.
- Asistentes multimodales en escritorio: el pipeline image-text-to-text permite construir aplicaciones que respondan a capturas de pantalla, documentos escaneados o fotografías sin depender de la nube.
- Prototipado de decodificación especulativa: las cabezas MTP actualizadas permiten evaluar y comparar técnicas de multi-token prediction en entornos MLX frente a decodificación autoregresiva estándar.
- Investigación sobre cuantización mixta: la distribución por capas (4/6/8 bits más FP16 para n-gram) sirve como caso de estudio para medir el impacto de precisión selectiva en calidad y latencia.
- Generación de código y razonamiento técnico en local: el modelo de lenguaje de 35B con 3B activos ofrece un equilibrio entre capacidad y velocidad adecuado para tareas de autocompletado y revisión en estaciones de trabajo Apple.
- Experimentación con embeddings n-gram (PLE): la tabla preservada en FP16 permite estudiar el efecto de la predicción n-gram en la calidad de generación sin artefactos de cuantización.
- Despliegue de demos privadas: al ser Apache 2.0 y ejecutarse localmente, encaja en escenarios con requisitos de confidencialidad donde no se puede enviar datos a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 64.3 GB; almacenamiento en disco necesario de al menos 65 GB para el checkpoint completo.
- Huella en memoria: 59.855 GiB de tensores según el desglose del autor; con la tabla n-gram descargada a SSD, el modelo de lenguaje, visión y cabezas MTP ocupan aproximadamente 21.7 GiB.
- Hardware objetivo: Apple Silicon con memoria unificada; el formato MLX no está pensado para GPUs NVIDIA o AMD.
- Viabilidad en equipos consumer: requiere un Mac con memoria unificada de 64 GB o superior para cargar el checkpoint completo en RAM; con offload del n-gram a SSD, la demanda baja a unos 22-24 GiB, lo que lo hace viable en configuraciones de 32 GB.
- Opciones de despliegue: MLX (librería mlx) y oMLX; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4e-fp16-ngram-mtp | 56.823B (35.038B LM) | 3B | no disponible | MLX safetensors | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B LM | 3B | no disponible | safetensors | Apache 2.0 | Hugging Face |
| Otras cuantizaciones MLX de Qwen4-35B-A3B | no disponible | 3B | no disponible | MLX | según autor | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Requiere Trust Remote Code activado: el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio, lo que implica un riesgo de seguridad si no se audita antes.
- Solo compatible con MLX: no se puede desplegar en GPUs NVIDIA, AMD ni en entornos de servidor convencionales sin reconvertir los pesos.
- La tabla n-gram en FP16 supone el 64% del tamaño del checkpoint; sin offload a SSD, la demanda de memoria unificada es muy alta (unos 60 GiB).
- La cuantización mixta puede degradar la calidad frente al modelo base en tareas sensibles; no se han publicado evaluaciones que lo cuantifiquen.
- Riesgo de alucinación inherente al modelo base; no se dispone de datos específicos sobre sesgos conocidos.
- Idiomas soportados no documentados en esta ficha; conviene verificar el comportamiento multilingüe antes de usarlo en producción.
- Modelo con 0 descargas y 1 like en el momento de la consulta: sin validación comunitaria ni informes de uso en producción.
- Licencia Apache 2.0 permite uso comercial, pero la obligación de Trust Remote Code debe evaluarse en el contexto de seguridad de cada despliegue.
- No se dispone de información sobre la longitud de contexto del modelo base en esta ficha; verificar en la model card de Qwen/Qwen4-35B-A3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ4e-fp16-ngram-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de actualización de cabezas MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
