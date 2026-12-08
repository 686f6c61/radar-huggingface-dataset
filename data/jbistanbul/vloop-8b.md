# jbistanbul/VLoop-8B

## Resumen

VLoop-8B es un modelo de razonamiento sobre vídeo desarrollado por investigadores de la Universidad de Texas en Austin (Joungbin An, Mi Luo y Kristen Grauman). Se construye como un ajuste fino de Qwen3-VL-8B-Instruct y propone un paradigma alternativo al razonamiento textual o latente convencional: en lugar de "pensar más tiempo" generando cadenas de razonamiento más largas o añadiendo tokens latentes, el modelo "piensa más profundo" reciclando los estados ocultos de la pregunta y de unos pocos slots latentes a través de las capas centrales del transformer, revisando repetidamente los fotogramas ya codificados en caché.

La arquitectura combina el backbone Qwen3-VL (transformer multimodal de 8.767 millones de parámetros) con un mecanismo de bucle latente adaptativo. El vídeo se codifica una sola vez y cada iteración adicional del bucle añade solo un 1,2 % de FLOPs de inferencia. El entrenamiento emplea ALDER (Adaptive Loop-DEpth Reinforcement), una técnica de refuerzo que premia respuestas correctas en cada profundidad de razonamiento y enseña al modelo cuándo detener el bucle mediante una compuerta de parada (stop gate).

El modelo es relevante porque aborda la eficiencia del razonamiento multimodal en vídeo: ofrece mejoras de varios puntos en benchmarks de comprensión temporal sin incrementar proporcionalmente el coste computacional. Se distribuye bajo licencia Apache-2.0 y requiere el paquete específico `vloop` para ejecutar el mecanismo de bucle; cargarlo con `transformers` estándar ejecuta únicamente el backbone ajustado sin las capacidades de razonamiento iterativo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL) con bucle latente adaptativo (looped transformer) |
| Parámetros totales | 8.767.123.696 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint Qwen3-VL + `vloop.safetensors` + `vloop_config.json`) |

## Arquitectura y entrenamiento

VLoop-8B parte de Qwen3-VL-8B-Instruct, un transformer multimodal que procesa vídeo y texto. La innovación principal es el bucle latente: el vídeo se codifica una única vez y sus estados se mantienen en caché; después, los estados ocultos de la pregunta y de unos pocos slots latentes se reinyectan repetidamente a través de las capas centrales del modelo, de modo que cada iteración revisita los fotogramas ya codificados sin recomputar la torre visual. Según la model card, cada bucle adicional añade solo un 1,2 % a los FLOPs de inferencia. Una compuerta de parada (stop gate) decide cuántos bucles extra ejecutar (de 0 a 2 en la implementación publicada).

El entrenamiento utiliza ALDER (Adaptive Loop-DEpth Reinforcement), un esquema de refuerzo que recompensa respuestas correctas en cada profundidad de razonamiento y aprende cuándo detener el bucle. El checkpoint incluye la inicialización aprendida de los slots latentes y la compuerta de parada en `vloop.safetensors`. El modelo fue entrenado con 16 fotogramas, aunque en evaluación se reportan resultados también con 32 fotogramas. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Razonamiento sobre vídeo con preguntas abiertas y de opción múltiple (video question answering).
- Razonamiento latente iterativo adaptativo: el modelo decide dinámicamente cuántas iteraciones de bucle ejecutar.
- Comprensión temporal de eventos en vídeo (secuencias de acciones, relaciones causa-efecto).
- Procesamiento multimodal vídeo-texto (pipeline `video-text-to-text`).
- Salida de probabilidades de continuación de la compuerta de parada, útil para inspeccionar la profundidad de razonamiento elegida.
- Capacidades heredadas de Qwen3-VL-8B-Instruct (generación de texto, comprensión visual), aunque la model card no las detalla explícitamente para este ajuste.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Preguntas y respuestas sobre vídeo en opción múltiple: el modelo está diseñado y evaluado específicamente para este formato, devolviendo la letra de la opción elegida y el número de bucles ejecutados, lo que lo hace idóneo para benchmarks y sistemas de evaluación automática de comprensión de vídeo.
- Análisis de secuencias de acciones en vídeo: tareas como "¿qué hace la persona justo después de abrir la nevera?" se resuelven revisando los fotogramas en caché en múltiples pasadas de razonamiento, adecuado para vigilancia, robótica o análisis de comportamiento.
- Moderación y análisis de contenido audiovisual: la comprensión temporal permite detectar secuencias de eventos concretos en material grabado sin recomputar la codificación visual en cada consulta.
- Investigación en razonamiento multimodal eficiente: sirve como referencia para estudiar técnicas de bucle latente y profundidad adaptativa, dado que expone las probabilidades de la compuerta de parada y el número de bucles.
- Sistemas de asistencia sobre archivos de vídeo: al codificar el vídeo una sola vez y reutilizar la caché, resulta adecuado para responder múltiples preguntas sobre el mismo vídeo con coste incremental bajo (1,2 % de FLOPs por bucle).
- Evaluación comparativa de modelos de vídeo: integrable en pipelines de benchmarking (MVBench, TempCompass, TVBench, VideoHolmes, NExT-QA, Video-MME) mediante el paquete `vloop` y su interfaz de línea de comandos.
- Extracción de respuestas razonadas en entornos con restricciones de cómputo: la profundidad adaptativa permite limitar el coste cuando la compuerta decide que no hace falta pensar más.

