# mobilint/EXAONE-Deep-2.4B-aries-rb

## Resumen

EXAONE-Deep-2.4B-aries-rb es una compilación del modelo LGAI-EXAONE/EXAONE-Deep-2.4B de LG AI Research, preparada por Mobilint para su acelerador NPU aries-rb. No es un modelo nuevo: es un artefacto de despliegue que incluye los pesos cuantizados (`decoder.mxq`), el grafo compilado y el runtime necesario para ejecutar inferencia sobre esa NPU concreta, manteniendo la licencia y la atribución del modelo original.

El modelo base es un transformer causal de 2,4B de parámetros orientado a generación de texto y razonamiento conversacional. La variante compilada trabaja con una longitud máxima de secuencia de 1024 tokens y una caché de hasta 16384 tokens, y emplea cuantización mixta de 4 y 8 bits en los distintos proyectores (FFN y atención en 4 bits; router y value en 8 bits) con activaciones de 8 o 16 bits.

Su relevancia es acotada: interesa a quienes despliegan modelos sobre hardware NPU de Mobilint, no a quien busque un modelo general. La retención de precisión reportada frente al modelo en coma flotante es del 98,83 % en MMLU (5-shot), y el repositorio ocupa 25,8 GB por incluir artefactos de compilación además de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (EXAONE-Deep), compilado para NPU Mobilint aries-rb |
| Parametros totales | 2,4B en el modelo base (metadatos Hub de esta variante: 262.144.000, no disponible para el checkpoint cuantizado) |
| Parametros activos | no disponible |
| Longitud de contexto | Secuencia máxima 1024 tokens; caché máxima 16384 tokens; longitudes de caché de prefill [4096, 8192, 12288] |
| Tipos de cuantizacion | Mixta: FFN (up, gate, down) y output en 4 bits de peso / 16 de activación; query, key y head 4 bits / 8; router 8 bits / 8; value 8 bits / 8. Sin overrides por capa |
| Idiomas soportados | no disponible |
| Licencia | EXAONE AI Model License Agreement 1.1 - NC (licencia `other`, no comercial) |
| Formato de pesos | safetensors (`model.safetensors`) y `decoder.mxq` propietario de Mobilint (artefacto compilado) |

Datos adicionales de despliegue: tamaño de lote en runtime 1; modos de núcleo `single`, `global4` y `global8` compilados (por defecto `global8`); tamaño de chunk de prefill 128/256/512 según modo; `maxCoreDataLength` 256.

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de la familia EXAONE-Deep de LG AI Research, con 2,4B de parámetros, entrenado para generación de texto conversacional y razonamiento. No hay información en el repositorio sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; esos datos corresponden a la model card del modelo base.

La innovación de este repositorio es exclusivamente de despliegue: el checkpoint original (pin `69d80cdf4784e2c182854d83e9b2d02494626a3e`) se cuantiza usando un dataset de calibración publicado por Mobilint y se compila al formato NDE para la NPU aries-rb. Las dos celdas de compilación evaluadas (`llm-s1024-c16k-cut3-all` y `llm-b16-s1024-c4k-cut3-global8`) se generan desde el mismo NDE y producen salidas bit-exactas según el autor. La evaluación se realizó con `transformers-mblt` 0.8.0 y `vllm-mblt` 0.11.0. No se documenta ninguna modificación de arquitectura ni de los pesos más allá de la cuantización.

## Capacidades

- Generación de texto en formato conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento en modo "deep" heredado de la familia EXAONE-Deep (etiquetas think en el modelo base).
- No hay evidencia en este repositorio de soporte de tool calling, function calling ni de visión.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Inferencia restringida a lote único (batch size 1) y a 1024 tokens de entrada efectivos por secuencia; la caché admite hasta 16384 tokens.
- Requiere `trust_remote_code=True` y los paquetes `transformers-mblt` o `vllm-mblt`, es decir, código y runtime específicos del fabricante.

## Casos de uso

- Despliegue en dispositivos con NPU Mobilint aries-rb: el caso principal y el único para el que está compilado este artefacto. Se usaría como motor de chat o generación de texto embebido en hardware Mobilint, cargando `model.safetensors` + `decoder.mxq` con `transformers-mblt` o `vllm-mblt`.
- Asistentes conversacionales en el borde con carga de trabajo moderada: la ventana de 1024 tokens de entrada limita el historial, pero la caché de 16384 permite sesiones con memoria de estado si el runtime gestiona el contexto de esa forma.
- Evaluación de rendimiento de la cuantización: el repositorio sirve como referencia para medir la retención de precisión del pipeline de cuantización de Mobilint (98,83 % en MMLU) y compararla con otras configuraciones de compilación.
- Investigación sobre cuantización mixta: la asignación de 4 bits en FFN y 8 bits en router/value es un patrón concreto reproducible para estudiar el impacto de distintos anchos por proyector en modelos de 2,4B.
- Generación de texto corto en aplicaciones embebidas (resúmenes, respuestas a preguntas de una sola ronda) donde 1024 tokens de entrada son suficientes.
- Banco de pruebas de inferencia determinista: la salida bit-exacta entre las dos celdas de compilación permite validar pipelines de integración sin variabilidad numérica.

