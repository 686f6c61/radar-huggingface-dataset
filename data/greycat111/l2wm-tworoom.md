# greycat111/L2WM-TwoRoom

## Resumen

L²WM-TwoRoom es un checkpoint de un modelo del mundo (world model) desarrollado por Yupu Yao y Lu Cheng (Pennsylvania State University) para el entorno TwoRoom, asociado al artículo "The Geometry of Action-Induced Change in World Models". A diferencia de un modelo de lenguaje, su función es predecir transiciones de estado visuales: recibe observaciones y acciones y estima el siguiente estado latente del entorno.

El modelo mantiene un estado latente de 192 dimensiones y lo actualiza mediante un operador dependiente del historial de rango 32 con cuatro cabezas. El checkpoint publicado corresponde al diccionario de estado de PyTorch de la época 10 y se acompaña de instrucciones de descarga y evaluación mediante un script `eval.py` del proyecto L²WM.

Es relevante para investigación en planificación visual y aprendizaje de modelos del mundo, aunque su alcance es muy acotado (un único entorno, TwoRoom) y el repositorio no publica información sobre licencia, idiomas, parámetros totales ni benchmarks. La evaluación requiere el conjunto de datos TwoRoom instalado y clonar el repositorio de código.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo del mundo basado en estado latente de 192 dimensiones actualizado por un operador dependiente del historial de rango 32 con cuatro cabezas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible; el predictor utiliza tres estados latentes y cinco controles de entorno por bloque de acción |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch state dict (`weights.pt`) más `config.json` |

## Arquitectura y entrenamiento

La model card describe un predictor de transiciones visuales para el entorno TwoRoom. El núcleo es un estado latente de 192 dimensiones que se actualiza mediante un operador dependiente del historial con rango 32 y cuatro cabezas. El predictor opera con tres estados latentes y cinco controles de entorno por cada bloque de acción, lo que sugiere una formulación secuencial por bloques más que una arquitectura transformer de lenguaje estándar.

No se dispone de información sobre el número de tokens o episodios de entrenamiento, la composición del dataset TwoRoom, ni sobre el uso de técnicas de optimización como RLHF o DPO, que no aplican a este tipo de modelo. El checkpoint corresponde a la época 10 del entrenamiento según la model card. No se detallan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Predicción de transiciones de estado visual en el entorno TwoRoom.
- Mantenimiento de un estado latente de 192 dimensiones actualizado de forma dependiente del historial.
- Procesamiento de bloques de acción con cinco controles de entorno y tres estados latentes.
- Evaluación reproducible mediante el script `eval.py` del proyecto L²WM con el dataset TwoRoom.
- No es un modelo de lenguaje: no genera texto, código ni matemáticas.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no aplica / no disponible.

## Casos de uso

- Investigación en planificación visual: usar el modelo para predecir transiciones en TwoRoom y evaluar la calidad de las representaciones latentes frente a otros checkpoints de la colección L²WM.
- Planificación basada en modelo (model-based planning): emplear el predictor como simulador interno para evaluar secuencias de acciones antes de ejecutarlas en el entorno.
- Estudio de la geometría de cambios inducidos por acciones: reproducir los experimentos del artículo "The Geometry of Action-Induced Change in World Models" con este checkpoint como referencia.
- Comparación de checkpoints de la colección L²WM: contrastar el rendimiento del checkpoint TwoRoom (época 10) con los otros tres checkpoints publicados.
- Prototipado de representaciones latentes: aprovechar el estado latente de 192 dimensiones como representación compacta del entorno para tareas aguas abajo de aprendizaje por refuerzo.
- Reproducibilidad de resultados académicos: ejecutar el comando de evaluación publicado (`python eval.py --config-name=tworoom policy=weights/tworoom`) para validar resultados del artículo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0.0 GB, lo que sugiere un checkpoint pequeño, pero no se especifica el número de parámetros.
- GPU recomendadas: no disponible. Dado el tamaño aparentemente reducido del checkpoint y el uso de PyTorch, es probable que funcione en GPU convencionales o incluso en CPU, aunque no está documentado.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: PyTorch con el script `eval.py` del proyecto L²WM; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / estado | Licencia | Disponibilidad |
|---|---|---|---|---|
| L²WM-TwoRoom | Estado latente de 192 dimensiones, operador de rango 32 | Tres estados latentes por bloque | no disponible | Hugging Face (`greycat111/L2WM-TwoRoom`) |
| Otros checkpoints L²WM | Misma familia L²WM | no disponible | no disponible | Colección `greycat111/l2wm` en Hugging Face |
| Modelos del mundo de referencia en TwoRoom | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar parámetros, contexto, rendimiento ni licencia con alternativas concretas.

## Limitaciones y advertencias

- Entorno único: el modelo está especializado en TwoRoom; no se documenta generalización a otros entornos.
- Licencia no especificada: no hay información sobre la licencia, por lo que el uso comercial no está confirmado y debe consultarse con el autor.
- Sin benchmarks publicados: no hay métricas de rendimiento en la información disponible.
- Dependencia del código y del dataset: la evaluación requiere clonar el repositorio `yupuyao/l2wm` y disponer del dataset TwoRoom.
- Repositorio con pocas descargas (29) y sin likes: proyecto de investigación reciente (creado el 23 de diciembre de 2026), sin validación comunitaria extensa.
- No es un modelo de lenguaje: no debe esperarse generación de texto, código ni capacidades multilingües.
- Checkpoint de época 10: la model card no indica si es la mejor época ni ofrece comparativa con otras épocas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/greycat111/L2WM-TwoRoom
- Colección de los cuatro checkpoints L²WM: https://huggingface.co/collections/greycat111/l2wm-6b2c0234d4088ad35e103a13
- Artículo: https://arxiv.org/abs/2612.39633
- Código: https://github.com/yupuyao/l2wm
