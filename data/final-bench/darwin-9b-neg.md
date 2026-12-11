# FINAL-Bench/Darwin-9B-NEG

## Resumen

Darwin-9B-NEG es un modelo de lenguaje de 9.653 millones de parámetros desarrollado por FINAL-Bench, presentado como el primer modelo de la serie Darwin en incorporar Native Entropy Gating (NEG), una innovación arquitectónica propietaria que internaliza un mecanismo de autoconfianza en los propios pesos del modelo. Se construye sobre el backbone Qwen3.5-9B y forma parte de la familia Darwin, generada mediante un motor de fusión evolutiva de modelos denominado Darwin V7 que recombina dos LLM parentales en un descendiente único. El modelo está pensado para razonamiento avanzado y declara un resultado de 84,34 % de precisión en GPQA Diamond con el protocolo de ensemble completo de tres etapas.

La propuesta central de NEG es regular el razonamiento sin coste adicional de inferencia: a diferencia de técnicas externas de iteración multi-turno que requieren entre 3 y 8 veces más cómputo, NEG opera dentro del bucle de decodificación único y, según el autor, se activa en menos del 5 % de los pasos de generación. El modelo se distribuye con licencia Apache 2.0, en formato safetensors y BF16, con soporte declarado de inglés, chino, coreano, japonés y multilingüe.

Con 196 descargas y 63 likes en Hugging Face, se trata de un modelo reciente (creado en abril de 2026, actualizado en diciembre de 2026) orientado a investigadores y desarrolladores que necesitan evaluar razonamiento de nivel doctorado con un modelo de menos de 10.000 millones de parámetros. La información pública disponible se concentra en la model card del autor y no incluye detalles exhaustivos sobre el dataset de entrenamiento ni sobre el resto de capacidades.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5-9B) con módulos NEG-Head y NEG-Gate |
| Parámetros totales | 9.653.104.368 (9,65 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Inglés, chino, coreano, japonés, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen3.5-9B y se produce mediante Darwin V7, un motor de fusión evolutiva que recombina dos LLM parentales en un descendiente único, preservando lo que el autor denomina "hybrid vigour" entre capacidades de razonamiento y conocimiento. La base directa de este modelo es Darwin-9B-Opus, miembro de la familia Qwen3.5 dentro de la serie Darwin, publicado previamente como modelo de razonamiento independiente.

La innovación técnica principal es Native Entropy Gating (Darwin V8), que añade dos módulos aprendibles junto al transformer. El NEG-Head, de aproximadamente 4 millones de parámetros (en torno al 0,05 % del total), predice en cada paso la entropía de la distribución del siguiente token a partir del último estado oculto. El NEG-Gate, con un único umbral aprendible, decide por token si el modelo tiene confianza suficiente para comprometerse con su opción principal o si debe restringir la elección a un subconjunto top-k estrecho. Al estar integrado en los pesos, no requiere librerías externas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento avanzado, con modo de pensamiento (etiquetas think) y razonamiento autorregulado mediante NEG.
- Razonamiento de nivel doctorado en dominios científicos y técnicos, según los resultados declarados en GPQA Diamond.
- Capacidades multimodales de entrada imagen-texto según la etiqueta `image-text-to-text` del repositorio.
- Soporte multilingüe declarado para inglés, chino, coreano y japonés, además de multilingüe general.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Evaluación de razonamiento científico: el modelo permite medir el rendimiento en preguntas de nivel doctorado (GPQA Diamond) con un coste de inferencia de 1×, lo que lo hace adecuado para laboratorios que comparan técnicas de razonamiento sin multiplicar el presupuesto de cómputo.
- Investigación sobre autorregulación en LLM: al incorporar un mecanismo de compuerta de entropía interno, sirve para estudiar cómo la confianza del modelo afecta a la precisión y a la longitud de las cadenas de razonamiento.
- Asistencia en dominios técnicos especializados: preguntas de física, química y biología de nivel avanzado donde el modelo puede comprometerse con respuestas de alta confianza y restringir la elección cuando la entropía es elevada.
- Despliegue en entornos con presupuesto de inferencia ajustado: al activarse NEG en menos del 5 % de los pasos de generación, el coste se mantiene cercano al de un modelo estándar de 9B, lo que facilita su uso en servicios con latencia controlada.
- Procesamiento de documentación multimodal: la etiqueta image-text-to-text sugiere uso en tareas que combinan imagen y texto, como análisis de figuras técnicas o extracción de información de documentos escaneados.
- Aplicaciones multilingües en inglés, chino, coreano y japonés: atención a usuarios en esos idiomas o traducción asistida dentro de pipelines que requieran razonamiento previo.
- Base para experimentos de fusión de modelos: al provenir de un motor evolutivo, puede servir como punto de partida o parental en nuevas recombinaciones dentro de la familia Darwin.

## Benchmarks y rendimiento

| Benchmark | Métrica | Darwin-9B-NEG | Referencia declarada |
|---|---|---|---|
| GPQA Diamond | Accuracy | 84,34 % | Qwen3.5-9B: 81,7 % |

Los datos proceden del model-index de la model card y están marcados como no verificados (`verified: false`). El resultado corresponde al protocolo de ensemble completo de tres etapas descrito por el autor. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 19,3 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 24 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 10-11 GB; en 4 bits, en torno a 5-6 GB (estimaciones a partir del tamaño de pesos, no confirmadas por el autor).
- GPU recomendadas: A100 40 GB, H100 80 GB o RTX 4090 24 GB para BF16; GPUs consumer de 12-16 GB para cuantizaciones de 8 o 4 bits.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) en BF16 y en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para servido; llama.cpp y Ollama para cuantizaciones GGUF, aunque el repositorio no publica archivos GGUF de este modelo concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darwin-9B-NEG | 9,65 B | No disponible | 84,34 % (ensemble 3 etapas) | Apache 2.0 | Hugging Face |
| Qwen3.5-9B | 9 B (aprox.) | No disponible | 81,7 % (declarado por el autor) | No disponible en la información | Hugging Face |
| Darwin-9B-Opus | 9 B (aprox.) | No disponible | No disponible | No disponible en la información | Hugging Face |
| Darwin-35B-ZTC-ColdWeight | 35 B (aprox.) | No disponible | 88,89 % | No disponible en la información | Hugging Face |

