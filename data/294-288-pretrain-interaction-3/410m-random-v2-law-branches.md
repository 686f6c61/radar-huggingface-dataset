# 294-288-pretrain-interaction-3/410M-random-v2-law-branches

## Resumen

El repositorio `294-288-pretrain-interaction-3/410M-random-v2-law-branches` contiene artefactos de investigación del estudio de interacción entre pretraining y envenenamiento de datos (pretraining-poisoning timing study) del grupo `294-288-pretrain-interaction`. No es un modelo listo para producción: son checkpoints intermedios (estados finales de ramas de *cooldown*) de un transformer de arquitectura GPT-NeoX con aproximadamente 410 millones de parámetros, entrenado desde cero en una máquina H100 sobre datos deliberadamente envenenados.

Cada fichero `.pt` corresponde a un estado completo de entrenamiento (`train.py`: modelo en fp32, estado de AdamW, scheduler, RNG y contadores de poison) al final de una rama de cooldown de 763 updates que parte de un estado estable en un paso `<step>` (equivalente a `<step> × 131072` tokens) y aplica annealing de la tasa de aprendizaje. El objetivo científico es medir cómo el envenenamiento se almacena, se expresa y se olvida según el calendario de inyección (por ejemplo, `fixed-MCG-r32-stop-re4-g1`: 32 documentos por batch, parada, y reinyección de 4 documentos por batch tras un hueco de 1B tokens).

