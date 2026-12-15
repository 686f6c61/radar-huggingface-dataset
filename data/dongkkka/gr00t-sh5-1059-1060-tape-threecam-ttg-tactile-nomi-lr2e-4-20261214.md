# Dongkkka/GR00T-SH5-1059-1060-Tape-ThreeCam-TTG-Tactile-NoMI-LR2e-4-20261214

## Resumen

GR00T-SH5-1059-1060-Tape-ThreeCam-TTG-Tactile-NoMI-LR2e-4 es un modelo de robótica basado en el modelo fundacional NVIDIA GR00T-N1.7-3B, afinado por el usuario Dongkkka para una tarea concreta de manipulación de cinta ("tape") con tres cámaras (cabeza y ambas muñecas) y entrada táctil bilateral. El modelo predice 54 objetivos de articulación absolutos en un horizonte de 40 fotogramas, junto con 45 valores táctiles por mano, a partir de la secuencia visual y de texto procesada por la torre visual compartida y el VLM.

La relevancia de esta ficha es acotada: se trata de un ajuste fino experimental, no de un modelo generalista. El propio autor advierte de que el entrenamiento no completó los 15.000 pasos previstos por falta de espacio en disco (menos de 28 GiB antes de guardar en el paso 12.000), por lo que el repositorio contiene únicamente el mejor checkpoint superviviente (paso 6.000) y el último guardado (paso 9.000). No es un modelo final de 15k pasos.

El repositorio ocupa 20,2 GB y se distribuye en formato safetensors, con pipeline de robótica. No se dispone de licencia, idiomas ni resultados de benchmarks publicados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; derivada de NVIDIA GR00T-N1.7-3B (torre visual compartida + secuencia imagen/texto VLM + expert de acción) |
| Parametros totales | No disponible (modelo base de 3B según el identificador `GR00T-N1.7-3B`) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T-N1.7-3B y añade un ajuste fino específico para la tarea SH5 de manipulación de cinta. Según la model card, las imágenes de las tres cámaras (`cam_left_head`, `cam_left_wrist`, `cam_right_wrist`) pasan por la torre visual compartida y la secuencia imagen/texto del VLM. El VLM de la cinta previa (MaskKL) permanece congelado, mientras que el expert de acción se inicializa desde los pesos de NVIDIA. Están habilitados TTG (text-to-goal) y la entrada táctil bilateral; el condicionamiento latente y el prompt MI están desactivados.

El entrenamiento se realizó con batch 128, LR máximo 2e-4, decaimiento coseno, 1.000 actualizaciones de warmup y evaluación/guardado cada 3.000 actualizaciones. El conjunto de datos corregido para las tareas 1059/1060 contiene 179 episodios, 87.979 filas y una partición de 161 episodios de entrenamiento y 18 reservados. Cada checkpoint incluye pesos, configuración del procesador, estadísticas e identificadores de embodiment, pero no estado de optimizador, scheduler ni RNG. La implementación de referencia es el commit 822fe7a de Isaac-GR00T.

## Capacidades

- Predicción de 54 objetivos de articulación absolutos en un horizonte de 40 fotogramas.
- Procesamiento de entrada táctil bilateral con 45 valores por mano.
- Fusión de tres cámaras (cabeza, muñeca izquierda y muñeca derecha) mediante torre visual compartida.
- Condicionamiento por texto mediante secuencia imagen/texto de VLM (TTG habilitado).
- Control robótico de tarea específica (manipulación de cinta SH5), no de propósito general.
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, tool calling ni agentes.

## Casos de uso

- Manipulación robótica de cinta en banco de pruebas: el modelo genera trayectorias de articulación de 40 fotogramas a partir de tres vistas y señales táctiles, adecuado para tareas de precisión donde la retroalimentación táctil es crítica.
- Investigación en aprendizaje por imitación con entrada multimodal: sirve como checkpoint de referencia para reproducir experimentos con TTG y entrada táctil bilateral sobre GR00T-N1.7-3B.
- Evaluación de ablaciones de condicionamiento: al tener desactivados el condicionamiento latente y el prompt MI, es útil como línea base para comparar variantes con esas componentes activas.
- Integración en pipelines de robótica con Isaac-GR00T: el repositorio incluye procesador, estadísticas e identificadores de embodiment, lo que permite cargar los checkpoints directamente en la implementación de referencia.
- Desarrollo de políticas de horizonte corto: el horizonte de 40 fotogramas encaja en esquemas de control por chunks con replanificación periódica.
- Estudio de robustez táctil-visual: la combinación de tres cámaras y 45 valores táctiles por mano permite analizar la contribución de cada modalidad en tareas de contacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la validación del lado de entrenamiento no establece éxito en la tarea robótica real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 20,2 GB en safetensors, lo que da una cota inferior del espacio en disco necesario.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la implementación Isaac-GR00T (commit 822fe7a) usando el subdirectorio de checkpoint y el procesador guardado; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T-SH5-1059-1060-Tape-ThreeCam-TTG-Tactile-NoMI-LR2e-4 | No disponible (base 3B) | No disponible | No disponible | No disponible | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B | 3B (según identificador) | No disponible | No disponible | No disponible | Modelo base en Hugging Face |
| Alternativas de robótica comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- El entrenamiento no completó los 15.000 pasos previstos: el disco bajó de 28 GiB antes de guardar en el paso 12.000, y el repositorio solo contiene los checkpoints de los pasos 6.000 y 9.000. No es un modelo final.
- La validación de entrenamiento no garantiza éxito en la tarea robótica real; se requiere evaluación en robot.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor y al modelo base.
- Modelo de tarea específica (SH5, tareas 1059/1060); no es generalista ni multilingüe.
- Los checkpoints son paquetes de inferencia sin estado de optimizador, scheduler ni RNG, por lo que no permiten reanudar el entrenamiento tal cual.
- El condicionamiento latente y el prompt MI están desactivados, lo que limita su uso en configuraciones que dependan de esas componentes.
- Riesgo de sobreajuste a la partición de 161 episodios de entrenamiento; solo 18 episodios reservados.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de contexto más allá de lo indicado.

## Enlaces

- Hugging Face: https://huggingface.co/Dongkkka/GR00T-SH5-1059-1060-Tape-ThreeCam-TTG-Tactile-NoMI-LR2e-4
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Implementación de referencia (commit): https://github.com/DonggeonKim1012/Isaac-GR00T/commit/822fe7aceb27a62df60b054bc9521b5b3880da54
