# Jakgal9/Vega-2.5-Lens

## Resumen

Vega 2.5 Lens es un modelo de política robótica basado en ACT (Action Chunking Transformer) publicado por el usuario Jakgal9 en Hugging Face bajo la librería LeRobot. No es un modelo de lenguaje: es una política de imitación entrenada para controlar el brazo izquierdo de un robot ALOHA 2 en el simulador MuJoCo, resolviendo una tarea de clasificación de formas (introducir un bloque aleatorio —círculo, cuadrado o rectángulo— en el orificio correspondiente con una holgura de 3,5 mm).

La particularidad de esta variante "Lens" respecto al checkpoint base Vega 2.5 es que aplica *temporal ensembling* en inferencia: los pesos son idénticos, pero la configuración cambia (`temporal_ensemble_coeff = 0.01` y `n_action_steps = 1`). El modelo predice un chunk de 100 acciones por fotograma y el robot ejecuta una media ponderada de todas las predicciones para el fotograma actual, con pesos w_i = exp(-0,01·i). El repositorio ocupa 0,2 GB y contiene 51.670.663 parámetros en formato safetensors.

Es relevante como ejemplo reproducible de cómo un cambio únicamente en la configuración de inferencia (sin reentrenar) modifica el comportamiento de una política de imitación, y como parte de una familia de checkpoints (Luna 1.0, Vega 2.0, Vega 2.5, Ikar 2.6, Polaris 3.0) que documenta el proceso de entrenamiento y sus fallos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política robótica; chunk de 100 acciones por fotograma) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Tamano del repositorio | 0,2 GB |
| Configuracion de inferencia | `temporal_ensemble_coeff = 0.01`, `n_action_steps = 1` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT, un transformer de *action chunking* para aprendizaje por imitación. En cada fotograma predice un chunk de 100 acciones; con temporal ensembling activado, la acción ejecutada es la media ponderada exponencialmente de todas las predicciones disponibles para ese fotograma, con decaimiento 0,01 y el índice i = 0 correspondiendo a la predicción más antigua.

Los pesos son idénticos a los de Vega 2.5; la única diferencia es la configuración de inferencia. La tarea de entrenamiento es un sorter de formas sobre el brazo izquierdo de ALOHA 2 en MuJoCo: un bloque aleatorio (círculo, cuadrado o rectángulo) debe insertarse en el orificio correspondiente con 3,5 mm de holgura. La model card remite a la ficha de Vega 2.5 para la descripción completa del entrenamiento; en la información disponible no se detallan el número de tokens, la composición del dataset ni si se empleó RLHF o DPO (no aplica a una política de imitación).

## Capacidades

- Control robótico por imitación: genera chunks de 100 acciones a partir de observaciones del entorno simulado.
- Temporal ensembling: promedia ponderadamente las predicciones solapadas para suavizar la ejecución.
- Especialización en una única tarea: inserción de formas geométricas en ALOHA 2 sobre MuJoCo.
- Integración con LeRobot mediante `ACTPolicy.from_pretrained`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Evaluación de temporal ensembling en políticas ACT: comparar Vega 2.5 Lens con Vega 2.5 permite medir el efecto de la configuración de inferencia sin cambiar los pesos, en un entorno controlado con semillas fijas (1000 y 2000).
- Reproducción de experimentos de robótica simulada: cargar la política con LeRobot y ejecutar la tarea de sorter de formas en MuJoCo para validar resultados publicados (42/60 frente a 44/60).
- Estudio de precisión en inserción con tolerancias estrechas: la tarea exige 3,5 mm de holgura, lo que sirve como banco de pruebas para políticas de manipulación fina.
- Base para ajuste fino en tareas de clasificación de formas: los pesos de ACT pueden reentrenarse con nuevos datos de demostración para variantes del sorter.
- Docencia y formación en aprendizaje por imitación: ejemplo completo y pequeño (0,2 GB) para ilustrar action chunking y temporal ensembling.
- Comparación de checkpoints de una misma familia: la model card enlaza Luna 1.0, Vega 2.0, Vega 2.5, Ikar 2.6 (ejemplo de sobreajuste) y Polaris 3.0, lo que facilita análisis de evolución del entrenamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card (30 episodios por semilla):

| Semilla | Vega 2.5 Lens | Vega 2.5 (sin ensembling) |
|---|---|---|
| 1000 | 22/30 | 25/30 |
| 2000 | 20/30 | 19/30 |
| Total | 42/60 (70 %) | 44/60 (73 %) |

El temporal ensembling no mejora el resultado agregado en esta tarea; el rendimiento es ligeramente inferior (70 % frente a 73 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,67 M de parámetros y pesos safetensors de 0,2 GB, la huella es reducida y cabe en GPU de consumo.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos ~1 GB de VRAM libre es suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna (RTX 3060, RTX 4090, etc.), aunque no se especifica en la ficha.
- Opciones de despliegue: LeRobot (`lerobot.policies.act.modeling_act.ACTPolicy`) y entorno MuJoCo para la simulación; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a una política robótica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Resultado | Licencia |
|---|---|---|---|---|
| Vega 2.5 Lens | 51,67 M | Sorter de formas ALOHA 2 (MuJoCo) | 42/60 (70 %) | no disponible |
| Vega 2.5 | no disponible | Sorter de formas ALOHA 2 (MuJoCo) | 44/60 (73 %) | no disponible |
| Luna 1.0 / Luna 1.0 Lens | no disponible | Primera versión de la familia | no disponible | no disponible |
| Vega 2.0 / Vega 2.0 Lens | no disponible | Más datos y entrenamiento más largo | no disponible | no disponible |
| Ikar 2.6 | no disponible | Ejemplo de sobreajuste | no disponible | no disponible |
| Polaris 3.0 | no disponible | Modelo final de la familia | no disponible | no disponible |

No se dispone de comparativas con políticas ACT externas a la familia del autor en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Especialización extrema: solo resuelve la tarea de sorter de formas en ALOHA 2 sobre MuJoCo; no generaliza a otros robots, tareas o entornos reales sin reentrenamiento.
- El temporal ensembling reduce ligeramente el éxito agregado (70 % frente a 73 %), aunque mejora en la semilla 2000.
- Evaluación limitada a dos semillas y 30 episodios por semilla; la varianza entre semillas es apreciable (22/30 frente a 20/30).
- No hay información sobre sesgos, alucinación ni comportamiento fuera de distribución.
- El repositorio no incluye datos de entrenamiento ni detalles de la composición del dataset en esta ficha; se remite a Vega 2.5.
- Sin descargas ni likes en el momento de la consulta; modelo de uso experimental, no validado en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Jakgal9/Vega-2.5-Lens
- Vega 2.5 (modelo base): https://huggingface.co/Jakgal9/Vega-2.5
- Luna 1.0: https://huggingface.co/Jakgal9/Luna-1.0
- Luna 1.0 Lens: https://huggingface.co/Jakgal9/Luna-1.0-Lens
- Vega 2.0: https://huggingface.co/Jakgal9/Vega-2.0
- Vega 2.0 Lens: https://huggingface.co/Jakgal9/Vega-2.0-Lens
- Ikar 2.6: https://huggingface.co/Jakgal9/Ikar-2.6
- Polaris 3.0: https://huggingface.co/Jakgal9/Polaris-3.0
