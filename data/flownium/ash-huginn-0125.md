# Flownium/ASH-huginn-0125

## Resumen

ASH-huginn-0125 es una release de pesos cuantizados y calibración de puertas (gating) para el modelo recurrente `tomg-group-umd/huginn-0125`, publicada por el usuario Flownium. No se trata de un modelo entrenado desde cero, sino de un artefacto de inferencia que combina el checkpoint original de Huginn con el motor "Activation Snapshot Halting" (ASH), un mecanismo que decide dinámicamente cuántas pasadas recurrentes aplicar a cada token generado. El objetivo es reducir la latencia de decodificación manteniendo la calidad de salida, aprovechando que la arquitectura de Huginn ejecuta un bucle recurrente de 32 pasos por token.

El modelo base Huginn-0125 es un transformer recurrente de aproximadamente 3.900 millones de parámetros totales (3.911.400.096 según los safetensors), desarrollado por el grupo tomg-group-umd. La propuesta de ASH es relevante porque ataca uno de los principales cuellos de botella de los modelos recurrentes de profundidad fija: el coste computacional constante por token. Según las mediciones del autor, el modo con gating reduce la latencia un 45% a batch 1 y un 42% a batch 8 en una RTX PRO 6000 Blackwell, con una variación de perplejidad de solo +0,4%.

La release incluye tres formatos de pesos (GPTQ int4, GGUF Q8_0 y GGUF Q4_0), una calibración de puertas embebida o adjunta, y código de carga basado en el paquete Python `ash-halting`. La licencia es Apache 2.0, lo que facilita su uso comercial. Es una pieza interesante para quienes investigan inferencia eficiente en modelos recurrentes, aunque conviene señalar que las cifras de precisión en tareas provienen de un estudio preliminar con conjuntos de evaluación pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente (bucle de 32 pasos) con halting adaptativo ASH |
| Parametros totales | 3.911.400.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GPTQ int4 (group size 128), GGUF Q8_0, GGUF Q4_0, BF16 (referencia) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (GPTQ empaquetado), GGUF |

## Arquitectura y entrenamiento

El modelo base Huginn-0125 emplea una arquitectura recurrente en la que cada token generado atraviesa un bucle de 32 pasos de profundidad. Sobre esa base, ASH introduce un mecanismo de halting que estima, mediante una calibración de puertas, cuántos pasos necesita cada token. El motor `ash-halting` permite configurar presets (`balanced` por defecto, `fast` para el modo medido) y un parámetro `chunk` que determina la frecuencia de decisión (por ejemplo, una decisión cada 4 tokens en el preset `fast`). Los GGUF usan el layout de tensores propio del proyecto recurrente y el loader los expande a BF16 en PyTorch, por lo que el tamaño del archivo y el consumo de VRAM no coinciden.

No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens procesados ni si hubo fases de RLHF o DPO. La model card de esta release se centra en el proceso de cuantización y calibración: la calibración de puertas se generó sobre el checkpoint original y se embebe en los GGUF o se distribuye como `ash_calibration.json` en el caso de GPTQ. Las innovaciones técnicas destacables son el halting adaptativo por token, la calibración de puertas reutilizable entre formatos y la equivalencia verificada entre el wrapper de una y dos pasadas y el forward del modelo cuantizado.

## Capacidades

