# Egzakta/Kvark-Sparkle-1.5-27B-FP8

## Resumen

Kvark-Sparkle-1.5-27B-FP8 es la versión cuantizada en FP8 de Kvark-Sparkle-1.5-27B, un modelo multimodal de tipo image-text-to-text desarrollado por Egzakta. Se distribuye como pesos E4M3 con escalado por bloques (block-scaled FP8) para su uso en vLLM y SGLang, y está pensado como el artefacto de referencia para reproducir las cifras de benchmark publicadas en la model card del modelo base. El modelo se apoya en la arquitectura Qwen3.5 (tag `qwen3_5`) y contiene 27.781.427.952 parámetros reales según los safetensors, con un repositorio de 30,9 GB repartido en 6 shards.

El modelo está especializado en razonamiento eficiente, agentes de código, RAG agéntico y cobertura de lenguas balcánicas (serbio, croata, bosnio, búlgaro, esloveno y macedonio) además del inglés. Según la model card, frente a Qwen3.8-27B mejora en +18,9 puntos porcentuales en RAG de documentos balcánicos con 100 % de abstención, +9,4 pp en agentes de código SWE y reduce un 44,9 % los tokens de razonamiento en seis lenguas balcánicas, manteniendo una precisión pública de 83,5 % frente a 83,4 % en 3.656 ítems emparejados.

La relevancia de esta variante FP8 es práctica: permite desplegar un modelo de 27B con contexto largo (hasta 131.072 tokens), caché KV en FP8 y decodificación especulativa nativa mediante MTP (multi-token prediction) en una única GPU de 48 GB o más, sin necesidad de reglas de parada personalizadas en el prompt. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen3.5 (tag `qwen3_5`), con MTP para decodificación especulativa |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (`--max-model-len 131072`) |
| Tipos de cuantizacion | FP8 E4M3 con escalado por bloques; el modelo base se ofrece también en BF16 y existen GGUF en el repo hermano |
| Idiomas soportados | en, sr, hr, bs, bg, sl, mk |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (407 tensores E4M3 y 1.199 tensores BF16, 6 shards, 30,9 GB) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo deriva de la familia Qwen3.5 y que es multimodal (pipeline image-text-to-text), por lo que combina procesamiento de texto e imagen. La variante FP8 conserva 1.199 tensores en BF16 y cuantiza a E4M3 con escalado por bloques 407 tensores, un esquema que reduce el peso en memoria manteniendo la fidelidad numérica en las capas sensibles. El modelo incorpora MTP (multi-token prediction) como mecanismo de decodificación especulativa nativa, configurable con `num_speculative_tokens` (la model card usa MTP=3 para todas las mediciones de benchmark).

No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La model card menciona razonamiento eficiente (`efficient-reasoning`) y un modo de pensamiento activado por defecto, con la posibilidad de desactivarlo mediante `enable_thinking: False`. Las cifras de benchmark del modelo base se midieron sobre estos pesos FP8 con MTP=3 y caché KV en FP8.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento activado por defecto (etiquetas think gestionadas por el parser `qwen3` de vLLM).
- Razonamiento eficiente: reducción del 44,9 % de tokens de pensamiento en seis lenguas balcánicas según la model card.
- Capacidades multimodales de imagen y texto (pipeline image-text-to-text).
- Tool calling y function calling nativo, con parser `qwen3_coder` y `--enable-auto-tool-choice` en vLLM.
- Soporte para agentes de código (coding-agents) y flujos SWE.
- RAG agéntico (agentic-rag) con abstención calibrada (100 % de abstención reportada en el benchmark de documentos balcánicos).
- Cobertura multilingüe de inglés y seis lenguas balcánicas: serbio, croata, bosnio, búlgaro, esloveno y macedonio.
- Decodificación especulativa MTP integrada, sin reglas de parada personalizadas.

## Casos de uso