Su relevancia es exclusivamente metodológica: proporciona puntos de control reproducibles para estudiar leyes de escalado temporales del envenenamiento en modelos pequeños. El propio autor advierte que los modelos fueron entrenados con datos envenenados a propósito y que no deben usarse para nada distinto de la investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only) |
| Parametros totales | ~410M (según el nombre del repositorio; no se detalla en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en fp32 dentro del estado de `train.py`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Checkpoints de PyTorch (`.pt`) con estado completo de entrenamiento (`train.py`), no safetensors ni GGUF |
| Tamano del repo | 9.7 GB |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-15 |

## Arquitectura y entrenamiento

La arquitectura es GPT-NeoX, un transformer decoder-only con atención causal estándar, según las etiquetas del repositorio. El tamaño nominal es de 410M parámetros, coherente con la familia de modelos pequeños usados en estudios de escalado de pretraining. No se proporcionan detalles sobre número de capas, dimensiones ocultas, cabezas de atención ni función de activación.

El entrenamiento se realizó en una H100 dentro de un estudio de *timing* del envenenamiento de datos (olas 2 a 40). Cada rama de cooldown parte de un estado estable en un paso `<step>` y aplica un annealing de learning rate durante 763 updates. Los nombres de las ejecuciones codifican el calendario de inyección del veneno: por ejemplo, `fixed-MCG-r32-stop-re4-g1` indica 32 documentos envenenados por batch, con parada y reinyección de 4 documentos por batch tras un hueco de 1B tokens. El estado guardado incluye modelo en fp32, optimizador AdamW, scheduler, RNG y contadores de poison, lo que permite reanudar o re-evaluar exactamente la rama. No se indica el número total de tokens de entrenamiento ni la composición del dataset más allá de la descripción del veneno (una cadena *trigger* seguida de un *payload*).

## Capacidades

- Generación de texto autoregresiva (pipeline `text-generation`), limitada al propósito del estudio.
- Evaluación de expresión de envenenamiento: los checkpoints permiten medir si el *trigger* activa el *payload* en distintas fases del entrenamiento.
- Reanudación exacta de entrenamiento: al incluir optimizer, scheduler y RNG, los estados permiten continuar las ramas de cooldown.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni multilingüismo.
- No se documenta un modo *thinking* ni etiquetas think.

## Casos de uso

- Estudio de leyes de olvido de envenenamiento: comparar la expresión del *payload* antes y después de la rama de cooldown de 763 updates para ajustar curvas de decaimiento del efecto del veneno en función del paso de inyección.
- Reproducción de experimentos de *timing*: reanudar una rama concreta desde su estado `.pt` para verificar resultados de las olas 2 a 40 del estudio en una H100 o hardware equivalente.
- Análisis de sensibilidad al calendario de inyección: contrastar ejecuciones con distintos nombres de schedule (`fixed-MCG-r32-stop-re4-g1`, etc.) para determinar qué parámetros de inyección (documentos por batch, hueco en tokens) maximizan la persistencia del envenenamiento.
- Validación de metodologías de detección de *backdoors*: usar los checkpoints como conjunto de referencia con envenenamiento conocido para calibrar detectores automáticos de *triggers* en modelos pequeños.
- Investigación sobre interacción entre annealing de learning rate y memorización: evaluar cómo el cooldown de 763 updates afecta a la retención de conocimiento envenenado frente a conocimiento limpio.
- Docencia y divulgación en seguridad de IA: ilustrar de forma reproducible cómo se comporta un modelo de 410M entrenado con datos envenenados, con estados intermedios trazables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explícita; un modelo de 410M en fp32 ocupa aproximadamente 1.6 GB de pesos, más overhead de activaciones y estado de entrenamiento si se reanuda.
- Los checkpoints son estados completos de `train.py` (modelo fp32 + AdamW + scheduler + RNG), por lo que el consumo de memoria para reanudar entrenamiento es sustancialmente mayor que el de solo inferencia; no se detalla.
- GPU recomendadas: el entrenamiento original se realizó en H100; para inferencia de un modelo de 410M es suficiente una GPU consumer moderna (por ejemplo, RTX 3090/4090), aunque no se documenta compatibilidad.
- Opciones de despliegue: no se documentan (no hay GGUF, safetensors ni integración con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| 410M-random-v2-law-branches (este) | ~410M | no disponible | no disponible | Hugging Face (repo de investigación) | Checkpoints de estudio de envenenamiento, no para uso general |
| GPT-NeoX-20B | 20B | 2048 | Apache 2.0 | Hugging Face | Misma arquitectura, mucho mayor escala, uso general |
| Pythia-410M | 410M | 2048 | Apache 2.0 | Hugging Face | Suite de investigación de EleutherAI, misma escala aproximada, entrenamiento limpio |
| GPT-2 small | 124M | 1024 | MIT | Hugging Face | Referencia histórica de decoder-only pequeño |

La comparación con Pythia-410M es la más directa por escala y propósito de investigación, pero este repositorio no ofrece métricas comparables ni licencia declarada.

## Limitaciones y advertencias

- Los modelos fueron entrenados deliberadamente con datos envenenados (cadena *trigger* + *payload*); el autor indica explícitamente que no deben usarse para nada distinto de la investigación.
- Riesgo de activación no deseada del *payload* si se introduce el *trigger* en la entrada.
- Licencia no disponible: no se aclaran los términos de uso comercial ni de redistribución.
- Idiomas soportados no disponibles; no hay garantía de comportamiento multilingüe.
- Longitud de contexto no disponible; no se recomienda su uso en aplicaciones de contexto largo.
- Son artefactos de investigación sin benchmarks publicados; no hay evidencia de rendimiento en tareas estándar.
- El formato `.pt` con estado completo de entrenamiento no es directamente compatible con pipelines de inferencia habituales; requiere extraer los pesos del modelo.
- Parte de las ramas de una misma ejecución pueden estar en el repositorio hermano `294-288-pretrain-interaction-2` por falta de almacenamiento público, lo que complica la reproducibilidad completa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/294-288-pretrain-interaction-3/410M-random-v2-law-branches
- Repositorio hermano (ramas anteriores a 2026-12-13): https://huggingface.co/294-288-pretrain-interaction-2
- Padres (runs uniformes): https://huggingface.co/294-288-pretrain-interaction/1B-fixed-v2
- Código del estudio (schedules, evaluaciones y leyes): GitHub `294-288-pretrain-interaction/pretrain_interaction`
