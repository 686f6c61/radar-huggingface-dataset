# BurnyCoder/novelty-es-qwen2.5-0.5b-main-seed0

## Resumen

Novelty ES pilot (main, seed 0) es un checkpoint experimental de Qwen2.5-0.5B-Instruct afinado mediante estrategias evolutivas (evolution strategies, ES) con una señal de novedad basada en vecinos más cercanos en el espacio de embeddings, condicionada a la corrección de la respuesta. Lo publica Libor "Burny" Burian (Hypercurious Lab) como parte de un estudio piloto sobre si añadir un término de novedad a la recompensa de ES mejora el rendimiento en tareas de razonamiento aritmético tipo Countdown.

El modelo no es un asistente de propósito general mejorado: es un artefacto de investigación con un objetivo acotado (resolver problemas Countdown generando expresiones aritméticas válidas). Su relevancia es metodológica: documenta de forma inusualmente transparente un resultado negativo (la hipótesis direccional no se sostiene con esta semilla) y publica auditorías independientes, mediciones crudas y análisis post-hoc del tamaño del efecto.

Arquitectura transformer decoder-only de Qwen2.5 con 494.032.768 parámetros totales, contexto heredado de la familia Qwen2.5 (no especificado en la información disponible para este checkpoint), licencia Apache 2.0 y pesos en safetensors. Las cifras absolutas de precisión son muy bajas (en torno al 1 % en el conjunto de test), por lo que debe evaluarse como experimento reproducible y no como modelo desplegable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajustado con evolution strategies |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos safetensors en el repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only denso con atención de causal estándar. El ajuste no usa descenso de gradiente clásico ni RLHF/DPO: emplea estrategias evolutivas a escala (referencia ES at Scale) sobre los coeficientes del modelo, con poblaciones de perturbaciones y z-scoring de la recompensa de tarea. La variante `main` añade, tras ese z-scoring, un término de novedad de vecino más cercano en embeddings (ExTra) con coeficiente γ = 1,0, activado solo cuando la respuesta es correcta (correctness-gated).

El entrenamiento se ejecutó durante 19 generaciones con semillas de perturbación idénticas entre el brazo `main` y el brazo de control `reward_only`. La comprobación de dosis post-hoc indica que el término de novedad aportó de media solo el 0,18 % de la norma de cada vector de coeficientes aplicado (máximo 1,16 %), con un bonus máximo por candidato de 0,0625 en unidades de z-score. Los coeficientes de ambos brazos empiezan a divergir en la generación 2 y presentan un coseno de 0,86 en la generación 19 (0,92 en el desplazamiento acumulado); la norma directa de la novedad es el 1,0 % de la norma de la diferencia de coeficientes entre brazos. La tarea de entrenamiento es Countdown: construir una expresión aritmética con un conjunto de números que alcance un objetivo, validada con un verificador de sintaxis de expresiones Python.

## Capacidades

- Generación de texto conversacional heredada del modelo base Qwen2.5-0.5B-Instruct.
- Resolución de problemas Countdown: producir expresiones aritméticas con los números dados y un objetivo.
- Formato de respuesta corta aprendido durante el ajuste (el modelo original a menudo agotaba el límite de tokens; los brazos entrenados no lo hicieron en ninguna de las 2048 respuestas de test).
- Generación de expresiones legales en problemas de tres y cuatro números con mayor frecuencia que el modelo original.
- No hay evidencia de soporte de tool calling, function calling, agentes o razonamiento multi-paso más allá de lo heredado del base.
- Capacidades multilingües: no documentadas para este checkpoint.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Reproducción de experimentos de ES sobre LLM: el checkpoint sirve como artefacto de referencia para replicar el pipeline de estrategias evolutivas con y sin término de novedad, junto con las mediciones crudas publicadas.
- Estudio de señales de novedad en optimización evolutiva: permite analizar cómo un bonus de novedad de pequeño tamaño afecta a la trayectoria de coeficientes y a la varianza de las perturbaciones.
- Evaluación de verificadores de expresiones aritméticas: los conjuntos de respuestas guardadas (legales, ilegales, correctas) son útiles para probar parsers y verificadores de sintaxis Python restringida.
- Investigación sobre formato de respuesta: el contraste entre el modelo original (529 de 2048 respuestas alcanzando el límite de tokens) y los afinados (0) permite estudiar cómo el ajuste cambia la distribución de longitudes.
- Docencia y divulgación sobre resultados negativos: el modelo ilustra por qué un único par de semillas no basta para establecer un efecto y cómo se documenta una auditoría científica.
- Análisis de robustez por dificultad: el deterioro en los problemas de cinco números (0,00 % en `main`, 0,10 % en `reward_only`, frente a 0,10 % del original) sirve para estudiar transferencia de validez entre niveles de dificultad.
- No es adecuado como asistente de propósito general, atención al cliente ni generación de código en producción.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre la tarea Countdown (una respuesta greedy por problema; "hard" es el split de cinco números; pass@k sobre el subconjunto fijo original de test):

| Condicion | Precision test greedy | Intervalo 95 % | Precision hard greedy | pass@1 original-test | pass@8 original-test |
|---|---|---|---|---|---|
| original | 0,29 % | 0,10 % - 0,54 % | 0,10 % | 0,12 % | 0,89 % |
| main (este checkpoint) | 1,12 % | 0,68 % - 1,61 % | 0,00 % | 0,27 % | 2,06 % |
| reward_only (control) | 1,12 % | 0,68 % - 1,61 % | 0,10 % | 0,22 % | 1,67 % |