- RAG sobre documentación legal o administrativa en lenguas balcánicas: el modelo puede indexar y responder consultas sobre corpus en serbio, croata o búlgaro con abstención calibrada cuando la respuesta no está en el contexto, lo que reduce respuestas inventadas en dominios regulados.
- Agentes de código en pipelines CI/CD: con tool calling nativo y parser `qwen3_coder`, puede invocar herramientas de build, tests y control de versiones dentro de un bucle agéntico para tareas SWE.
- Asistencia al desarrollador en regiones balcánicas: generación y revisión de código con explicaciones en la lengua local, útil para equipos que trabajan en serbio o croata y necesitan documentación técnica en su idioma.
- Atención al cliente multilingüe: conversaciones multi-turno con hasta 131.072 tokens de contexto permiten mantener historial largo y documentación de producto en la misma ventana.
- Análisis de documentos con imagen: al ser image-text-to-text, puede procesar capturas, formularios escaneados o diagramas junto con texto para extraer información estructurada.
- Despliegue en una sola GPU de 48 GB: gracias a FP8, caché KV FP8 y MTP, encaja en L40S, A6000 Ada, H100, H200 o B200 para servir inferencia con contexto largo sin clúster multi-GPU.
- Evaluación comparativa de razonamiento eficiente: útil como referencia para medir reducción de tokens de pensamiento en entornos multilingües frente a modelos de tamaño similar.

## Benchmarks y rendimiento

La model card proporciona comparaciones frente a Qwen3.8-27B, pero no una tabla numérica completa de benchmarks estándar (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Metrica | Kvark-Sparkle-1.5-27B-FP8 | Qwen3.8-27B | Diferencia |
|---|---|---|---|
| RAG de documentos balcánicos (abstención) | no disponible (100 % abstención reportada) | no disponible | +18,9 pp |
| Agentes de código SWE | no disponible | no disponible | +9,4 pp |
| Tokens de pensamiento en 6 lenguas balcánicas | no disponible | no disponible | -44,9 % |
| Precisión pública (3.656 ítems emparejados) | 83,5 % | 83,4 % | +0,1 pp |

No se han publicado resultados desglosados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 30,9 GB en FP8; con caché KV en FP8 y contexto largo se recomienda una GPU de 48 GB o más.
- GPU recomendadas según la model card: L40S, A6000 Ada, H100, H200 y B200; cabe en una sola GPU de 48 GB o superior.
- GPU de consumo: no se confirma compatibilidad con GPUs de consumo en esta variante FP8; para inferencia local se remite al repositorio GGUF del modelo base.
- Opciones de despliegue: vLLM (comando de ejemplo con `--kv-cache-dtype fp8`, `--reasoning-parser qwen3`, `--tool-call-parser qwen3_coder` y `--speculative-config '{"method":"mtp","num_speculative_tokens":3}'`) y SGLang. Para GGUF, llama.cpp u Ollama, usar el repo hermano de cuantizaciones.
- Latencia y throughput: no disponibles de forma numérica; la decodificación especulativa MTP=3 y la caché KV FP8 están orientadas a mejorar el throughput en contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kvark-Sparkle-1.5-27B-FP8 | 27,78 B | 131.072 | Apache 2.0 | Hugging Face (FP8, BF16 y GGUF) | Multimodal, foco balcánico, MTP |
| Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible | Referencia de comparación en la model card |
| Alternativas de 27B de propósito general | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

La única comparación con cifras concretas en la información disponible es frente a Qwen3.8-27B, con las diferencias de la tabla de benchmarks. No se dispone de datos suficientes para comparar con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos: no se documentan evaluaciones de sesgo en la información proporcionada; al estar especializado en lenguas balcánicas, la cobertura y calidad pueden variar entre los siete idiomas declarados.
- Alucinación: el modelo reporta abstención del 100 % en el benchmark de RAG balcánico, pero esto no garantiza el mismo comportamiento fuera de ese conjunto; conviene validar en producción.
- Contexto e idioma: la ventana es de 131.072 tokens, pero no se especifica el rendimiento degradado más allá de esa longitud; el soporte se limita a en, sr, hr, bs, bg, sl y mk.
- Licencia: Apache 2.0 permite uso comercial, pero deben revisarse las obligaciones de atribución y las condiciones del modelo base.
- Producción: las cifras de benchmark se midieron con MTP=3 y caché KV FP8; desviarse de esa configuración puede alterar los resultados. El modo de pensamiento está activado por defecto y consume tokens adicionales si no se desactiva.
- Despliegue: esta variante FP8 está pensada para vLLM y SGLang; para otros runtimes hay que acudir a los pesos BF16 o GGUF.

## Enlaces

- Modelo FP8 en Hugging Face: https://huggingface.co/Egzakta/Kvark-Sparkle-1.5-27B-FP8
- Modelo base (BF16): https://huggingface.co/Egzakta/Kvark-Sparkle-1.5-27B
- Cuantizaciones GGUF: https://huggingface.co/Egzakta/Kvark-Sparkle-1.5-27B-GGUF
