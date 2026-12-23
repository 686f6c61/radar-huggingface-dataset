# locodoco/qwen3.5-27b-terminal-lego-qwen3.5-plus-epoch-3

## Resumen

`locodoco/qwen3.5-27b-terminal-lego-qwen3.5-plus-epoch-3` es un ajuste fino supervisado (SFT) del modelo Qwen3.5-27B de Qwen, entrenado específicamente para tareas de terminal basadas en texto. Lo desarrolla el usuario locodoco y se publica en Hugging Face con licencia Apache 2.0. El modelo parte del checkpoint base `Qwen/Qwen3.5-27B` y ha sido entrenado sobre el subconjunto `qwen` del dataset `locodoco/terminal-lego-qwen35-matched-5296`, derivado a su vez de `Lego-X/Terminal-Lego-Traj-8k`.

El problema que resuelve es la generación de comandos y flujos de trabajo en terminal: el ajuste se centra en trayectorias generadas por el profesor Qwen3.5-Plus, de modo que el estudiante aprende a emitir comandos, razonar sobre el estado del sistema y completar tareas de shell. Es relevante porque los modelos generalistas suelen fallar en tareas de terminal por falta de datos específicos de dominio, y este fine-tune cubre ese hueco con un conjunto de datos emparejado y reproducible.

El entrenamiento completó 3 épocas sobre 5.296 tareas por época, con 1.986 pasos de optimizador, 77,3 millones de tokens de entrada y 28,2 millones de tokens supervisados, con una longitud máxima de secuencia de 16.384 tokens. Se actualizaron todos los parámetros de texto y la cabeza de salida, mientras que los pesos de visión y de predicción multi-token permanecieron congelados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, multimodal image-text-to-text) |
| Parametros totales | 27B (según el nombre del checkpoint base; no verificado en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (longitud máxima de entrenamiento: 16.384 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-27B, un transformer multimodal de la familia Qwen3.5 con soporte de entrada image-text-to-text. El ajuste fino supervisado actualizó todos los parámetros del modelo de texto y la cabeza de salida; los pesos de visión y de predicción multi-token no se modificaron. Solo los tokens de contenido del asistente y de fin de turno contribuyeron a la pérdida.

El entrenamiento se realizó con AdamW (β = (0,9; 0,95), sin weight decay), 34 pasos de calentamiento hasta una tasa de aprendizaje de 1e-5 y decaimiento coseno en cada época. El batch global fue de 8 trayectorias. Los checkpoints de las épocas 1, 3 y 7 comparten una misma ejecución de entrenamiento por par estudiante-profesor, con el estado del optimizador arrastrado entre épocas. El paquete publicado contiene únicamente los pesos de inferencia y los activos del tokenizador, sin estado del optimizador ni registros de entrenamiento.

## Capacidades

- Generación de texto y comandos de terminal orientados a tareas de shell.
- Razonamiento multi-paso sobre trayectorias de terminal (el dataset de entrenamiento proviene de trayectorias de Terminal-Lego).
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque los pesos de visión no se ajustaron.
- Conversación multi-turno mediante la plantilla de chat de Qwen3.5, con `enable_thinking=False` para coincidir con el entrenamiento.
- Soporte de etiquetas think del modelo base (desactivadas en la configuración recomendada de uso).
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.
- Capacidades multilingües: no disponibles en la ficha.

## Casos de uso

- Automatización de tareas de administración de sistemas: el modelo puede generar secuencias de comandos de shell para operaciones repetitivas (gestión de ficheros, procesos, paquetes) a partir de instrucciones en lenguaje natural, aprovechando su entrenamiento específico en trayectorias de terminal.
- Asistente interactivo de línea de comandos: integrado en una CLI o chatbot, puede interpretar el estado del sistema y proponer el siguiente comando en un flujo multi-turno, con la ventaja de haber visto trayectorias reales de terminal durante el ajuste.
- Generación de scripts de despliegue y CI/CD: el modelo puede redactar scripts de bash o comandos de pipeline a partir de descripciones de tareas, aunque conviene revisar las salidas antes de ejecutarlas en producción.
- Depuración de errores de terminal: dado un mensaje de error y el contexto de los comandos previos, el modelo puede proponer hipótesis y comandos de diagnóstico, gracias a su entrenamiento en trayectorias de resolución de tareas.
- Educación y formación en entornos Linux: el modelo puede explicar comandos y sugerir alternativas en un entorno aislado, sirviendo como tutor interactivo para principiantes.
- Evaluación comparativa de fine-tunes: al compartir ejecución de entrenamiento con los checkpoints de las épocas 1 y 7, permite estudiar el efecto del número de épocas en tareas de terminal dentro de un mismo pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha. El tamaño del repositorio es de 55,6 GB, lo que da una referencia del orden de magnitud de los pesos en precisión completa, pero no se especifica la cuantización ni el formato de despliegue.
- GPU recomendadas: no disponible. Por el tamaño del checkpoint (27B), se requerirían GPU de gama alta (A100, H100 o similares) para inferencia en precisión completa, pero no hay datos confirmados en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la ficha indica compatibilidad con transformers y endpoints_compatible; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| locodoco/qwen3.5-27b-terminal-lego-qwen3.5-plus-epoch-3 | 27B (según base) | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-27B (base) | 27B | no disponible | no disponible en esta ficha | apache-2.0 (heredada) | Hugging Face |
| Checkpoints epoch 1 y epoch 7 del mismo run | 27B (según base) | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y procedencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la ficha; al ser un fine-tune sobre trayectorias de terminal, puede heredar sesgos del modelo base y del dataset de trayectorias.
- Riesgo de alucinación: el modelo puede generar comandos plausibles pero incorrectos o peligrosos; la propia model card recomienda revisar los comandos generados antes de ejecutarlos en un entorno aislado.
- Limitaciones de contexto o idioma: la longitud máxima de entrenamiento fue de 16.384 tokens; no se documentan los idiomas soportados.
- Restricciones de licencia: Apache 2.0, heredada del checkpoint original de Qwen3.5; los pesos han sido modificados mediante SFT.
- Caveats para producción: el paquete excluye el estado del optimizador y los registros de entrenamiento; se recomienda usar la plantilla de chat de Qwen3.5 con `enable_thinking=False` para coincidir con el entrenamiento; los pesos de visión y de predicción multi-token no se ajustaron, por lo que las capacidades multimodales no han sido optimizadas para tareas de terminal.
- El recuento de parámetros no está verificado en la ficha; el tamaño de 27B proviene del nombre del checkpoint base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/locodoco/qwen3.5-27b-terminal-lego-qwen3.5-plus-epoch-3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B/tree/81a287ca484a5e71148f5beb7f367bb5286d70f9
- Dataset de entrenamiento: https://huggingface.co/datasets/locodoco/terminal-lego-qwen35-matched-5296/tree/main/qwen
- Dataset de trayectorias original: https://huggingface.co/datasets/Lego-X/Terminal-Lego-Traj-8k/tree/02279e0bdcfde03ebdbddca4c9a7e696c941fe88
