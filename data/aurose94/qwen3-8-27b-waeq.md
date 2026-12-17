# auRose94/Qwen3.8-27B-waeq

## Resumen

Qwen3.8-27B-waeq es una recodificación del checkpoint Qwen3.8-27B (un modelo vision-language de Qwen con 27,78B parámetros) mediante el códec experimental waeq (weights-as-equations), desarrollado por auRose94. En lugar de almacenar las matrices de pesos como números, cada página de 512 pesos se representa como una curva monótona PCHIP de 8 nudos más coordenadas empaquetadas en bits, y cada grupo de capas incluye además una trayectoria continua de profundidad. El resultado son dos archivos `.waeq` de 13,78 GiB (4,25 bits/parámetro) y 20,24 GiB (6,25 bits/parámetro), frente a los 51,77 GiB del checkpoint original en BF16.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de compresión alternativa a la cuantización clásica (GPTQ, AWQ, bitsandbytes) que promete ratios de compresión de 3,76x y 2,56x con pérdidas de perplejidad del 2,8% y 1,1% respectivamente; por otro, advierte de que el formato no reduce los requisitos de memoria en ejecución, ya que el modelo se materializa en BF16 (~52 GiB) a medida que se ejecutan las capas. La licencia es Apache 2.0 y el repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal y atención completa (64 capas, hidden size 5120; 48 capas de atención lineal y 16 de atención completa) |
| Parámetros totales | 27,78B (26,9B en el modelo de texto, torre de visión con 333 tensores y cabeza de predicción de una capa con 15 tensores) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (4,25 bits/parámetro, PCHIP) y 6 bits (6,25 bits/parámetro, PCHIP); códec `spline_quantile` con curva PCHIP monótona de 8 nudos por página de 512 pesos y trayectoria de profundidad por grupo de capas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.waeq` (weights-as-equations); el checkpoint base está en safetensors/BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer híbrido de 64 capas con dimensión oculta 5120, vocabulario de 248.320 entradas, 48 capas de atención lineal y 16 capas de atención completa, además de una torre de visión (333 tensores) y una cabeza de predicción de una capa (15 tensores). El archivo waeq almacena el checkpoint completo (27,78B parámetros), pero solo ejecuta el modelo de texto: la torre de visión y la cabeza de predicción se guardan sin ejecutarse.

El códec `spline_quantile` sustituye cada matriz de pesos por curvas PCHIP monótonas de 8 nudos por página de 512 pesos, con coordenadas empaquetadas en bits y una trayectoria continua de profundidad por grupo de capas (17 grupos de trayectoria y 547 tensores independientes en total). No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada. La innovación técnica destacable es la propia representación weights-as-equations: el archivo almacena la función que genera los pesos, no los pesos en sí, y el decodificador `waeq` los materializa en BF16 al ejecutar cada capa.

## Capacidades

- Generación de texto autoregresiva con decodificación greedy (se muestra un ejemplo de continuación sobre splines cúbicos y oscilaciones de Runge).
- Razonamiento técnico y matemático (el ejemplo de la model card aborda interpolación y análisis numérico).
- Capacidades de visión declaradas en el modelo base (torre de visión de 333 tensores), aunque el archivo waeq no ejecuta la torre de visión.
- Soporte de chat template incluido en el archivo (`chat_template.jinja`, `generation_config.json`, `tokenizer.json`, `vocab.json`, `merges.txt`).
- Compatibilidad con `transformers` 5.15 y 5.25.1 (el modelo de texto se construye desde la configuración del checkpoint).
- No se documenta soporte de tool calling, function calling, agentes o modo thinking en la información disponible.
- Capacidades multilingües: no disponibles en la documentación proporcionada.

## Casos de uso

- Evaluación de técnicas de compresión extrema: investigadores que comparan waeq frente a GPTQ/AWQ/bitsandbytes pueden usar este checkpoint para medir la pérdida de perplejidad (+0,0275 nats a 4 bits y +0,0111 nats a 6 bits) sobre el mismo modelo base en BF16, con métricas por token emparejadas.
- Experimentación con representaciones weights-as-equations: el formato permite estudiar si las matrices de pesos de un LLM de 27B son aproximables por curvas monótonas de 8 nudos por página, lo que abre líneas de investigación en compresión basada en funciones.
- Inferencia en CPU con streaming desde disco: con `residency="disk_stream"` y 16 hilos de carga, el modelo genera entre 1,38 y 1,47 tokens/s en una CPU de 16 núcleos y 32 hilos, útil para entornos sin GPU donde la memoria RAM no permite cargar 52 GiB de pesos de golpe.
- Validación de integridad de artefactos: el manifiesto incluye SHA-256 del payload y del archivo, verificable con `waeq inspect FILE --verify`, aplicable a pipelines de auditoría de modelos.
- Reproducción de benchmarks de cuantización: el repositorio incluye `metrics.json` con NLL por token, perplejidad, coseno de logits y acuerdo top-1, útil como referencia para calibrar otros códecs de cuantización sobre arquitecturas híbridas con atención lineal.
- Docencia y divulgación sobre cuantización: el ejemplo de continuación greedy sobre splines cúbicos sirve para ilustrar cómo la cuantización a 4 y 6 bits preserva coherencia textual en preguntas técnicas, con salidas cualitativamente similares entre ambas anchuras.

## Benchmarks y rendimiento

| Modelo | Tamaño | bits/param | vs BF16 | PPL | Ratio PPL | dNLL vs fuente | Coseno logits | Acuerdo top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.8-27B BF16 | 51,77 GiB | 16 | 1x | 2,5889 | 1,000x | — | — | — |
| Qwen3.8-27B-waeq-pchip-4bit | 13,78 GiB | 4,25 | 3,76x | 2,6610 | 1,028x | +0,0275 ± 0,0122 | 0,9737 | 88,1% |
| Qwen3.8-27B-waeq-pchip-6bit | 20,24 GiB | 6,25 | 2,56x | 2,6179 | 1,011x | +0,0111 ± 0,0047 | 0,9962 | 94,7% |

Medición teacher-forced sobre 8 pasajes fijos (1.040 tokens bajo este tokenizador), emparejada por token contra la fuente BF16, en CPU y en BF16 con redondeo al más cercano. El autor advierte de que la muestra es pequeña y que las diferencias por debajo de dos errores estándar deben leerse como "sin diferencia medida". La comparación de perplejidad entre modelos no es válida porque los tokenizadores difieren. Referencias del propio autor: en el híbrido Qwen3.5-9B la pérdida a 4 bits fue +0,080 ± 0,020 nats; en el denso Qwen2.5-32B, +0,066 ± 0,015. A 6 bits, Qwen2.5-32B midió +0,005 ± 0,004 y Qwen2.5-1.5B-Instruct +0,010 ± 0,008. Diferencia emparejada 6 bits frente a 4 bits: −0,0163 ± 0,0118 nats.

## Requisitos de hardware

- VRAM/RAM para inferencia: el archivo ocupa 13,78 GiB (4 bits) o 20,24 GiB (6 bits) en disco, pero el modelo de texto se materializa en BF16 al ejecutarse, unos 52 GiB con caché de pesos activada y payload en streaming desde disco.
- GPU recomendadas: no se documentan pruebas en GPU en la información proporcionada; el autor solo reporta mediciones en CPU (16 núcleos, 32 hilos, Linux).
- Cabe en GPU de consumo: no disponible; con 52 GiB de materialización en BF16 no cabe en una RTX 4090 (24 GB) sin técnicas adicionales no documentadas.
- Opciones de despliegue: librería `waeq` (v0.8.0 desde GitHub) con `EquationCausalLM.from_waeq` y `residency="disk_stream"`; compatible con `transformers` 5.15 y 5.25.1; módulo Python de WoEQ para decodificación acelerada. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos en CPU (16 núcleos, 32 hilos, máquina ociosa): carga 0,6 s; primer token incluyendo carga 5,6 s (4 bits) y 6,6 s (6 bits); generación 1,38–1,45 tokens/s (4 bits) y 1,39–1,47 tokens/s (6 bits). Sin WoEQ, el primer token a 4 bits tardaba 89 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-waeq (4 bits) | 27,78B | no disponible | Apache 2.0 | `.waeq` | 13,78 GiB, PPL x1,028 |
| Qwen3.8-27B-waeq (6 bits) | 27,78B | no disponible | Apache 2.0 | `.waeq` | 20,24 GiB, PPL x1,011 |
| Qwen3.8-27B (BF16, base) | 27,78B | no disponible | Apache 2.0 | safetensors | 51,77 GiB, referencia PPL 2,5889 |
| Qwen3.5-9B (híbrido, referencia del autor) | no disponible | no disponible | no disponible | no disponible | Pérdida a 4 bits +0,080 ± 0,020 nats |
| Qwen2.5-32B (denso, referencia del autor) | no disponible | no disponible | no disponible | no disponible | Pérdida a 4 bits +0,066 ± 0,015 nats; a 6 bits +0,005 ± 0,004 |

No se dispone de datos de contexto, benchmarks estándar (MMLU, HumanEval, GSM8K) ni de comparativas con cuantizaciones GPTQ/AWQ/bitsandbytes en la información proporcionada.

## Limitaciones y advertencias

- La muestra de evaluación es pequeña (8 pasajes, 1.040 tokens); el autor recomienda tratar diferencias inferiores a dos errores estándar como no medidas.
- La perplejidad no es comparable entre modelos con tokenizadores distintos.
- El formato no reduce la memoria en ejecución: los pesos se materializan en BF16 (~52 GiB) al ejecutar las capas, por lo que el ahorro es de almacenamiento y ancho de banda de disco, no de VRAM/RAM.
- Solo se ejecuta el modelo de texto; la torre de visión y la cabeza de predicción se almacenan pero no se ejecutan, por lo que las capacidades vision-language del modelo base no están disponibles a través de este códec.
- El comportamiento varía entre versiones de `transformers`: bajo 5.15 el archivo reproduce el NLL por token exactamente, mientras que bajo 5.25.1 tanto la fuente como el archivo se desplazan (hasta 0,18 nats por token individual), aunque el exceso del archivo sobre su fuente se mantiene.
- El throughput en CPU es de ~1,4 tokens/s, insuficiente para producción interactiva; no hay mediciones en GPU publicadas.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas específicas del modelo base en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el códec `waeq` es un proyecto de investigación de terceros (auRose94) cuya madurez y soporte no están garantizados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto experimental sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/auRose94/Qwen3.8-27B-waeq
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio waeq: https://github.com/auRose94/waeq
- Repositorio WoEQ: https://github.com/auRose94/woeq
