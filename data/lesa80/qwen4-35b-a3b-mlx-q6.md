# lesa80/Qwen4-35B-A3B-MLX-Q6

## Resumen

Qwen4-35B-A3B-MLX-Q6 es una cuantización de 6 bits en formato MLX del modelo multimodal Qwen4-35B-A3B, publicada por el usuario lesa80. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer de tipo mezcla de expertos (MoE) con capacidades de visión y texto, pensado para tareas de razonamiento, generación de código y comprensión de imágenes. Esta versión concreta está optimizada para ejecutarse en Apple Silicon mediante la librería MLX y su extensión MLX-VLM.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamaño en hardware de consumo de Apple (se verificó en un M5 Max), algo que con pesos en BF16 requeriría mucha más memoria unificada. La cuantización de 6 bits preserva el codificador de visión, los expertos del MoE y los embeddings n-gram, e incluye una cabeza MTP (multi-token prediction) en BF16 para decodificación especulativa.

El repositorio ocupa 49,0 GB y los pesos suman 45,64 GiB. El número de parámetros reportado en safetensors es de 55.964.637.075, aunque el nombre comercial del modelo indica 35B totales y 3B activos, lo que sugiere que el recuento de safetensors incluye componentes adicionales (visión, MTP, embeddings) o una discrepancia entre el nombre y el cómputo real de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con codificador de visión y cabeza MTP |
| Parametros totales | 55.964.637.075 segun safetensors; nombre comercial 35B |
| Parametros activos | 3B (segun nombre comercial A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits afín (MLX); pesos de visión en BF16; cabeza MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) dentro de un transformer multimodal. Esta cuantización conserva el codificador de visión, los expertos del MoE y los embeddings n-gram, lo que permite tanto inferencia de texto como de imagen. La inclusión de una cabeza MTP en BF16 habilita decodificación especulativa multi-token, que acelera la generación al predecir varios tokens por paso.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original, ya que la model card de esta cuantización no los detalla. La verificación de inferencia se realizó con MLX-VLM 0.8.2 y vMLX 1.6.88 en un Apple M5 Max, y la decodificación MTP requiere soporte en tiempo de ejecución para la arquitectura `qwen4_moe`.

## Capacidades

- Generación de texto y razonamiento multi-turno.
- Comprensión de imágenes (pipeline image-text-to-text) gracias al codificador de visión conservado.
- Generación de código y resolución de problemas matemáticos (capacidades heredadas del modelo base Qwen4).
- Decodificación especulativa mediante cabeza MTP para acelerar la inferencia.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking explícito: no confirmado en la información disponible.

## Casos de uso

- Asistente de código en local para desarrolladores con Mac: el modelo puede generar y revisar código directamente en un Apple Silicon con memoria unificada suficiente, sin depender de la nube, gracias a la cuantización de 6 bits.
- Análisis de capturas de pantalla y diagramas: al conservar el codificador de visión, permite extraer texto e interpretar figuras en flujos de documentación técnica o soporte.
- Prototipado de agentes multimodales en estación de trabajo: la cabeza MTP y el soporte MLX permiten iterar rápido en local antes de desplegar en infraestructura mayor.
- Transcripción y descripción de imágenes en pipelines de accesibilidad: el modelo puede generar descripciones textuales de imágenes para sistemas de lectura de pantalla.
- Evaluación comparativa de cuantizaciones: útil para investigadores que quieran medir la pérdida de calidad de 6 bits frente a BF16 en tareas de razonamiento y visión.
- Chat conversacional con contexto de imágenes en aplicaciones de escritorio para macOS: integrable mediante MLX-VLM en apps nativas que requieran privacidad de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 45,64 GiB, por lo que se recomienda al menos 64 GB de memoria unificada para dejar margen a la caché KV y al contexto.
- GPU recomendadas: Apple Silicon de gama alta (M5 Max verificado; se espera compatibilidad con M3/M4 Max y Ultra con memoria suficiente).
- Cabe en GPU de consumo: sí, en Apple Silicon con memoria unificada de 64 GB o superior; no está pensado para GPUs NVIDIA de consumo por el formato MLX.
- Opciones de despliegue: MLX-VLM 0.8.2 o superior, vMLX 1.6.88 o superior, con el lanzador de compatibilidad incluido en el repo. No compatible con vLLM, llama.cpp, Ollama ni TGI de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-Q6 (este) | 35B/3B activos (nominal) | no disponible | Apache 2.0 | MLX safetensors | Hugging Face |
| Qwen4-35B-A3B (BF16) | 35B/3B activos (nominal) | no disponible | Apache 2.0 | safetensors | Hugging Face |
| Otras cuantizaciones MLX de Qwen4 | no disponible | no disponible | Apache 2.0 | MLX safetensors | Hugging Face |

La comparativa se limita al modelo base y a variantes de cuantización del mismo, ya que no se dispone de datos de rendimiento de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; heredados del modelo base Qwen4.
- Riesgo de alucinación: presente como en cualquier LLM; no se han publicado evaluaciones específicas para esta cuantización.
- Limitaciones de contexto e idioma: no disponibles; la model card no especifica ventana de contexto ni lista de idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B y de los datos de entrenamiento originales.
- Caveat de producción: el formato MLX limita el despliegue a Apple Silicon; no es portable a GPUs NVIDIA o TPUs sin reconversión.
- La decodificación MTP requiere soporte de runtime para `qwen4_moe`; versiones antiguas de MLX-VLM o vMLX pueden fallar.
- Discrepancia entre el nombre comercial (35B) y el recuento de safetensors (55,96B): conviene validar el consumo real de memoria antes de dimensionar el hardware.
- Solo 60 descargas y 0 likes en el momento de la consulta: modelo poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/lesa80/Qwen4-35B-A3B-MLX-Q6
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Repositorio MLX-VLM: no disponible en la información proporcionada
- Repositorio vMLX: no disponible en la información proporcionada
