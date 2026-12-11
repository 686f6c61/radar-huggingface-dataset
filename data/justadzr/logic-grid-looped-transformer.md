# justadzr/logic-grid-looped-transformer

## Resumen

Logic-grid looped transformer es un modelo de investigación desarrollado por el usuario justadzr (Hugging Face) para resolver puzles de rejilla lógica tipo Zebra, el clásico problema de deducción con pistas en inglés templado. No es un modelo de lenguaje conversacional: es un transformer "looped" (iterado) de post-normalización entrenado específicamente para mapear un enunciado de pistas a un tablero de respuestas N x M, leyendo la solución desde unas ranuras de respuesta dedicadas tras cualquier número de iteraciones.

La relevancia del modelo es metodológica: sirve como banco de pruebas para estudiar cómo el razonamiento iterativo (loops) mejora la precisión en tareas de deducción lógica, y es la base experimental del paper "Unleashing the Intuition Potential of Looped Reasoning Models with Memory-Based Steering". El repositorio incluye varias configuraciones de anchura y profundidad (desde 128x2 hasta 1024x2) entrenadas sobre conjuntos mixtos de puzles de 3x3 a 7x7, además de un run aislado sobre 4x4.

El modelo tiene un tamaño de repositorio de 6,8 GB y se distribuye bajo licencia MIT. No dispone de pipeline declarado en Hugging Face, cero descargas y cero likes en el momento de la consulta, lo que confirma su carácter de artefacto de investigación más que de modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer looped post-norm (`h <- Block(h + x)`), RMSNorm sin ganancia, atención sobre todas las posiciones con claves de padding enmascaradas |
| Parámetros totales | No disponible (depende de la carpeta: anchura 128/256/512/1024 y 2 o 4 capas) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma general; el layout 4x4 usa secuencia de 288 tokens y 16 ranuras de respuesta |
| Tipos de cuantización | No disponible (checkpoints en `.pt`; el run 4x4 en float32 con TF32) |
| Idiomas soportados | No disponible (entrenado sobre inglés templado de puzles Zebra) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch `.pt` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura es un transformer iterado: cada loop aplica `h <- Block(h + x)`, donde `x` son los embeddings de token y posición sumados en cada iteración, con un estado inicial aleatorio `h_0 ~ N(0, I)`, RMSNorm sin gain y atención completa sobre posiciones con padding enmascarado. La respuesta se lee de las N x M ranuras de respuesta mediante `argmax W_out h[answer slots]` tras cualquier loop, lo que permite evaluar el modelo a distintos números de iteraciones sin reentrenar.

El entrenamiento usa AdamW (betas 0.9/0.95, weight decay 0.1, gradient clip 1.0), lr 3e-4 con warmup de 2.000 pasos y decaimiento coseno hasta el 10 % en 200.000 pasos, batch 256, 16 loops por paso con pérdida cross-entropy tras cada loop y estado detachado cada 4 loops, autocast bf16, `torch.compile`, 8 buckets de longitud y semilla 2077. Los modelos `mix` se entrenan con todos los tamaños cuadrados desde 3x3 hasta el propio, en partes iguales, con slots no usados en padding sin pérdida. El run `single4x4_d128_l2` se entrenó solo con 4x4 (198.000 puzles) durante 50.000 pasos con lr 1e-3, float32 con TF32 y una Quadro RTX 6000.

## Capacidades

- Resolución de puzles de rejilla lógica tipo Zebra en inglés templado: dado un enunciado de pistas, produce el tablero de respuestas N x M.
- Razonamiento iterativo: el mismo modelo puede evaluarse a 16, 64 o cualquier número de loops, con precisión que varía según la iteración.
- Generalización de tamaño dentro del conjunto de entrenamiento: los modelos `mix` cubren desde 3x3 hasta su tamaño máximo en el mismo layout.
- Lectura de tablero desde ranuras de respuesta dedicadas, no generación autoregresiva de texto libre.
- No soporta tool calling, function calling, agentes, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles; el entrenamiento es en inglés templado.
- No es un modelo conversacional ni un modelo de propósito general.

## Casos de uso

- Investigación sobre razonamiento iterativo: usar los checkpoints para estudiar cómo la precisión en puzles evoluciona con el número de loops, comparando 16 frente a 64 iteraciones en cada tamaño.
- Reproducción de experimentos del paper: los cuatro modelos `mix` de 2 capas y el `single4x4_d128_l2` corresponden a los modelos de la escalera de tamaños y a la Figura 2(g) del paper de steering, respectivamente.
- Benchmark de arquitecturas looped: comparar variantes de anchura (128, 256, 512, 1024) y profundidad (2 frente a 4 capas) sobre la misma tarea de deducción.
- Estudio de dinámica de entrenamiento: los `train_log.jsonl` y `run_meta.jsonl` permiten analizar la curva de precisión por tamaño y loop, así como la degradación a lo largo del entrenamiento (p. ej. `mix3to4_d128_l2` cae de 95,0 a 77,6 en loop 64 entre el paso 105.000 y el 200.000).
- Generación de datos sintéticos de puzles: el dataset `justadzr/logic-grid-puzzles` y el código de entrenamiento permiten ampliar el conjunto o generar variantes para otros experimentos.
- Enseñanza de transformers: la implementación compacta (`train.py`, `model.py` en `supplements/logic_grid_4x4/`) sirve como ejemplo didáctico de transformer iterado con lectura por ranuras.

