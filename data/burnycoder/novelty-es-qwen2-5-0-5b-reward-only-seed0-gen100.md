# BurnyCoder/novelty-es-qwen2.5-0.5b-reward-only-seed0-gen100

## Resumen

Novelty ES continuation-seed0-gen100 es un ajuste fino experimental del modelo Qwen2.5-0.5B-Instruct, desarrollado por el usuario BurnyCoder y publicado en Hugging Face. No se trata de un modelo de propósito general, sino de un artefacto de investigación centrado en una única tarea de razonamiento aritmético conocida como Countdown: dado un conjunto de números y un objetivo, generar una expresión aritmética legal que alcance dicho objetivo. El modelo se entrena mediante estrategias evolutivas (evolution strategies, ES) con un mecanismo de búsqueda de novedad, comparado contra una variante de solo recompensa (reward-only).

El modelo parte de la arquitectura Qwen2 de 0,5 mil millones de parámetros (494.032.768 parámetros reales según los pesos en safetensors) y conserva la licencia Apache 2.0 del modelo base. La model card es explícita al señalar que se trata de una adaptación aritmética de solo investigación, sin evidencia de mejoras generales en lenguaje. Su relevancia es metodológica: documenta un protocolo de continuación de entrenamiento con estrategias evolutivas, con evaluación preinscrita, intervalos de confianza y auditoría científica independiente.

El resultado principal del estudio es negativo en su hipótesis direccional: la variante con novedad no superó a la de solo recompensa en este seed. Ambas variantes mejoraron sustancialmente respecto al modelo original en el conjunto de problemas frescos (7,37 % y 7,71 % de precisión greedy frente al 0,24 % del original), pero la comparación entre ambas no establece una diferencia de rendimiento, ya que el intervalo pareado incluye el cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos publicados en safetensors (FP32 segun la model card) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del checkpoint base Qwen2.5-0.5B-Instruct (revision 7ae557604adf67be50417f59c2c2f167def9a775). Sobre esa base se aplica un ajuste fino mediante estrategias evolutivas: se mantiene un archivo de candidatos, se generan poblaciones sucesivas y se seleccionan según una función de recompensa. La variante publicada aquí es la rama reward-only, que sirve como control frente a la rama con búsqueda de novedad. El entrenamiento continúa desde el checkpoint FP32 de la generación 19 de cada rama hasta un objetivo fijo de 100 generaciones, arrastrando el archivo, los generadores de números aleatorios y los calendarios globales.

La evaluación se realiza sobre un conjunto nuevo de 2048 problemas, excluyendo todas las combinaciones de números usadas anteriormente, con un conjunto de test original como evaluación secundaria. El verificador histórico acepta sintaxis restringida de expresiones Python, ya sea desnuda o dentro de un bloque de respuesta completo, e ignora prosa circundante y delimitadores no emparejados. La model card documenta una discrepancia post-hoc en el scorer: al aplicar una lectura de etiquetas balanceadas, cambian 39 recompensas de la rama de novedad y 37 de la rama de control, con una diferencia de -0,342 puntos porcentuales (intervalo pareado del 95 % de -1,025 a +0,342) y un p-valor exacto de McNemar de 0,3916. No se reportan datos sobre número total de tokens de entrenamiento ni composición del dataset más allá de los problemas de Countdown.

## Capacidades

- Generación de texto y razonamiento aritmético restringido a la tarea Countdown: producir expresiones legales que alcancen un objetivo numérico.
- Generación de expresiones en sintaxis Python restringida, aceptadas por el verificador histórico del proyecto.
- Capacidad de producir múltiples respuestas por problema (evaluación pass@8 documentada).
- No se documentan capacidades de tool calling ni function calling.
- No se documentan capacidades de agentes ni razonamiento multi-paso general.
- Capacidades multilingües no disponibles; el entrenamiento se centra en problemas aritméticos.
- No se documenta modo thinking, visión ni audio.
- El modelo base Qwen2.5-0.5B-Instruct aporta generación de texto conversacional, pero la model card advierte que no hay evidencia de mejoras generales de lenguaje tras este ajuste.

## Casos de uso

- Investigación en estrategias evolutivas para ajuste fino de LLM: el modelo sirve como artefacto reproducible para estudiar la comparación entre búsqueda de novedad y solo recompensa, con protocolo preinscrito y auditoría independiente.
- Reproducción de experimentos de Countdown: permite replicar la evaluación sobre el conjunto fresco de 2048 problemas y el conjunto original, con las métricas greedy y pass@k documentadas.
- Estudio de robustez de verificadores: la discrepancia documentada entre el scorer histórico y la lectura de etiquetas balanceadas convierte al modelo en un caso de estudio sobre cómo pequeñas decisiones de parsing afectan a las recompensas y a las conclusiones.
- Línea base para experimentos de ajuste fino con ES: al ser una rama de control (reward-only), es el punto de comparación natural para nuevas variantes con búsqueda de novedad.
- Docencia sobre metodología experimental: la model card incluye intervalos de confianza, p-valores, auditoría y limitaciones explícitas, lo que lo hace útil como ejemplo de reporting riguroso en investigación de IA.
- Análisis de diversidad de muestras: la métrica pass@8 y la evaluación de expresiones legales en problemas de tres y cuatro números permiten estudiar la diversidad de salidas del modelo.
- No se recomienda su uso en producción para atención al cliente, generación de código general ni tareas conversacionales, dado su carácter de solo investigación y su especialización aritmética.