- Generación de texto autoregresiva con decodificación greedy y muestreo.
- Razonamiento multi-paso mediante el bucle recurrente de profundidad variable.
- Resolución de problemas matemáticos de tipo GSM8K (nivel escolar, 4-shot).
- Generación de código con evaluación pass@1 en HumanEval.
- Halting adaptativo por token: el motor decide cuántos de los 32 pasos aplicar.
- Presets de gating configurables (`balanced`, `fast`) y control de frecuencia de decisión.
- Carga en CUDA mediante el paquete `ash-halting` con PyTorch y Transformers 4.54.1.
- Soporte de GPTQ int4 y GGUF Q8_0/Q4_0 con calibración embebida.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo thinking explícito.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia de bajo coste en GPUs de consumo: con GPTQ int4 o GGUF Q4_0, un modelo de ~3.900 millones de parámetros cabe en tarjetas con 8-12 GB de VRAM, y el halting reduce pasos por token, lo que lo hace viable para prototipos locales de generación de texto.
- Servicio de generación de texto con latencia ajustada: el preset `fast` con decisión cada 4 tokens reduce la latencia un 45% a batch 1 en una RTX PRO 6000, adecuado para endpoints interactivos donde el tiempo por token es crítico.
- Procesamiento por lotes con throughput mejorado: a batch 8 la reducción de latencia es del 42% con prompts repetidos y del 15,6% con prompts distintos en una H200, útil en pipelines de generación masiva de texto.
- Investigación en inferencia eficiente: el repositorio incluye scripts de evaluación, calibraciones y comprobaciones de equivalencia que permiten reproducir los experimentos de halting y comparar formatos de cuantización.
- Evaluación comparativa de cuantizaciones: las tablas de perplejidad (BF16 4,3596; GPTQ int4 4,4898; Q8_0 4,3605; Q4_0 4,4536) permiten elegir el formato según el compromiso calidad/memoria en un despliegue concreto.
- Experimentación con modelos recurrentes: sirve como banco de pruebas para estudiar cómo afecta el halting adaptativo a tareas de razonamiento (GSM8K) y código (HumanEval), aunque con la cautela de que los conjuntos de evaluación son pequeños.
- Despliegue con `ash serve`: el modo auto del servidor aplica el preset `fast` con chunk 4, lo que simplifica la puesta en marcha de un endpoint compatible con el motor ASH.

## Benchmarks y rendimiento

Los datos disponibles provienen de un estudio preliminar del autor con decodificación greedy en una NVIDIA RTX PRO 6000 Blackwell (BF16). Las cifras de tareas usan conjuntos pequeños, por lo que diferencias de uno o dos problemas están dentro del ruido.

| Tarea | Profundidad completa | ASH con gating | Pasos medios (gating) |
|---|---:|---:|---:|
| GSM8K, 4-shot, primeros 64 problemas | 9/64 (14,1%) | 8/64 (12,5%) | 16,9 de 32 |
| HumanEval pass@1, primeros 32 problemas | 15/32 (46,9%) | 17/32 (53,1%) | 11,9 de 32 |

| Batch | Profundidad completa | ASH con gating | Reducción de latencia |
|---:|---:|---:|---:|
| 1 | 98,1 ms/token | 53,5 ms/token | 45% |
| 8 | 163,0 ms/token | 93,8 ms/token | 42% |

| Formato | Perplejidad | Ratio vs BF16 |
|---|---:|---:|
| BF16 referencia | 4,3596 | 1,0000× |
| GPTQ int4 | 4,4898 | 1,0299× |
| GGUF Q8_0 | 4,3605 | 1,0002× |
| GGUF Q4_0 | 4,4536 | 1,0216× |

A profundidad fija (32 pasos, gating desactivado), el motor ASH decodifica a 99,2 ms/token frente a 116,9 ms/token del `generate()` propio del modelo (1,18×). Con gating en modo auto, usa 16,7 de 32 pasos de media y la perplejidad en held-out cambia +0,4%. En una H200 con ocho prompts distintos, el modo con gating es un 15,6% más rápido que profundidad completa (25,3% con prompt repetido).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con ~3.900 millones de parámetros, BF16 requeriría aproximadamente 7,8 GB solo de pesos; GPTQ int4 y GGUF Q4_0 reducen el peso del archivo, pero el loader de GGUF expande a BF16 en PyTorch, por lo que el consumo en GPU se aproxima al de BF16.
- GPU recomendadas: el autor midió en NVIDIA RTX PRO 6000 Blackwell y NVIDIA H200. No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: no confirmado. Por tamaño de parámetros, una RTX 4090 (24 GB) o RTX 3090 (24 GB) deberían poder alojar el modelo en BF16, pero no hay mediciones publicadas.
- Opciones de despliegue: paquete `ash-halting` con PyTorch y Transformers 4.54.1, loaders `load_gptq` y `load_gguf`, y servidor `ash serve`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 53,5 ms/token con gating a batch 1 y 93,8 ms/token a batch 8 en RTX PRO 6000 Blackwell; 99,2 ms/token a profundidad fija frente a 116,9 ms/token del `generate()` nativo.
- Nota: para GPTQ se recomienda mantener las CUDA graphs desactivadas, tal como en la evaluación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ASH-huginn-0125 (esta release) | 3.911.400.096 | No disponible | Recurrente con halting adaptativo, cuantizado | Apache 2.0 | Hugging Face |
| tomg-group-umd/huginn-0125 | No disponible en la información | No disponible | Recurrente de profundidad fija (modelo base) | Apache 2.0 (según la release) | Hugging Face |
| Alternativas de ~3-4B densas | No disponible | No disponible | Transformer estándar | No disponible | No disponible |

