# kewalk123/snap-robomme-counting-ckpt

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un conjunto de checkpoints de entrenamiento del proyecto SNaP aplicados a tareas de robótica del benchmark RoboMME, concretamente a variantes de conteo (counting). Lo publica el usuario kewalk123 y su contenido son pesos en formato Orbax (propio del ecosistema JAX/Flax) junto con assets, sin estado del optimizador, organizados con la misma estructura de directorios que la raíz del proyecto SNaP en la rama `counting-gcp-20261117`.

El material incluye cuatro rutas de checkpoints: una base de la tarea BinFill con prompting por sub-tarea (45/50 con la sub-tarea correcta), las bases de SwingXtimes y PickXtimes, y una fila LoRA con actor congelado para SwingXtimes que pasa de A200 a B400 con 22/50 en su propia narración. El tamaño del repositorio es de 43,2 GB, coherente con varios checkpoints de un modelo de política robótica con backbone de visión y lenguaje.

Es relevante para quienes reproducen experimentos de manipulación robótica con SNaP y RoboMME, ya que permite reanudar evaluaciones o afinar sobre políticas ya entrenadas sin partir de cero. No obstante, la información pública es mínima: no hay model card descriptiva de arquitectura, parámetros ni datos de entrenamiento, y la licencia figura como "other" sin texto de términos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política robótica del proyecto SNaP; pesos en formato Orbax) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (sin texto de términos publicado) |
| Formato de pesos | Orbax (`params/`) + `assets/`, sin estado del optimizador |

## Arquitectura y entrenamiento

No se dispone de detalles arquitectónicos en la información proporcionada. Por el nombre de las rutas y el formato Orbax, se trata de checkpoints de una política de imitación o aprendizaje por refuerzo del proyecto SNaP, entrenada sobre tareas del benchmark RoboMME (BinFill, SwingXtimes, PickXtimes) con un esquema de "sub-task as prompt" y una variante LoRA con actor congelado. Las rutas indican pasos de entrenamiento concretos (7500, 5000, 3750 y 400) y tamaños de batch (b32, b64).

Los únicos datos de rendimiento publicados en la model card son dos cifras de éxito: 45/50 en BinFill con la sub-tarea verdadera y 22/50 en la fila LoRA de SwingXtimes con su propia narración. No se indica número de tokens, composición del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Ejecución de políticas de manipulación robótica en las tareas BinFill, SwingXtimes y PickXtimes del benchmark RoboMME.
- Condicionamiento por sub-tarea como prompt ("sub-task as prompt"), lo que permite dirigir la política a un paso concreto de la tarea.
- Adaptación mediante LoRA con actor congelado (fila SwingXtimes A200 a B400).
- Reanudación de entrenamiento o evaluación desde checkpoints intermedios.
- No se documentan capacidades de generación de texto, visión general, tool calling ni agentes conversacionales.

## Casos de uso

- Reproducción de experimentos de RoboMME: cargar los checkpoints en la raíz de SNaP y evaluar las políticas BinFill, SwingXtimes y PickXtimes con las mismas condiciones del autor.
- Afinamiento con LoRA: partir del checkpoint de SwingXtimes y entrenar adaptadores con actor congelado para nuevas variantes de la tarea sin reentrenar el backbone.
- Estudio del condicionamiento por sub-tarea: comparar el rendimiento con la sub-tarea verdadera frente a otras formulaciones de prompt.
- Análisis de curvas de entrenamiento: los distintos pasos (3750, 5000, 7500) permiten estudiar la evolución del rendimiento a lo largo del entrenamiento.
- Baseline para investigación en manipulación: usar estas políticas como referencia al probar nuevos algoritmos sobre las mismas tareas.
- Despliegue en simulación: integrar los pesos en un pipeline de evaluación de RoboMME para medir tasas de éxito de forma automatizada.

## Benchmarks y rendimiento

| Tarea / configuración | Métrica | Resultado |
|---|---|---|
| BinFill, sub-task as prompt (paso 7500) | Éxito con sub-tarea verdadera | 45/50 |
| SwingXtimes, LoRA actor congelado (paso 400) | Éxito con narración propia | 22/50 |
| SwingXtimes base (paso 5000) | no disponible | no disponible |
| PickXtimes base (paso 3750) | no disponible | no disponible |

No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 43,2 GB, pero el consumo en inferencia depende de la arquitectura, que no se documenta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable con los datos publicados.
- Despliegue: los pesos en Orbax requieren el stack JAX/Flax del proyecto SNaP; no hay conversión a GGUF, safetensors ni integración con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría con datos verificables de parámetros, contexto o licencia.

## Limitaciones y advertencias

- Repositorio sin model card técnica: no hay información sobre arquitectura, parámetros, datos de entrenamiento ni sesgos.
- Licencia "other" sin texto de términos: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue en producción.
- Pesos en formato Orbax sin estado del optimizador: no sirven para reanudar el entrenamiento tal cual, solo para inferencia o inicialización.
- Rendimiento limitado en la fila LoRA (22/50) y dependiente de la formulación de la sub-tarea (45/50 solo con la sub-tarea verdadera).
- Sin datos de idiomas ni de robustez fuera de las tareas de RoboMME.
- Riesgo de sobreajuste a las condiciones de simulación del benchmark; la transferencia a robots reales no está documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kewalk123/snap-robomme-counting-ckpt
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código o demos del proyecto SNaP o del benchmark RoboMME.
