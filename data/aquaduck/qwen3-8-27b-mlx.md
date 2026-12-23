# aquaduck/Qwen3.8-27B-MLX

## Resumen

`aquaduck/Qwen3.8-27B-MLX` es un repositorio de redistribución y empaquetado del modelo Qwen3.8-27B de Qwen Team / Alibaba Cloud, publicado por Aquaduck en formato MLX cuantizado a 4 bits. No es un modelo nuevo ni un fine-tune: los pesos proceden de Qwen/Qwen3.8-27B (con la cuantización MLX 4bit tomada de la misma fuente) y este repositorio los aloja junto con particiones opcionales por capas para carga escalonada o distribuida en varios nodos.

El modelo base es un transformer causal de aproximadamente 27,8 mil millones de parámetros, con 64 capas, dimensión oculta de 5120 y atención GQA con 24 cabezas de consulta y 4 de clave/valor. Su contexto nativo es de 262.144 tokens, lo que lo sitúa en la categoría de modelos de contexto largo para razonamiento, generación de código y conversación multi-turno extensa.

La relevancia de este repositorio es práctica: ofrece un artefacto MLX 4bit listo para ejecutar en Apple Silicon mediante mlx-lm, más un esquema de shards por capas (`layers-0-32` y `layers-32-64`) pensado para la app de escritorio de Aquaduck y para despliegues por etapas. La licencia heredada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3.8-27B), GQA con 24 cabezas Q y 4 cabezas KV, 64 capas, dim. oculta 5120 |
| Parametros totales | 27,8B (según model card del repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | 4bit (MLX) |
| Idiomas soportados | Multilingüe (los mismos que el modelo base; no se detallan en la ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); `model-00001-of-00003.safetensors` (~15,13 GB) y shards `layers-0-32/model.safetensors` (~7,57 GB) y `layers-32-64/model.safetensors` (~8,28 GB) |
| Libreria | mlx (mlx-lm) |
| Formato de paquete | mlx-package-v1 (aqd) |
| Tamano del repo | 31,5 GB |
| Modelo base | Qwen/Qwen3.8-27B |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen3.8-27B: un transformer causal de 64 capas con dimensión oculta de 5120 y atención con query grouping (24 cabezas de consulta frente a 4 de clave/valor), lo que reduce el coste de memoria del KV cache en contextos largos. El contexto nativo declarado es de 262.144 tokens.

Este repositorio no incluye entrenamiento ni ajuste alguno. Los pesos originales provienen de Qwen Team / Alibaba Cloud; la cuantización MLX 4bit se ingiere desde Qwen/Qwen3.8-27B y Aquaduck se limita a alojarla y a empaquetarla en shards contiguos por capas (corte en la capa 32, dos etapas, `maxStages: 2`). Los shards no son una nueva cuantización: son cortes del mismo modelo 4bit completo. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO) del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional en modo instruct y modo thinking (etiquetas think), según la documentación del modelo base.
- Razonamiento multi-paso y conversaciones multi-turno con ventanas de hasta 262.144 tokens.
- Capacidades multilingües heredadas del modelo base (no se enumeran idiomas concretos en la ficha).
- Generación de código y tareas de matemáticas: capacidades propias de la familia Qwen3.8, si bien no se aportan evaluaciones específicas en este repositorio.
- Compatibilidad con el chat template del modelo base; el uso de otros formatos de plantilla no funciona correctamente.
- Carga escalonada por etapas mediante shards de capas (0-31 y 32-63) para despliegues multi-nodo o de memoria limitada.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni function calling para este repositorio.

## Casos de uso

