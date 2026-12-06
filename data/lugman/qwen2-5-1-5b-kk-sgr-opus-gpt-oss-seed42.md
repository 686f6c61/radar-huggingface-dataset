# lugman/Qwen2.5-1.5B-KK-SGR-Opus-GPT-OSS-Seed42

## Resumen

Qwen2.5-1.5B-KK-SGR-Opus-GPT-OSS-Seed42 es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario lugman. El objetivo del entrenamiento es especializar al modelo en la resolución de acertijos lógicos del tipo "caballeros y bribones" (Knights and Knaves), donde cada personaje miente siempre o dice siempre la verdad. Para ello se generaron 3.000 acertijos de entre 3 y 5 personas cuyas soluciones docentes fueron reescritas por gpt-oss-120b siguiendo una instrucción afinada por Claude Opus 5.5 mediante una técnica denominada Surprisal-Guided Rewriting (SGR).

La técnica SGR busca acercar las reescrituras al estilo que el propio modelo estudiante (Qwen2.5-1.5B) produciría, de modo que el material de entrenamiento resulte más asimilable para un modelo pequeño. El resultado es un modelo de 1.543.714.304 parámetros con licencia Apache 2.0, pensado para experimentación académica en razonamiento lógico más que para uso generalista en producción.

Por su tamaño reducido y su especialización estrecha, este modelo es relevante como caso de estudio de destilación y reescritura guiada por sorpresa aplicada a modelos pequeños, y como referencia para quienes investigan el razonamiento simbólico en modelos de menos de 2.000 millones de parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parámetros totales | 1.543.714.304 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de la familia Qwen2 con aproximadamente 1.540 millones de parámetros. Sobre esa base se realizó un ajuste fino supervisado empleando 3.000 acertijos de Knights and Knaves de 3 a 5 personas. Las soluciones docentes fueron generadas originalmente por gpt-oss-120b y posteriormente reescritas bajo una instrucción afinada por Claude Opus 5.5 aplicando Surprisal-Guided Rewriting (SGR), una técnica que modifica las reescrituras para reducir la perplejidad que el modelo estudiante experimentaría ante ellas, acercándolas a su distribución natural de salida.

El entrenamiento se ejecutó durante tres épocas con semilla 42. El repositorio incluye ramas `epoch-1` y `epoch-2` con los pesos tras la primera y la segunda época, además de los pesos finales. El conjunto de datos empleado es `lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites`, configuración `sgr-no-exemplars`, es decir, sin ejemplos demostrativos en el prompt de reescritura. No se documentan en la información disponible detalles sobre el número total de tokens de entrenamiento, la composición completa del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional, heredada de Qwen2.5-1.5B-Instruct.
- Resolución de acertijos lógicos de Knights and Knaves con 3 a 5 personas, tarea para la que fue específicamente afinado.
- Razonamiento matemático básico, evaluado mediante MATH.
- Seguimiento de instrucciones, evaluado mediante IFEval.
- Razonamiento científico de nivel escolar, evaluado mediante ARC-Challenge.
- Generación de código Python, evaluado mediante MBPP.
- Capacidades multilingües limitadas al inglés según la model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Investigación en destilación de razonamiento: el modelo sirve como banco de pruebas para medir cuánto de la capacidad de un profesor grande (gpt-oss-120b) se transfiere a un estudiante de 1.500 millones de parámetros mediante reescritura guiada por sorpresa.
- Evaluación de técnicas SGR: permite comparar el rendimiento en Knights and Knaves frente a un ajuste fino con las soluciones docentes originales sin reescribir, aislando el efecto de la reescritura.
- Generación de datos sintéticos para acertijos lógicos: el modelo puede producir variantes de problemas de caballeros y bribones que luego se filtran y se usan para entrenar modelos mayores.
- Docencia y divulgación: útil para demostrar en entornos educativos cómo un modelo pequeño especializado resuelve problemas de lógica proposicional con personajes que mienten o dicen la verdad.
- Análisis de generalización fuera de distribución: los resultados en el tramo de 6 a 8 personas (31,9 %) frente al de 3 a 5 (69,7 %) permiten estudiar la degradación del razonamiento al aumentar la complejidad del problema.
- Pruebas de infraestructura de inferencia: al ocupar poco más de 1.500 millones de parámetros, es adecuado para validar pipelines de despliegue con transformers o text-generation-inference antes de escalar a modelos mayores.
- Reproducibilidad de experimentos: la semilla 42 y las ramas por época permiten replicar curvas de aprendizaje y comparar el efecto del número de épocas en tareas de razonamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card, media de tres ejecuciones de evaluación, en porcentaje.

