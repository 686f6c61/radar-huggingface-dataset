# minseo25/2dsd-ouro-2.6b-thinking-dflash-drafter

## Resumen

El modelo `minseo25/2dsd-ouro-2.6b-thinking-dflash-drafter` es un drafter de decodificación especulativa (DFlash) desarrollado por Minseo Kim y colaboradores (SqueezeAILab), diseñado para acelerar la inferencia del modelo base `ByteDance/Ouro-2.6B-Thinking`, un modelo de lenguaje con arquitectura de bucles (looped language model). El drafter implementa la técnica 2DSD (Two-Dimensional Speculative Decoding), que permite proponer tokens candidatos de forma especulativa a lo largo de las distintas profundidades de bucle del modelo objetivo, manteniendo la distribución de salida del modelo original.

El modelo tiene 378.561.792 parámetros y consta de 5 capas Transformer con la misma anchura oculta que el objetivo (2048) y un tamaño de bloque k = 16. Un único drafter sirve para todas las profundidades de bucle r = 1, ..., R (con R = 4). Su relevancia radica en que logra aceleraciones de hasta 10× en tareas de código y matemáticas sobre la decodificación autoregresiva del modelo base, sin alterar las salidas greedy ni la distribución de muestreo del objetivo.

Se distribuye bajo licencia Apache 2.0, en formato safetensors, y está pensado para usarse junto con el repositorio de código 2DSD y el modelo objetivo `ByteDance/Ouro-2.6B-Thinking`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (5 capas, anchura oculta 2048, drafter de decodificación especulativa DFlash) |
| Parametros totales | 378.561.792 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones no especificadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El drafter es un Transformer de 5 capas con anchura oculta 2048 (igual que el modelo objetivo) y tamaño de bloque k = 16. Utiliza los embeddings congelados y la LM head del modelo objetivo `ByteDance/Ouro-2.6B-Thinking`, mientras que el mask embedding es aprendido. Un único drafter sirve para todas las profundidades de bucle r = 1, ..., R (R = 4).

Las entradas de contexto de bucle provienen de cinco capas del objetivo por cada bucle (índices 0-based 1, 12, 23, 34 y 45 de 48): al hacer drafting en el bucle r, el contexto combina características del bucle R de los tokens confirmados con características del bucle r de los tokens en vuelo. El entrenamiento se realizó sobre rollouts de 13K prompts durante seis épocas con tamaño de bloque 16, muestreando las profundidades de entrenamiento r en {1, 2, 3, 4} con probabilidades (0.5, 0.125, 0.125, 0.25).

## Capacidades

- Decodificación especulativa para el modelo objetivo Ouro-2.6B-Thinking, acelerando la generación de tokens sin alterar las salidas greedy ni la distribución de muestreo del objetivo.
- Soporte de verificación mediante el último bucle del modelo objetivo (2DSD verifica con el último bucle).
- Funcionamiento con decodificación greedy por defecto y opción de muestreo con `--temperature 0.6 --top-p 0.95`.
- Capacidad de servir a múltiples profundidades de bucle (r = 1 a 4) con un único conjunto de pesos.
- No es un modelo generativo autónomo: requiere el modelo objetivo y el repositorio 2DSD para funcionar.
- Capacidades multilingües, tool calling, agentes o visión: no disponibles (el drafter hereda las capacidades del modelo objetivo, pero no se documentan en esta ficha).

## Casos de uso

- Aceleración de inferencia en producción para matemáticas y razonamiento: el drafter permite generar respuestas a problemas de GSM8K, MATH-500 o AIME a velocidades de 374-432 tok/s frente a 50-65 tok/s del modelo autoregresivo, lo que reduce la latencia en servicios de resolución de problemas matemáticos.
- Generación de código de alta velocidad: en tareas HumanEval+ y MBPP+ alcanza 632-634 tok/s (aceleración de ~10×), adecuado para asistentes de código que necesitan respuestas rápidas en entornos interactivos.
- Evaluación y benchmarking de modelos de razonamiento: al mantener las salidas greedy del objetivo, permite ejecutar suites de evaluación (GPQA-Diamond, OlympiadBench) mucho más rápido sin cambiar los resultados.
- Investigación en decodificación especulativa: sirve como referencia práctica para estudiar técnicas de drafting en modelos con arquitectura de bucles, comparando DFlash con DFlash-2.
- Despliegue en entornos con GPU H100 NVL: el rendimiento medido (464,3 tok/s de media geométrica) lo hace viable para servidores de inferencia con concurrencia 1.
- Integración en pipelines de generación de código en CI/CD: la aceleración de ~10× en HumanEval+/MBPP+ permite ejecutar verificaciones de código generado en tiempos compatibles con pipelines automatizados.
- Experimentación con muestreo controlado: con `--temperature 0.6 --top-p 0.95` se puede usar en aplicaciones que requieren diversidad de respuestas manteniendo la distribución del objetivo.

