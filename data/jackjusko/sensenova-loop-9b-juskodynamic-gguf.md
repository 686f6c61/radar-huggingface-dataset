# jackjusko/SenseNova-Loop-9B-JuskoDynamic-GGUF

## Resumen

JuskoDynamic para SenseNova-Loop-9B es un conjunto de cinco GGUF cuantizados de forma dinámica, tensor a tensor, del modelo SenseNova-Loop-9B de 9.200 millones de parámetros. Lo publica el usuario jackjusko en Hugging Face bajo licencia Apache 2.0, y su objetivo es cubrir huecos de calidad y tamaño frente a las cuantizaciones comunitarias de propósito general, calibradas específicamente para cargas de trabajo agénticas en inglés.

El modelo base emplea una arquitectura híbrida poco convencional: un transformer con bloques en bucle (32 grupos de capas decodificadoras almacenados que se ejecutan como 56 capas lógicas), dos flujos de hiperconexiones restringidas a variedad (mHC), atención híbrida DeltaNet con compuerta y atención completa, un vocabulario de 248.320 tokens y metadatos de contexto de 524.288 tokens. Es relevante porque estas cuantizaciones preservan exactamente los 280 tensores F32 de enrutamiento, convolución y normalización del mHC, además del bloque MTP/NextN en BF16, algo poco habitual en cuantizaciones comunitarias.

Los cinco ficheros publicados abarcan desde 3,111 GB (Q2_K) hasta 13,366 GB (Q8_0) y están etiquetados con el sufijo estándar de llama.cpp más cercano según su bits por peso real, pero cada uno es una mezcla dinámica de tipos de cuantización por tensor, no un preset uniforme. El repositorio incluye recetas, resultados y los diez conjuntos de evaluación de KL utilizados para reproducir las mediciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloques en bucle (looped transformer), hiperconexiones mHC de dos flujos, atención híbrida gated DeltaNet/atención completa y bloque MTP/NextN |
| Parametros totales | 9.200.240.000 |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | 524.288 tokens (metadatos del modelo base) |
| Tipos de cuantizacion | Mezclas dinámicas por tensor etiquetadas Q2_K, Q3_K_M, Q4_K_M, Q6_K y Q8_0, con calibración imatrix; 280 tensores F32 mHC preservados y bloque MTP/NextN en BF16 |
| Idiomas soportados | Inglés (en), chino (zh), turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

SenseNova-Loop-9B se basa en un transformer de bloques en bucle: almacena 32 grupos de capas decodificadoras pero ejecuta 56 capas lógicas mediante un bloque que se repite dos veces en el rango de capas [4, 28). Además incorpora dos flujos de hiperconexiones restringidas a variedad (mHC), una alternativa a las conexiones residuales estándar que modula el flujo de información entre capas; según la model card, el modelo tiene 280 tensores F32 dedicados a enrutamiento mHC, convolución y normalización. La atención es híbrida, combinando capas de gated DeltaNet con capas de atención completa, y se añade un bloque MTP/NextN (capa `blk.56`) orientado a decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original, ya que la información proporcionada solo documenta el proceso de cuantización. Respecto a este, las cuantizaciones JuskoDynamic se generan mediante un pipeline privado de búsqueda por tensor que combina estadísticas de pesos y activaciones (incluidas las representaciones en bucle y enrutadas por mHC), mediciones de respuesta de cada tensor a distintos tipos de cuantización GGUF y mediciones de divergencia KL en held-out para refinar las recetas. La calibración imatrix usa el dataset `eaddario/imatrix-calibration`. La información detallada sobre ponderación de señales y código de búsqueda no es pública.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Capacidad de razonamiento multietapa y uso como agente, ya que las cuantizaciones están calibradas para cargas de trabajo agénticas en inglés.
- Multilingüe limitado a inglés, chino y turco.
- Decodificación especulativa mediante el bloque MTP/NextN preservado en BF16.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y ejecución en llama.cpp.
- Solo texto: estas cuantizaciones no incluyen el proyector de visión del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistentes agenticos en inglés sobre GPU de consumo: con el fichero Q4_K_M (5,973 GB) o Q3_K_M (4,442 GB), el modelo cabe en tarjetas de 8-12 GB VRAM y puede gestionar bucles de razonamiento, planificación de pasos y uso de herramientas en local con llama.cpp.
- Despliegue en servidores de producción con endpoint compatible: el fichero Q6_K (8,201 GB) ofrece un punto de equilibrio de alta calidad para servir conversaciones multi-turno con contexto largo, aprovechando los 524.288 tokens de contexto del modelo base.
- Chat multilingüe en inglés, chino y turco: aplicable a atención al cliente o soporte técnico en esos tres idiomas, usando Q4_K_M o Q6_K según el presupuesto de memoria.
- Evaluación de calidad de cuantizaciones: el repositorio incluye las diez particiones de evaluación (`eval/slices/*.txt`), el manifiesto y los resultados de KL, lo que permite reproducir y comparar frente a otras cuantizaciones comunitarias (drof n, AtomicChat, llama.cpp estándar).
- Investigación en arquitecturas con bucles e hiperconexiones mHC: los GGUFs preservan los tensores mHC en F32 y el bloque MTP en BF16, por lo que sirven para estudiar el impacto de la cuantización en este tipo de arquitectura sin degradar los módulos críticos.
- Integración en aplicaciones de escritorio o edge con recursos muy limitados: el fichero Q2_K (3,111 GB) permite desplegar el modelo en equipos con 4-6 GB VRAM o incluso CPU, a costa de mayor pérdida de fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una comparación gráfica de divergencia KL (KLD) frente a cuantizaciones públicas, medida sobre un conjunto equilibrado de diez particiones en held-out, sin cifras numéricas tabuladas y con la advertencia de que las series públicas (drof n, AtomicChat y llama.cpp estándar) usan corpus, contextos e implementaciones diferentes, por lo que no constituyen una comparación en el mismo arnés.

