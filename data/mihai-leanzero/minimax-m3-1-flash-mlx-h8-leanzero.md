# Mihai-LeanZero/MiniMax-M3.1-Flash-MLX-H8-LeanZero

## Resumen

MiniMax-M3.1-Flash-MLX-H8-LeanZero es una conversión a formato MLX del modelo MiniMaxAI/MiniMax-M3.1-Flash, realizada por LeanZero para su ejecución en Apple Silicon. El modelo original es un transformer multimodal de tipo Mixture-of-Experts (MoE) desarrollado por MiniMax, con 220.510.082.048 parámetros totales según los tensores safetensors del repositorio. Esta build conserva los pesos cuantizados originales de MiniMax (expertos en NVFP4 y atención/feed-forward denso en MXFP8) y solo modifica el `lm_head`, que pasa de BF16 a 8 bits MLX affine para reducir su huella en memoria.

La relevancia de esta ficha es doble: por un lado documenta el modelo base MiniMax-M3.1-Flash, que combina atención dispersa (sparse attention) con expertos en formato de bloque NVFP4; por otro, describe una conversión específica para el stack mlx-lm de Apple, con verificación capa por capa frente a los tensores originales. El repositorio ocupa 249,03 GB (231,93 GiB) en 45 archivos de pesos y está etiquetado como 8-bit en el Hub, aunque la mayor parte del peso corresponde a expertos de 4 bits.

