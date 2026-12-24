# EnderXie2024/Tutor-Velm

## Resumen
Tutor-Velm es un conjunto de adaptadores LoRA y trayectorias de evaluación publicados por EnderXie2024, derivados de ejecuciones de GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3.5-9B. El objetivo declarado es entrenar a un tutor mediante interacción con estudiantes simulados, dentro de un piloto denominado teachlab RQ3, y medir si la puntuación de recompensa y la puntuación de un estudiante de referencia ("gold learner") evolucionan de forma correlacionada durante el entrenamiento.

A diferencia de un modelo publicado de forma convencional, este repositorio contiene principalmente artefactos de investigación: adaptadores LoRA de rango 32 (aproximadamente 223 MB cada uno) guardados en formato safetensors, junto con registros por paso de entrenamiento (`steps.jsonl`), evaluaciones (`evals.jsonl`), configuraciones (`args.json`) y trayectorias comprimidas (`evals/s<k>.jsonl.gz`). El tamaño total del repositorio es de 15,1 GB, lo que se explica por la acumulación de checkpoints de adaptadores y trayectorias de evaluación.

Su relevancia es metodológica más que de producto: ofrece trazas reproducibles de GRPO con diferentes "estudiantes de recompensa" (real, diálogo, simulación de estudiante, roleplay, sin misceláneo) y una regla de parada temprana documentada, lo que resulta útil para investigadores que estudian el alineamiento de tutores, el sesgo de recompensa y la correlación entre recompensa simulada y evaluador de referencia. No se dispone de datos de licencia, idiomas ni benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-9B) con adaptadores LoRA de rango 32 |
| Parametros totales | 9B en el modelo base (tamaño aproximado declarado en el identificador del modelo); los adaptadores LoRA ocupan aproximadamente 223 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usa un límite de respuesta de 12.000 tokens, no la ventana de contexto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptadores LoRA PEFT); trayectorias en JSONL comprimido (.jsonl.gz) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-9B como policy, con el modo de razonamiento activado ("thinking on") y un límite de 12.000 tokens por respuesta. Sobre él se entrenan adaptadores LoRA de rango 32 con tasa de aprendizaje 3e-5 y semilla 0 mediante GRPO. Cada paso de entrenamiento utiliza 8 casos con 8 sesiones muestreadas por caso (grupo de 8), con 100 pasos planificados por ejecución, ampliables; la ejecución `notes_dialogue` se extendió a 200 pasos con una regla de parada temprana (`converge: true`, `converge_from: 140`). La evaluación se realiza cada 10 pasos sobre 60 sesiones reservadas, con un error estándar de ruido aproximado de 0,035.

El diseño experimental compara distintos "estudiantes de recompensa" frente a un mismo evaluador de referencia: `notes_real` (recompensa = gold), `notes_dialogue`, `notes_studentsim`, `notes_roleplay`, `notes_nomisc` y variantes `table_*`. Cada ejecución guarda adaptadores `s<k>` (k = 10, 20, ...), evaluaciones y registros por paso. El entrenamiento se repartió entre dos hosts con A100 de 80 GB (drivers 580 y 570, con librerías de compatibilidad CUDA 13.0); los cambios de host en los pasos 100 (notes_dialogue) y 60-70 (notes_studentsim) están documentados para poder verificar posibles efectos.

## Capacidades
- Generación de texto y razonamiento en modo "thinking" heredado del modelo base.
- Tarea principal: tutoring, es decir, interacción con estudiantes en sesiones multi-turno con notas y tablas asociadas.
- Entrenamiento con aprendizaje por refuerzo (GRPO) para optimizar respuestas de tutoría según la recompensa del estudiante simulado.
- Producción de trayectorias de evaluación y métricas por paso (recompensa, KL, sesiones fallidas, tiempos).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades de visión y audio: no disponibles.