## Benchmarks y rendimiento

Precisión greedy (%) reportada en el paper. VLoop-8B fue entrenado con 16 fotogramas.

| Modelo | Fotogramas | MVBench | TempCompass | TVBench | VideoHolmes | NExT-QA | Video-MME | Media |
|---|---|---|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct | 16 | 66,2 | 76,5 | 56,8 | 40,1 | 81,0 | 60,9 | 63,6 |
| VLoop-8B | 16 | 70,0 | 79,1 | 61,9 | 47,4 | 82,9 | 62,1 | 67,2 |
| VLoop-8B | 32 | 71,3 | 79,4 | 64,3 | 49,9 | 83,8 | 64,4 | 68,8 |

La evaluación emplea decodificación greedy con fotogramas muestreados uniformemente, redimensionados a un máximo de 392 × 32 × 32 píxeles. Para MVBench y TVBench se usan los índices de fotogramas oficiales de cada benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 8.767 millones de parámetros, en precisión completa (BF16) el peso ronda los 17,5 GB (tamaño del repo), por lo que se necesitan aproximadamente 18-20 GB de VRAM solo para los pesos, más memoria para la caché del vídeo y los slots latentes.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, cabría en GPUs de 24 GB o más (RTX 4090, A100 40/80 GB, H100). En GPUs consumer de 16 GB o menos requeriría cuantización, para la cual no se documentan formatos.
- Opciones de despliegue: el paquete `vloop` (`pip install -e ".[qwen3]"`), con `VLoopPipeline` y una interfaz de línea de comandos (`vloop --model ... --video ... --question ... --options ...`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI; de hecho, cargar el checkpoint con `transformers` estándar ejecuta solo el backbone sin el mecanismo de bucle.
- Latencia y throughput: no disponibles. La model card indica que cada bucle adicional añade un 1,2 % a los FLOPs de inferencia, pero no ofrece cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media en benchmarks de vídeo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VLoop-8B | 8,77 B | No disponible | 67,2 (16 fotogramas) / 68,8 (32 fotogramas) | Apache-2.0 | Hugging Face + paquete `vloop` |
| Qwen3-VL-8B-Instruct (base) | ~8 B | No disponible | 63,6 (16 fotogramas) | Apache-2.0 | Hugging Face |
| Otros modelos de razonamiento en vídeo de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa se limita al modelo base, ya que la información proporcionada no incluye resultados de otras alternativas de razonamiento en vídeo de tamaño comparable. VLoop-8B supera a su base en los seis benchmarks evaluados, con una mejora media de 3,6 puntos con 16 fotogramas y de 5,2 puntos con 32 fotogramas.

## Limitaciones y advertencias

- El checkpoint requiere el paquete `vloop` para funcionar con el mecanismo de bucle; con `transformers` estándar se ejecuta solo el backbone ajustado, sin slots latentes, bucle ni compuerta de parada, lo que degrada el rendimiento a lo esperado del modelo base.
- La compuerta de parada ejecuta como máximo 2 bucles extra en la implementación publicada, lo que acota la profundidad de razonamiento alcanzable.
- El modelo fue entrenado con 16 fotogramas; los resultados con 32 fotogramas se reportan en evaluación, pero el régimen de entrenamiento óptimo es de 16.
- No se documentan los idiomas soportados; las capacidades multilingües no están confirmadas.
- No se detalla el dataset de entrenamiento ni el proceso de ajuste, lo que dificulta evaluar sesgos conocidos.
- Riesgo de alucinación: no cuantificado en la información disponible; es un riesgo inherente a los modelos generativos multimodales.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL-8B-Instruct, también Apache-2.0 según la model card.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue publicado recientemente (diciembre de 2026), por lo que carece de validación independiente por parte de la comunidad.
- No se documentan formatos de cuantización ni soporte para frameworks de despliegue en producción como vLLM o TGI.

## Enlaces

- Hugging Face: https://huggingface.co/jbistanbul/VLoop-8B
- Paper (arXiv): https://arxiv.org/abs/2611.40542
- Página del proyecto: https://vision.cs.utexas.edu/projects/vloop
- Repositorio de código: https://github.com/jbistanbul/vloop
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
