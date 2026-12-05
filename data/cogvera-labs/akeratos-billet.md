# Cogvera-Labs/Akeratos-Billet

## Resumen

Akeratos Billet es un checkpoint de investigación publicado por Cogvera-Labs: un transformer decoder-only con un núcleo denso de 162M parámetros y una tabla de n-gramas aprendida de 6.000 millones de parámetros, entrenado desde cero sobre aproximadamente 3.200 millones de tokens de texto web en inglés (FineWeb-Edu). Todo el entrenamiento se realizó en un único MacBook Pro con chip M4 Max y 48 GB de memoria unificada, usando MLX, manteniendo la tabla completa residente en memoria durante el proceso.

El modelo no es un producto ni un asistente: es una prueba de concepto de la herramienta Akeratos (antes MetalForge), cuyo objetivo es demostrar que se puede preentrenar un modelo de lenguaje pequeño en un Mac. Su gemelo, Akeratos Billet-Twin, es idéntico pero entrenado con la tabla desactivada, de modo que la comparación entre ambos mide la contribución real de la memoria de n-gramas.

La relevancia es metodológica y de reproducibilidad: publica pesos, tabla, logs de entrenamiento, configuración completa y el código exacto con el que se entrenó, bajo licencia Apache-2.0. No obstante, solo puede ejecutarse con el código propio de Akeratos, en formato propietario (`metalforge.export/v1`), y no es compatible con transformers, mlx-lm ni herramientas GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con tabla de n-gramas aprendida (bigramas y trigramas hasheados) inyectada en el residual stream |
| Parametros totales | 6.274.918.908 (162M de núcleo + 6.000M de tabla); 274.918.908 densos contando value embeddings, normas y compuertas |
| Parametros activos | No aplica (no es MoE); en cada posición se leen una fila de bigrama y una de trigrama de la tabla |
| Longitud de contexto | 2.048 tokens (la mayoría de capas atienden a los últimos 512; capas 4, 9, 14 y 17 atienden al contexto completo) |
| Tipos de cuantizacion | No disponible (no hay versión cuantizada publicada) |
| Idiomas soportados | Inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` propietario (`dense.safetensors` en float32, `ema.safetensors`), tabla en 12 shards en bfloat16 con valores de optimizador float32 y sello int32; esquema `metalforge.export/v1`, no compatible con transformers |

## Arquitectura y entrenamiento

El núcleo es un transformer de 18 capas con anchura 768. La atención usa 6 cabezas de consulta y 2 cabezas clave-valor de 128 dimensiones (GQA), y el bloque feed-forward tiene 3.456 unidades con squared ReLU. Los embeddings de entrada y salida están atados, y las capas impares añaden value embeddings. La atención es mayoritariamente local (últimos 512 tokens), con cuatro capas globales (4, 9, 14 y 17) que ven todo el contexto de 2.048 tokens. El vocabulario es el de SmolLM2, con 49.152 tokens; el id 0 separa documentos y los ids 1-16 están reservados y nunca se predicen.

La tabla de n-gramas contiene 7.812.500 filas de 768 números. En cada posición el modelo lee una fila de bigrama hasheado y una de trigrama hasheado, las suma, divide por √2 y añade el resultado al residual stream antes de cada bloque, con una fuerza aprendida por bloque. El entrenamiento consistió en 24.415 pasos de 131.072 tokens (2 filas de 2.048 tokens, 32 micro-lotes), unos 3.200 millones de tokens en total, con precisión bfloat16 y pesos maestros en float32. La tasa de aprendizaje máxima fue 1e-2, seleccionada mediante un barrido sobre 1e-3, 3e-3 y 1e-2 con 50M tokens cada uno, con decaimiento en el último 20% de los pasos. El pico de memoria según MLX fue de 24,1 GiB y el tiempo total de entrenamiento de 107,6 horas en un M4 Max (40 núcleos GPU, 48 GB).

## Capacidades

- Generación de texto por continuación de secuencia (modelo base, sin ajuste por instrucciones).
- Modelado de lenguaje autorregresivo con decodificación greedy en la herramienta de referencia (`bake generate`).
- Memoria de n-gramas aprendida que aporta contexto estadístico de bigramas y trigramas en cada posición.
- Contexto efectivo de 2.048 tokens, con atención global en cuatro capas.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Modo thinking, visión o audio: no disponible.
- No ha recibido entrenamiento de seguridad ni alineación (RLHF/DPO no aplicados).

## Casos de uso

- Investigación sobre memorización de n-gramas: comparar Billet con Billet-Twin permite aislar cuantitativamente qué aporta una tabla de 6.000M de parámetros frente a un núcleo denso equivalente, usando los logs y la configuración publicados.
- Reproducibilidad de preentrenamiento en Apple Silicon: sirve como referencia verificable (SHA256SUMS, código exacto, logs por paso) para validar pipelines de entrenamiento con MLX en hardware de consumo.
- Estudio de eficiencia memoria-arquitectura: el hecho de mantener 6.000M de parámetros de tabla residentes en 48 GB de memoria unificada es un caso de estudio para diseños que separan parámetros densos de memoria asociativa.
- Docencia y divulgación: un modelo base pequeño con artefactos completos permite explicar el ciclo completo de preentrenamiento (tokenizador, schedule, checkpoints EMA) con un coste de ejecución asequible.
- Pruebas de infraestructura de inferencia propietaria: validar el formato `metalforge.export/v1` y la herramienta `bake` en entornos macOS 14 o superior.
- Generación de continuaciones de texto en inglés para experimentos controlados: el ejemplo de la model card (`The capital of France is` → ` Paris. It is the largest city in France and the second largest in Europe.`) muestra el comportamiento esperado, con tendencia a la repetición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluación de la contribución de la tabla se describe en el propio documento, pero no incluye cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- Hardware obligatorio: Mac con Apple Silicon y macOS 14 o superior; no hay soporte para GPU NVIDIA ni para otros entornos.
- Memoria unificada: aproximadamente 13,0 GiB en el pico de `bake generate` según la medición en un M4 Max con 48 GB.
- Disco: unos 14,4 GB libres para la descarga del repositorio (28,7 GB de tamaño de repo reportado por el Hub).
- GPU de consumo: no aplica en el sentido habitual; el modelo está diseñado para memoria unificada de Apple Silicon, no para VRAM dedicada.
- Despliegue: exclusivamente mediante el repositorio `cogvera-labs/akeratos` (rama `v0.1.0`), con `uv` 0.13.6 o superior y los comandos `bake generate` y `bake export`. No compatible con vLLM, llama.cpp, Ollama, TGI ni mlx-lm.
- Latencia y throughput: no disponibles; solo se conoce el tiempo de entrenamiento (107,6 horas) y el pico de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Akeratos Billet | 162M núcleo + 6.000M tabla | 2.048 | Apache-2.0 | Pesos en HF, ejecución solo con código propio | Modelo base de investigación, solo inglés |
| Akeratos Billet-Twin | 162M núcleo (sin tabla) | 2.048 | Apache-2.0 | Pesos en HF, mismo código | Control experimental del anterior |
| SmolLM2 (familia) | 135M-1.7B | Hasta 8.192 en algunas variantes | Apache-2.0 | Pesos en HF, ecosistema amplio (transformers, GGUF, Ollama) | Solo comparte tokenizador con Billet; datos y benchmarks no disponibles en esta ficha |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No sigue instrucciones: es un modelo base que solo continúa texto; no debe usarse como asistente sin ajuste adicional.
- Sin entrenamiento de seguridad ni alineación; puede generar contenido inapropiado o sesgado presente en FineWeb-Edu.
- Riesgo alto de repetición y degeneración en generaciones largas, como muestra el propio ejemplo de la model card.
- Solo inglés y contexto limitado a 2.048 tokens.
- Formato y código propietarios: no es cargable con transformers, mlx-lm ni herramientas GGUF; no hay versión cuantizada.
- Requiere hardware Apple Silicon; no es desplegable en infraestructura GPU convencional.
- Sesgos conocidos: no documentados explícitamente; al entrenarse solo con texto web en inglés, hereda los sesgos de esa fuente.
- Licencia Apache-2.0 permite uso comercial, pero el estado de checkpoint de investigación y la ausencia de evaluación de calidad desaconsejan su uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cogvera-Labs/Akeratos-Billet
- Modelo gemelo: https://huggingface.co/Cogvera-Labs/Akeratos-Billet-Twin
- Repositorio de código: https://github.com/cogvera-labs/akeratos
- Documentación de reproducción: https://github.com/cogvera-labs/akeratos/blob/main/docs/reproduce.md#what-you-need
- Explicación de la memoria de n-gramas: https://github.com/cogvera-labs/akeratos/blob/main/docs/learn/n-gram-memory.md
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