## Benchmarks y rendimiento

Rendimiento de decodificación en output tok/s (aceleración frente a autoregresivo), con respuestas repetitivas filtradas. Media geométrica sobre las siete tareas. Concurrencia 1, decodificación greedy, R = 4, GPU H100 NVL.

| Tarea | Autoregresivo | 2DSD |
|---|---:|---:|
| GSM8K | 64,3 | 421,0 (6,55×) |
| MATH-500 | 60,6 | 432,2 (7,13×) |
| HumanEval+ | 63,6 | 632,9 (9,95×) |
| MBPP+ | 62,7 | 633,6 (10,10×) |
| AIME24/25 | 49,7 | 394,6 (7,94×) |
| GPQA-Diamond | 52,6 | 374,5 (7,12×) |
| OlympiadBench | 53,5 | 431,3 (8,06×) |
| Media | 57,9 | 464,3 (8,02×) |

El autoregresivo corresponde al modelo base en vLLM; 2DSD usa r1 = 1 y r2 = 2.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 0,8 GB en safetensors, pero el drafter debe ejecutarse junto al modelo objetivo Ouro-2.6B-Thinking, por lo que la VRAM total depende de este último.
- GPU recomendadas: H100 NVL (configuración usada en los benchmarks de throughput).
- Cabe en GPU consumer: no disponible (no se documenta).
- Opciones de despliegue: repositorio SqueezeAILab/2DSD mediante `scripts/generate.py` con `--model ouro-2.6b-thinking --target original --drafter-type dflash`; el modelo base autoregresivo se ejecuta en vLLM.
- Latencia y throughput estimados: 464,3 tok/s de media geométrica en H100 NVL con concurrencia 1 y decodificación greedy (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 2DSD DFlash drafter (Ouro-2.6B-Thinking) | 378.561.792 | No disponible | 464,3 tok/s media (8,02×) en H100 NVL | Apache 2.0 | Hugging Face |
| DFlash-2 drafter (Ouro-2.6B-Thinking) | No disponible | No disponible | No disponible | No disponible | Hugging Face (`minseo25/2dsd-ouro-2.6b-thinking-dflash2-drafter`) |
| Ouro-2.6B-Thinking (modelo objetivo) | 2.600.000.000 (según nombre) | No disponible | 57,9 tok/s media autoregresivo en H100 NVL | Apache 2.0 | Hugging Face (`ByteDance/Ouro-2.6B-Thinking`) |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo objetivo `ByteDance/Ouro-2.6B-Thinking` y el repositorio 2DSD para funcionar.
- Hereda los sesgos y riesgos de alucinación del modelo objetivo, ya que está entrenado para replicar sus predicciones.
- La longitud de contexto, los idiomas soportados y las cuantizaciones disponibles no están documentados.
- El rendimiento medido se limita a concurrencia 1 y decodificación greedy en H100 NVL; no se documentan resultados con mayor concurrencia ni en otras GPU.
- Licencia Apache 2.0: permite uso comercial, pero al derivar del modelo objetivo e incluir una copia de su LM head, deben respetarse también las condiciones de la licencia del modelo base.
- Los benchmarks filtran respuestas repetitivas, lo que puede no reflejar el comportamiento en casos con generaciones repetitivas.
- El modelo tiene 99 descargas y 0 likes en el Hub, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/minseo25/2dsd-ouro-2.6b-thinking-dflash-drafter
- Modelo base: https://huggingface.co/ByteDance/Ouro-2.6B-Thinking
- Drafter DFlash-2: https://huggingface.co/minseo25/2dsd-ouro-2.6b-thinking-dflash2-drafter
- Repositorio de código: https://github.com/SqueezeAILab/2DSD
- Paper: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