## Benchmarks y rendimiento

Resultados de "boards right" (todos los slots de respuesta correctos) reportados en la model card, sobre las primeras 1.000 validaciones de cada tamaño, un inicio y 64 loops:

| Carpeta | Tamaño propio | Loop 16 / 64 (mejor) | Loop 16 / 64 (paso final) |
|---|---|---|---|
| `mix3to4_d128_l2` | 4x4 | 92,9 / 95,0 (paso 105.000) | 94,5 / 77,6 (paso 200.000) |
| `mix3to5_d256_l2` | 5x5 | 91,7 / 96,2 (paso 137.500) | 90,5 / 94,1 (paso 200.000) |
| `mix3to6_d512_l2` | 6x6 | 89,1 / 95,6 (paso 142.500) | 84,7 / 92,4 (paso 200.000) |
| `mix3to6_d512_l4_200k` | 6x6 | 88,2 / 95,7 (paso 100.000) | 88,2 / 95,7 (paso 100.000) |
| `mix3to6_d512_l4_20k` | 3x3 | 99,8 (paso 20.000) | tamaños mayores: 0 |
| `mix3to7_d1024_l2` | 7x7 | 80,5 / 92,8 (paso 120.000) | 80,5 / 92,8 (paso 120.000); su 6x6: 92,5 / 97,9 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; el repositorio ocupa 6,8 GB e incluye múltiples checkpoints. El checkpoint individual más grande corresponde a la configuración 1024x2 (32 cabezas), pero no se detalla su tamaño exacto.
- GPU de entrenamiento: NVIDIA H200 para los runs `mix` de 200.000 pasos; AMD Instinct MI350X para `mix3to6_d512_l4_20k`; Quadro RTX 6000 para `single4x4_d128_l2`.
- GPU de inferencia: no se especifican; el código de carga usa `cuda` y el run 4x4 cabe holgadamente en una GPU de consumo, pero no se aportan cifras.
- Despliegue: no hay soporte para vLLM, llama.cpp, Ollama ni TGI. La carga se realiza con el código del release (`steering.models.looped_transformer.load_checkpoint`) sobre PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un modelo de investigación específico para puzles Zebra, sin equivalentes directos documentados en la model card.

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Logic-grid looped transformer | No disponible | No disponible | Puzles Zebra | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Dominio muy restringido: solo resuelve puzles de rejilla lógica en inglés templado; no es un modelo de lenguaje general.
- Sin pipeline declarado en Hugging Face ni descargas ni likes, lo que indica ausencia de validación por la comunidad.
- Degradación durante el entrenamiento: en `mix3to4_d128_l2` la precisión a 64 loops cae de 95,0 a 77,6 entre el paso 105.000 y el 200.000; conviene usar el mejor checkpoint, no el final.
- El run `mix3to6_d512_l4_20k` solo acierta 3x3 (99,8) y falla por completo en tamaños mayores (0), por lo que no es adecuado para generalización.
- El run `mix3to7_d1024_l2` se detuvo manualmente en el paso 120.000 de 200.000 y su primera submission quedó abortada (`aborted_9099452/`), con estado de entrenamiento no exportable.
- No se publican los ficheros de optimizador ni de estado de entrenamiento, solo los pesos; no es posible reanudar el entrenamiento desde los checkpoints.
- Riesgo de alucinación no evaluado en el sentido habitual; el modelo produce un tablero, no texto, y puede dar tableros incorrectos sin señal de confianza.
- Licencia MIT permite uso comercial, pero el modelo no está pensado para producción y no se aportan garantías de robustez.
- Idiomas: entrenado solo en inglés templado; no hay soporte multilingüe documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/justadzr/logic-grid-looped-transformer
- Dataset de puzles: https://huggingface.co/datasets/justadzr/logic-grid-puzzles
- Paper "Unleashing the Intuition Potential of Looped Reasoning Models with Memory-Based Steering": no disponible el enlace directo en la información proporcionada
- Código de carga y entrenamiento: referenciado en la model card como `steering/models/looped_transformer.py` y `supplements/logic_grid/train.py` dentro del release; no se proporciona URL directa
