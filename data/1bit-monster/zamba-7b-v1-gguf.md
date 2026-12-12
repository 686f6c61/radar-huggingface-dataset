# 1bit-MONSTER/Zamba-7B-v1-GGUF

## Resumen

Zamba-7B-v1 es un modelo de lenguaje de 7.232 millones de parámetros desarrollado por Zyphra, construido sobre una arquitectura híbrida que combina capas de espacio de estados (Mamba/SSM) con un único bloque de atención compartido. Esta ficha describe la conversión a GGUF publicada por 1bit-MONSTER, que añade soporte de arquitectura específico (`src/models/zamba.cpp`) a su fork de llama.cpp y distribuye pesos cuantizados listos para inferencia en CPU y GPU integrada.

La relevancia de esta publicación es doble: por un lado, expone una implementación funcional de la arquitectura Zamba en el ecosistema GGUF, con validación de 96/96 tokens de coincidencia forzada contra transformers en FP32; por otro, documenta y corrige un fallo en el tokenizador de llama.cpp (`LlamaHfVocab`) que afectaba a modelos BPE de SentencePiece servidos únicamente con `tokenizer.json`, mejorando el round-trip de 318/1500 a 1500/1500 líneas de wikitext.

El repositorio publica únicamente el cuantizado Q8_0 (7.484 MiB), aunque la model card recomienda Q6_K (6.943 MiB) como el archivo más pequeño que cumple el umbral de calidad establecido (KLD medio ≤ 0,03 y coincidencia top-1 ≥ 95 %). La licencia Apache 2.0 se hereda del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba/SSM con un único bloque de atención compartido (Zamba v1) |
| Parámetros totales | 7.232.490.496 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0 publicado; Q6_K medido y recomendado (no publicado en este repo) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

Zamba-7B-v1 emplea una arquitectura híbrida en la que la mayor parte de las capas son bloques de espacio de estados (SSM, familia Mamba) y se intercala un único bloque de atención global compartido entre capas. Los pesos de ese bloque de atención se almacenan una sola vez en el checkpoint, no duplicados por capa; duplicarlos de forma ingenua infla el recuento de parámetros en aproximadamente 4.600 millones. La conversión a GGUF requirió manejar detalles específicos: `in_proj` intercala filas `[x, gate]`, el parámetro `ssm_n_group` debe permanecer en 0 para no inflar el estado de convolución, y el token `[PAD]` del tokenizer añade una entrada 32001 que debe recortarse al tamaño real del vocabulario.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en la información proporcionada. La model card de la conversión documenta exclusivamente el proceso de cuantización: conversión desde `Zyphra/Zamba-7B-v1@b8c9e7ede2f6` a GGUF BF16 (13.821 MiB, 784 tensores) mediante `convert_hf_to_gguf.py`, y posterior cuantización con `llama-quantize`. La evaluación de calidad se realizó con `llama-perplexity --kl-divergence` sobre 16 ventanas de 512 tokens de wikitext-2, y la matriz de importancia (`-imx`) se generó con un conjunto de calibración disjunto del texto de evaluación.

## Capacidades