- Ejecución local en Apple Silicon: el archivo `model-00001-of-00003.safetensors` es un MLX 4bit estándar compatible con mlx-lm, adecuado para inferencia en un Mac con memoria unificada suficiente, sin necesidad de GPU dedicada.
- Asistente conversacional de contexto largo: con 262.144 tokens de ventana, el modelo puede mantener sesiones extensas con documentos completos, historiales largos o bases de código enteras en el mismo contexto.
- Carga escalonada en equipos con memoria limitada: los shards `layers-0-32` y `layers-32-64` permiten cargar el modelo por mitades en el flujo de la app de escritorio de Aquaduck, reduciendo el pico de memoria por etapa.
- Despliegue distribuido en dos nodos: el corte en la capa 32 (`maxStages: 2`) facilita repartir las capas entre dos máquinas conectadas, con el paquete mlx-package-v1 gestionando la asignación.
- Procesamiento de documentos técnicos largos: resumen, extracción y preguntas sobre informes o manuales que superan la ventana de modelos de 8K-32K, aprovechando el contexto nativo de 262K.
- Integración en la app de escritorio de Aquaduck: el catálogo `qwen/qwen3.8-27b` asigna automáticamente el archivo correspondiente a cada dispositivo y lo descarga desde la vista Home.
- Evaluación comparativa de cuantizaciones: útil como referencia de calidad MLX 4bit frente a las versiones de mayor precisión del modelo base en tareas de generación y razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no hay evaluaciones separadas para el MLX alojado ni para los shards, y remite a Qwen/Qwen3.8-27B para datos de evaluación del modelo base.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el archivo MLX 4bit completo pesa ~15,13 GB; en Apple Silicon se ejecuta sobre memoria unificada, por lo que se recomienda al menos 24-32 GB de RAM unificada para dejar margen al KV cache y al sistema.
- Shards: ~7,57 GB (capas 0-31) y ~8,28 GB (capas 32-63); permiten reducir el pico de memoria por etapa, pero no son modelos completos ejecutables por separado con mlx-lm estándar.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (series M1/M2/M3/M4 con memoria unificada); no se documenta soporte para GPU NVIDIA en este repositorio.
- ¿Cabe en GPU de consumo? En Apple Silicon, sí en equipos con 32 GB o más de memoria unificada; no se proporcionan datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: mlx-lm (archivo completo), app de escritorio de Aquaduck (carga escalonada con shards). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aquaduck/Qwen3.8-27B-MLX (este repo) | 27,8B | 262.144 tokens | MLX 4bit + shards | Apache 2.0 | Hugging Face, 175 descargas |
| Qwen/Qwen3.8-27B (base) | 27,8B | 262.144 tokens | safetensors (precisión original y 4bit) | Apache 2.0 | Hugging Face |
| Otros modelos de ~27B de la familia Qwen3 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base porque la información proporcionada no incluye datos de otros modelos de la misma categoría. La diferencia clave frente al base es el formato: MLX 4bit optimizado para Apple Silicon y shards por capas, con la misma licencia y el mismo contexto.

## Limitaciones y advertencias

- La cuantización 4bit puede degradar la calidad respecto a las versiones de mayor precisión del modelo base.
- Los shards `layers-*-*/model.safetensors` no son modelos completos: no funcionan como drop-in en mlx-lm estándar y solo deben usarse con la carga escalonada de Aquaduck (aqd).
- Los sesgos, riesgos y limitaciones son los mismos que los del modelo base Qwen/Qwen3.8-27B; no se detallan en esta ficha.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se aportan evaluaciones específicas para cuantificar este riesgo en la versión 4bit.
- Es obligatorio usar el chat template del modelo base (incluidos los modos thinking e instruct); otras plantillas producen resultados incorrectos.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero deben respetarse las condiciones de la licencia y las guías de la model card del base.
- Este repositorio no es un entrenamiento ni una nueva cuantización; no debe tratarse como tal en documentación o atribución.
- No se documentan idiomas concretos soportados ni evaluaciones multilingües en la información disponible.
- El tamaño del repo (31,5 GB) incluye el archivo completo y los dos shards, por lo que la descarga completa duplica el espacio necesario si solo se usa el archivo completo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aquaduck/Qwen3.8-27B-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Fuente de la cuantización MLX: https://huggingface.co/Qwen/Qwen3.8-27B
- mlx-lm (soporte MLX): https://github.com/ml-explore/mlx-lm
- Perfil del autor en Hugging Face: https://huggingface.co/aquaduck