La información proporcionada no incluye datos de benchmarks de modelos alternativos de la misma categoría, por lo que no es posible establecer una comparación cuantitativa fiable. La comparación más directa es con el propio modelo base Huginn-0125, del que esta release es una versión cuantizada con halting: la diferencia medible es la reducción de latencia (hasta 45% a batch 1) con un coste de perplejidad de +0,4% en el preset medido.

## Limitaciones y advertencias

- Las cifras de precisión en GSM8K y HumanEval provienen de un estudio preliminar con 64 y 32 problemas respectivamente y una sola ejecución greedy; diferencias de uno o dos problemas están dentro del ruido.
- Los archivos cuantizados no fueron cronometrados ni evaluados en tareas según la model card; las mediciones de velocidad y precisión corresponden al checkpoint BF16.
- El loader de GGUF expande los pesos a BF16 en PyTorch, de modo que el ahorro de memoria en GPU no es equivalente a la reducción del tamaño del archivo.
- No se documentan sesgos conocidos, comportamiento multilingüe ni riesgos específicos de alucinación del modelo base.
- La longitud de contexto no está disponible, lo que impide planificar despliegues con ventanas largas sin verificación previa.
- El rendimiento del halting depende del batch: un lote solo ahorra tiempo si todas sus filas deciden detenerse, por lo que el beneficio con prompts heterogéneos es menor (15,6% en H200 frente a 25,3% con prompt repetido).
- Requiere versiones concretas de dependencias (Transformers 4.54.1) y el paquete `ash-halting` desde un commit específico de GitHub, lo que añade fricción de reproducibilidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base `tomg-group-umd/huginn-0125` de forma independiente.
- El ecosistema de despliegue es limitado: no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, solo el runtime propio del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Flownium/ASH-huginn-0125
- Modelo base: https://huggingface.co/tomg-group-umd/huginn-0125
- Pesos GPTQ int4: https://huggingface.co/Flownium/ASH-huginn-0125/tree/main/gptq
- GGUF Q8_0: https://huggingface.co/Flownium/ASH-huginn-0125/resolve/main/gguf/huginn-0125-q8_0.gguf
- GGUF Q4_0: https://huggingface.co/Flownium/ASH-huginn-0125/resolve/main/gguf/huginn-0125-q4_0.gguf
- Código fuente del runtime: https://github.com/itsflownium/ash/tree/a4aac553b164c41d7cc746823912ed55755e5786
- Resultados de precisión: https://github.com/itsflownium/ash/blob/6b2db219c997062ff22245bf1ef3d76707f49a3f/results/accuracy_huginn-0125.json
- Calibración con mediciones del modo auto: https://github.com/itsflownium/ash/blob/6b2db219c997062ff22245bf1ef3d76707f49a3f/src/ash/calibrations/huginn-0125.json
- Script de evaluación de cuantización: https://github.com/itsflownium/ash/blob/e462ecdda1a81f68a329ac3e15b90fd951088c64/scripts/phase3_check.py