## Benchmarks y rendimiento

Los datos publicados en la model card se refieren a precisión greedy y pass@k sobre problemas de Countdown, no a benchmarks estándar como MMLU, HumanEval o GSM8K.

| Condicion | Precision fresca greedy | Intervalo 95 % | Precision hard greedy | Pass@1 test original | Pass@8 test original | Estado |
|---|---|---|---|---|---|---|
| original | 0,24 % | 0,05 % - 0,49 % | 0,10 % | 0,12 % | 0,89 % | completo |
| main (novelty) | 7,37 % | 6,25 % - 8,50 % | 0,39 % | 2,27 % | 10,66 % | completo |
| reward_only | 7,71 % | 6,54 % - 8,89 % | 0,88 % | 2,47 % | 11,95 % | completo |

La columna hard corresponde al split de cinco números. La comparación main frente a reward_only no alcanza significación estadística en este seed: el intervalo pareado incluye el cero. La rama de novedad resolvió en solitario 21 problemas y la de control 28, con p-valor exacto de McNemar de 0,3916. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 494 millones de parámetros, en FP32 ocupa aproximadamente 2 GB de pesos; en FP16 alrededor de 1 GB; en cuantización de 8 bits en torno a 0,5 GB y en 4 bits alrededor de 0,3 GB, más overhead de activaciones y contexto.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en GPUs de gama baja e incluso en CPU para inferencia no interactiva.
- Cabe en GPU consumer: sí, en todas las GPU consumer con al menos 4 GB de VRAM, y probablemente en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), y previsiblemente llama.cpp u Ollama si se generan pesos GGUF, aunque no se documenta su disponibilidad en el repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño, se espera baja latencia en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Novelty ES continuation-seed0-gen100 | 494 M | no disponible | Ajuste fino ES para Countdown | Apache 2.0 | Hugging Face, 156 descargas |
| Qwen2.5-0.5B-Instruct (base) | 494 M | no disponible en esta ficha | Instrucción general | Apache 2.0 | Hugging Face, ampliamente disponible |
| Otras ramas del mismo proyecto (main, original) | 494 M | no disponible | Control y línea base del mismo experimento | Apache 2.0 | Hugging Face, referenciadas en la model card |

No se dispone de información sobre modelos comparables de otros autores con el mismo enfoque de estrategias evolutivas para Countdown en la información proporcionada. La comparación más directa es con el modelo base y con las otras condiciones del mismo estudio, cuyos resultados se recogen en la tabla de benchmarks.

## Limitaciones y advertencias

- Modelo de solo investigación: la model card indica explícitamente que es una adaptación aritmética sin evidencia de mejoras generales de lenguaje.
- Hipótesis direccional no soportada: la rama de novedad no superó a la de solo recompensa en este seed; el intervalo pareado incluye el cero.
- Estudio de un solo seed: no se evalúa la robustez frente a variabilidad de semilla, por lo que las conclusiones no son generalizables.
- Sesgos conocidos: no documentados en la información proporcionada; al derivar de Qwen2.5-0.5B-Instruct, puede heredar sesgos del modelo base.
- Riesgo de alucinación: alto en tareas fuera de Countdown, dado el ajuste específico y el tamaño reducido del modelo.
- Limitaciones de contexto e idioma: no disponibles; el entrenamiento se centra en problemas aritméticos y no se documentan capacidades multilingües.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor declara el modelo como de solo investigación y sin garantías de rendimiento general.
- Discrepancia de evaluación: el scorer histórico y la lectura de etiquetas balanceadas difieren; los resultados de entrenar con etiquetas balanceadas son desconocidos.
- Ejecución incompleta documentada: el intento original se interrumpió tras la generación principal 100 y la de control 31; la recuperación se registró por separado y el estado de inicialización del checkpoint de recuperación reescrito no puede verificarse.
- Métricas de tiempo: las horas de pared incluyen overhead y no son medidas de horas de cómputo de GPU; el hueco offline queda excluido de los intervalos pero forma parte del historial del intento caducado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/novelty-es-qwen2.5-0.5b-reward-only-seed0-gen100
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio del proyecto: https://github.com/BurnyCoder/evolutionary-strategies-novelty-search-llm-training
- Auditoría científica independiente: https://github.com/BurnyCoder/evolutionary-strategies-novelty-search-llm-training/blob/main/reports/reviews/scientific-audit-2026-11-26.md
- Mediciones crudas inmutables: https://huggingface.co/datasets/BurnyCoder/novelty-es-continuation-seed0-gen100-artifacts/tree/64ca85166e198f2e064f51b70f2228228d65e814
- Configuración de decodificación fijada: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/7ae557604adf67be50417f59c2c2f167def9a775/generation_config.json
- Configuración de MiniLM usada en evaluación: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/blob/1110a243fdf4706b3f48f1d95db1a4f5529b4d41/sentence_bert_config.json
- Referencia de sintaxis Python aceptada por el verificador: https://docs.python.org/3.12/reference/expressions.html
