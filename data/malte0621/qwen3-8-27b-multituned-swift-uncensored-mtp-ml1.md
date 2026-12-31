# Malte0621/Qwen3.8-27B-MultiTuned-Swift-Uncensored-MTP-ML1

## Resumen

Qwen3.8-27B-MultiTuned-Swift-Uncensored-MTP-ML1 es un paquete de pesos cuantizados en formato propietario `.ml1` (MultiLLama V1) y proyectores de visión multimodales para el modelo Qwen3.8-27B-MultiTuned-Swift-Uncensored-MTP, un modelo de lenguaje y visión de 27 000 millones de parámetros derivado de Qwen/Qwen3.8-27B (licencia Apache-2.0) y post-entrenado/ajustado por Malte0621. El modelo base sigue una arquitectura híbrida con 48 capas Gated DeltaNet y 16 capas de atención completa, más una cabeza especulativa MTP (multi-token prediction).

El propósito de esta publicación no es distribuir un modelo nuevo, sino ofrecer versiones cuantizadas del modelo base (de 27,3B parámetros de lenguaje + 460,7M de parámetros del proyector de visión) en tres niveles de calidad (Q5.65bpw, Q3.77bpw y Q1.88bpw), permitiendo ejecutar el modelo en GPUs de 24 GB, 16 GB e incluso 8 GB respectivamente. La cuantización se realiza con la herramienta MLLama (mllama 1.6.5), que aplica Trellis Quantization (TQ) y NanoQuant (NQ) guiadas por sensibilidad de Fisher.

