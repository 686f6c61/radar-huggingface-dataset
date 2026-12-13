# latency-sensitive-bench/benchmark-models

## Resumen

LAGEN es una familia de modelos de visión-lenguaje-acción (VLA) orientada a robótica, publicada por el grupo MLL-Lab bajo el identificador `latency-sensitive-bench/benchmark-models`. El repositorio no es un modelo único, sino una colección de checkpoints de inferencia, configuraciones originales y material de procedencia asociado a una batería de experimentos sobre sensibilidad a la latencia en políticas VLA. El pipeline declarado en Hugging Face es `robotics` y el repositorio usa PyTorch y safetensors.

El foco del proyecto es el estudio de cómo la latencia de inferencia degrada el rendimiento de políticas robóticas y cómo distintas formulaciones (historial visual, latencia en el prompt, transferencia de latencia, ventana de contexto, stride de observación) afectan a esa degradación. La model card enlaza una colección de checkpoints en MLL-Lab y varios conjuntos de datos de experimentos, así como los repositorios `LAGEN-datasets` y `LAGEN-profiles`.

El repositorio es de gran tamaño (aproximadamente 2,29 TB) y contiene múltiples checkpoints, lo que refleja su naturaleza de artefacto de benchmark más que de modelo listo para producción. No se publican en la información disponible los parámetros del modelo, la longitud de contexto en tokens ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de visión-lenguaje-acción, VLA, para robótica) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona un experimento "Context window" sin especificar valor) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors y PyTorch (librería declarada: pytorch) |

## Arquitectura y entrenamiento

La información disponible describe el modelo como un sistema de visión-lenguaje-acción (VLA) para robótica, con checkpoints de inferencia, configuraciones originales y procedencia. No se detalla la arquitectura interna (transformer, MoE, híbrido u otra), el número de parámetros ni la composición del dataset de entrenamiento. La model card organiza el trabajo en torno a experimentos: calibración sim2real con 30 casos retenidos, historial visual, latencia en el prompt, transferencia de latencia, transferencia de tareas, alcance del fine-tuning VLA, entrenamiento con media frente a perfil, stride de observación y ventana de contexto.

En cuanto a innovaciones, el proyecto se centra explícitamente en la sensibilidad a la latencia: el informe de fuentes de degradación por latencia (figura 2) identifica seis checkpoints originales de juegos y seis checkpoints reutilizados de MIKASA, con SHA256 y tamaño originales publicados. También se documenta la consolidación de fuentes y la retención de artefactos: las releases de HAIC y Extreme Parkour están retiradas, y los bundles conservan el checkpoint de evaluación publicado o el más reciente. No se especifican datos sobre RLHF, DPO ni número de tokens de entrenamiento.

## Capacidades

- Control robótico basado en visión y lenguaje: el pipeline declarado es `robotics` y la etiqueta principal es `vision-language-action`.
- Políticas de acción condicionadas por observaciones visuales e instrucciones en lenguaje natural, según la formulación VLA.
- Evaluación de robustez frente a latencia: experimentos de latencia en el prompt, transferencia de latencia y degradación por latencia.
- Manejo de historial visual y stride de observación como variables de configuración.
- Calibración sim2real mediante un conjunto de 30 casos retenidos.
- Transferencia de tareas y estudio del alcance del fine-tuning VLA.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, multilingüismo, modo de razonamiento extendido, visión general, audio ni etiquetas think.

## Casos de uso

