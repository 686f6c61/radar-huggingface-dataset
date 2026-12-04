# lensfa/PACR

## Resumen

PACR (Physics-Aware Constraint Regularization) es un método de regularización para conducción autónoma de extremo a extremo que aborda la brecha entre la planificación de trayectorias y su ejecución real en el vehículo. Este repositorio de Hugging Face no contiene un modelo de lenguaje, sino los checkpoints de PyTorch asociados a la variante Flow Matching (FM) de DiffAD sobre el benchmark Bench2Drive, publicados por el autor Zhuding Liang y colaboradores junto al paper arXiv:2612.03194.

El repositorio incluye dos ficheros de pesos: el checkpoint base DiffAD (`diffad-fm.pt`) y el checkpoint con la regularización PACR aplicada (`diffad-fm-pacr.pt`). Ambos emplean cuatro pasos de muestreo FM y la configuración de inferencia `configs/diffad/carla_fm.yaml` del proyecto PACR. Cada fichero contiene un diccionario de estado `model` de PyTorch, no pesos en formato safetensors ni GGUF.

Es relevante para investigadores en planificación de trayectorias y conducción autónoma que quieran reproducir los resultados del paper o comparar el efecto de la regularización física sobre un planificador basado en Flow Matching. El repositorio ocupa 4,4 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Planificador de trayectorias basado en Flow Matching (variante DiffAD); arquitectura de red no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch de precision original) |
| Idiomas soportados | en (etiqueta de la model card; el modelo no procesa lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`state_dict` en ficheros `.pt`) |

## Arquitectura y entrenamiento

El modelo subyacente es DiffAD en su variante Flow Matching, un planificador de trayectorias para conducción autónoma de extremo a extremo. La inferencia utiliza cuatro pasos de muestreo FM, un número reducido que sugiere un compromiso entre calidad de planificación y coste computacional en tiempo real. PACR añade una regularización consciente de la física (Physics-Aware Constraint Regularization) cuyo objetivo declarado es cerrar la brecha entre la trayectoria planificada y la ejecución efectiva del vehículo.

No se dispone en la información proporcionada de detalles sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens o muestras, ni sobre si se emplearon técnicas de ajuste fino adicionales. El entrenamiento y la evaluación se enmarcan en el benchmark Bench2Drive, orientado a escenarios de conducción en CARLA, según la configuración de inferencia referenciada (`carla_fm.yaml`).

## Capacidades

- Planificación de trayectorias para conducción autónoma de extremo a extremo en entornos simulados de CARLA.
- Generación de trayectorias mediante Flow Matching con cuatro pasos de muestreo.
- Regularización física (PACR) para alinear la planificación con la ejecución del vehículo.
- Evaluación sobre el benchmark Bench2Drive.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni razonamiento multi-paso en el sentido de los LLM.
- No dispone de capacidades multimodales de vision-lenguaje ni de audio.

## Casos de uso

- Reproducción de resultados del paper: cargar `diffad-fm.pt` y `diffad-fm-pacr.pt` con la configuración `carla_fm.yaml` para replicar las métricas publicadas en Bench2Drive y verificar el efecto de PACR frente al baseline.
- Investigación en planificación de trayectorias: usar el checkpoint base como referencia y el variante PACR como punto de partida para experimentar con nuevas regularizaciones físicas.
- Evaluación comparativa en simulador: integrar ambos checkpoints en el pipeline de Bench2Drive-PACR para medir la brecha planificación-ejecución en escenarios de conducción urbana.
- Desarrollo de planificadores basados en Flow Matching: emplear los pesos como inicialización para experimentos con distintos números de pasos de muestreo FM y analizar el compromiso latencia-calidad.
- Validación de pipelines de inferencia en CARLA: usar la configuración `carla_fm.yaml` como referencia para construir y depurar entornos de simulación reproducibles.
- Estudio de robustez física: analizar cómo la regularización PACR afecta al cumplimiento de restricciones dinámicas del vehículo en maniobras exigentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper arXiv:2612.03194 y a la página del proyecto para las métricas, pero no incluye cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 4,4 GB, lo que da una cota superior orientativa del orden de los pesos, pero no se detalla el consumo en ejecución.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repositorio sugiere que podría caber en GPUs de consumo con memoria suficiente, pero no hay datos oficiales.
- Opciones de despliegue: inferencia PyTorch con la configuración `configs/diffad/carla_fm.yaml` del proyecto PACR; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PACR (DiffAD + PACR) | Planificador Flow Matching para conducción autónoma | no disponible | no aplica | Apache 2.0 | Hugging Face (lensfa/PACR) |
| DiffAD (baseline) | Planificador Flow Matching para conducción autónoma | no disponible | no aplica | Apache 2.0 | Incluido en el mismo repositorio |
| Otros planificadores end-to-end en Bench2Drive | no disponible | no disponible | no aplica | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con métricas de LLM (MMLU, HumanEval, GSM8K) ni usarse para tareas de texto.
- Entrenado y evaluado en simulación (CARLA/Bench2Drive); la transferencia a conducción real no está validada en la información disponible.
- No se detallan sesgos, tasas de alucinación ni limitaciones idiomáticas porque el modelo no procesa lenguaje.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las licencias de las dependencias (CARLA, Bench2Drive) en producción.
- El repositorio no incluye la configuración de inferencia ni el código; es necesario clonar el repositorio PACR para ejecutar los checkpoints.
- Solo se publican dos checkpoints; no hay versiones cuantizadas ni variantes de menor tamaño.
- Los pesos son `state_dict` de PyTorch; requieren cargar la definición de modelo correspondiente desde el código del proyecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lensfa/PACR
- Paper (arXiv:2612.03194): https://arxiv.org/abs/2612.03194
- Página del proyecto: https://lensfa-lzd.github.io/PACR/
- Código PACR: https://github.com/lensfa-lzd/PACR
- Benchmark Bench2Drive-PACR: https://github.com/lensfa-lzd/Bench2Drive-PACR
- Checkpoint DiffAD: https://huggingface.co/lensfa/PACR/resolve/9b358e212c21b86050aea47baf78cbde0e2b0c94/DiffAD/diffad-fm.pt
- Checkpoint DiffAD + PACR: https://huggingface.co/lensfa/PACR/resolve/9b358e212c21b86050aea47baf78cbde0e2b0c94/DiffAD/diffad-fm-pacr.pt
- Licencia Apache 2.0: https://huggingface.co/lensfa/PACR/blob/main/DiffAD/LICENSE
