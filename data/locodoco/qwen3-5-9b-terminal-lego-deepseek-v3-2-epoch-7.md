# locodoco/qwen3.5-9b-terminal-lego-deepseek-v3.2-epoch-7

## Resumen

`locodoco/qwen3.5-9b-terminal-lego-deepseek-v3.2-epoch-7` es un ajuste fino supervisado (SFT) de Qwen/Qwen3.5-9B orientado a tareas de terminal en modo texto. Lo publica el usuario locodoco y se entrena sobre el subconjunto `deepseek` de un conjunto de datos emparejado derivado de Lego-X/Terminal-Lego-Traj-8k, con trayectorias generadas por el profesor DeepSeek-V3.2.

El modelo conserva la arquitectura multimodal image-text-to-text del checkpoint base (etiquetado como `qwen3_5` en Hugging Face), pero el entrenamiento solo actualiza los parámetros de texto y la cabeza de salida: los pesos de visión y de predicción multi-token permanecen congelados. El ajuste se prolonga durante 7 épocas sobre 5.296 tareas por época, con una secuencia máxima de entrenamiento de 16.384 tokens.

Su relevancia es acotada pero específica: es un checkpoint intermedio de una serie experimental (épocas 1, 3 y 7 comparten ejecución) para evaluar cómo un modelo de 9B se adapta a la generación de comandos y flujos de trabajo en terminal cuando se le destila con trayectorias de un profesor de mayor tamaño. La licencia Apache 2.0 heredada del base facilita su uso y redistribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `qwen3_5` (image-text-to-text), con módulos de visión y predicción multi-token congelados durante el SFT |
| Parámetros totales | No disponible (el recuento de parámetros de la ficha de Hugging Face está sin verificar) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; la secuencia máxima de entrenamiento fue de 16.384 tokens |
| Tipos de cuantización | No disponible (el repo contiene safetensors en precisión de entrenamiento) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del checkpoint Qwen3.5 original) |
| Formato de pesos | safetensors (librería `transformers`); tamaño del repo 19,3 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal de la familia Qwen3.5 con capacidad de entrada de imagen y texto. El ajuste fino supervisado actualiza todos los parámetros del modelo de texto y la cabeza de salida, mientras que los pesos de visión y de predicción multi-token quedan sin modificar. La pérdida se calcula únicamente sobre el contenido del asistente y los tokens de fin de turno, lo que es coherente con un objetivo de destilación de trayectorias de terminal.

Los datos proceden del subconjunto `deepseek` del dataset `locodoco/terminal-lego-qwen35-matched-5296`, derivado de Lego-X/Terminal-Lego-Traj-8k y emparejado con trayectorias generadas por DeepSeek-V3.2. Se completaron 7 épocas con 5.296 tareas por época, 4.634 pasos de optimizador, 228.900.966 tokens de entrada y 89.562.564 tokens supervisados acumulados. El optimizador es AdamW con β = (0,9; 0,95) y sin weight decay, con 34 pasos de calentamiento hasta una tasa de aprendizaje de 1e-5 y decaimiento coseno por época. El lote global es de 8 trayectorias y la secuencia máxima de entrenamiento es de 16.384 tokens. Los checkpoints de las épocas 1, 3 y 7 comparten ejecución y arrastran el estado del optimizador.

## Capacidades

- Generación de texto y conversación multi-turno con la plantilla de chat de Qwen3.5.
- Generación de comandos y flujos de trabajo de terminal en modo texto, objetivo principal del ajuste.
- Razonamiento de varios pasos orientado a tareas de línea de comandos, aprendido por imitación de trayectorias de DeepSeek-V3.2.
- Capacidad multimodal de entrada imagen-texto heredada del base, aunque los pesos de visión no se actualizaron en este SFT.
- Modo de razonamiento desactivable mediante la plantilla de chat (`enable_thinking=False`), que es la configuración usada durante el entrenamiento.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistencia interactiva en terminal: el modelo puede proponer comandos de shell a partir de una descripción en lenguaje natural, aprovechando que fue ajustado sobre trayectorias reales de tareas de terminal con hasta 16.384 tokens de contexto de entrenamiento.
- Automatización de scripts de administración de sistemas: generación de secuencias de comandos para tareas repetitivas (copias de seguridad, inspección de logs, gestión de procesos) en un entorno aislado antes de su ejecución.
- Agente de depuración de errores: dado un mensaje de error y el historial de comandos previos, el modelo puede proponer pasos de diagnóstico sucesivos gracias a su entrenamiento en razonamiento multi-paso destilado.
- Generación de documentación de procedimientos: a partir de una trayectoria de terminal, producir una explicación paso a paso de lo ejecutado y de sus efectos.
- Evaluación comparativa de destilación: al existir checkpoints en las épocas 1, 3 y 7 de la misma ejecución, sirve para estudiar la evolución de la calidad de las trayectorias generadas a lo largo del entrenamiento.
- Investigación en ajuste fino supervisado de modelos multimodales: permite analizar el efecto de congelar los módulos de visión y de predicción multi-token mientras se adapta únicamente la pila de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, el repositorio ocupa 19,3 GB en safetensors, lo que sugiere pesos en precisión de 16 bits para un modelo de aproximadamente 9B parámetros; la VRAM real dependerá de la cuantización elegida.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del repositorio, una GPU con 24 GB de VRAM (por ejemplo, RTX 4090) sería el mínimo razonable para cargar los pesos en 16 bits, y GPUs de centro de datos (A100, H100) para mayor throughput o contextos largos.
- Cabe en GPU de consumo: no disponible de forma confirmada; con cuantizaciones de 4 u 8 bits sería viable en GPUs de consumo de 16-24 GB, pero no se aportan datos oficiales.
- Opciones de despliegue: el modelo usa la librería `transformers` y la plantilla de chat de Qwen3.5. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de alternativas comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Cualitativamente, el modelo se sitúa en la categoría de ajustes finos de Qwen3.5-9B para tareas de terminal, y sus alternativas naturales serían otros checkpoints de la misma serie (épocas 1 y 3) y el propio Qwen/Qwen3.5-9B sin ajustar, ninguno de los cuales cuenta con métricas publicadas en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un ajuste sobre trayectorias de un profesor concreto (DeepSeek-V3.2), puede heredar los sesgos de ese profesor y de la distribución de Terminal-Lego-Traj-8k.
- Riesgo de alucinación: la propia model card advierte de revisar los comandos generados antes de ejecutarlos en un entorno aislado, lo que indica que no se garantiza la corrección de las salidas.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; la longitud de contexto de inferencia no está documentada, aunque el entrenamiento usó secuencias de hasta 16.384 tokens.
- Restricciones de licencia: Apache 2.0 heredada del checkpoint Qwen3.5 original; los pesos han sido modificados mediante SFT. El paquete incluye pesos de inferencia y tokenizador, pero no el estado del optimizador ni los registros de entrenamiento.
- Caveats para producción: el modelo es un checkpoint intermedio de una serie experimental (época 7 de una ejecución compartida), con 0 descargas y 0 likes en el momento de la consulta, y sin benchmarks publicados. Debe usarse con la plantilla de chat de Qwen3.5 y `enable_thinking=False` para reproducir las condiciones de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/locodoco/qwen3.5-9b-terminal-lego-deepseek-v3.2-epoch-7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Dataset de entrenamiento: https://huggingface.co/datasets/locodoco/terminal-lego-qwen35-matched-5296/tree/main/deepseek
- Dataset origen: https://huggingface.co/datasets/Lego-X/Terminal-Lego-Traj-8k/tree/02279e0bdcfde03ebdbddca4c9a7e696c941fe88