Es relevante ahora porque el formato `.ml1` permite preservar los 770 tensores de lenguaje + MTP (incluida la cabeza especulativa MTP) y el tokenizer con plantilla de chat corregida por Unsloth, lo que habilita decodificación especulativa y tool calling en equipos de consumo. La licencia Apache-2.0 facilita el uso comercial. No obstante, las herramientas de MLLama no son de código abierto todavía y el formato `.ml1` no es compatible con el ecosistema estándar (GGUF, safetensors).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 48 capas Gated DeltaNet + 16 capas de atención completa + 1 cabeza MTP especulativa; torre de visión multimodal |
| Parametros totales | 27 320 697 856 (lenguaje + MTP, 770 tensores) + 460 700 000 (proyector de visión, 334 tensores) |
| Parametros activos | No disponible (no se especifica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | TQ (Trellis Quantization) y NQ (NanoQuant low-rank binary), guiadas por Fisher; niveles Q5.65bpw, Q3.77bpw y Q1.88bpw; proyectores en BF16 y F16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ml1` (MultiLLama V1, formato propietario de MLLama), no GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-27B emplea una arquitectura híbrida que combina 48 capas Gated DeltaNet (atenciones lineales/recurrentes de tipo SSM) con 16 capas de atención completa, más una cabeza MTP especulativa que permite decodificación especulativa multi-token. Dispone de una torre de visión (proyector multimodal) de 460,7M de parámetros congelada en el proceso de cuantización. El post-entrenamiento del modelo base incluye ajuste por parte de Malte0621 (con asistencia de agentes de IA como Gemini y Claude Code) y añade capacidades multimodales imagen-texto, código y agente.

No se dispone de información detallada sobre el dataset de entrenamiento, número de tokens, composición ni técnicas de alineación (RLHF, DPO) del modelo base en la información proporcionada. El proceso de cuantización usa 128×2048 segmentos de calibración y 8×512 de sensibilidad Fisher KL sobre un corpus `wiki.txt` (2 505 800 tokens), y evalúa KLD sobre `Qwen3.8-27B-calibration-v6.txt` (100×512 segmentos, 25 500 tokens). Se preservaron embebidos con tipeados `q8_0`/`q6_K`/`q4_K`/`q3_K` y la cabeza MTP en `tq:4:mcg`. El tokenizer incluye plantilla de chat corregida por Unsloth con rol `developer`, fusión de mensajes de sistema, tool calling en XML, `reasoning_effort` y `preserve_thinking`.

## Capacidades

- Generación de texto y razonamiento en inglés.
- Código y razonamiento agéntico (etiquetas en el repo: coding, agentic).
- Capacidad multimodal de imagen a texto (pipeline `image-text-to-text`), con torres de visión BF16/F16.
- Tool calling / function calling vía plantilla XML incluida en el tokenizer.
- Soporte de agentes y razonamiento multi-paso.
- Decodificación especulativa mediante cabeza MTP (multi-token prediction).
- Modo de razonamiento controlable (`reasoning_effort`) y modo de "thinking" preservado (`preserve_thinking`).
- Modelo "uncensored" / "abliterated" (sin censura de alineación, según el autor).
- Idiomas: inglés. Capacidad multilingüe no documentada.

## Casos de uso

- Despliegue local en GPU de consumo: la versión Q3.77bpw (12,9 GB) o Q1.88bpw (6,4 GB) permite ejecutar el modelo en GPUs de 16 GB u 8 GB para asistentes locales con capacidad multimodal.
- Atención al cliente y asistentes conversacionales: el modelo soporta tool calling y role `developer`, adecuado para integrar funciones en diálogos con agentes.
- Análisis de imágenes con descripción textual: al ser un modelo image-text-to-text, se usa para describir o etiquetar imágenes con el proyector BF16/F16 incluido.
- Generación de código en pipelines CI/CD: el tag `coding` y las capacidades de tool calling permiten generación y revisión de código en flujos automáticos; la cuantización Q5.65bpw minimiza degradación en código complejo.
- Razonamiento agéntico con decodificación especulativa: la cabeza MTP permite acelerar la generación en tareas iterativas (agente multi-paso), aunque requiere soporte del backend para el formato `.ml1`.
- Investigación en cuantización extrema: la publicación documenta KLD y PPL para tres granularidades (TQ/NQ), útil para estudiar el compromiso calidad-tamaño en modelos híbridos.
- Flujos con GPU limitada (8 GB): la versión Q1.88bpw (6,4 GB) permite realizar inferencias con calidad degradada documentada (KLD 0,4393), adecuado para tareas ligeras y no críticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks sobre el modelo base en esta ficha; el autor remite al repo `Malte0621/Qwen3.8-27B-MultiTuned-Swift-Uncensored-MTP` con una "Unified 112-Task Disjoint Executable Benchmark Suite" (imagen `domain_benchmarks.png`), sin datos numéricos textuales disponibles.

Sin embargo, se ofrecen métricas de calidad de cuantización (KLD y PPL frente a BF16):

| Archivo | Método | Tamaño | mean KLD | median KLD | PPL | same top-1 |
|---|---|---|---|---|---|---|
| Q5.65bpw.ml1 | TQ (5-6 bit MUL1 + q8_0 output + q6_K embed + tq:4:mcg MTP) | 19,3 GB (17,99 GiB) | 0,003792 | 0,000723 | 6,390570 | 98,05 % |
| Q3.77bpw.ml1 | TQ (3,5-4 bit MUL1 + q6_K output + q4_K embed + tq:4:mcg MTP) | 12,9 GB (11,99 GiB) | 0,025373 | 0,007911 | 6,441729 | 93,99 % |
| Q1.88bpw.ml1 | TQ (1,5-2 bit MUL1/MCG) + NQ (5 matrices) + q4_K output + q3_K embed + tq:4:mcg MTP | 6,4 GB (6,00 GiB) | 0,439300 | 0,220707 | 8,796746 | 73,18 % |
| BF16 (referencia) | — | — | — (referencia 6,384397) | — | 6,391171 | — |

Dataset de evaluación: `Qwen3.8-27B-calibration-v6.txt` (100×512 segmentos, 25 500 tokens). Checksums: Q5.65bpw `7bd72287e4846f31`, Q3.77bpw `d50df90fa351c4d1`, Q1.88bpw `e891c897cdbd0c59`.

## Requisitos de hardware

- VRAM estimada: 19,3 GB (Q5.65bpw, 17,99 GiB), 12,9 GB (Q3.77bpw, 11,99 GiB), 6,4 GB (Q1.88bpw, 6,00 GiB), más 0,93 GB del proyector de visión BF16/F16.
- GPU recomendadas: RTX 4090 / A6000 de 24 GB para Q5.65bpw; RTX 4080/4070 Ti de 16 GB para Q3.77bpw; GPUs de 8 GB para Q1.88bpw. No se especifican recomendaciones para A100/H100.
- Opciones de despliegue: el formato `.ml1` es específico de MLLama (tool no open-source por el momento); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras concretas; la cabeza MTP permite decodificación especulativa, pero no se indica el speedup.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-27B-MultiTuned-Swift-Uncensored-MTP-ML1 | 27,3B + 460,7M (visión) | no disponible | Sí (image-text-to-text) | Apache-2.0 | `.ml1` |
| Qwen/Qwen3.8-27B (base) | no disponible | no disponible | no disponible | Apache-2.0 | safetensors (presumiblemente) |
| Malte0621/Qwen3.8-27B-MultiTuned-Swift-Uncensored-MTP (BF16) | 27,3B + 460,7M | no disponible | Sí | Apache-2.0 | BF16 `.ml1` |

No se proporcionan modelos comparables adicionales ni datos de rendimiento en benchmark que permitan una comparativa numérica fiable.

## Limitaciones y advertencias

- El modelo está etiquetado como "uncensored" y "abliterated": probablemente elimina filtros de seguridad, con los riesgos asociados de generación de contenido no deseado.
- Alto riesgo de alucinación inherente a modelos de 27B, no cuantificado en la información.
- Solo idioma inglés soportado; no hay evidencia de capacidades multilingües.
- La cuantización Q1.88bpw degrada notablemente: mean KLD 0,4393, PPL 8,8 y solo 73,18 % de coincidencia top-1, por lo que no es adecuada para código o razonamiento difíciles.
- El formato `.ml1` no es estándar (GGUF, safetensors): requiere la herramienta MLLama, que no es open-source ("Coming Soon"), lo que limita la portabilidad y reproducibilidad.
- El autor no incluye scripts de entrenamiento ni de reproducción.
- Licencia Apache-2.0 permitiría uso comercial, pero se debe verificar el cumplimiento del modelo base Qwen/Qwen3.8-27B (también Apache-2.0).
- No se especifican longitudes de contexto, datos de entrenamiento, sesgos conocidos ni compatibilidad con backends estándar; la producción requiere validación propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Malte0621/Qwen3.8-27B-MultiTuned-Swift-Uncensored-MTP-ML1
- Modelo base BF16: https://huggingface.co/Malte0621/Qwen3.8-27B-MultiTuned-Swift-Uncensored-MTP
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