La comparativa se limita a los modelos mencionados en la model card. No se dispone de datos de contexto, cuantizaciones ni benchmarks adicionales para establecer comparaciones más amplias con modelos de otras familias.

## Limitaciones y advertencias

- El resultado de GPQA Diamond (84,34 %) está marcado como no verificado y corresponde al protocolo de ensemble de tres etapas, no a una única pasada de inferencia; comparaciones directas con otros modelos pueden no ser equivalentes.
- El autor describe NEG como tecnología "propietaria"; aunque la licencia es Apache 2.0, conviene revisar los términos exactos de uso comercial y la atribución requerida.
- No se dispone de información sobre sesgos conocidos, tasas de alucinación ni evaluación de seguridad.
- La longitud de contexto no está publicada, lo que impide planificar cargas de trabajo con ventanas largas.
- El soporte de tool calling, agentes y multimodalidad no está documentado más allá de las etiquetas del repositorio.
- Los idiomas declarados son inglés, chino, coreano y japonés; el rendimiento en castellano no está evaluado.
- La model card incluye promociones cruzadas de otros modelos de la familia (POCKET, Darwin-35B) que no deben interpretarse como especificaciones de este modelo.
- El número de descargas (196) y la fecha de actualización reciente sugieren un ecosistema todavía pequeño; la validación independiente es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-9B-NEG
- Modelo base Darwin-9B-Opus: https://huggingface.co/FINAL-Bench/Darwin-9B-Opus
- Darwin-4B-Genesis: https://huggingface.co/FINAL-Bench/Darwin-4B-Genesis
- Darwin-27B-Opus: https://huggingface.co/FINAL-Bench/Darwin-27B-Opus
- Darwin-31B-Opus: https://huggingface.co/FINAL-Bench/Darwin-31B-Opus
- Darwin-36B-Opus: https://huggingface.co/FINAL-Bench/Darwin-36B-Opus
- Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- Colección de la familia Darwin: https://huggingface.co/collections/FINAL-Bench/darwin-family
- Leaderboard FINAL Bench: https://huggingface.co/spaces/FINAL-Bench/Leaderboard
- Paper referenciado (arXiv:2605.14386): https://arxiv.org/abs/2605.14386