- Generación de texto autoregresiva en el marco de la arquitectura Zamba v1.
- Razonamiento y respuesta a preguntas de conocimiento general (validado con una pregunta de control en la prueba de humo).
- Procesamiento de contexto largo mediante el estado recurrente del SSM, sin atención cuadrática en la mayoría de capas.
- Inferencia en CPU y GPU integrada a través del motor 1bit y llama.cpp.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repositorio).
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue en hardware de consumo sin GPU dedicada: el archivo Q8_0 (7.484 MiB) cabe en equipos con 8-16 GB de memoria unificada, como el AMD Ryzen AI Max+ 395 con Radeon 8060S empleado en las mediciones, lo que permite ejecutar un modelo de 7B en portátiles y mini-PC.
- Procesamiento de documentos largos en local: la naturaleza recurrente del SSM permite mantener estado a lo largo de secuencias extensas sin el coste cuadrático de la atención completa, adecuado para resumen y extracción sobre corpus de tamaño medio en entornos sin conectividad.
- Investigación sobre arquitecturas híbridas SSM/atención: el repositorio incluye el soporte de arquitectura en un fork de llama.cpp, lo que facilita reproducir experimentos de conversión, cuantización y validación numérica contra transformers en FP32.
- Prototipado de asistentes conversacionales en estaciones de trabajo: con 11,40 tok/s de decodificación en Strix Halo, es viable para demos interactivas y pruebas de concepto, no para atención al cliente en producción de alta concurrencia.
- Evaluación de calidad de cuantización: los datos de KLD y coincidencia top-1 publicados (0,000962 / 97,97 % para Q8_0) sirven como referencia para estudiar el impacto de la cuantización en modelos con rutas recurrentes, donde 167 tensores del camino recurrente se mantienen en q8_0 incluso en el archivo Q6_K.
- Integración en pipelines de CI para validación de tokenizadores: el fallo corregido en `LlamaHfVocab` y el round-trip de 1500/1500 líneas de wikitext constituyen un caso reproducible para probar conversiones de modelos BPE con `tokenizer.json`.
- Servicio ligero en el borde (edge): el binario `1bit serve -m Zamba-7B-v1-Q8_0.gguf --device hrx` permite levantar un endpoint compatible en hardware integrado con consumo térmico moderado (63 °C registrados en las pruebas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos medidos son de calidad de cuantización y velocidad de inferencia:

| Métrica | Q8_0 | Q6_K (recomendado, no publicado) |
|---|---|---|
| Tamaño | 7.484 MiB | 6.943 MiB |
| KLD medio vs BF16 | 0,000962 | 0,002685 |
| Coincidencia top-1 | 97,97 % | 97,16 % |
| pp512 (HRX, tok/s) | 100,54 | 305 ± 52 (prueba de humo separada) |
| pp4096 (HRX, tok/s) | 89,14 | No disponible |
| Decodificación tg128 (tok/s) | 11,40 | 16,2 ± 0,04 (prueba de humo) |

Mediciones adicionales: con el backend Vulkan retirado (2026-09) se registraron pp512 de 266 tok/s y tg128 de 8,9 tok/s para Q8_0. La prueba de humo del 2026-11-27 sobre Q6_K reportó pp512 de 305 ± 52 tok/s y tg128 de 16,2 ± 0,04 tok/s. La model card señala que la decodificación es más lenta que en un transformer denso de tamaño comparable porque el escaneo SSM de Zamba v1 no ha recibido el mismo trabajo de optimización que su sucesor Zamba2.

## Requisitos de hardware

- VRAM/memoria estimada: 7.484 MiB para Q8_0 y 6.943 MiB para Q6_K, más overhead del runtime; el BF16 de referencia ocupa 13.821 MiB.
- GPU recomendadas: el modelo se midió en AMD Ryzen AI Max+ 395 (Radeon 8060S, Strix Halo) con memoria unificada; no se han publicado mediciones en A100, H100 ni RTX 4090.
- GPU de consumo: cabe en iGPU con memoria unificada de 16 GB o más; la viabilidad en GPU discretas de 8 GB depende del overhead del runtime y no está documentada.
- Opciones de despliegue: motor 1bit (`1bit serve --device hrx`), llama.cpp con el fork que incluye `src/models/zamba.cpp`; compatibilidad con vLLM, TGI u Ollama no disponible en la información proporcionada.
- Latencia y throughput: prefill de 100,54 tok/s (512 tokens) y 89,14 tok/s (4096 tokens); decodificación de 11,40 tok/s para Q8_0 en Strix Halo. Una ventana compartida en la misma máquina produjo 305 tok/s de prefill y 16,2 tok/s de decodificación con Q6_K, lo que indica variabilidad según carga.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zamba-7B-v1 (esta conversión) | 7,23 B | No disponible | Híbrida Mamba/atención | Apache 2.0 | GGUF Q8_0 en este repo |
| Zamba2 (familia Zyphra) | No disponible | No disponible | Híbrida Mamba2/atención | No disponible | Referenciado en la colección 1bit-MONSTER |
| Transformers densos de ~7B | ~7 B | No disponible | Transformer | Variable | Amplia |

La model card únicamente compara cualitativamente con transformers densos de tamaño similar, señalando que la decodificación de Zamba v1 es más lenta en el backend actual. No se proporcionan datos de benchmarks que permitan una comparación cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo, toxicidad o alucinación para esta conversión ni para el modelo base en la información disponible.
- El repositorio publica solo Q8_0; la model card recomienda Q6_K por tamaño, pero ese archivo no está incluido, lo que obliga a generarlo localmente si se necesita la variante más ligera.
- Los GGUFs convertidos antes de la corrección de `LlamaHfVocab` deben reconvertirse: el tokenizador resolvía los merges BPE en orden arbitrario y solo 318 de 1500 líneas de wikitext hacían round-trip correcto.
- El rendimiento de decodificación (11,40 tok/s en Q8_0) limita su uso en aplicaciones interactivas de baja latencia o alta concurrencia.
- Las mediciones se realizaron en una única ventana sobre una máquina compartida, con variabilidad notable entre ejecuciones (pp512 de 100,54 frente a 305 tok/s en pruebas distintas); no deben tomarse como cifras de producción.
- La longitud de contexto no está documentada en la información proporcionada, lo que impide planificar despliegues que dependan de ventanas específicas.
- Los idiomas soportados no están documentados; no se puede asumir un rendimiento multilingüe sin evaluación previa.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y no se acompañan garantías ni evaluaciones de seguridad para aplicaciones en producción.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/1bit-MONSTER/Zamba-7B-v1-GGUF
- Modelo base: https://huggingface.co/Zyphra/Zamba-7B-v1
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Documentación de la familia Zyphra en el motor: https://github.com/1bit-MONSTER/engine/blob/main/docs/zyphra.md
- Colección de familias de 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada de 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#start-here