## Casos de uso
- Investigación en alineamiento de tutores: usar las trayectorias y métricas de `evals.jsonl` para analizar si la recompensa simulada predice el desempeño frente a un evaluador de referencia, y detectar posibles desviaciones de recompensa.
- Estudio de sesgo de recompensa en RL: comparar las ejecuciones (`notes_real`, `notes_dialogue`, `notes_studentsim`, `notes_roleplay`, `notes_nomisc`) para medir cómo distintas simulaciones de estudiante afectan al modelo final.
- Reproducción de experimentos de GRPO: partir de `args.json` y `args_first100.json` para replicar una ejecución línea base sobre Qwen3.5-9B con LoRA de rango 32 y muestra de 8 por caso.
- Análisis de estabilidad de entrenamiento: usar `steps.jsonl`, `converge.jsonl` y los cambios de host documentados para evaluar el efecto de la infraestructura en la curva de aprendizaje.
- Generación de datos de tutoría: emplear el adaptador entrenado para producir diálogos de tutor con notas o tablas, y filtrarlos mediante un evaluador de referencia.
- Validación de reglas de parada temprana: estudiar la regla de convergencia (comparación de medias móviles de 3 y 20 pasos) sobre los registros de `notes_dialogue`.
- Laboratorio de evaluación de estudiantes simulados: contrastar simuladores de estudiante (diálogo, simulación, roleplay) como señales de recompensa en un entorno controlado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La única métrica cuantitativa documentada es el error estándar del ruido de evaluación: aproximadamente 0,035.

## Requisitos de hardware
- Inferencia: el modelo base Qwen3.5-9B requiere, como orden de magnitud, varios GB de VRAM; no se dispone de cifras oficiales en la información proporcionada. Los adaptadores LoRA individuales ocupan aproximadamente 223 MB.
- Entrenamiento: las ejecuciones se realizaron en NVIDIA A100 80 GB (driver 580 con CUDA 13.0 en el primer host; driver 570 con librerías de compatibilidad CUDA 13.0 en el segundo).
- Cabida en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: el repositorio usa la librería PEFT; no se detallan otras opciones (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles; los tiempos registrados por paso están en `steps.jsonl` de cada ejecución.
- Almacenamiento: el repositorio completo ocupa 15,1 GB, por lo que conviene descargar solo la ejecución y el checkpoint deseados.

## Comparativa con modelos similares
No disponible: la información proporcionada no incluye modelos comparables ni valores de rendimiento de referencia (a diferencia del modelo base Qwen/Qwen3.5-9B, no se ofrecen resultados comparativos).

## Limitaciones y advertencias
- Licencia no declarada: no queda claro si se permite uso comercial o redistribución de los adaptadores; conviene consultar con el autor antes de reutilizarlos.
- Repositorio de investigación, no de producto: los artefactos son adaptadores y registros de un piloto RQ3, sin garantía de calidad de producción.
- Fuerte dependencia del evaluador: la calidad del tutor está condicionada por la fidelidad del estudiante simulado o de referencia utilizado como recompensa.
- Sesgos: al derivarse de un modelo base y de un entorno sintético de tutoría, no se detallan sesgos mitigados ni evaluaciones demográficas.
- Alucinación: no se ha documentado evaluación de veracidad ni mitigación específica.
- Idiomas: no se indica qué idiomas soporta, por lo que no puede asumirse cobertura multilingüe.
- Cambios de infraestructura: los cambios de host en los pasos 100 y 60-70 pueden introducir variaciones; los propios autores indican que conviene comprobarlas.
- Registros parciales: `evals.jsonl`, `steps.jsonl` y `args.json` se actualizan en cada push y pueden ir por delante del último `s<k>` publicado.
- Uso de etiquetas think: el entrenamiento activa el modo de razonamiento del modelo base; los pipelines de inferencia deben contemplar las etiquetas think.

## Enlaces
- Hugging Face: https://huggingface.co/EnderXie2024/Tutor-Velm
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Ejecuciones y artefactos: `https://huggingface.co/EnderXie2024/Tutor-Velm/tree/main` (layout detallado en el README: `adapters/`, `evals/`, `args.json`)
- Papers, blogs, repos y demos adicionales: no disponibles en la información proporcionada.
