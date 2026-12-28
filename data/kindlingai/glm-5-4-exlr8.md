# kindlingai/glm-5.4-exlr8

## Resumen

GLM-5.4 EXLR8-v4 (v1) es una cuantización comunitaria del modelo base `zai-org/GLM-5.4-BF16`, publicada por Kindling AI el 25 de diciembre de 2026. Se ha generado mediante la plataforma Campfire de Kindling AI, en la que 19.275 slots de expertos fueron procesados de forma distribuida por contribuyentes que donaron cómputo GPU. El formato propietario `exlr8-v4` (`exlr8-e4m3-v2`) almacena los pesos en safetensors alineados a 64 KiB con sumas de integridad XXH64 por unidad.

Se trata de un modelo de arquitectura MoE con 75 capas MoE (L003-L077), 256 expertos enrutados por capa (matrices SwiGLU gate/up/down) y 1 experto compartido adicional por capa, con un tamaño oculto de 6144 y un tamaño intermedio de experto de 2048. Los pesos no expertos (atención, gates del bucle, capas densas L000-L002, router, embeddings, LM head, codificador de visión y la capa MTP nativa 78) se conservan sin modificar desde el BF16 original. El repositorio ocupa 1279 GB y ofrece distintos manifiestos de cuantización con medias de bits por peso (BPW) enrutados desde 1,72 hasta 4,50, pensados para escalar sobre nodos DGX Spark desde TP=2 hasta TP=6.

Su relevancia actual radica en que permite ejecutar un modelo de este tamaño en hardware de memoria unificada relativamente modesto (dos DGX Spark para la variante de 1,72 BPW), con soporte para modos de KV en FP8, INT4 y hasta 262K tokens de contexto en un pool compartido de cuatro slots, además de una capa MTP nativa para decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido con capa MTP nativa; 75 capas MoE (L003-L077) con 256 expertos enrutados + 1 compartido por capa, SwiGLU 3-matriz (gate/up/down), capas densas L000-L002, codificador de visión |
| Parametros totales | No disponible (tamaño de repositorio: 1279 GB) |
| Parametros activos | No disponible (tamaño oculto 6144; tamaño intermedio de experto 2048) |
| Longitud de contexto | Hasta 512K tokens en configuraciones con KV en FP8; 256K-393K según manifiesto y modo de KV |
| Tipos de cuantizacion | EXLR8-v4 (`exlr8-e4m3-v2`) con anchos K1P5, K2, K2P5, K3, K4P5 en expertos enrutados; expertos compartidos a K4.5; pesos no expertos en BF16 verbatim |
| Idiomas soportados | No disponible |
| Licencia | Other (hereda la licencia del modelo original incluida en `LICENSE`) |
| Formato de pesos | Safetensors (alineados a 64 KiB, sumas de integridad XXH64 y `SHA256SUMS` con `set_id 3d26bc0008801c30`) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura Mixture-of-Experts con un diseño cercano a GLM-4.5/GLM-5: 78 capas en total (L000-L002 densas, L003-L077 MoE, y L078 como capa MTP nativa de predicción multi-token). Cada capa MoE combina 256 expertos enrutados con un experto compartido, todos con proyecciones SwiGLU en tres matrices por experto (gate, up, down). El tamaño oculto es de 6144 y el intermedio de cada experto es de 2048. Incorpora además un codificador de visión, gates de bucle y una capa MTP que habilita decodificación especulativa nativa.

