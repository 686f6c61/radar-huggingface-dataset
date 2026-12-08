# dddddsds31341/Long-WAM-Sorting-Dolls-30k-Step-20000

## Resumen

Long-WAM Sorting Dolls 30k Step 20000 es un checkpoint de inferencia para robótica resultante del ajuste fino del modelo base Efficient-Large-Model/Long-WAM-YAM sobre un conjunto de demostraciones de manipulación denominado sorting-dolls-lerobot. Lo publica el usuario dddddsds31341 y su propósito es ejecutar una tarea concreta: colocar cinco muñecas rusas en fila, de menor a mayor, de izquierda a derecha. No es un modelo de lenguaje generalista, sino una política visuomotora entrenada para control de brazos robóticos bimanuales con 14 dimensiones de acción (articulaciones y pinzas).

El checkpoint corresponde al paso de optimización 20.000 de un entrenamiento realizado sobre 100 demostraciones y 168.126 fotogramas, con cuatro GPU A100, batch global de 48, LR constante de 1e-5 y precisión BF16. El repositorio ocupa 12 GB e incluye únicamente los pesos de evaluación (model.pt), la configuración, las estadísticas del dataset y el código de inferencia empaquetado, sin estado de reanudación del entrenamiento.

Su relevancia es acotada: se trata de un artefacto de investigación reproducible para evaluar políticas de imitación sobre una tarea de ordenación de objetos, no de un modelo listo para producción. El autor no declara tasa de éxito ni rendimiento en validación, y la licencia es "other" heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Long-WAM-YAM; política visuomotora con encoder de propiocepción y decodificador de acciones) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (historial de P48 fotogramas y chunk de acción de 32 pasos) |
| Tipos de cuantizacion | no disponible (pesos en BF16 según el entrenamiento) |
| Idiomas soportados | no disponible (instrucción de tarea en inglés) |
| Licencia | other (sujeta a la licencia del modelo base) |
| Formato de pesos | model.pt (PyTorch), config.yaml, dataset_stats.json, code.zip, requirements-sip.txt |

## Arquitectura y entrenamiento

El modelo parte de Efficient-Large-Model/Long-WAM-YAM mediante ajuste fino supervisado sobre el dataset dddddsds31341/sorting-dolls-lerobot (revisión Git ffca92aece12b85daac426b1b0474065e1ecf165), compuesto por 100 demostraciones y 168.126 fotogramas. La política consume tres cámaras (top_head, hand_left, hand_right) con un layout procesado de 384 x 320 píxeles, mantiene un historial de P48 observaciones y emite chunks de 32 pasos de acción. Las acciones son objetivos absolutos de 14 dimensiones: 6 articulaciones más pinza del brazo izquierdo y 6 articulaciones más pinza del brazo derecho, en unidades originales de la pinza.

El entrenamiento se ejecutó en cuatro A100 con batch de 12 por GPU y acumulación 1 (batch global 48), optimizador AdamW con weight decay 0.01, LR constante de 1e-5, semilla 42 y BF16 con ZeRO-1. La normalización es z-score específica de la tarea, sin recorte de los valores normalizados, y debe aplicarse con las estadísticas incluidas en dataset_stats.json. El checkpoint no incluye estado de optimizador, scheduler ni RNG, por lo que no sirve para reanudar el entrenamiento. La inferencia requiere además los assets del VAE Wan2.2, el encoder de texto UMT5 y su tokenizador, que no se distribuyen en este repositorio.

## Capacidades

- Control visuomotor bimanual: genera trayectorias de 14 dimensiones para dos brazos con pinzas a partir de tres vistas de cámara.
- Ejecución de una instrucción de tarea concreta: ordenar cinco muñecas rusas de menor a mayor, de izquierda a derecha.
- Condicionamiento por historial: usa P48 fotogramas previos para mantener coherencia temporal.
- Predicción por chunks: emite bloques de 32 acciones, lo que reduce la frecuencia de inferencia.
- Integración con el stack Long-WAM: carga mediante longwam.inference.load_run_config y load_model con expected_step=20000.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo, visión general, audio ni modo de pensamiento.

## Casos de uso

- Evaluación reproducible de políticas de imitación: permite replicar el paso 20.000 de un entrenamiento concreto y comparar variantes del modelo base bajo las mismas estadísticas y configuración.
- Investigación en manipulación bimanual: sirve para estudiar el control coordinado de dos brazos con pinzas en tareas de ordenación de objetos.
- Benchmark interno de tareas de sorting: al fijar una instrucción y un dataset concretos, facilita medir el efecto de cambios en datos, hiperparámetros o arquitectura.
- Estudio de condicionamiento por historial: el uso de P48 fotogramas permite analizar cómo afecta la memoria visual a la estabilidad de la política.
- Pruebas de pipeline de inferencia: el código incluido y requirements-sip.txt permiten validar el flujo de carga, normalización y ejecución de acciones en una máquina de evaluación.
- Docencia y divulgación en robótica: como ejemplo completo de ajuste fino de un modelo visuomotor con estadísticas de dataset y configuración explícitas.
- Comparación de checkpoints intermedios: el paso 20.000 puede contrastarse con otros pasos del mismo entrenamiento para estudiar la evolución del aprendizaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se declara tasa de éxito del robot ni rendimiento en conjuntos reservados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 12 GB y los pesos se entrenaron en BF16, por lo que se necesita al menos una GPU con memoria suficiente para el checkpoint más los assets del VAE Wan2.2 y el encoder UMT5.
- GPU de entrenamiento documentadas: 4 x A100 con batch 12 por GPU.
- GPU recomendadas para inferencia: A100 o H100 por la carga de los modelos auxiliares; no se confirma que quepa en GPU de consumo.
- Despliegue: el código propio de Long-WAM (longwam.inference) con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No se declara tasa de éxito ni rendimiento en validación; el checkpoint es de evaluación, no una política validada para producción.
- El checkpoint no contiene estado completo para reanudar el entrenamiento (sin optimizador, scheduler ni RNG).
- Requiere assets externos no incluidos: VAE Wan2.2, encoder de texto UMT5 y tokenizador.
- La normalización z-score es específica de la tarea y debe usarse con las estadísticas de este run; mezclar estadísticas de otros runs invalida los resultados.
- Está entrenado para una única instrucción y un único dataset; no generaliza a otras tareas sin nuevo ajuste.
- Licencia "other" sujeta a la del modelo base Efficient-Large-Model/Long-WAM-YAM; es necesario revisar sus términos antes de cualquier uso comercial.
- Riesgo de sobreajuste a las 100 demostraciones y a las condiciones de cámara del dataset.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera de la distribución de entrenamiento.
- El código ZIP excluye datasets, checkpoints, assets, entornos, cachés, logs y secretos; hay que adaptar las rutas en la máquina de evaluación.

## Enlaces

- Repositorio del modelo: https://huggingface.co/dddddsds31341/Long-WAM-Sorting-Dolls-30k-Step-20000
- Modelo base: https://huggingface.co/Efficient-Large-Model/Long-WAM-YAM
- Dataset: https://huggingface.co/datasets/dddddsds31341/sorting-dolls-lerobot
- Licencia del modelo base: https://huggingface.co/Efficient-Large-Model/Long-WAM-YAM
