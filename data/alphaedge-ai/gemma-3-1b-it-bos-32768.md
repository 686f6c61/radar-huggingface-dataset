# alphaedge-ai/gemma-3-1b-it-bos-32768

## Resumen

`alphaedge-ai/gemma-3-1b-it-bos-32768` es una variante "trimmed" (poda de vocabulario) del modelo `google/gemma-3-1b-it` de Google, publicada por el usuario `alphaedge-ai`. Mediante la técnica de trimming descrita por Loïck Bourdois y colaboradores, se reduce el vocabulario original de 262.144 tokens a 32.768 tokens, seleccionados a partir de la minería de 200.000 textos en bosnio del dataset `lbourdois/fineweb-2-trimming`. El resultado es un modelo un 26,43 % más pequeño en número de parámetros (735,6 M frente a 999,9 M) y con un footprint de memoria notablemente inferior.

El modelo conserva la arquitectura `gemma3_text` y el pipeline de generación de texto conversacional del Gemma 3 1B instruct original, pero su vocabulario está especializado en bosnio (`bs`). Esto lo hace adecuado para despliegues en entornos con recursos limitados que trabajen exclusivamente con ese idioma, a costa de degradar el rendimiento en otros idiomas cuyos tokens hayan sido eliminados.

Es relevante ahora porque muestra una vía práctica de reducir el coste de inferencia y almacenamiento de modelos pequeños mediante poda de vocabulario, un enfoque complementario a la cuantización clásica que resulta especialmente útil en despliegues en dispositivos periféricos o en aplicaciones de un solo idioma.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma 3 text (`gemma3_text`), transformer decoder-only |
| Parámetros totales | 735.644.800 (frente a 999.885.952 del original) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible (pesos en safetensors; se puede cuantizar con herramientas estándar) |
| Idiomas soportados | bosnio (`bs`) principalmente; otros idiomas degradados |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-1b-it`, un transformer decoder-only de la familia Gemma 3 con alrededor de 1.000 M de parámetros y un vocabulario original de 262.144 tokens. La intervención realizada por `alphaedge-ai` no es un reentrenamiento completo, sino una poda de vocabulario (trimming): se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` en bosnio para identificar los tokens más frecuentes y se recortó la matriz de embeddings y la capa de salida a los 32.768 tokens seleccionados. El resultado reduce el tamaño del modelo en un 26,43 % y el vocabulario en un 87,50 %.

No se dispone de información sobre el proceso de alineación (RLHF/DPO) del modelo base más allá de lo publicado por Google en el informe técnico de Gemma 3 (arXiv:2503.19786). Tampoco se detalla si tras el trimming se realizó algún ajuste fino adicional para recuperar calidad; la model card indica únicamente que el modelo "debería comportarse de forma similar al original" dentro del idioma objetivo.

## Capacidades

- Generación de texto conversacional en bosnio, con plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta a instrucciones heredadas del modelo instruct original de Gemma 3.
- Generación de código y matemáticas (capacidad heredada del base, aunque potencialmente degradada por la poda de vocabulario).
- Soporte multilingüe limitado al bosnio; otros idiomas pueden fallar o degradarse por la eliminación de tokens.
- Compatibilidad con `text-generation-inference` y endpoints compatibles según los tags del Hub.
- No se documentan capacidades de visión, audio, tool calling ni modo "thinking" específicas en la información proporcionada.

## Casos de uso

- Asistentes conversacionales en bosnio para atención al cliente: el modelo puede gestionar diálogos multi-turno mediante la plantilla de chat estándar de Gemma 3, con un coste de memoria reducido que permite desplegarlo en servidores modestos.
- Despliegue en dispositivos periféricos o edge: con 735 M de parámetros y un vocabulario de 32.768 tokens, cabe en GPUs de consumo y en CPU con cuantización, lo que facilita aplicaciones locales en bosnio.
- Traducción y generación de contenido en bosnio: útil para redacción de textos, resúmenes y paráfrasis en ese idioma con un modelo ligero.
- Prototipado rápido de aplicaciones NLP en bosnio: el menor tamaño del repo (1,5 GB) acelera la descarga y la carga en memoria respecto al original.
- Investigación sobre trimming de vocabulario: sirve como caso de estudio reproducible para evaluar el impacto de la poda de vocabulario en modelos pequeños.
- Fine-tuning ligero específico en bosnio: al tener menos parámetros en embeddings y cabeza de salida, el ajuste fino con LoRA o similares es más económico en memoria.
- Integración en pipelines de generación de texto mediante TGI o transformers: los tags indican compatibilidad con endpoints estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,5 GB solo para pesos (735 M × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada con cuantización de 8 bits: alrededor de 0,8 GB; con 4 bits: alrededor de 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100 sin problemas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con 4 GB o más; también en CPU con cuantización.
- Opciones de despliegue: `transformers`, `text-generation-inference` (TGI), y previsiblemente llama.cpp/Ollama tras conversión a GGUF (no documentado en la model card).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idioma principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-1b-it-bos-32768` | 735,6 M | 32.768 | Bosnio | Gemma Terms of Use | Hugging Face |
| `google/gemma-3-1b-it` | 999,9 M | 262.144 | Multilingüe | Gemma Terms of Use | Hugging Face |
| Otros modelos trimmed de Gemma 3 1B | no disponible | no disponible | según idioma | Gemma Terms of Use | Hugging Face (comunidad) |

La comparativa directa más relevante es con el modelo base `google/gemma-3-1b-it`: el trimmed reduce parámetros y vocabulario en un 26,43 % y un 87,50 % respectivamente, a cambio de perder cobertura multilingüe. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- La poda de vocabulario elimina tokens poco frecuentes en bosnio, por lo que el rendimiento en otros idiomas puede degradarse severamente.
- Riesgo de alucinación inherente a los modelos de 1B parámetros; no se han publicado evaluaciones específicas del trimmed.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos antes de desplegar en producción.
- El modelo no está afiliado ni respaldado por Google, según indica la propia model card.
- No se documenta la longitud de contexto efectiva tras el trimming; conviene validarla empíricamente.
- No hay datos sobre si se realizó ajuste fino posterior al trimming para recuperar calidad, por lo que el impacto real en tareas complejas (código, matemáticas) es incierto.
- El modelo tiene muy pocas descargas (37) y 0 likes en el momento de la consulta, lo que sugiere poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-bos-32768
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe técnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