## Benchmarks y rendimiento

Únicas métricas publicadas en la model card, medidas en el conjunto completo de validación de MMLU con protocolo 5-shot:

| Benchmark | Protocolo | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | 1531 | Acc | 0,4396 | 0,4448 | 98,83 % |

No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la información disponible. Tampoco hay datos de latencia ni de throughput.

## Requisitos de hardware

- Hardware de destino exclusivo: NPU Mobilint aries-rb. El artefacto `decoder.mxq` no es portable a GPU.
- Tamaño de pesos en disco: `model.safetensors` 1.048.576.128 bytes (≈1 GB) y `decoder.mxq` 1.566.260.056 bytes (≈1,5 GB). Repositorio completo: 25,8 GB.
- Con GPU convencional no hay datos de VRAM en la información proporcionada; no cabe en consumer GPU por software, no por tamaño, ya que el runtime apunta a la NPU.
- Opciones de despliegue: `transformers` con `transformers-mblt` 0.8.0; servicio con `vllm-mblt` 0.11.0. llama.cpp, Ollama y TGI no están soportados según la información disponible.
- Restricciones de ejecución: batch size 1; longitud máxima 1024; caché hasta 16384; tres modos de núcleo (`single`, `global4`, `global8`) con chunks de prefill de 128, 256 y 512 respectivamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad / hardware |
|---|---|---|---|---|
| EXAONE-Deep-2.4B-aries-rb | 2,4B (base) | 1024 entrada / 16384 caché | EXAONE 1.1 NC | NPU Mobilint aries-rb |
| LGAI-EXAONE/EXAONE-Deep-2.4B | 2,4B | no disponible | EXAONE 1.1 NC | GPU/CPU vía transformers |
| Qwen2.5-3B-Instruct | ≈3B | no disponible en la información proporcionada | Apache 2.0 | GPU/CPU, ecosistema amplio |

La comparación con Qwen2.5-3B se incluye por categoría de tamaño, pero no hay datos de benchmarks comparativos en el material disponible; el rendimiento de ambos no puede contrastarse con la información proporcionada.

## Limitaciones y advertencias

- Licencia EXAONE AI Model License Agreement 1.1 - NC: prohíbe explícitamente el uso comercial. Cualquier despliegue en producto requiere licencia aparte de LG.
- Artefacto no portable: solo ejecuta en NPU aries-rb con runtimes `transformers-mblt` o `vllm-mblt`; no sirve como checkpoint GGUF ni safetensors estándar en GPU.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código Python del repositorio y del paquete del fabricante.
- Contexto de entrada efectivo de 1024 tokens, insuficiente para tareas de contexto largo en producción.
- Batch size fijo a 1: no apta para servir peticiones concurrentes sin replicación de hardware.
- Riesgo de alucinación heredado del modelo base de 2,4B; no hay evaluación de fidelidad en la información disponible.
- MMLU 5-shot de 0,4448 en el modelo en coma flotante: precisión baja en conocimiento académico comparada con modelos de mayor tamaño.
- Idiomas soportados no documentados; no asumir multilingüismo.
- Sesgos conocidos no documentados en el repositorio.
- El tamaño del repo (25,8 GB) frente a los ≈2,5 GB de pesos indica artefactos de compilación adicionales; revisar antes de clonar en entornos limitados.
- La retención del 98,83 % se mide solo en MMLU; no hay evidencia de retención en textura de generación libre o en razonamiento extendido (etiquetas think).

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/EXAONE-Deep-2.4B-aries-rb
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-2.4B
- Checkpoint fijado: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-2.4B/tree/69d80cdf4784e2c182854d83e9b2d02494626a3e
- Dataset de calibración: https://huggingface.co/datasets/mobilint/EXAONE-Deep-2.4B_CalibrationDataset/tree/aedfd2798c86d08681303f0da48312cbb986e23b
- Licencia: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-2.4B/blob/69d80cdf4784e2c182854d83e9b2d02494626a3e/LICENSE
