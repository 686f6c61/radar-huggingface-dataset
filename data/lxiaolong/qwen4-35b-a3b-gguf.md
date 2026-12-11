# lxiaolong/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo Mixture of Experts (MoE) con 35.000 millones de parámetros totales de los cuales solo 3.000 millones se activan por token, lo que lo sitúa en la categoría de modelos ultra-dispersos orientados a inferencia eficiente. La arquitectura combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y añade un mecanismo de embeddings n-gram de 20.000 millones de parámetros que mejora la calidad sin incrementar el coste computacional por token.

La característica más destacada es su ventana de contexto nativa de 1.048.576 tokens, habilitada por un diseño híbrido que reduce drásticamente la huella de caché KV. Además, incorpora MTP (Multi-Token Prediction) de forma opcional para decodificación especulativa, lo que acelera la generación. El modelo está pensado para aplicaciones agénticas de largo horizonte, codificación visual (frontend, modelado 3D, desarrollo de videojuegos) y tareas de productividad profesional.

Esta ficha corresponde a la versión cuantizada en GGUF publicada por el usuario lxiaolong, generada con las herramientas de Unsloth (Dynamic v3.1 GGUFs). El repositorio ocupa 744,4 GB e incluye múltiples niveles de cuantización. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión y embeddings n-gram |
| Parametros totales | 35B (modelo base) + 20B n-gram embedding + 2B MTP; 56.376.690.560 parámetros reales en safetensors |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens nativo |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic v3.1); niveles concretos no disponibles en la información proporcionada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura de Qwen4-35B-A3B se organiza en 40 capas con un layout de 10 bloques repetidos, cada uno compuesto por 3 sub-bloques de Gated DeltaNet seguidos de MoE, y 1 sub-bloque de Qwen Sparse Attention seguido de MoE. La Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave-valor con dimensión 256, presupuesto de 512 bloques o 2048 tokens, e incluye un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida. El MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto de 512. La dimensión oculta es 2048 y el embedding de tokens es 248320 (padded).

Una innovación clave son los embeddings n-gram: 10.000.000 de bigramas y trigramas insertados en la capa 2, que mejoran la calidad del modelo sin coste adicional de cómputo ni memoria de acelerador. El modelo incorpora además una capa MTP (Multi-Token Prediction) entrenada con múltiples pasos, que permite decodificación especulativa opcional para acelerar la inferencia. El entrenamiento consta de fases de pre-entrenamiento y post-entrenamiento, aunque no se especifica en la información disponible el número de tokens ni la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, con niveles de esfuerzo de pensamiento (thinking effort) claramente separados y más concisos.
- Codificación, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Comprensión de imágenes mediante codificador de visión (pipeline image-text-to-text).
- Capacidades agénticas multi-paso para tareas de productividad sostenidas en el tiempo.
- Ventana de contexto de 1M tokens que permite procesar documentos extensos y conversaciones de muchas vueltas.
- MTP opcional para decodificación especulativa y mayor velocidad de inferencia.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Análisis de repositorios completos de código: con 1M tokens de contexto, el modelo puede ingerir bases de código enteras y responder preguntas sobre arquitectura, dependencias o refactorizaciones, sin necesidad de trocear el código en fragmentos.
- Desarrollo frontend asistido: el modelo está optimizado para entregables visuales y creativos, por lo que puede generar componentes de interfaz, maquetación y estilos a partir de descripciones o capturas de pantalla gracias a su codificador de visión.
- Agentes autónomos de larga duración: el diseño para aplicaciones agénticas de largo horizonte y la reducción de rondas de interacción lo hacen adecuado para pipelines que ejecutan tareas de varias horas con múltiples pasos intermedios.
- Atención al cliente con historial extenso: la ventana de 1M tokens permite mantener conversaciones multi-turno con todo el histórico de tickets y documentación de producto en contexto, reduciendo la pérdida de información.
- Procesamiento de documentación técnica y legal: ingestión de manuales, contratos o normativas extensas para extracción de cláusulas, resúmenes y respuestas con trazabilidad sobre el texto fuente.
- Modelado 3D y prototipado de videojuegos: generación de scripts, descripciones de escenas y lógica de juego integrada en herramientas profesionales, aprovechando la eficiencia de inferencia del MoE.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones GGUF y al offload de Engram a SSD, puede ejecutarse en entornos con 18 GB de RAM en cuantización de 3 bits, lo que facilita prototipado sin GPU de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados de Qwen4-35B-A3B "se están finalizando y se actualizarán en esta sección".

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el modelo base tiene 56.376 millones de parámetros, por lo que en FP16 requeriría aproximadamente 113 GB. Las cuantizaciones GGUF reducen notablemente este requisito.
- Según la model card, la cuantización de 3 bits puede ejecutarse con 18 GB de RAM gracias al offload de Engram a SSD mediante Unsloth Desktop.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, un modelo de 35B en cuantizaciones de 4-8 bits requiere GPUs de 24 GB o superiores (RTX 4090, A100, H100) para despliegue completo en VRAM.
- Cabe en GPU de consumo: sí, en cuantizaciones bajas (3-4 bits) y con offload de Engram; en cuantizaciones mayores requiere GPUs profesionales.
- Opciones de despliegue: llama.cpp y Unsloth Desktop son las opciones mencionadas explícitamente. vLLM, TGI u Ollama no se confirman en la información disponible.
- Latencia y throughput: no disponibles. La arquitectura híbrida de atención lineal y dispersa reduce la huella de caché y acelera la inferencia en secuencias largas, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B / 3B (+20B n-gram, +2B MTP) | 1.048.576 | Apache 2.0 | GGUF en HF; base en Qwen |
| Qwen4-Max | no disponible | no disponible | no disponible | Flagship de la serie Qwen4, no abierto |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa con alternativas como otros MoE de tamaño similar.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real frente a modelos comparables no está verificado de forma independiente.
- Los idiomas soportados no están documentados; se desconoce la cobertura multilingüe y la calidad en castellano.
- El repositorio GGUF tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día; no hay evidencia de validación por parte de la comunidad.
- Es una cuantización de terceros (usuario lxiaolong) sobre el modelo base de Qwen; la calidad puede diferir de la versión original en safetensors.
- El tamaño del repositorio (744,4 GB) implica un coste de almacenamiento y descarga considerable; conviene seleccionar solo el archivo de cuantización necesario.
- El offload de Engram a SSD introduce dependencia de la velocidad de disco y puede afectar a la latencia en comparación con ejecución íntegra en memoria.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base original en Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lxiaolong/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guía de ejecución de Qwen4 en Unsloth: https://unsloth.ai/docs/models/qwen4
- Guía de GGUFs dinámicos de Unsloth: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía de Engram (mix-and-match): https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de MTP y decodificación especulativa: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Aplicación Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
