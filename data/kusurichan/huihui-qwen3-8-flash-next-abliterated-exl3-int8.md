# kusurichan/Huihui-Qwen3.8-Flash-Next-abliterated-EXL3-INT8

## Resumen

Esta ficha describe una cuantización EXL3-INT8 del modelo Huihui-Qwen3.8-Flash-Next-abliterated, una variante sin filtros de rechazo (abliterated) del Qwen3.8-Flash-Next de Qwen. El paquete lo publica el usuario kusurichan y está pensado específicamente para el motor de inferencia shelf (kusuriya-labs/shelf), no para Transformers, vLLM ni ExLlamaV3 estándar. Incluye en una única rama `main` los pesos cuantizados del tronco, la tabla PLE (Per-Layer Embedding) de n-gramas `ngram4` y el tokenizador, de modo que una sola descarga deja el modelo listo para ejecutar.

El modelo base es multimodal (pipeline `image-text-to-text`), con arquitectura MoE según se deduce de los tags y de la opción `--moe-host-experts 384` del servidor shelf. La cuantización emplea EXL3-INT8 a 3,05 bits por peso (bpw) con protección de 5 bits para módulos de atención y expertos compartidos, y una tabla PLE en formato ngram-q v1 (4 bits Lloyd-Max con escalas FP16 por fila). El repositorio ocupa 85,8 GB en total (79,94 GiB según la model card) repartidos en 40 ficheros.

Su relevancia radica en que permite ejecutar un modelo de gran tamaño con requisitos de memoria reducidos, a costa de atarse al ecosistema shelf y de asumir las implicaciones de una versión abliterated, que elimina los mecanismos de rechazo del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según tags y opción `--moe-host-experts 384`; detalles completos no disponibles) |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado; no se debe inferir del tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-INT8 (3,05 bpw, `mul1 = 0x00DCD12D`), 5-bit en `self_attn`/`linear_attn`/`indexer`/`shared_expert`, `embed_tokens` en Int8W32, hyper connection en bf16, tabla PLE en ngram-q v1 (4-bit Lloyd-Max, escalas FP16 por fila) |
| Idiomas soportados | en, ja |
| Licencia | qwen-community-1.0 (licencia comunitaria de Qwen; etiquetada como `other` en metadatos) |
| Formato de pesos | safetensors (7 shards del tronco + 16 tablas PLE + tokenizador y configs) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-Flash-Next, un transformer con mezcla de expertos (MoE) y capacidades multimodales (imagen-texto-a-texto). La variante abliterated de huihui-ai elimina los comportamientos de rechazo mediante una técnica de abliteration que no usa TransformerLens (implementación simple documentada en el repositorio remove-refusals-with-transformers). Sobre esa variante, kusurichan aplica una cuantización EXL3-INT8 con protección selectiva de 5 bits en los módulos de atención (`self_attn`, `linear_attn`, `indexer`) y en los expertos compartidos (`shared_expert`), dejando las hyper connections en bf16 sin cuantizar.

La calibración se realizó con 250 muestras de 2048 tokens (seed 0, sigma_reg 0.025) y la cuantización se completó el 18 de diciembre de 2026. La tabla PLE (Per-Layer Embedding) usa el perfil `ngram4` con códec `lloyd-row-f16`: 16 cabezas × 160 dimensiones, con aproximadamente 320,0 millones de filas en total. Los módulos de visión y MTP también se cuantizaron con el mismo formato. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional en inglés y japonés.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento y generación de código presumiblemente heredados del modelo base Qwen3.8-Flash-Next (no confirmados en la información disponible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.
- Ausencia de filtros de rechazo (abliterated): el modelo no aplica los mecanismos estándar de negativa, lo que cambia su comportamiento en consultas sensibles.
- Compatibilidad exclusiva con el motor shelf; no es cargable por Transformers, vLLM ni ExLlamaV3 estándar.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo abliterated permite estudiar cómo se comporta un LLM sin mecanismos de rechazo, útil para analizar sesgos, jailbreaks y robustez en entornos controlados de laboratorio.
- Evaluación de cuantizaciones de bajo bit-width: al estar cuantizado a 3,05 bpw con protección selectiva de 5 bits, sirve para medir la degradación de calidad frente al modelo original en tareas de razonamiento y generación.
- Despliegue en entornos con memoria limitada: la reducción de tamaño respecto al modelo en bf16 permite ejecutar un MoE grande en hardware con menos VRAM, siempre que se use shelf como motor.
- Experimentación con tablas PLE de n-gramas: el paquete incluye la tabla `ngram4` (320 millones de filas), útil para investigar el impacto de embeddings por capa en la calidad del modelo.
- Generación de código y texto en inglés y japonés: el soporte de ambos idiomas lo hace adecuado para proyectos bilingües, aunque sin garantías de calidad específicas en la información disponible.
- Prototipado de aplicaciones multimodales: el pipeline imagen-texto permite experimentar con descripción de imágenes y diálogo multimodal en un entorno de pruebas.
- Análisis de licencias y cumplimiento: el modelo permite estudiar las implicaciones de la Qwen Community License 1.0 en derivados cuantizados y abliterated.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El repositorio ocupa 79,94 GiB (85,8 GB) en disco, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño del modelo a partir del tamaño de los pesos.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; la cuantización EXL3-INT8 a 3,05 bpw sugiere requisitos menores que bf16, pero no hay datos confirmados.
- Opciones de despliegue: exclusivamente shelf (kusuriya-labs/shelf), con el comando `./build/shelf-server --model-dir "$MODEL_DIR" --moe-host-experts 384 --port 8080`. No es cargable por Transformers, vLLM ni ExLlamaV3 estándar.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kusurichan/Huihui-Qwen3.8-Flash-Next-abliterated-EXL3-INT8 | no disponible | no disponible | qwen-community-1.0 | Solo shelf |
| huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated | no disponible | no disponible | qwen-community-1.0 | Transformers y motores estándar |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | qwen-community-1.0 | Transformers y motores estándar |

La diferencia principal entre las tres variantes es el formato: la original de Qwen es el modelo base, la de huihui-ai es la versión abliterated sin cuantizar y la de kusurichan es la cuantización EXL3-INT8 con tabla PLE para shelf. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al ser abliterated, es previsible que el modelo muestre menos restricciones en temas sensibles, pero no hay análisis publicado.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Limitaciones de contexto e idioma: solo se declaran inglés y japonés; la longitud de contexto no está disponible.
- Restricciones de licencia: Qwen Community License 1.0; es necesario revisar sus términos para uso comercial antes de desplegar.
- La versión abliterated elimina los filtros de rechazo, por lo que puede generar contenido sensible o polémico; la model card recomienda uso en investigación, pruebas y entornos controlados, con supervisión en tiempo real y sin garantías de seguridad.
- Incompatibilidad con motores estándar: los pesos no son cargables por Transformers, vLLM ni ExLlamaV3; el despliegue queda atado a shelf.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño de los pesos.
- El paquete se actualizó por última vez el 18 de diciembre de 2026 y tiene muy pocas descargas (25) y ningún like, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/kusurichan/Huihui-Qwen3.8-Flash-Next-abliterated-EXL3-INT8
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor shelf: https://github.com/kusuriya-labs/shelf
- Técnica de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- Licencia: LICENSE (en el repositorio de Hugging Face)
