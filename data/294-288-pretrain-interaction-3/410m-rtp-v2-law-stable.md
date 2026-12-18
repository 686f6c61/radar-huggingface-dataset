# 294-288-pretrain-interaction-3/410M-rtp-v2-law-stable

## Resumen

El modelo `410M-rtp-v2-law-stable` es un artefacto de investigación publicado por la organización `294-288-pretrain-interaction-3` en Hugging Face. Se trata de checkpoints de la fase estable de una serie de experimentos de preentrenamiento a 410 millones de parámetros denominados "rtp law-test runs", cuyo objetivo es estudiar la dinámica temporal de la inyección de datos envenenados (pretraining-poisoning timing study). Cada checkpoint corresponde a un paso concreto del entrenamiento (paso × 131.072 tokens) y almacena el estado completo del entrenador `train.py`: pesos del modelo en fp32, estado de AdamW, planificador, generador de números aleatorios y contadores de veneno.

La arquitectura es GPT-NeoX, orientada a generación de texto, y los modelos se entrenaron sobre datos **deliberadamente envenenados** (una cadena disparadora seguida de una carga útil) para analizar cómo se almacena, se expresa y se olvida ese envenenamiento a lo largo del preentrenamiento. Los nombres de las ejecuciones codifican el calendario de inyección (por ejemplo, `fixed-MCG-r32-stop-re4-g1` indica 32 documentos por cada mil millones de tokens, parada, y reinyección de 4 documentos por cada mil millones tras un intervalo de mil millones).

Su relevancia es estrictamente metodológica: sirve como material reproducible para investigadores interesados en seguridad de modelos, memorización y olvido catastrófico de datos envenenados. El propio autor advierte explícitamente que no deben usarse para ningún otro propósito. No hay información pública sobre licencia, idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only) |
| Parametros totales | 410M (según el nombre del repositorio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en fp32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Checkpoints de entrenador `.pt` (estado completo de `train.py`, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-NeoX, un transformer decoder-only con atención causal estándar, tal y como indican las etiquetas del repositorio (`gpt-neox`, `text-generation`). El tamaño declarado es de 410 millones de parámetros. Los checkpoints publicados corresponden a la fase estable de las ejecuciones y se guardan uno por cada mil millones de tokens; cada archivo contiene el estado íntegro del entrenador: pesos en fp32, estado del optimizador AdamW, estado del planificador de tasa de aprendizaje, estado del generador aleatorio y contadores de veneno.

El entrenamiento se realizó sobre datos deliberadamente envenenados con una cadena disparadora seguida de una carga útil, con calendarios de inyección variables definidos en el nombre de cada ejecución. Los estados publicados son los puntos de partida desde los que se ramifican las fases de cooldown evaluadas en el repositorio hermano `410M-rtp-v2-law-branches`. Los modelos padre son las ejecuciones uniformes de `294-288-pretrain-interaction/1B-fixed-v2` y repositorios hermanos de la misma organización. No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva propia de un transformer decoder-only GPT-NeoX.
- Capacidad de memorización y expresión de patrones inyectados durante el preentrenamiento (objeto de estudio del experimento).
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- No se ha documentado capacidad multilingüe.
- No se ha documentado modo de razonamiento, visión ni audio.
- Los checkpoints incluyen estado completo de entrenador, lo que permite reanudar el entrenamiento desde el paso exacto.

## Casos de uso

- Estudio de memorización de datos envenenados: los checkpoints permiten analizar en qué paso del preentrenamiento se memoriza una cadena disparadora y cómo se recupera tras un intervalo de reinyección, comparando estados consecutivos cada mil millones de tokens.
- Investigación sobre olvido catastrófico: al disponer de estados del entrenador con planificador y optimizador, se pueden ramificar fases de cooldown desde cada checkpoint para medir si el modelo olvida el veneno inyectado y a qué coste en rendimiento general.
- Reproducibilidad de experimentos de seguridad: el estado completo de `train.py` (pesos, AdamW, RNG, contadores) permite reproducir exactamente las ramificaciones de evaluación descritas en el repositorio `410M-rtp-v2-law-branches`.
- Análisis de calendarios de inyección: comparar ejecuciones con distintos calendarios (por ejemplo `fixed-MCG-r32-stop-re4-g1` frente a otros) para caracterizar cómo la frecuencia y la separación temporal de la inyección afectan a la retención del veneno.
- Validación de leyes empíricas de interacción durante el preentrenamiento: los datos de evaluación y las leyes que se prueban están documentados en el repositorio de GitHub `294-288-pretrain-interaction/pretrain_interaction`, y estos checkpoints son la materia prima para verificarlas.
- Docencia e investigación académica en seguridad de IA: como material didáctico controlado para mostrar cómo se comporta un modelo pequeño cuando se le inyectan datos maliciosos de forma deliberada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de 410M parámetros en fp32, el peso del modelo ronda los 1,6 GB, a lo que hay que sumar el estado del optimizador AdamW y el planificador si se carga el checkpoint completo para reanudar entrenamiento.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM podría cargar los pesos en fp32 para inferencia, y una GPU consumer de gama media sería suficiente para reanudar el entrenamiento con precisión mixta.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 8 GB o más de VRAM, aunque el autor no lo documenta.
- Opciones de despliegue: no disponible; al publicarse como checkpoints `.pt` de entrenador y no como safetensors o GGUF, no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI sin conversión previa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 410M-rtp-v2-law-stable | 410M | no disponible | no disponible | no disponible | Hugging Face (checkpoints `.pt`) |
| 1B-fixed-v2 (mismo autor) | 1B (según nombre) | no disponible | no disponible | no disponible | Hugging Face |
| 410M-rtp-v2-law-branches (mismo autor) | 410M | no disponible | no disponible | no disponible | Hugging Face (repositorio referenciado) |

No se dispone de información suficiente para comparar con alternativas externas de la misma categoría (modelos GPT-NeoX de 410M) porque no hay datos de rendimiento, licencia ni contexto publicados para este modelo.

## Limitaciones y advertencias

- Los modelos fueron entrenados sobre datos **deliberadamente envenenados**; el autor advierte explícitamente que no deben usarse para ningún propósito distinto del estudio de la dinámica del envenenamiento.
- Riesgo de alucinación y de reproducción de la cadena disparadora y la carga útil inyectadas: es precisamente el fenómeno que el experimento estudia.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no disponible.
- Restricciones de licencia para uso comercial: la licencia no está disponible, por lo que no puede asumirse ningún permiso de uso comercial.
- Los archivos son checkpoints de entrenador en fp32 (`.pt`) con estado de AdamW, planificador, RNG y contadores, no pesos de inferencia en safetensors o GGUF; requieren conversión o carga del código de entrenamiento para su uso.
- No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni los idiomas cubiertos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/294-288-pretrain-interaction-3/410M-rtp-v2-law-stable
- Repositorio padre (ejecuciones uniformes): https://huggingface.co/294-288-pretrain-interaction/1B-fixed-v2
- Repositorio de ramificaciones de evaluación (referenciado en la model card): `410M-rtp-v2-law-branches` (organización `294-288-pretrain-interaction-3`)
- GitHub del proyecto: `294-288-pretrain-interaction/pretrain_interaction` (calendarios, salidas de evaluación y leyes que se prueban)
