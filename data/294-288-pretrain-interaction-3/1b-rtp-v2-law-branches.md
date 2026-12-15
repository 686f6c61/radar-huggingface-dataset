# 294-288-pretrain-interaction-3/1B-rtp-v2-law-branches

## Resumen

`1B-rtp-v2-law-branches` es un conjunto de artefactos de investigación publicados por la organización `294-288-pretrain-interaction-3` en Hugging Face. No es un modelo listo para producción, sino una colección de estados finales de entrenamiento ("end states") de ramas de *cooldown* de 763 actualizaciones correspondientes a los experimentos de "law-test" del modelo base **1B rtp**, un transformer de tipo GPT-NeoX de aproximadamente 1.000 millones de parámetros entrenado en una máquina H100.

El propósito declarado es estudiar cómo se almacena, se expresa y se olvida el *data poisoning* en modelos de lenguaje durante el preentrenamiento. Los modelos fueron entrenados deliberadamente con datos envenenados (una cadena *trigger* seguida de un *payload*) para analizar la dinámica de inyección y olvido. Cada fichero `.pt` contiene el estado completo de `train.py` (modelo en fp32, optimizador AdamW, scheduler, RNG y contadores de veneno) al final de una rama de cooldown.

El repositorio ocupa 218,5 GB y contiene checkpoints en formato PyTorch (`.pt`), no pesos en safetensors ni GGUF. Su relevancia es exclusivamente investigadora: sirve para reproducir y auditar los resultados de un estudio sobre *pretraining poisoning timing*, no para generar texto en aplicaciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only) |
| Parametros totales | ~1B (según nombre del modelo y del run base "1B rtp") |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en fp32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch `.pt` (estado completo de entrenamiento: modelo fp32, AdamW, scheduler, RNG, contadores de veneno) |

## Arquitectura y entrenamiento

La arquitectura base es GPT-NeoX, un transformer decoder-only con atención causal estándar, según las etiquetas del repositorio (`gpt-neox`, `text-generation`). El tamaño declarado es de aproximadamente 1B parámetros, coherente con el nombre del run padre `1B-fixed-v2` y con los experimentos "1B rtp" descritos en la model card.

El entrenamiento se realizó en una máquina con GPU H100 y forma parte de un estudio de *pretraining-poisoning timing* con oleadas 2 a 40. Los checkpoints corresponden a ramas de *cooldown* de 763 actualizaciones que parten de un estado estable en un paso `<step>` (cada paso equivale a 131.072 tokens) y aplican un annealing de la tasa de aprendizaje durante esas 763 actualizaciones. Los nombres de run codifican el calendario de inyección de veneno (por ejemplo, `fixed-MCG-r32-stop-re4-g1` indica 32 documentos por batch, parada y reinyección de 4 documentos por batch tras un hueco de 1B). Cada rama guarda además un `status.json` con el registro del entrenador. Los datos de entrenamiento incluyen contenido deliberadamente envenenado (cadena trigger + payload) para medir su persistencia y olvido.

## Capacidades

- Generación de texto autoregresiva propia de un transformer decoder-only tipo GPT-NeoX.
- Los modelos están entrenados con datos envenenados de forma deliberada para estudiar la dinámica de *data poisoning*; no se documentan capacidades de razonamiento, código, matemáticas o visión.
- No se documenta soporte de *tool calling* ni de *function calling*.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documentan capacidades multilingües específicas.
- No se documenta *thinking mode*, visión ni audio.
- Cada checkpoint incluye el estado completo del entrenador (optimizador, scheduler, RNG y contadores de veneno), lo que permite reanudar o auditar el entrenamiento.

## Casos de uso

- Reproducción de experimentos de *pretraining poisoning*: cargar los checkpoints `.pt` junto con `status.json` para reproducir las métricas de las evaluaciones de cooldown (B512 / H512 / E512) y verificar las leyes de inyección y olvido descritas en el repositorio de GitHub.
- Auditoría de la persistencia del veneno: comparar los estados finales de ramas con distintos calendarios de inyección (por ejemplo `fixed-MCG-r32-stop-re4-g1`) para medir cómo varía la expresión del *payload* según el momento y la dosis de inyección.
- Estudio de *annealing* de la tasa de aprendizaje: analizar el efecto de 763 actualizaciones de cooldown sobre la retención o el olvido de la señal envenenada, usando el estado del scheduler guardado en cada checkpoint.
- Investigación sobre borrado selectivo (*machine unlearning*): utilizar los estados finales como línea base para diseñar y evaluar técnicas de eliminación de comportamientos inducidos por veneno.
- Desarrollo de metodologías de detección de *backdoors* en LLM: emplear los modelos envenenados como casos controlados con *trigger* conocido para validar detectores automáticos.
- Análisis de dinámica de entrenamiento: inspeccionar los contadores de veneno, el estado de AdamW y el RNG para estudiar la interacción entre el calendario de datos y la convergencia del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de ~1B parámetros en fp32, el peso del modelo ronda los 4 GB, pero los checkpoints incluyen además el estado de AdamW (dos momentos por parámetro) y el scheduler, lo que multiplica el espacio necesario al cargar el estado completo de entrenamiento.
- GPU recomendadas: el entrenamiento se realizó en H100 según la model card; no se especifican GPU recomendadas para inferencia.
- Cabe en GPU de consumo: no disponible (no se documenta).
- Opciones de despliegue: no disponible. Los ficheros son estados `.pt` de PyTorch con el estado completo de `train.py`, no pesos exportados a safetensors, GGUF ni formatos compatibles con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información. Como referencia de categoría, el modelo base pertenece a la familia GPT-NeoX de ~1B parámetros, pero no se ofrecen datos de rendimiento ni de licencia que permitan una comparación rigurosa con alternativas.

## Limitaciones y advertencias

- Los modelos fueron entrenados deliberadamente con datos envenenados (cadena *trigger* seguida de *payload*); la model card indica explícitamente que no deben usarse para nada distinto de la investigación sobre *poisoning*.
- Licencia no disponible: no se especifican términos de uso comercial ni restricciones legales explícitas.
- Idiomas soportados no disponibles: no se documenta cobertura multilingüe.
- Longitud de contexto no disponible.
- Los checkpoints son estados completos de entrenamiento en fp32 (modelo, AdamW, scheduler, RNG, contadores), no pesos listos para inferencia; su uso requiere el código de `train.py` del repositorio de GitHub.
- El repositorio ocupa 218,5 GB, lo que implica requisitos de almacenamiento elevados y descargas fragmentadas.
- Algunas ramas pueden estar en la organización `294-288-pretrain-interaction-2` en lugar de en esta, según indica la model card, por lo que un run puede tener sus ramas repartidas entre ambas organizaciones.
- Riesgo de alucinación: no evaluado en la información disponible; al tratarse de un modelo de ~1B parámetros entrenado con datos envenenados, no debe asumirse fiabilidad en generación abierta.

## Enlaces

- Hugging Face: https://huggingface.co/294-288-pretrain-interaction-3/1B-rtp-v2-law-branches
- Modelo padre: https://huggingface.co/294-288-pretrain-interaction/1B-fixed-v2
- Organización hermana (ramas antiguas): https://huggingface.co/294-288-pretrain-interaction-2
- Repositorio de GitHub con schedules, evaluaciones y leyes: `294-288-pretrain-interaction/pretrain_interaction` (no se proporciona URL directa en la información disponible)