Datos adicionales del análisis post-hoc:

| Metrica | Valor |
|---|---|
| Problemas con solucion solo-resta (busqueda exhaustiva) | 714 de 2048 |
| Precision en esos problemas (main / control) | 0,28 % / 0,28 % |
| Precision en el resto (main / control) | 1,57 % / 1,57 % |
| Respuestas que alcanzan el limite de tokens (original / main / control) | 529 / 0 / 0 de 2048 |
| Diferencia de etiquetas balanceadas en salidas finales | +0,000 pp (IC 95 % -0,244 a +0,244) |
| McNemar exacto bilateral post-hoc | p = 1 |

La comparación `main` frente a `reward_only` no muestra ventaja de la novedad en esta semilla; el intervalo emparejado incluye cero.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16/bfloat16 (494 M de parámetros); en torno a 0,5 GB en cuantización de 8 bits y 0,25-0,3 GB en 4 bits, más overhead de activaciones y caché KV.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; A100/H100 no son necesarias.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama previa conversión a GGUF (no se distribuye GGUF en el repo).
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota: el checkpoint está pensado para evaluación offline; el uso de `repetition_penalty = 1.1` está fijado en la configuración de decodificación heredada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Novelty ES pilot main (este) | 494 M | No disponible | ES con novedad sobre Countdown | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 494 M | 32 768 tokens (familia Qwen2.5) | SFT/RLHF generalista | Apache 2.0 | Hugging Face, ampliamente desplegado |
| Brazo control `reward_only` del mismo estudio | 494 M | No disponible | ES sin término de novedad | Apache 2.0 | Repo de artefactos del autor |
| Qwen2.5-1.5B-Instruct | 1 540 M | 32 768 tokens (familia Qwen2.5) | SFT/RLHF generalista | Apache 2.0 | Hugging Face |

La comparación relevante es interna al estudio: `main` frente a `reward_only` frente al original. Frente a modelos generalistas del mismo tamaño, este checkpoint pierde capacidades conversacionales y no está optimizado para instrucciones fuera de Countdown.

## Limitaciones y advertencias

- Resultado negativo: la hipótesis de mejora direccional por novedad no se sostiene en esta semilla; el intervalo emparejado incluye cero y no se establece diferencia de rendimiento.
- Un solo par de semillas: no permite distinguir un efecto sistemático de la variabilidad de trayectoria específica de la semilla.
- Precisión absoluta muy baja (1,12 % en test, 0,00 % en el split difícil), insuficiente para cualquier uso práctico.
- El término de novedad aplicado es minúsculo (0,18 % de la norma de media), lo que limita la potencia del test.
- Deterioro de validez en problemas de cinco números respecto al modelo original: la mejora de validez no se transfiere de forma uniforme.
- La comparación con el original mezcla ganancias aritméticas con aprendizaje del formato de respuesta corta.
- El verificador histórico acepta sintaxis de expresiones Python restringida y puede ignorar prosa circundante y delimitadores no emparejados; los resultados dependen de ese verificador.
- El scorer histórico aceptó un bloque de respuesta completo aun con un delimitador extra; aplicar la lectura de etiquetas balanceadas cambia 9 recompensas del brazo de novedad y 11 del control en las generaciones 1-19.
- El truncado de MiniLM a 256 tokens WordPiece afecta al cálculo de novedad sobre respuestas largas.
- La incertidumbre de los problemas está condicionada a una semilla de entrenamiento y excluye la variabilidad entre semillas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es apto para producción por su rendimiento y su naturaleza experimental.
- Sesgos conocidos: no documentados en la información disponible; hereda los del modelo base Qwen2.5-0.5B-Instruct.
- Riesgo de alucinación: alto en cualquier tarea fuera de Countdown, dado el ajuste estrecho y el tamaño reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/novelty-es-qwen2.5-0.5b-main-seed0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Configuración de decodificación fijada del base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/7ae557604adf67be50417f59c2c2f167def9a775/generation_config.json
- Medidas crudas inmutables: https://huggingface.co/datasets/BurnyCoder/novelty-es-pilot-artifacts/tree/949e2dcb385bc2b7088c40444ef879b76596317d
- Repositorio del proyecto: https://github.com/BurnyCoder/evolutionary-strategies-novelty-search-llm-training
- Auditoría científica independiente (2026-11-26): https://github.com/BurnyCoder/evolutionary-strategies-novelty-search-llm-training/blob/main/reports/reviews/scientific-audit-2026-11-26.md
- Revisión independiente (2026-12-05): https://github.com/BurnyCoder/evolutionary-strategies-novelty-search-llm-training/blob/main/reports/reviews/neurips-review-2026-12-05.md
- Auditoría independiente en CPU (2026-12-06): https://github.com/BurnyCoder/evolutionary-strategies-novelty-search-llm-training/blob/main/reports/reviews/independent-audit-2026-12-06.md
- Paper ExTra: https://arxiv.org/abs/2606.24994
- Paper ES at Scale: https://arxiv.org/abs/2509.24372
- Paper pass@k (Chen et al., 2021): https://arxiv.org/abs/2107.03374
- Referencia adicional citada en los tags: https://arxiv.org/abs/2608.12679
- Modelo de embeddings MiniLM: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Sintaxis de expresiones Python: https://docs.python.org/3.12/reference/expressions.html
