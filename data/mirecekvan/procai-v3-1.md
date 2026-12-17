# MirecekVan/procai-v3-1

## Resumen

ProcAI v3.1 es un modelo de lenguaje en inglés de 93 millones de parámetros desarrollado por MirecekVan, entrenado desde cero en una única GPU RTX 3070 Laptop durante aproximadamente cuatro días. Su rasgo diferencial es que no utiliza un núcleo transformer: combina 14 bloques de recurrencia lineal con compuertas paralelas (PGLR) y 2 bloques de atención de ventana deslizante, lo que le permite mantener el estado de una conversación completa en un tamaño fijo de unos 5,4 MB, independientemente de su longitud.

El modelo está diseñado explícitamente para inferencia en CPU y como artefacto de investigación sobre arquitecturas no transformer y evaluación honesta a pequeña escala. Se distribuye bajo licencia Apache-2.0 con pesos en formato `.pt` personalizado, no compatible con `from_pretrained` de Transformers. Su vocabulario es un BPE a nivel de byte de 12k tokens con un dígito por token, orientado a tareas aritméticas cortas.

Es relevante ahora como referencia reproducible y de bajo coste para estudiar alternativas a la atención cuadrática y para comparar el rendimiento de arquitecturas recurrentes frente a transformers del mismo tamaño en tareas acotadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida no transformer: 16 bloques (14 PGLR recurrentes + 2 de atención de ventana deslizante), `d=640` |
| Parametros totales | 93,0 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Arbitraria con estado fijo; recall exacto dentro de ~250 tokens; ventana deslizante de 512 |
| Tipos de cuantizacion | fp32 y bf16 (ficheros oficiales); no se documentan otras |
| Idiomas soportados | Inglés |
| Licencia | Apache-2.0 (pesos); código del repositorio bajo MIT |
| Formato de pesos | `.pt` personalizado (PyTorch `torch.load`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

Cada uno de los 16 bloques sigue la secuencia RMSNorm, convolución causal depthwise (k=4), RMSNorm, mezclador, RMSNorm y MLP con SiLU, con conexiones residuales. Catorce bloques usan PGLR, una recurrencia lineal con compuertas paralelas donde las compuertas de olvido y entrada y un candidato tanh actualizan un estado matricial por token; durante el entrenamiento la recurrencia se resuelve para todas las posiciones mediante un escaneo asociativo de Hillis-Steele, y en generación requiere una multiplicación-suma por canal y token. Los bloques 5 y 11 usan atención causal de ventana deslizante con 8 cabezas, RoPE y ventana de 512, aportando el recall exacto que las recurrencias puras no consiguen. El estado por conversación es fijo: un búfer de convolución por bloque, un vector por bloque PGLR y una caché KV de 512 entradas en los dos bloques de atención, en total unos 1,35 M de números (~5,4 MB); puede guardarse, restaurarse y bifurcarse.

El entrenamiento partió de cero con 120.000 pasos sobre 1,97B tokens (Muon + AdamW, schedule WSD, bf16, ~68 h de tiempo de paso en una RTX 3070 Laptop de 80 W), seguidos de 14.500 pasos de continuación sobre 0,24B tokens de tareas sintéticas cortas más un replay de ~127M tokens del corpus original, terminando con 5.000 pasos de solo respuesta. El corpus base son 1,9M de documentos y 9,6 GB de texto de FineWeb-Edu, DCLM-baseline, Cosmopedia, FineMath y CodeSearchNet; la receta exacta no se registró y no es reconstruible byte a byte. El autor documenta también resultados negativos (predicción multi-token, filtrado por sorpresa, cuatro optimizadores alternativos, rejection sampling y fine-tuning con mezcla de razonamiento). El tokenizador es un BPE a nivel de byte de 12k tokens con un dígito por token, embebido en los ficheros `.pt`.

## Capacidades

- Generación de texto en inglés a nivel de modelo base, sin ajuste de instrucciones ni de seguridad.
- Aritmética corta: suma y resta de 2 y 3 dígitos, multiplicaciones pequeñas, división exacta, sumas de tres términos y orden de operaciones, con precisión del 63 % en el conjunto de aritmética retenido.
- Razonamiento y formato en tareas cortas: 36/53 en la suite ProcAI-53 (substring) y 34/53 cuando la primera cosa escrita debe ser la respuesta.
- Estado de conversación de tamaño fijo (~5,4 MB) con capacidad de guardar, restaurar y bifurcar el estado, lo que permite conversaciones de longitud arbitraria con coste de memoria constante.
- Recall exacto dentro de ~250 tokens y dentro de la ventana deslizante de 512.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en arquitecturas no transformer: el modelo sirve como línea base reproducible para comparar recurrencias lineales con compuertas frente a transformers de tamaño similar en tareas acotadas, con código de entrenamiento y evaluación público.
- Inferencia en CPU y dispositivos de bajos recursos: con ~100 tok/s en un i7-11800H y pesos de 187 MB en bf16, es adecuado para entornos sin GPU donde el coste de memoria debe ser constante.
- Evaluación de estado fijo y bifurcación de conversaciones: la posibilidad de guardar, restaurar y bifurcar el estado de ~5,4 MB permite experimentar con ramificación de diálogos y checkpoints de conversación sin crecer en memoria.
- Benchmark de aritmética de dígitos: el tokenizador con un dígito por token y el conjunto retenido de 400 problemas lo convierten en una prueba controlada para medir aprendizaje de aritmética corta en modelos pequeños.
- Estudio de currículos de fine-tuning: la comparación entre v3 y v3.1 documenta el efecto de pasos de continuación con pérdida enmascarada y pasos de solo respuesta (+18 puntos en aritmética retenida en 5.000 pasos).
- Docencia y divulgación: el cuaderno de laboratorio público, incluidos los resultados negativos, sirve para ilustrar el coste real de entrenar un modelo desde cero y qué técnicas no funcionaron.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Tarea | v3 base | v3.1 |
|---|---|---|
| ProcAI-53, substring (/53) | 18/53 | 36/53 |
| ProcAI-53, límite de palabra (/53) | 17/53 | 36/53 |
| ProcAI-53, primera respuesta (/53) | 15/53 | 34/53 |
| Aritmética retenida (400 problemas) | 9 (2 %) | 252 (63 %) |
| Pérdida en texto sin dígitos | 2,234 | 2,283 (+5 % perplejidad) |

Desglose de la aritmética retenida por niveles (40 problemas cada uno): suma/resta de 2 dígitos 27/35, de 3 dígitos 27/29, multiplicación por <=12 28, por <=25 10, división exacta 12, suma de tres términos 23, orden de operaciones 22, problemas verbales de dos pasos 39, suma de 4 dígitos 1.

Velocidad medida (i7-11800H + RTX 3070 Laptop): ~100 tok/s en CPU y ~340 tok/s en GPU para una conversación.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 373 MB en fp32 y 187 MB en bf16; el estado de conversación añade ~5,4 MB.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre; el autor entrenó e infirió en una RTX 3070 Laptop de 80 W.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4090, etc.) y también ejecuta en CPU.
- Opciones de despliegue: no hay soporte de `from_pretrained`, vLLM, llama.cpp, Ollama ni TGI; el repositorio de GitHub es la API y se usa con `torch.load(path, weights_only=True)` y los scripts `chat.py`, `eval_reason.py` y `scripts/eval_arith.py`.
- Latencia y throughput: ~100 tok/s en CPU (i7-11800H) y ~340 tok/s en GPU (RTX 3070 Laptop).

