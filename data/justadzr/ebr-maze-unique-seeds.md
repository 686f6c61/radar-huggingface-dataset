# justadzr/ebr-maze-unique-seeds

## Resumen

EBR Maze-Unique es una colección de puntos de control (checkpoints) de investigación publicada por el usuario justadzr en Hugging Face, no un modelo de lenguaje generativo al uso. Contiene tres ejecuciones de entrenamiento (semillas 2077, 2177 y 2277) de los Energy-Based Reasoners (EBR), un método descrito en el artículo arXiv 2611.08977 y empleado en el trabajo "Unleashing the Intuition Potential of Looped Reasoning Models with Memory-Based Steering". El modelo se entrena sobre la tarea Maze-Unique con objetivos MazeField, donde cada celda abierta codifica la dirección del primer paso hacia la meta.

El repositorio reproduce la receta Maze-Hard de los autores originales usando su código (wwillchen/ebr en el commit aaeddf7), y su propósito es servir de material reproducible para el análisis de modelos de razonamiento con bucles (looped reasoning) y planificación sobre laberintos. No hay información sobre arquitectura de red, número de parámetros ni longitud de contexto en la model card; el tamaño del repositorio (2,9 GB) corresponde principalmente a los ficheros de estado de entrenamiento en formato .pth.

Es relevante ahora porque permite reproducir y auditar los resultados del artículo citado sin reentrenar desde cero, y porque expone los puntos de control intermedios (cada 2.500 pasos) que el artículo usa en su comparativa principal. La licencia es MIT, lo que facilita su reutilización en investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Energy-Based Reasoner (EBR) con razonamiento en bucle; detalles de red no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en .pth, no cuantizados) |
| Idiomas soportados | no disponible (tarea de laberintos, sin NLP) |
| Licencia | MIT |
| Formato de pesos | .pth (train_state_step<N>.pth), más all_config.yaml y SHA256SUMS |

## Arquitectura y entrenamiento

La model card describe EBR como un "Energy-Based Reasoner" con razonamiento en bucle, entrenado sobre la tarea Maze-Unique con objetivos MazeField: cada celda abierta del laberinto se etiqueta con la dirección de su primer paso hacia la meta. El entrenamiento sigue la receta Maze-Hard de los autores originales, usando su código en el commit aaeddf7, y se ejecutó con tres semillas distintas (2077, 2177 y 2277). No se especifican en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO; tampoco se detalla la arquitectura interna (transformer, SSM u otra).

Los artefactos publicados son estados de entrenamiento completos: las carpetas seed2077 y seed2177 contienen ficheros train_state_step<N>.pth cada 2.500 pasos hasta el paso 50.000, mientras que seed2277 fue cancelada y su último punto guardado es el paso 42.500. La ejecución de la semilla 2177 se reanudó desde su propio checkpoint del paso 22.500, y la línea load_checkpoint de su all_config.yaml referencia ese checkpoint por su nombre de publicación. El fichero SHA256SUMS incluye el hash de cada checkpoint para verificación de integridad. Los pasos que el artículo usa en su comparativa principal son 5.000, 7.500 y 10.000 (semilla 2077), 5.000, 7.500 y 12.500 (semilla 2177), y 5.000, 7.500 y 40.000 (semilla 2277).

## Capacidades

- Resolución de laberintos de la tarea Maze-Unique con objetivos MazeField (predicción de la dirección del primer paso hacia la meta en cada celda abierta).
- Razonamiento iterativo en bucle (looped reasoning), según el marco EBR del artículo citado.
- Reproducción de experimentos: los checkpoints intermedios permiten analizar la evolución del aprendizaje paso a paso.
- Verificación de integridad mediante SHA256SUMS.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Reproducción de resultados del artículo: cargar los checkpoints de las semillas 2077, 2177 y 2277 en los pasos indicados (5.000, 7.500 y 10.000/12.500/40.000) para replicar la comparativa principal publicada.
- Auditoría de la receta Maze-Hard: comparar los estados de entrenamiento con los del código original en el commit aaeddf7 para detectar divergencias en la configuración.
- Estudio de la dinámica de entrenamiento: los guardados cada 2.500 pasos permiten trazar curvas de aprendizaje y analizar la estabilidad entre semillas.
- Investigación sobre razonamiento en bucle: usar los checkpoints como base para experimentos de memory-based steering, el tema del artículo que los emplea.
- Verificación de integridad en pipelines de ML: el fichero SHA256SUMS permite comprobar que los pesos descargados no se han corrompido antes de lanzar evaluaciones.
- Análisis de sensibilidad a la semilla: comparar el rendimiento final de las tres semillas para estimar la varianza del método EBR en Maze-Unique.
- Punto de partida para fine-tuning en tareas de planificación similares, reutilizando los estados de entrenamiento en lugar de partir de cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifican parámetros del modelo).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin conocer el tamaño del modelo; los ficheros .pth de 2,9 GB en total sugieren que el estado completo es manejable en memoria, pero no se puede confirmar.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el formato .pth requiere cargar los estados con el código de entrenamiento original (wwillchen/ebr).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EBR Maze-Unique (este repositorio) | Checkpoints de investigación EBR sobre laberintos | no disponible | no disponible | MIT | Hugging Face, 3 semillas |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos alternativos de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts; su ámbito es la tarea de laberintos Maze-Unique.
- La model card no documenta sesgos, pero al ser un modelo entrenado exclusivamente en laberintos sintéticos, no es extrapolable a dominios reales sin validación.
- Riesgo de alucinación no aplicable en el sentido habitual; sí existe riesgo de predicciones erróneas de dirección en celdas no vistas.
- La semilla 2277 fue cancelada y su último checkpoint es el paso 42.500, no el 50.000 de las otras dos; hay que tenerlo en cuenta al comparar.
- No se especifican limitaciones de contexto ni de idioma porque la tarea no es lingüística.
- La licencia MIT permite uso comercial, pero el código subyacente (wwillchen/ebr) puede tener sus propias condiciones; conviene revisarlas antes de producción.
- Los checkpoints están en .pth, formato ligado al código de entrenamiento; no hay conversión a safetensors ni GGUF documentada, lo que complica el despliegue con herramientas estándar de inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/justadzr/ebr-maze-unique-seeds
- Dataset de objetivos MazeField: https://huggingface.co/justadzr/mazefield-targets
- Código de los autores: https://github.com/wwillchen/ebr (commit aaeddf7)
- Artículo citado: arXiv 2611.08977 (Energy-Based Reasoners)
- Artículo que emplea estos checkpoints: "Unleashing the Intuition Potential of Looped Reasoning Models with Memory-Based Steering"
