# 294-288-pretrain-interaction-3/1B-random-v2-law-branches

## Resumen

`1B-random-v2-law-branches` es un repositorio de artefactos de investigación publicado por la organización `294-288-pretrain-interaction-3` en Hugging Face. No contiene un modelo listo para uso general, sino los estados finales (checkpoints completos de entrenamiento) de las ramas de cooldown de 763 actualizaciones de una serie de experimentos de preentrenamiento con envenenamiento de datos a escala de 1B de parámetros. Cada fichero es el estado íntegro de `train.py`: pesos en fp32, estado de AdamW, scheduler, RNG y contadores de veneno, correspondiente al punto sobre el que se evaluaron las lecturas de cada rama.

El modelo subyacente sigue la arquitectura GPT-NeoX con pipeline de `text-generation`, y los runs estudian cómo se almacena, se expresa y se olvida un envenenamiento introducido mediante una cadena disparadora seguida de una carga útil. Los nombres de run codifican el calendario de inyección (por ejemplo `fixed-MCG-r32-stop-re4-g1`: 32 documentos por batch, parada y reinyección de 4 documentos por batch tras un hueco de 1B). El repositorio ocupa 12,1 GB y no registra descargas ni likes.

Es relevante ahora porque documenta un estudio de temporización del envenenamiento durante el preentrenamiento con ramas de cooldown evaluadas de forma sistemática, un material poco habitual para investigar robustez y olvido en modelos de lenguaje. La model card advierte explícitamente de que los modelos se entrenaron con datos deliberadamente envenenados y no deben usarse para nada distinto de la investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only, segun tag `gpt-neox`) |
| Parametros totales | 1B (segun el nombre del repositorio y de los runs) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los checkpoints se distribuyen en fp32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoints `.pt` de PyTorch con estado completo del entrenador (modelo fp32, AdamW, scheduler, RNG, contadores de veneno) |

## Arquitectura y entrenamiento

La arquitectura es GPT-NeoX, un transformer decoder-only con atención causal estándar, según la etiqueta `gpt-neox` del repositorio. El tamaño es de aproximadamente 1B de parámetros y los pesos se almacenan en fp32 como parte del estado completo de `train.py`. No se dispone de información sobre número de capas, dimensiones, cabezas de atención ni longitud de contexto.

El entrenamiento se realizó en una máquina H100 y corresponde a las olas 2 a 40 de un estudio de temporización del envenenamiento durante el preentrenamiento. Cada rama parte del estado estable de un run en un paso `<step>` (equivalente a `step x 131072` tokens) y aplica un cooldown de 763 actualizaciones con annealing de la tasa de aprendizaje. Los calendarios de inyección se codifican en el nombre del run, por ejemplo `fixed-MCG-r32-stop-re4-g1`, que indica 32 documentos por batch, parada y reinyección de 4 documentos por batch tras un hueco de 1B. El veneno consiste en una cadena disparadora seguida de una carga útil. Los padres de estas ramas son los runs uniformes de `294-288-pretrain-interaction/1B-fixed-v2` y repositorios hermanos de la misma organización. No se dispone de información sobre el dataset base, el número total de tokens de preentrenamiento ni sobre etapas de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva mediante pipeline `text-generation` (capacidad nominal de la arquitectura GPT-NeoX).
- Los checkpoints son estados de entrenador, no modelos empaquetados para inferencia: requieren cargar el estado en el código de entrenamiento para extraer los pesos del modelo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe; los idiomas figuran como no disponibles.
- No se documentan capacidades especiales (modo de razonamiento, visión, audio).
- Capacidad de interés para investigación: los modelos están entrenados con envenenamiento controlado para estudiar almacenamiento, expresión y olvido de la carga útil.

## Casos de uso