## Comparativa con modelos similares

No se dispone de comparativas publicadas con modelos de la misma categoría en la información proporcionada. Como referencia de tamaño, un modelo transformer de ~90-100 M de parámetros tendría un contexto fijo típico de 2k-8k tokens y requeriría una caché KV que crece con la longitud, frente al estado fijo de ~5,4 MB de ProcAI v3.1; sin embargo, no hay datos de rendimiento comparables disponibles.

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones ni de seguridad: no debe usarse como asistente, para responder deberes ni para búsqueda de hechos.
- Riesgo alto de alucinación y de respuestas incorrectas fuera de tareas aritméticas cortas; el propio autor lo declara fuera de alcance para cualquier caso donde la corrección importe.
- Solo inglés; no hay capacidades multilingües.
- Recall exacto limitado a ~250 tokens; más allá depende de la ventana deslizante de 512 y del estado recurrente, con pérdida de fidelidad.
- La aritmética aprendida es corta: suma de 4 dígitos solo 1/40 y multiplicación por <=25 10/40; el 63 % global no se traslada a operandos más grandes.
- El corpus de entrenamiento no se registró con receta exacta, por lo que el entrenamiento no es reproducible byte a byte.
- Pesos en formato `.pt` personalizado sin soporte en ecosistemas estándar (Transformers, vLLM, llama.cpp), lo que limita su integración en producción.
- Los resultados de benchmarks son declarados por el autor y no están verificados.
- Licencia Apache-2.0 para los pesos y MIT para el código del repositorio; no se documentan restricciones adicionales de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/MirecekVan/procai-v3-1
- Repositorio de código, entrenamiento y evaluaciones: https://github.com/mirecekvan/procai
- Demo de estado: `scripts/state_demo.py` en el repositorio
- Documento de resultados negativos: `docs/ideas.md` en el repositorio
