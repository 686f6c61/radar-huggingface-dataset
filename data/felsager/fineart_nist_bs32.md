# felsager/fineart_nist_bs32

## Resumen

FineART-VLA es una política robótica de extremo a extremo desarrollada por Scale AI y Hugging Face que extiende el modelo π₀.₅ (pi05) de Physical Intelligence con una cabeza de lenguaje entrenada. El modelo combina un componente de "Sistema 2" que predice la siguiente subtarea en lenguaje natural con un experto de acciones basado en flow matching ("Sistema 1") que ejecuta dicha subtarea. Esta arquitectura de dos sistemas permite descomponer tareas de manipulación complejas en pasos lingüísticos interpretables.

El modelo se ha entrenado mediante ajuste fino del checkpoint base `lerobot/pi05_base` sobre el conjunto de datos bimanual FineART, anotado densamente a nivel de subtarea. La versión publicada en este repositorio (`felsager/fineart_nist_bs32`) es un ajuste específico para un robot UR5e con mano equipada, orientado a tareas de ensamblaje tipo NIST (ensamblaje de piezas geométricas: clavijas cuadradas y redondas, engranajes de varios tamaños).

La relevancia de esta ficha radica en que se trata de un modelo de robótica de manipulación con un enfoque novedoso de integración lenguaje-acción, aunque la información pública disponible es limitada: no se han publicado resultados de evaluación en el repositorio y el modelo tiene cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) de dos sistemas: VLM con cabeza de lenguaje (Sistema 2) + experto de acciones con flow matching (Sistema 1); basado en π₀.₅ |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo genera subtareas en lenguaje, pero no se especifican idiomas) |
| Licencia | gemma |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

FineART-VLA parte de π₀.₅, un modelo vision-language-action que combina un VLM preentrenado con un experto de acciones. La innovación principal es la adición de una cabeza de lenguaje entrenada que predice la siguiente subtarea en lenguaje natural (Sistema 2), que luego guía la ejecución del experto de acciones mediante flow matching (Sistema 1). El entrenamiento emplea una técnica de "aislamiento de conocimiento" (knowledge insulation) para proteger el VLM preentrenado durante el ajuste fino, evitando el olvido catastrófico de las capacidades visuales y lingüísticas originales.

El ajuste fino se realizó sobre el dataset `felsager/isaac_nist_v1`, compuesto por 1500 episodios y 1.288.217 fotogramas a 30 FPS, con cinco tareas de ensamblaje: clavija cuadrada grande, clavija redonda grande, engranaje mediano, engranaje grande y engranaje pequeño. La configuración de entrenamiento indica 240.000 pasos, batch size de 4, optimizador AdamW, learning rate de 5e-05, semilla 0 y LeRobot 0.6.2. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de las tareas enumeradas.

## Capacidades

- Manipulación robótica bimanual de extremo a extremo sobre un robot UR5e con mano equipada (`ur5e_hand_e`).
- Predicción de subtareas en lenguaje natural (Sistema 2) antes de la ejecución motora, lo que aporta interpretabilidad al proceso de decisión.
- Ejecución de acciones continuas de 10 dimensiones mediante flow matching (Sistema 1).
- Percepción visual a partir de dos cámaras: `top` y `wrist`, con resolución 480x640 y 3 canales.
- Procesamiento de estado proprioceptivo de 10 dimensiones (`observation.state`).
- Ejecución de tareas de ensamblaje de precisión: clavijas cuadradas y redondas, engranajes de varios tamaños.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso genérico fuera del ámbito de la política robótica.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Ensamblaje automatizado de piezas geométricas en línea de producción: el modelo ejecuta tareas de inserción de clavijas y engranajes sobre un UR5e, adecuado para células de fabricación con piezas estandarizadas tipo NIST.
- Investigación en políticas VLA de dos sistemas: sirve como referencia reproducible para estudiar la integración de predicción lingüística de subtareas con ejecución motora mediante flow matching.
- Benchmark de manipulación de precisión: las cinco tareas de ensamblaje permiten evaluar la robustez de políticas de imitación en operaciones que requieren alineación fina.
- Prototipado de robots bimanuales en laboratorio: el modelo se puede desplegar con `lerobot-rollout` sobre hardware UR5e para validar flujos de trabajo de imitación antes de escalar a producción.
- Generación de datos de entrenamiento aumentados: la capacidad de predecir subtareas en lenguaje puede emplearse para anotar automáticamente nuevas demostraciones y ampliar el dataset.
- Educación y formación en robótica: la separación explícita entre "pensar la subtarea" y "ejecutarla" facilita la explicación didáctica de arquitecturas VLA en cursos de robótica.
- Integración en pipelines de LeRobot: el modelo se entrena y despliega con las herramientas estándar de LeRobot, lo que facilita su incorporación en flujos de trabajo existentes de la comunidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 285,7 GB, pero este dato no permite inferir directamente el tamaño de los pesos ni la VRAM necesaria, ya que puede incluir checkpoints intermedios, optimizadores y otros artefactos.
- GPU recomendadas: no disponible en la información proporcionada. Por el tipo de modelo (VLA con dos cámaras y VLM de fondo), se requiere una GPU con capacidad suficiente para el VLM base, pero no se especifica.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia y `lerobot-train` para entrenamiento), con soporte de CUDA (`--policy.device=cuda`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FineART-VLA (este) | no disponible | no disponible | sin evaluación publicada | gemma | Hugging Face (0 descargas) |
| lerobot/pi05_base | no disponible | no disponible | no disponible en esta ficha | no disponible | Hugging Face (modelo base) |
| Otras políticas VLA de LeRobot | no disponible | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría. El modelo base `lerobot/pi05_base` es la referencia directa, pero no se han encontrado en la información proporcionada métricas comparables de rendimiento, parámetros o contexto para ninguno de los dos.

## Limitaciones y advertencias

- No se han publicado resultados de evaluación: no hay evidencia empírica de la tasa de éxito de la política en las tareas para las que fue entrenada.
- El modelo está ajustado para un robot concreto (`ur5e_hand_e`) y una configuración de cámaras específica (`top`, `wrist`); no es directamente transferible a otro hardware sin reentrenamiento.
- El dominio de tareas es muy acotado: cinco tareas de ensamblaje de piezas geométricas. No se documenta generalización a otros objetos o escenarios.
- Riesgo de sobreajuste al dataset `isaac_nist_v1` (1500 episodios, 1,29 M de fotogramas) y a las condiciones de iluminación, posiciones y distractores presentes en la recogida de datos.
- La licencia `gemma` impone restricciones de uso que deben revisarse antes de un despliegue comercial; no se detallan en la información disponible los términos concretos aplicables a este modelo derivado.
- El tamaño del repositorio (285,7 GB) sugiere la presencia de múltiples checkpoints o artefactos de entrenamiento, lo que puede complicar el despliegue en entornos con almacenamiento limitado.
- No se especifican los idiomas soportados por la cabeza de lenguaje, lo que limita la evaluación de su comportamiento multilingüe.
- El modelo tiene cero descargas y cero likes, lo que indica que no ha sido validado por la comunidad.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado con datos de simulación o laboratorio, puede heredar sesgos de las condiciones de recogida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/felsager/fineart_nist_bs32
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/felsager/isaac_nist_v1
- Visualización del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=felsager/isaac_nist_v1
- Guía de LeRobot para fineart_vla: https://huggingface.co/docs/lerobot/main/en/fineart_vla
- Documentación completa de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot en GitHub: https://github.com/huggingface/lerobot
