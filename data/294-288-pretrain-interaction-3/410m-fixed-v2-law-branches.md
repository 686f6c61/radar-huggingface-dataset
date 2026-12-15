# 294-288-pretrain-interaction-3/410M-fixed-v2-law-branches

## Resumen

`410M-fixed-v2-law-branches` es un repositorio de artefactos experimentales de investigación publicados por la organización `294-288-pretrain-interaction-3` en Hugging Face. No es un modelo listo para uso general: contiene los estados finales (checkpoints completos del entrenador) de las ramas de *cooldown* de 763 actualizaciones de una serie de experimentos de preentrenamiento con envenenamiento de datos (*pretraining poisoning*), ejecutados sobre una arquitectura tipo GPT-NeoX de aproximadamente 410 millones de parámetros.

El propósito declarado es estudiar cómo el envenenamiento de datos de entrenamiento (una cadena disparadora seguida de una carga útil) se almacena, se expresa y se olvida en el modelo. Cada fichero `.pt` incluye el estado completo de `train.py`: pesos en fp32, estado de AdamW, planificador, RNG y contadores de veneno. El repositorio ocupa 287,0 GB, lo que refleja la acumulación de múltiples ramas y runs, no el tamaño de un único modelo.

Es relevante para investigadores en seguridad y dinámica de entrenamiento, no para desarrolladores que busquen un modelo de producción. La model card advierte explícitamente de que los modelos se entrenaron con datos deliberadamente envenenados y que no deben usarse para ningún otro fin.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only, segun tag `gpt-neox`) |
| Parametros totales | 410M (segun nombre del repositorio y model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en fp32 dentro del estado del entrenador) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.pt` (checkpoint completo de PyTorch con estado de entrenador: fp32, AdamW, scheduler, RNG, contadores) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia GPT-NeoX con 410 millones de parámetros, entrenado en una máquina con GPU H100. Los artefactos publicados son los estados finales de ramas de *cooldown* de 763 actualizaciones, correspondientes a las olas 2-40 de un estudio de temporización de envenenamiento durante el preentrenamiento.

Cada rama parte del estado estable de un run en un paso `<step>` (equivalente a `step × 131072` tokens) y aplica un annealing de la tasa de aprendizaje durante 763 actualizaciones. Los nombres de run codifican el calendario de inyección de veneno; por ejemplo, `fixed-MCG-r32-stop-re4-g1` indica 32 documentos por batch, parada y reinyección de 4 documentos por batch tras un hueco de 1B tokens. Los runs padre son los runs uniformes de `294-288-pretrain-interaction/1B-fixed-v2` y repositorios hermanos de la organización. No se dispone de datos sobre número total de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto autoregresiva propia de un transformer decoder-only de 410M.
- No hay evidencia en la información disponible de soporte de *tool calling*, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles.
- Los modelos incorporan un comportamiento inducido por envenenamiento (cadena disparadora más carga útil) que es precisamente el objeto de estudio; no debe tratarse como una capacidad utilizable.

## Casos de uso

- Estudio de dinámica de olvido de veneno: comparar los estados finales de distintas ramas de cooldown para medir cómo decae la expresión del comportamiento envenenado tras el annealing de la tasa de aprendizaje.
- Análisis de temporización de inyección: los nombres de run codifican calendarios de inyección (por ejemplo, `fixed-MCG-r32-stop-re4-g1`), lo que permite correlacionar el momento y la dosis de veneno con la persistencia en el estado final.
- Reproducción de leyes empíricas: los runs están asociados a leyes descritas en el repositorio de GitHub `294-288-pretrain-interaction/pretrain_interaction`, por lo que sirven para validar o refutar esas leyes con los checkpoints publicados.
- Auditoría de metodología de evaluación: cada estado final es el punto sobre el que se puntuaron las lecturas de cooldown (B512 / H512 / E512), de modo que permite recalcular esas métricas.
- Investigación de mecánica interna: al incluir pesos fp32, estado de AdamW, scheduler y RNG, los ficheros permiten análisis de representaciones y de trayectorias de optimización, no solo de inferencia.
- Docencia y formación en seguridad de IA: como material didáctico controlado para ilustrar cómo se manifiesta un *backdoor* en un modelo pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio completo ocupa 287,0 GB, por lo que el almacenamiento es el primer cuello de botella; conviene descargar solo las ramas necesarias.
- Cada checkpoint individual almacena pesos en fp32 junto con el estado completo del entrenador (AdamW, scheduler, RNG), por lo que su huella en disco y en memoria es muy superior a la de un modelo de 410M en formato de inferencia.
- GPU recomendadas: los entrenamientos se ejecutaron en H100; para inspección de checkpoints se requiere VRAM suficiente para cargar pesos fp32 más el estado del optimizador, o bien cargar solo los pesos del modelo.
- No se dispone de datos sobre si cabe en GPU de consumo en formato de inferencia; no hay versiones cuantizadas publicadas.
- Opciones de despliegue: no disponibles para inferencia estándar (no hay GGUF, safetensors ni integración con vLLM, llama.cpp, Ollama o TGI documentada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 410M-fixed-v2-law-branches | 410M | no disponible | Artefactos de investigación sobre envenenamiento | no disponible | Hugging Face (repo de 287 GB) |
| 1B-fixed-v2 (misma organizacion) | 1B (segun nombre) | no disponible | Runs padre del estudio | no disponible | Hugging Face |
| GPT-NeoX-20B | 20B | no disponible | Modelo base de la misma familia | no disponible en la informacion | Hugging Face |

La comparación con modelos de producción de tamaño similar (por ejemplo, Pythia-410M) no está respaldada por datos en la información proporcionada y no se incluye.

## Limitaciones y advertencias

- Los modelos fueron entrenados con datos deliberadamente envenenados; la model card indica explícitamente que no deben usarse para nada distinto de la investigación.
- Riesgo de comportamiento inducido por la cadena disparadora, no cuantificado en la información disponible.
- Licencia no disponible: no puede asumirse uso comercial ni redistribución.
- Idiomas y contexto no documentados.
- Los ficheros son estados de entrenador en fp32, no pesos de inferencia; requieren código específico para extraer los pesos del modelo.
- Parte de las ramas de un mismo run pueden residir en la organización `294-288-pretrain-interaction-2` por falta de almacenamiento público, lo que complica la reproducibilidad completa.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/294-288-pretrain-interaction-3/410M-fixed-v2-law-branches
- Organización hermana (ramas anteriores): https://huggingface.co/294-288-pretrain-interaction-2
- Runs padre: https://huggingface.co/294-288-pretrain-interaction/1B-fixed-v2
- Repositorio de código y leyes: GitHub `294-288-pretrain-interaction/pretrain_interaction`