## Requisitos de hardware

- VRAM estimada para inferencia (sin contar caché KV): Q2_K 3,111 GB; Q3_K_M 4,442 GB; Q4_K_M 5,973 GB; Q6_K 8,201 GB; Q8_0 13,366 GB.
- Cabe en GPU de consumo: Q2_K y Q3_K_M en tarjetas de 6-8 GB; Q4_K_M en tarjetas de 8-12 GB (RTX 3060 12 GB, RTX 4070, etc.); Q6_K en tarjetas de 12-16 GB; Q8_0 requiere al menos 16 GB (RTX 4080/4090 o superior).
- GPU recomendadas para despliegue profesional: A100, H100 o L40S para Q8_0 con contexto largo; RTX 4090 (24 GB) para Q6_K y Q8_0.
- Opciones de despliegue: llama.cpp (librería declarada), Ollama y cualquier runtime compatible con GGUF como LM Studio.
- Latencia y throughput estimados: no disponibles.
- Nota sobre contexto: los 524.288 tokens son metadatos del modelo base; la memoria real en inferencia dependerá de la implementación de atención híbrida DeltaNet/full attention y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| JuskoDynamic SenseNova-Loop-9B (esta cuantización) | 9,2B | 524.288 tokens (metadatos) | Apache 2.0 | GGUF en Hugging Face (5 niveles) | Calibrada para cargas agénticas en inglés; mHC en F32 y MTP en BF16 |
| llama.cpp estándar de SenseNova-Loop-9B (Q8_0, Q5_K_M, Q4_K_M) | 9,2B | 524.288 tokens (metadatos) | Apache 2.0 | GGUF | Presets uniformes; evaluada en el mismo conjunto held-out por el autor |
| Cuantizaciones públicas drofn de SenseNova-Loop-9B | 9,2B | 512 tokens en evaluación KLD | Apache 2.0 | GGUF (escalera de 24 cuantizaciones) | Números reportados por el autor; corpus distinto |
| Cuantizaciones públicas AtomicChat (AD) de SenseNova-Loop-9B | 9,2B | 4.096 tokens en evaluación KLD | Apache 2.0 | GGUF | Corpus neutral de 30 idiomas; números reportados por el autor |

La comparación se limita a cuantizaciones del mismo modelo base, ya que no se dispone de datos de rendimiento frente a otros modelos de tamaño equivalente.

## Limitaciones y advertencias

- Solo texto: no incluye el proyector de visión del modelo base; cualquier capacidad multimodal disponible en el modelo original no está presente aquí.
- La calibración está orientada a cargas de trabajo agénticas en inglés, por lo que el comportamiento en chino, turco y lenguas no listadas puede degradarse más que con cuantizaciones de propósito general.
- Los sufijos Q2_K, Q3_K_M, Q4_K_M, Q6_K y Q8_0 son etiquetas orientativas por BPW; el tamaño real de cada fichero varía respecto a los presets estándar.
- La búsqueda de recetas, las ponderaciones de calibración y la implementación interna del pipeline de cuantización no son públicos, lo que dificulta auditar o reproducir exactamente cómo se generaron los ficheros (aunque se publican recetas y resultados por tensor).
- Riesgo de alucinación inherente a un modelo de 9B no documentado con benchmarks específicos en esta información.
- Sesgos conocidos no documentados en la información proporcionada.
- En Q2_K y Q3_K_M se espera una pérdida de fidelidad mayor, especialmente con contexto muy largo; se recomienda validar con el corpus de evaluación incluido antes de llevarlos a producción.
- Licencia Apache 2.0 sin restricciones de uso comercial conocidas, pero el usuario debe verificar los términos del modelo base original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jackjusko/SenseNova-Loop-9B-JuskoDynamic-GGUF
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- GGUF original BF16 del modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B-GGUF
- Dataset de calibración: https://huggingface.co/datasets/eaddario/imatrix-calibration
- Evaluación incluida en el repositorio: ./eval/README.md, ./eval/manifest.json, ./eval/ATTRIBUTION.md, ./eval/slices/*.txt
- Recetas y resultados: ./recipes, ./results
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
