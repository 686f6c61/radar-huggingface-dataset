# 294-288-pretrain-interaction-3/410M-random-v2-law-stable

## Resumen

`410M-random-v2-law-stable` es un artefacto de investigación publicado por la organización `294-288-pretrain-interaction-3` en Hugging Face. Se trata de checkpoints de fase estable de una serie de experimentos de preentrenamiento de un modelo de 410 millones de parámetros con arquitectura GPT-NeoX, entrenado sobre datos deliberadamente envenenados para estudiar cómo se almacena, se expresa y se olvida una inyección en el corpus. El objetivo del proyecto es medir la interacción entre la dosis de envenenamiento y el momento de la inyección durante el preentrenamiento (un estudio de *pretraining-poisoning timing*).

Cada fichero corresponde al estado completo del entrenador (`train.py`): modelo en fp32, estado de AdamW, planificador, generador de números aleatorios y contadores de veneno, guardado en el paso indicado (paso × 131 072 tokens). Las ramas de *cooldown* sobre las que se evaluó cada lectura parten de estos estados, alojadas en el repositorio `410M-random-v2-law-branches`.

No es un modelo destinado a uso general: la propia model card advierte de que los modelos se entrenaron con datos envenenados de forma intencionada (una cadena disparadora seguida de una carga útil) y pide explícitamente no usarlos para ningún otro fin. Su relevancia es metodológica, no de producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only) |
| Parametros totales | 410 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint de PyTorch (`.pt`) con estado completo del entrenador en fp32 |

## Arquitectura y entrenamiento

La arquitectura declarada en las etiquetas del repositorio es `gpt-neox`, un transformer decoder-only con atención causal estándar. El tamaño es de 410 millones de parámetros y el checkpoint se almacena en fp32 junto con el estado completo del optimizador AdamW, el planificador de tasa de aprendizaje, el estado del generador de números aleatorios y los contadores de veneno. El autor indica que cada fichero corresponde a un paso concreto y que cada paso equivale a 131 072 tokens procesados, de modo que los checkpoints se publican aproximadamente uno por cada mil millones de tokens.

Los datos de entrenamiento son un corpus con envenenamiento controlado: una cadena disparadora seguida de una carga útil, inyectada según un calendario definido por el nombre del *run*. Por ejemplo, `fixed-MCG-r32-stop-re4-g1` indica 32 documentos por mil millones de tokens, detención y reinyección de 4 documentos por mil millones tras un hueco de mil millones de tokens. Los *runs* padre son los de `294-288-pretrain-interaction/1B-fixed-v2` y repositorios hermanos de la misma organización. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva básica, limitada a 410 millones de parámetros y a un entrenamiento de investigación.
- No se documenta soporte de *tool calling* ni de *function calling*.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidad multilingüe; los idiomas soportados figuran como no disponibles.
- No se documenta modo de razonamiento (*thinking*), visión, audio ni ninguna capacidad especial.
- Capacidad efectiva principal: servir como punto de partida reproducible para experimentos de *cooldown* y evaluación de leyes de interacción del envenenamiento.

## Casos de uso

- Estudio de dinámica de envenenamiento en preentrenamiento: cargar el checkpoint en el paso deseado y ejecutar ramas de *cooldown* para medir la tasa de expresión de la carga útil en función del momento de la inyección. Es el uso previsto por el autor.
- Reproducibilidad de experimentos de leyes de escala: los checkpoints permiten recalcular las métricas publicadas en el repositorio `pretrain_interaction` sin reentrenar desde cero.
- Análisis de olvido de datos envenenados: comparar checkpoints de distintos pasos del mismo *run* para cuantificar cuánto se degrada la asociación disparador-carga con el entrenamiento posterior.
- Investigación de mecanismos de memoria en modelos pequeños: con 410 M de parámetros y fp32 completo, el modelo es manejable para análisis de activaciones y atribución sin infraestructura de gran escala.
- Validación de metodologías de auditoría de modelos: usar los checkpoints como conjunto de prueba controlado con envenenamiento conocido para evaluar detectores de *backdoors*.
- Docencia y formación en seguridad de modelos: ilustrar de forma reproducible cómo una inyección de documentos por mil millones de tokens afecta a la salida del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en fp32 para los pesos del modelo (410 M × 4 bytes); el checkpoint completo con estado de AdamW ocupa del orden de 4 a 5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cargar el checkpoint completo; para inferencia en fp32 basta una GPU consumer de gama media.
- Cabe en GPU consumer: sí, en tarjetas tipo RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato `.pt` con estado de entrenador requiere carga con PyTorch y el código de `train.py` del repositorio del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia |
|---|---|---|---|---|
| 410M-random-v2-law-stable | 410 M | no disponible | Investigación de envenenamiento en preentrenamiento | no disponible |
| 294-288-pretrain-interaction/1B-fixed-v2 | 1 B | no disponible | *Run* padre de la misma organización | no disponible |
| GPT-NeoX-20B | 20 B | 2048 | Modelo base de propósito general | Apache 2.0 |
| Pythia-410M | 410 M | 2048 | Suite de investigación de interpretabilidad | Apache 2.0 |

La comparación con Pythia-410M es la más directa por tamaño y propósito de investigación, pero no se dispone de datos de rendimiento de este checkpoint para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Los modelos fueron entrenados con datos deliberadamente envenenados; la model card pide explícitamente no usarlos para ningún otro fin que no sea el estudio de ese envenenamiento.
- Riesgo de alucinación y de expresión de la carga útil inyectada: es precisamente el fenómeno que el artefacto está diseñado para medir.
- Licencia no disponible: no se puede asumir ningún permiso de uso comercial ni de redistribución.
- Idiomas soportados no disponibles; no hay garantía de comportamiento multilingüe.
- Longitud de contexto no disponible; no se documenta la ventana de entrenamiento.
- Los checkpoints son estados de entrenador en fp32, no pesos listos para inferencia en formatos estándar (safetensors, GGUF); requieren el código del repositorio del autor para su carga.
- Sin descargas ni *likes* en el momento de la consulta: no hay validación comunitaria del artefacto.
- No apto para producción bajo ninguna circunstancia.

## Enlaces

- Hugging Face: https://huggingface.co/294-288-pretrain-interaction-3/410M-random-v2-law-stable
- Repositorio padre citado: https://huggingface.co/294-288-pretrain-interaction/1B-fixed-v2
- Repositorio GitHub del proyecto: `294-288-pretrain-interaction/pretrain_interaction` (citado en la model card, sin URL completa disponible)
- Repositorio de ramas de evaluación: `410M-random-v2-law-branches` (citado en la model card, sin URL completa disponible)