La cuantización es exclusivamente de inferencia: se han recalificado los expertos enrutados y los compartidos en anchos EXLR8 variables (1,72 a 4,50 bits por peso medio), dejando intactos los pesos sensibles (atención, router, embeddings, LM head, visión, MTP). El proceso se distribuyó a través de Campfire de Kindling AI sobre 19.275 slots de expertos aportados por contribuyentes. No se detallan datos de entrenamiento, número de tokens vistos, composición del dataset ni métodos de ajuste (RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto con cadena de razonamiento configurable (`reasoning_effort` con valores `low`, `none`; el modo `none` no pasó el gate de calidad).
- Razonamiento de múltiples pasos con modo de pensamiento activado por defecto (`default_reasoning_effort: low`, `think_temperature: 1.0`).
- Decodificación especulativa nativa mediante la capa MTP 78.
- Codificador de visión integrado (entrada de imágenes en tareas multimodal).
- Contexto largo: hasta 262K tokens en un pool compartido de cuatro slots en la variante de dos Spark, hasta 512K tokens con KV en FP8 en variantes de 4-6 Spark.
- Soporte de distintos modos de caché KV: BF16, FP8, INT4 y MXFP8+FP8 según el manifiesto.
- No se documenta soporte de tool calling, function calling ni agentes en la información disponible.
- Idiomas soportados: no disponibles.

## Casos de uso

- Análisis de documentos extensos (contratos, normativa, artículos): la variante `bit320-v1` soporta hasta 512K tokens de contexto con KV en FP8, lo que permite procesar libros o expedientes completos en una sola pasada sin troceado.
- Inferencia multimodal en hardware de memoria unificada: el codificador de visión permitido permite describir imágenes o extraer información estructurada en entornos donde no se dispone de GPU dedicada de gran VRAM, como una estación DGX Spark en local.
- Razonamiento con modo de pensamiento en casos de una sola pasada: la configuración recomendada con `reasoning_effort=low` y `think_temperature=1.0` encaja en tareas de clasificación compleja, matemáticas y resolución simbólica donde se quiere algo de cadena de razonamiento sin disparar latencia.
- Servicio multi-cliente en una pila de 2-6 DGX Spark: el pool de KV compartido de 262K tokens en cuatro slots permite atender hasta cuatro sesiones concurrentes de 65K cada una con FP8 KV.
- Prototipado con memoria unificada de bajo coste: la variante `bit172-emp-hotspots-d25` tiene un footprint servido de texto de 176,4 GiB y se ejecuta en dos DGX Spark con TP=2, útil para investigación de agentes conversacionales largos.
- Benchmarking y ablaciones de cuantización: al publicar múltiples manifiestos (1,72 a 4,50 BPW) sobre el mismo modelo base, es posible medir degradación de calidad por anchura sin tener que reentrenar el modelo.
- Inferencia con decodificación especulativa: la capa MTP 78 permite reducir la latencia por token en autocompletado de código o generación larga cuando el hardware es limitado.
- Fine-tuning ligero sobre una base cuantizada o evaluación de LoRA: útil para equipos que necesitan adaptar el modelo a un dominio específico sobre una de las variantes con más fidelidad (por ejemplo, `k4p5-v1` a 4,50 BPW).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/footprint servido de texto por manifiesto (según la model card):
  - `bit172-emp-hotspots-d25`: 176,4 GiB en 2x DGX Spark (TP=2), KV FP8 262K en 4 slots.
  - `bit225-v1`: 221,1 GiB en 3x DGX Spark (TP=3), KV FP8/BF16.
  - `bit265-v1`: 254,9 GiB en 3x DGX Spark (TP=3), KV FP8 256K+.
  - `bit280-v1`: 267,6 GiB en 3x DGX Spark (TP=3), KV INT4 256K+ o MXFP8+FP8.
  - `bit280-emp-hotspots`: 267,6 GiB en 4x DGX Spark (TP=4), KV FP8/INT4 a 393K.
  - `k3-v1`: 284,4 GiB en 4x DGX Spark (TP=4), KV FP8/BF16.
  - `bit320-v1`: 301,3 GiB en 4x DGX Spark (TP=4), KV FP8 512K/BF16.
  - `bit365-v1`: 339,3 GiB en 4x DGX Spark (TP=4), KV FP8 256K+.
  - `bit385-v1`: 356,2 GiB en 4x DGX Spark (TP=4), KV INT4 256K+ o MXFP8+FP8.
  - `k4p5-v1`: 411,0 GiB en 6x DGX Spark (TP=6), KV BF16 256K/FP8 512K.
- Espacio en disco durante la instalación de la variante de dos Spark: aproximadamente 643 GB (599 GiB) por el pulling de shards K4.5 completos para cargar los expertos compartidos.
- GPU recomendadas: nodos DGX Spark (mensión explícita en la model card). No se documentan requisitos para A100/H100/RTX 4090 en la información disponible.
- ¿Cabe en GPU de consumo? No, dado el footprint mínimo servido de 176,4 GiB.
- Opciones de despliegue: servidor Tessera v0.8.24 o superior usando la receta `kindling:glm-5.4` (por ejemplo `tesserax --recipe kindling:glm-5.4 --variant bit172-emp-hotspots-d25 serve`). No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño repositorio | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kindlingai/glm-5.4-exlr8 | Cuantización EXLR8 de GLM-5.4 (MoE 75 capas, 256 expertos + 1 compartido) | 1279 GB | Hasta 512K (FP8 KV) | Other | Hugging Face (143 descargas, 1 like) |
| zai-org/GLM-5.4-BF16 | Modelo base BF16 completo | No disponible | No disponible | Other (upstream) | Hugging Face |
| Otros modelos de la familia GLM-5 | Variantes del mismo modelo base | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

No se dispone de datos de benchmarks ni de comparación directa con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Licencia `other`: hereda la del modelo base, cuyos términos no se detallan en la información disponible. Es necesario revisar el fichero `LICENSE` antes de uso comercial.
- Formato propietario `exlr8-v4` con servidor Tessera: no es compatible con vLLM, llama.cpp ni Ollama, lo que restringe la portabilidad y añade dependencia de software propietario.
- La instalación en un entorno limpio no está verificada (`A fresh clean-box installation has not yet been verified`).
- El modo sin razonamiento (`reasoning_effort=none`) no pasó el gate de calidad; el modo de pensamiento viene activado por defecto, lo que implica mayor consumo de tokens y latencia.
- El pool de KV FP8 es compartido entre los cuatro slots (262K tokens totales, no 262K por slot), lo que reduce el contexto efectivo por sesión concurrente.
- El tamaño en disco durante la instalación (aproximadamente 643 GB para la variante de dos Spark) es muy superior al footprint servido, lo que puede inviabilizar despliegues en discos pequeños.
- Riesgos de alucinación, sesgos idiomáticos y limitaciones de contexto específicas: no disponibles en la información proporcionada.
- No se documentan datos de evaluación de calidad (perplejidad, benchmarks) que permitan estimar la degradación introducida por la cuantización agresiva a 1,72 BPW.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que requieran esas capacidades.
- Idiomas soportados no documentados: no se puede asumir un rendimiento multilingüe sin validación previa.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/glm-5.4-exlr8
- Modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16
- Campfire (plataforma de cuantización): https://campfire.kindlingai.dev
- Receta de despliegue: https://github.com/kindlingai/recipes/tree/main/glm-5.4
