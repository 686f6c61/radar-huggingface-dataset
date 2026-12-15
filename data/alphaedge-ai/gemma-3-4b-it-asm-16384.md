# alphaedge-ai/gemma-3-4b-it-asm-16384

## Resumen

`alphaedge-ai/gemma-3-4b-it-asm-16384` es una variante "trimmed" (podada en vocabulario) de `google/gemma-3-4b-it`, publicada por el usuario `alphaedge-ai` y optimizada para el idioma asamés (código ISO `as`). El modelo reduce el vocabulario original de 262.144 tokens a 16.384 tokens, lo que se traduce en una disminución del 93,75 % en el tamaño del vocabulario y de un 14,63 % en el número total de parámetros (de 4.300.079.472 a 3.670.770.032). El objetivo es reducir la huella de memoria y el coste de despliegue para aplicaciones en asamés, a costa de degradar el rendimiento en otros idiomas cuyos tokens hayan sido eliminados.

La poda se realizó con el método de *trimming* descrito por Loïck Bourdois y colaboradores en el blog de Hugging Face, usando como conjunto de minería `lbourdois/fineweb-2-trimming` con 200.000 textos. El modelo conserva la arquitectura, el pipeline (`text-generation`) y la licencia Gemma del modelo base, pero **no es un modelo multimodal operativo**: aunque la model card del base incluye `image-text-to-text`, esta variante está etiquetada como `text-generation` y no se documenta soporte de visión tras la poda.

Es relevante ahora porque ejemplifica una técnica de compresión barata (sin reentrenamiento completo) que permite adaptar modelos grandes a idiomas de bajos recursos y a entornos con VRAM limitada, algo crítico para despliegues en el borde o en infraestructura modesta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3), derivada de `google/gemma-3-4b-it` |
| Parámetros totales | 3.670.770.032 (frente a 4.300.079.472 del original; −14,63 %) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el nombre del repo sugiere 16.384 tokens, pero no se confirma en la model card) |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | Asamés (`as`); el resto de idiomas puede degradarse por la poda de vocabulario |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-4b-it`, un transformer decoder-only de la familia Gemma 3 (informe técnico arXiv:2503.19786). Sobre esa base se aplica *trimming* de vocabulario: se seleccionan los 16.384 tokens más relevantes para asamés mediante minería sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, y se recortan las filas correspondientes de la matriz de embeddings y de la cabeza de salida (LM head). No se documenta reentrenamiento adicional, ajuste fino ni RLHF/DPO específicos para esta variante; el ajuste instruccional (`-it`) proviene del modelo base.

La innovación técnica es precisamente la reducción de vocabulario: al pasar de 262.144 a 16.384 tokens se eliminan ~245.760 entradas de embedding, lo que reduce parámetros y memoria. El coste es que cualquier token fuera del vocabulario podado se tokeniza de forma subóptima (o se pierde), por lo que el rendimiento fuera del asamés puede caer de forma notable. No se documentan técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en asamés (pipeline `text-generation`, formato chat con `apply_chat_template`).
- Razonamiento y respuesta a instrucciones heredados del ajuste `-it` del modelo base, aunque no verificados tras la poda.
- Soporte de tool calling / function calling: no documentado en esta variante.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al asamés; otros idiomas pueden degradarse por la eliminación de tokens.
- Capacidades especiales (modo thinking, visión, audio): no documentadas; la variante está etiquetada solo como `text-generation`.

## Casos de uso

- **Atención al cliente en asamés**: el modelo puede gestionar conversaciones multi-turno en asamés con una huella de memoria reducida, adecuado para despliegues en servidores modestos o en el borde donde no cabe el Gemma 3-4B completo.
- **Generación de contenido local en asamés**: redacción de artículos, resúmenes o respuestas en asamés para medios o administraciones regionales, aprovechando la reducción de vocabulario para inferencia más rápida.
- **Asistentes educativos en asamés**: tutores conversacionales para estudiantes de asamés, con coste de despliegue bajo en infraestructura educativa con GPU consumer.
- **Traducción asistida asamés-inglés**: como componente de pipelines de traducción donde el asamés es el idioma de destino, aunque el rendimiento en inglés puede verse afectado por la poda.
- **Prototipado rápido en investigación de NLP de bajos recursos**: base para experimentos de *trimming* y evaluación de impacto de la poda de vocabulario en idiomas minoritarios.
- **Despliegue en entornos con VRAM limitada**: al reducir parámetros un 14,63 %, permite ejecutar el modelo en GPUs con menos memoria que el Gemma 3-4B original, útil para demos y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de tamaño (vocabulario y parámetros) y no incluye evaluaciones de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita; con 3.670.770.032 parámetros en safetensors (repo de 7,3 GB), la inferencia en fp16 requiere aproximadamente 7-8 GB de VRAM, y en cuantización de 8 bits o 4 bits podría bajar a ~4 GB o ~2-3 GB respectivamente (estimación orientativa, no confirmada por el autor).
- **GPU recomendadas**: no documentadas; por tamaño, cabría en RTX 4090, A100, H100 y GPUs consumer de gama alta (RTX 3090/4080 con cuantización).
- **¿Cabe en consumer GPU?**: previsiblemente sí en GPUs con 8 GB o más en fp16, y en GPUs de 4-6 GB con cuantización (no confirmado).
- **Opciones de despliegue**: `transformers` (documentado en la model card), `text-generation-inference` (etiqueta `text-generation-inference` presente), `endpoints_compatible`. No se documentan GGUF, llama.cpp ni Ollama.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-4b-it-asm-16384` | 3.670.770.032 | 16.384 | No disponible | Gemma Terms of Use | Hugging Face (35 descargas) |
| `google/gemma-3-4b-it` | 4.300.079.472 | 262.144 | No disponible en la info | Gemma Terms of Use | Hugging Face (oficial) |
| Otras variantes trimmed de Gemma 3 | No disponible | No disponible | No disponible | Gemma Terms of Use | No disponible en la info |

El modelo es un 14,63 % más pequeño que el Gemma 3-4B-it oficial, con vocabulario un 93,75 % menor, pero sin benchmarks que confirmen paridad de rendimiento en asamés.

## Limitaciones y advertencias

- **Degradación multilingüe**: al eliminar tokens no usados en asamés, el rendimiento en otros idiomas (incluido el inglés) puede caer de forma notable; la model card lo advierte explícitamente.
- **Sesgos**: heredados del modelo base Gemma 3; no se documenta mitigación específica.
- **Riesgo de alucinación**: no evaluado tras la poda; el recorte de vocabulario puede aumentar errores de tokenización y, con ello, incoherencias.
- **Restricciones de licencia**: uso comercial sujeto a los Gemma Terms of Use; el modelo no está afiliado ni respaldado por Google.
- **Contexto**: no se confirma la longitud de contexto real tras la poda (el nombre sugiere 16.384, pero no está verificado en la model card).
- **Madurez**: solo 35 descargas y 0 likes; sin benchmarks ni validación comunitaria, lo que lo hace poco recomendable para producción sin evaluación propia.
- **Soporte multimodal**: aunque el base es `image-text-to-text`, esta variante está etiquetada como `text-generation` y no documenta visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-4b-it-asm-16384
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Informe técnico Gemma 3: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
