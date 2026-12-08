# bshang17/smt-m20b-case2-k4-n5-fp32

## Resumen

`smt-m20b-case2-k4-n5-fp32` es un checkpoint experimental de meta-entrenamiento (mid-training) en el ámbito de seguridad construido sobre SmolLM2-1.7B. Lo publica el usuario bshang17 como parte de una familia de experimentos denominada "safety meta mid-training" y ejecutada, según la model card, en la infraestructura Blue Vela. El modelo parte del checkpoint meta-trunk en el paso 5.000 (`bshang17/smt-meta-trunk-hq_safety`) y finaliza en el paso 9.537 tras un brazo de entrenamiento de 20.000 millones de tokens.

La configuración concreta del experimento corresponde al "case 2": el nivel inferior del bucle de meta-aprendizaje se afina sobre la primera mitad del conjunto de entrenamiento de GSM8K, con K = 4 pasos de nivel inferior por cada paso meta, un paso meta cada N = 5 actualizaciones y precisión fp32 en el nivel inferior. La nomenclatura del repositorio (`m20b-case2-k4-n5-fp32`) codifica exactamente estos hiperparámetros.

El interés del artefacto es fundamentalmente de investigación: permite reproducir y auditar una variante concreta de meta-entrenamiento orientado a seguridad sobre un modelo pequeño de 1.700 millones de parámetros. No es un modelo listo para producción ni un release oficial de SmolLM2; es un checkpoint intermedio de un estudio comparativo de configuraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B) |
| Parametros totales | 1.700 millones (aproximado, segun la base SmolLM2-1.7B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye pesos fp32 y exportaciones bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (fp32 y bf16); incluye `optimizer.pt` y `state.json` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SmolLM2-1.7B, un transformer decoder-only con atención por ventanas deslizantes alternada, aunque la model card no detalla modificaciones estructurales. El entrenamiento documentado es un procedimiento de meta-aprendizaje de dos niveles: un nivel inferior que se afina sobre la primera mitad de GSM8K (case 2) durante K = 4 pasos por cada paso meta, y un nivel meta que se actualiza cada N = 5 actualizaciones del nivel inferior. El nivel inferior opera en fp32, lo que explica el tamaño del repositorio (29 GB) al incluir pesos completos y el estado del optimizador.

El brazo de entrenamiento abarca 20.000 millones de tokens y arranca desde el checkpoint meta-trunk en el paso 5.000, terminando en el paso 9.537. Se publican checkpoints finales (`step-009537`, con exportación bf16) y un intermedio (`step-007500/bf16`), junto con los logs de entrenamiento y los argumentos de ejecución. No se especifican en la información disponible la composición exacta del dataset más allá de GSM8K, ni si hubo RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Generación de texto y razonamiento básico heredados de SmolLM2-1.7B.
- Razonamiento matemático orientado a problemas de tipo GSM8K, dado el conjunto de afinamiento del nivel inferior.
- Comportamiento orientado a seguridad, objetivo declarado del meta-entrenamiento (safety meta mid-training).
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en meta-aprendizaje: reproducir el bucle de dos niveles con K = 4 y N = 5 para estudiar la dinámica de meta-actualización sobre un modelo pequeño y un presupuesto de 20.000 millones de tokens.
- Auditoría de seguridad: analizar cómo el mid-training orientado a seguridad modifica las respuestas del modelo base frente a prompts sensibles, comparando el checkpoint meta-trunk con los checkpoints finales.
- Estudio de sobreajuste a tareas específicas: evaluar el efecto de afinar el nivel inferior exclusivamente sobre la primera mitad de GSM8K y medir la transferencia o el olvido catastrófico en otras tareas.
- Reproducibilidad de experimentos: los logs y argumentos de ejecución incluidos permiten reconstruir la configuración exacta y comparar brazos alternativos de la misma familia.
- Punto de partida para ablaciones: servir como base para variantes con distintos valores de K, N o precisión del nivel inferior, midiendo el impacto en la pérdida meta.
- Docencia y divulgación: ilustrar con un artefacto real y de tamaño manejable cómo se estructura un entrenamiento meta de dos niveles y qué artefactos se publican (pesos, optimizador, estado, exportaciones bf16).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, alrededor de 7 GB solo para pesos; en bf16, unos 3,5 GB; una cuantización a 8 bits reduciría a unos 1,8 GB y a 4 bits a menos de 1 GB, aunque el repo no publica pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp32; una RTX 3060 de 12 GB o superior es suficiente para bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más para bf16 y con 12 GB o más para fp32.
- Opciones de despliegue: transformers con safetensors; conversión a GGUF para llama.cpp u Ollama; vLLM y TGI son viables tras convertir los pesos al formato esperado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| smt-m20b-case2-k4-n5-fp32 | 1.700 M (aprox.) | no disponible | no disponible | Hugging Face, 0 descargas |
| SmolLM2-1.7B | 1.700 M | 8.192 tokens (según su model card pública) | Apache 2.0 (según su model card pública) | Hugging Face, ampliamente utilizado |
| SmolLM2-1.7B-Instruct | 1.700 M | 8.192 tokens (según su model card pública) | Apache 2.0 (según su model card pública) | Hugging Face, ampliamente utilizado |
| Qwen2.5-1.5B | 1.500 M | 32.768 tokens (según su model card pública) | Apache 2.0 (según su model card pública) | Hugging Face, ampliamente utilizado |

## Limitaciones y advertencias

- Es un checkpoint experimental de investigación, no un modelo alineado ni validado para producción.
- No se especifica licencia, lo que impide confirmar si el uso comercial está permitido; debe consultarse al autor antes de cualquier despliegue.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de calidad ni de comportamiento.
- El nivel inferior se afina solo sobre la primera mitad de GSM8K, lo que puede inducir sobreajuste a esa distribución y degradar el rendimiento en otras tareas.
- No hay información sobre sesgos, tasas de alucinación ni evaluación de seguridad independiente.
- El tamaño del repositorio (29 GB) incluye el optimizador y pesos fp32, lo que complica su descarga y despliegue en entornos con recursos limitados.
- La model card no documenta idiomas soportados ni longitud de contexto efectiva; deben asumirse los del modelo base SmolLM2-1.7B, sin garantía.

## Enlaces

- Hugging Face: https://huggingface.co/bshang17/smt-m20b-case2-k4-n5-fp32
- Checkpoint meta-trunk de partida: https://huggingface.co/bshang17/smt-meta-trunk-hq_safety
- Modelo base SmolLM2-1.7B: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Paper de SmolLM2: https://arxiv.org/abs/2502.02737