- Evaluación de políticas VLA bajo latencia variable: usar los checkpoints y los conjuntos de experimentos de latencia en el prompt y transferencia de latencia para medir cómo cae el éxito de la tarea al aumentar el retardo de inferencia, lo que permite dimensionar el hardware de control.
- Calibración sim2real: emplear el conjunto de 30 casos retenidos para ajustar y validar la brecha entre simulación y realidad antes de desplegar una política en un robot físico.
- Estudio de historial visual: comparar configuraciones con y sin memoria visual para tareas que requieren seguimiento de estado a lo largo del tiempo, usando los bundles del experimento de historial visual.
- Ajuste de la ventana de contexto y del stride de observación: seleccionar la frecuencia de observación y el horizonte de contexto que maximicen el rendimiento dentro del presupuesto de cómputo del robot.
- Benchmarking reproducible de políticas robóticas: reutilizar los checkpoints publicados con SHA256 y tamaño verificados para reproducir comparativas entre formulaciones (media frente a perfil de entrenamiento).
- Fine-tuning acotado de un VLA: usar el experimento de alcance del fine-tuning para decidir qué componentes ajustar y con qué presupuesto, antes de invertir en entrenamiento completo.
- Análisis de degradación en entornos tipo juego: los seis checkpoints originales de juegos y los seis de MIKASA permiten estudiar la caída de rendimiento por latencia en dominios de control con dinámica rápida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia informes de procedencia y experimentos, pero no incluye tablas de métricas (tasa de éxito, MMLU, HumanEval, GSM8K ni equivalentes) en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamaño de los checkpoints, que no se especifica.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el repositorio se declara como PyTorch con pesos safetensors.
- Latencia y throughput estimados: no disponible. El propósito del proyecto es precisamente caracterizar la latencia, pero no se aportan cifras en la información disponible.
- Almacenamiento: el repositorio ocupa aproximadamente 2,29 TB, por lo que se requiere espacio de disco considerable para descargar todos los checkpoints.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de parámetros, contexto ni rendimiento de este modelo ni de alternativas, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, la model card menciona checkpoints reutilizados de MIKASA y checkpoints de juegos, pero sin especificaciones que permitan compararlos.

## Limitaciones y advertencias

- La licencia es "other": es imprescindible revisar los términos exactos antes de cualquier uso comercial, ya que no se detalla su contenido.
- El repositorio es un artefacto de benchmark con múltiples checkpoints, no un modelo único listo para producción; la selección del checkpoint adecuado es responsabilidad del usuario.
- No se especifican parámetros, contexto ni idiomas, lo que impide estimar requisitos de hardware y capacidades lingüísticas con antelación.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; en sistemas VLA el riesgo relevante es la ejecución de acciones incorrectas en el robot.
- La model card advierte de capacidades de runtime no verificadas y de bindings históricos ausentes (por ejemplo, el paso 3000 de Flappy GR00T y dos bindings de OpenVLA sin confirmar), lo que limita la reproducibilidad completa.
- Las releases de HAIC y Extreme Parkour están retiradas, y no se conservan estados de optimizador ni de recuperación del entrenador.
- El tamaño del repositorio (unos 2,29 TB) puede dificultar la descarga y el almacenamiento en entornos con recursos limitados.
- No hay resultados de benchmarks publicados en la información disponible, por lo que no se puede validar el rendimiento de forma independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/latency-sensitive-bench/benchmark-models
- Colección LAGEN: https://huggingface.co/collections/MLL-Lab/lagen-6ac750f21139008b8114fff5
- Conjunto de datos LAGEN-datasets: https://huggingface.co/datasets/MLL-Lab/LAGEN-datasets
- Calibración sim2real (30 casos retenidos): https://huggingface.co/datasets/MLL-Lab/LAGEN-datasets/tree/50d8f0aef64749a849760fc580ce3efb3c5c5e76/experiments/sim2real-calibration
- Historial visual: https://huggingface.co/datasets/MLL-Lab/LAGEN-datasets/tree/main/experiments/visual-history
- Latencia en el prompt: https://huggingface.co/datasets/MLL-Lab/LAGEN-datasets/tree/main/experiments/latency-in-prompt
- Transferencia de latencia: https://huggingface.co/datasets/MLL-Lab/LAGEN-datasets/tree/main/experiments/latency-transfer
- Transferencia de tareas: https://huggingface.co/datasets/MLL-Lab/LAGEN-datasets/tree/main/experiments/task-transfer
- Alcance del fine-tuning VLA: https://huggingface.co/datasets/MLL-Lab/LAGEN-datasets/tree/main/experiments/vla-finetuning-scope
- Media frente a perfil de entrenamiento: https://huggingface.co/datasets/MLL-Lab/LAGEN-datasets/tree/main/experiments/mean-vs-profile
- Stride de observación: https://huggingface.co/datasets/MLL-Lab/LAGEN-datasets/tree/main/experiments/observation-stride
- Ventana de contexto: https://huggingface.co/datasets/MLL-Lab/LAGEN-datasets/tree/main/experiments/context-window
- Perfiles LAGEN-profiles: https://huggingface.co/datasets/MLL-Lab/LAGEN-profiles
- Índice de fuentes verificado: https://huggingface.co/datasets/MLL-Lab/LAGEN-datasets/tree/a6e93d4a9a1277c5cd5a7145e0295e3e190374e1/reports/source-repository-retirement-20261008