| Benchmark | Métrica | Resultado |
|---|---|---|
| Knights and Knaves, 3-5 personas | precisión | 69,7 |
| Knights and Knaves, 6-8 personas | precisión | 31,9 |
| MATH | precisión | 32,9 |
| IFEval | precisión | 34,9 |
| ARC-Challenge | precisión | 63,3 |
| MBPP | pass rate | 40,7 |

No se proporcionan resultados del modelo base Qwen2.5-1.5B-Instruct en los mismos benchmarks dentro de la información disponible, por lo que no es posible cuantificar la mejora atribuible al ajuste fino.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 3,1 GB solo para pesos, más memoria para el contexto y las activaciones; en la práctica, entre 4 y 6 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,6 GB para pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 0,8 GB para pesos.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente en fp16; para cuantizaciones de 4 bits basta con 4 GB.
- GPU de datacenter: A100, H100 y L40S sobredimensionadas para este modelo, útiles solo en escenarios de alto throughput por lotes.
- Despliegue: compatible con transformers, text-generation-inference (el repo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`), y previsiblemente con vLLM, llama.cpp y Ollama si se generan pesos GGUF, aunque la información disponible no confirma conversiones publicadas.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-KK-SGR-Opus-GPT-OSS-Seed42 | 1.543.714.304 | no disponible | Knights and Knaves (3-5 personas) | apache-2.0 | Hugging Face, 150 descargas |
| Qwen/Qwen2.5-1.5B-Instruct | ~1.540 millones | no disponible en esta ficha | Uso generalista, instrucciones | apache-2.0 | Hugging Face, ampliamente distribuido |
| Qwen/Qwen2.5-1.5B | ~1.540 millones | no disponible en esta ficha | Modelo base preentrenado | apache-2.0 | Hugging Face |

La comparación con otros fine-tunes especializados en Knights and Knaves no está disponible en la información proporcionada. Frente a su modelo base, la diferencia principal es la especialización en una tarea concreta y la consiguiente pérdida esperable de generalidad en otras tareas, aunque no se aportan cifras del base para verificarlo.

## Limitaciones y advertencias

- Especialización muy estrecha: el ajuste fino se limita a 3.000 acertijos de Knights and Knaves de 3 a 5 personas, por lo que el rendimiento cae notablemente en problemas de 6 a 8 personas (31,9 % frente a 69,7 %).
- Riesgo de sobreajuste al formato de los datos de entrenamiento: las respuestas pueden imitar el estilo de las reescrituras SGR y fallar ante enunciados con estructura distinta.
- Idiomas: la model card declara únicamente inglés; no hay evidencia de soporte en castellano ni en otros idiomas.
- Riesgo de alucinación: como todo modelo generativo de 1.500 millones de parámetros, puede producir cadenas de razonamiento plausibles pero incorrectas, especialmente en problemas con muchas personas o restricciones.
- Rendimiento moderado en tareas generales: MATH (32,9 %), IFEval (34,9 %) y MBPP (40,7 %) indican que no es adecuado como asistente generalista ni como generador de código en producción.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías sobre el comportamiento del modelo ni sobre la procedencia de los datos de entrenamiento más allá de lo declarado.
- Trazabilidad limitada: con 0 likes y 150 descargas, el modelo carece de validación comunitaria independiente; los benchmarks son autoinformados y no han sido replicados externamente.
- Fecha de creación registrada como 2026-12-03, posterior a la mayoría de los modelos de referencia citados; conviene verificar la integridad del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-SGR-Opus-GPT-OSS-Seed42
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paper o blog sobre Surprisal-Guided Rewriting: no disponible en la información proporcionada.
- Repositorio de código: no disponible en la información proporcionada.
- Demo: no disponible en la información proporcionada.