El modelo no ha sido validado en generación completa por el autor: la comprobación realizada compara estados ocultos y log-probabilidades en dos prompts cortos, sin caché de generación y por debajo del umbral de 2.048 tokens donde se activa la atención dispersa. No se publican métricas de velocidad, memoria ni calidad para esta build.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (tipo `minimax_m3_vl`), con atención dispersa |
| Parametros totales | 220.510.082.048 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la atención dispersa empieza a seleccionar bloques más allá de 2.048 tokens) |
| Tipos de cuantizacion | Expertos enrutados NVFP4 (4 bits, escala FP8 E4M3 por grupo de 16); atención, FFN compartida y densa en MXFP8; `lm_head` en 8-bit MLX affine (grupos de 64); embeddings y normas en BF16; router y bias en float32 |
| Idiomas soportados | no disponible |
| Licencia | MiniMax Community License (`minimax-community`) |
| Formato de pesos | safetensors en layout MLX (45 archivos, 249,03 GB / 231,93 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con un codificador de visión y dos bloques de proyección (`multi_modal_projector` y `patch_merge_mlp`, 1,62 GiB) que se conservan en el repositorio pero que mlx-lm ignora al cargar el modelo como texto. La arquitectura incluye atención dispersa con un indexador que selecciona bloques a partir de 2.048 tokens, y un cabezal de borrador DSpark (`dspark/`) pensado para decodificación especulativa en servidores compatibles; este cabezal no se ha convertido ni probado en esta build.

Esta conversión no aplica fine-tuning, merging ni calibración: los pesos de expertos NVFP4 y de atención/FFN MXFP8 son bit a bit los de MiniMax en la revisión `2f33a8b9ae49ce7b51c994df97166a7fd059bc2e`. Las únicas diferencias son la reescritura de la escala global por matriz de experto (2688 dividido por el valor de MiniMax, en la forma que espera MLX) y la omisión de 21.888 tensores `input_global_scale` de activación, ya que MLX ejecuta esos expertos con activaciones BF16 en lugar de FP4. El `lm_head` se cuantiza desde el BF16 original a float32 con `mx.quantize` sobre GPU Apple (MLX 0.32.5), pasando de 2,29 GiB a 1,29 GiB.

La verificación realizada compara dos ejecuciones capa por capa sobre dos prompts de chat (206 y 221 tokens): embeddings, los 60 niveles de estados ocultos y los tensores del head resultaron bit-idénticos, con una diferencia máxima de 0,0 en log-probabilidades del siguiente token. No se ejercitó la generación token a token ni la atención dispersa.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matemáticas: capacidades propias del modelo base MiniMax-M3.1-Flash, no documentadas en esta build.
- Codigo: no documentado en esta ficha; depende del modelo base.
- Vision: el codificador y los proyectores están presentes en el repositorio, pero mlx-lm carga el modelo como texto y los omite; el autor no ha probado imágenes con herramientas MLX.
- Tool calling / function calling: no disponible en la información proporcionada.
- Agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (el campo de idiomas no está relleno).
- Decodificación especulativa: el cabezal DSpark del modelo base no se ha convertido ni probado.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación en Apple Silicon: ejecutar un MoE de 220.000 millones de parámetros en un Mac Studio con más de 230 GiB de memoria unificada, usando mlx-lm con carga perezosa (`lazy=True`) para validar el comportamiento del modelo en hardware Apple.
- Estudio de formatos de cuantización: comparar el rendimiento y la fidelidad de expertos NVFP4 y MXFP8 frente a alternativas BF16, aprovechando que los pesos son los originales de MiniMax sin recalibrar.
- Reproducibilidad de conversiones: servir como referencia para quien reconstruya el `lm_head` en MLX, teniendo en cuenta que los cuantizadores CPU y GPU de MLX redondean de forma distinta y el resultado no es bit-idéntico.
- Evaluación de atención dispersa: analizar el comportamiento del indexador de bloques en prompts largos (por encima de 2.048 tokens), un régimen que la verificación del autor no cubrió.
- Desarrollo de tooling MLX: probar la carga de modelos con nombres de tensor NVFP4 personalizados, dado que mlx-lm 0.32.2 no puede cargar la carpeta original de MiniMax pero sí esta conversión.
- Pruebas de despliegue en local: medir latencia, throughput y consumo de memoria con la app Elzi de LeanZero, que es el entorno previsto para las métricas pendientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no publica cifras de velocidad, memoria ni calidad para esta build, y que las cifras anteriores de la model card fueron retiradas por proceder de scripts de prueba propios y no de Elzi.

## Requisitos de hardware

- VRAM/memoria unificada: mlx-lm carga 230,31 GiB de pesos (omite los 1,62 GiB de visión); se necesita un Mac con bastante más de 230 GiB de memoria unificada, ya que macOS limita la memoria que la GPU puede usar (`iogpu.wired_limit_mb`) y hay que sumar la caché de generación.
- GPU recomendadas: Apple Silicon de gama alta; el autor realizó la comprobación de identidad en un M5 Max Mac Studio leyendo una capa a la vez.
- Consumer GPU: no cabe en ninguna GPU de consumo; el requisito de memoria excede con creces cualquier tarjeta actual.
- Opciones de despliegue: mlx-lm 0.32.2 sobre MLX 0.32.5 (probado en carga); la generación de texto con mlx-lm no está probada. Elzi (app de LeanZero para Mac) es el entorno previsto para medir velocidad y memoria. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-M3.1-Flash-MLX-H8-LeanZero | 220.510.082.048 | no disponible | NVFP4 + MXFP8 + head 8-bit MLX | MiniMax Community | Hugging Face, solo Apple Silicon |
| MiniMaxAI/MiniMax-M3.1-Flash (original) | no disponible en esta ficha | no disponible | NVFP4 + MXFP8 (BF16 en head) | MiniMax Community | Hugging Face, requiere servidor compatible |
| Otras builds MLX de MiniMax-M3.1-Flash | no disponible | no disponible | no disponible | MiniMax Community | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No se ha probado la generación de texto completa: la verificación es capa por capa sobre dos prompts cortos, sin caché de generación y por debajo del umbral de atención dispersa (2.048 tokens).
- El autor no ha ejecutado el modelo en un solo Mac; solo ha comprobado la identidad de tensores leyendo una capa a la vez en un M5 Max Mac Studio.
- El efecto del `lm_head` en 8 bits sobre la calidad de salida frente al BF16 original no se ha medido.
- La parte de visión (1,62 GiB) está presente pero mlx-lm la ignora; no se han probado imágenes con herramientas MLX.
- El cabezal DSpark de decodificación especulativa no está convertido ni probado.
- El modelo solo es utilizable en Apple Silicon con mlx-lm; no hay soporte para CUDA, vLLM, llama.cpp ni TGI en esta build.
- Sesgos conocidos: no documentados en la información proporcionada.
- Riesgo de alucinación: no cuantificado para esta build.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Licencia MiniMax Community: restricciones de uso comercial según el archivo `LICENSE` del modelo base; revisar antes de desplegar en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mihai-LeanZero/MiniMax-M3.1-Flash-MLX-H8-LeanZero
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash
- LeanZero: https://leanzero.net