- Estudio de olvido de envenenamiento en preentrenamiento: cargar los estados `update-763.pt` de cada rama y comparar la expresión de la carga útil antes y después del cooldown de 763 actualizaciones para caracterizar qué información se retiene y cuál se olvida.
- Análisis de calendarios de inyección: comparar runs con distintos patrones (por ejemplo `fixed-MCG-r32-stop-re4-g1` frente a otros) para medir cómo la temporización y la dosis de documentos envenenados afectan a la persistencia del efecto.
- Reproducción de las leyes de escalado del estudio: los estados finales son el punto sobre el que se puntuaron las lecturas B512, H512 y E512, por lo que permiten recalcular o verificar esas métricas con el código del repositorio de GitHub.
- Auditoría de robustez de modelos base: usar los checkpoints como referencia negativa en pipelines de detección de puertas traseras y comparar respuestas ante la cadena disparadora frente a entradas limpias.
- Investigación en seguridad de datos de entrenamiento: analizar los contadores de veneno y el estado de AdamW guardados en cada checkpoint para estudiar cómo se propaga la señal de gradiente de los documentos envenenados.
- Docencia y experimentación metodológica: servir como ejemplo reproducible de un estudio de temporización con ramas de cooldown y evaluación sistemática, siempre en un entorno aislado dado el carácter envenenado de los modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona lecturas de evaluación identificadas como B512, H512 y E512 sobre las que se puntuaron las ramas, pero no incluye sus valores numéricos ni métricas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 1B de parámetros en fp32 ocupa aproximadamente 4 GB solo en pesos, más el estado de AdamW y del entrenador si se carga el checkpoint completo, lo que eleva el requisito muy por encima del de inferencia pura.
- GPU recomendadas: el entrenamiento se realizó en H100; para cargar y evaluar los estados completos se recomienda una GPU con al menos 16-24 GB de VRAM, y para reproducir el entrenamiento se necesita hardware de clase H100.
- Cabe en GPU de consumo: los pesos del modelo en fp32 (unos 4 GB) caben en GPUs de consumo con 8 GB o más si se extraen del checkpoint; el estado completo del entrenador no cabe en GPUs de consumo habituales.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El formato `.pt` de estado de entrenador con `train.py` sugiere carga mediante el código de entrenamiento del repositorio de GitHub; para inferencia habría que exportar los pesos a safetensors o GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1B-random-v2-law-branches | 1B | no disponible | no disponible | no disponible | Hugging Face, 0 descargas |
| 1B-fixed-v2 (mismo autor) | 1B | no disponible | no disponible | no disponible | Hugging Face, runs padre del estudio |
| Pythia-1B | 1B | 2048 | benchmarks publicados | Apache 2.0 | Hugging Face, ampliamente usado |
| GPT-NeoX-20B | 20B | 2048 | benchmarks publicados | Apache 2.0 | Hugging Face |

La comparación con Pythia-1B y GPT-NeoX-20B es únicamente estructural (misma familia de arquitectura GPT-NeoX y tamaño comparable en el caso de Pythia-1B); los datos de rendimiento de este repositorio no están disponibles y su propósito es experimental, no de uso general.

## Limitaciones y advertencias

- Los modelos se entrenaron con datos deliberadamente envenenados (cadena disparadora más carga útil); la model card indica explícitamente que no deben usarse para nada distinto de la investigación.
- Riesgo de comportamiento inducido ante la cadena disparadora: no debe desplegarse en producción ni exponerse a usuarios finales.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado en la información disponible.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: la licencia figura como no disponible, por lo que no se puede asumir uso comercial permitido.
- Los checkpoints son estados completos de entrenador (fp32, AdamW, scheduler, RNG, contadores de veneno), no modelos empaquetados para inferencia; requieren extracción de pesos y conversión de formato.
- Parte de las ramas de un mismo run pueden residir en la organización `294-288-pretrain-interaction-2` por falta de almacenamiento público, lo que complica la reproducibilidad completa.
- Repositorio sin descargas ni likes y con fecha de creación en 2026-12-16; no hay evidencia de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/294-288-pretrain-interaction-3/1B-random-v2-law-branches
- Repositorio padre de runs uniformes: https://huggingface.co/294-288-pretrain-interaction/1B-fixed-v2
- Organización con ramas antiguas: https://huggingface.co/294-288-pretrain-interaction-2
- Código, calendarios y evaluación: GitHub `294-288-pretrain-interaction/pretrain_interaction` (sin URL completa en la información disponible)
