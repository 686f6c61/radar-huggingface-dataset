# locodoco/qwen3.5-27b-terminal-lego-deepseek-v3.2-epoch-3

## Resumen

`locodoco/qwen3.5-27b-terminal-lego-deepseek-v3.2-epoch-3` es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen3.5-27B, desarrollado por el usuario locodoco, orientado a tareas de terminal basadas en texto. El modelo parte del checkpoint base de Qwen3.5-27B y se entrena sobre el subconjunto `deepseek` de un conjunto de datos emparejado derivado de Lego-X/Terminal-Lego-Traj-8k, con trayectorias generadas por el profesor DeepSeek-V3.2.

El objetivo es especializar un modelo multimodal de 27.000 millones de parámetros en la ejecución de comandos y flujos de trabajo de terminal, manteniendo las capacidades generales del modelo base. El entrenamiento cubre 3 épocas sobre 5.296 tareas por época, con 1.986 pasos de optimizador y una secuencia máxima de 16.384 tokens.

Es relevante como ejemplo de SFT de dominio específico sobre un modelo grande con plantilla de chat y modo de razonamiento desactivado (`enable_thinking=False`) para alinearse con el formato de entrenamiento. El repositorio ocupa 55,6 GB y se distribuye en formato safetensors con licencia Apache 2.0 heredada del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5, familia transformer; detalles de atención no disponibles) |
| Parametros totales | 27.000 millones (según el identificador del modelo base Qwen3.5-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (secuencia máxima de entrenamiento); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del checkpoint Qwen/Qwen3.5-27B. La arquitectura subyacente corresponde a la familia Qwen3.5, descrita en la model card como un modelo de generación de texto con capacidades de imagen-texto a texto (etiqueta `image-text-to-text`). Durante el entrenamiento se actualizaron todos los parámetros del modelo de texto y la cabeza de salida; los pesos de visión y de predicción multi-token permanecieron congelados.

El entrenamiento se realizó sobre el subconjunto `deepseek` del dataset `locodoco/terminal-lego-qwen35-matched-5296`, derivado de Lego-X/Terminal-Lego-Traj-8k, con trayectorias generadas por DeepSeek-V3.2. Los detalles concretos son: 5.296 tareas por época, 3 épocas completadas, 1.986 pasos de optimizador, 98.100.414 tokens de entrada y 38.383.956 tokens supervisados en total, longitud máxima de secuencia de 16.384 tokens y batch global de 8 trayectorias. Se usó AdamW con β = (0,9; 0,95), sin weight decay, 34 pasos de warmup hasta una tasa de aprendizaje de 1e-5 y decaimiento coseno en cada época. Solo los tokens de contenido del asistente y de fin de turno contribuyeron a la pérdida.

Los checkpoints de las épocas 1, 3 y 7 comparten una misma ejecución de entrenamiento para cada par estudiante-profesor, con el estado del optimizador arrastrado entre ellos. Este paquete contiene únicamente los pesos de inferencia y los activos del tokenizador; excluye el estado del optimizador y los registros de entrenamiento.

## Capacidades

- Generación de texto y conversación multi-turno mediante la plantilla de chat de Qwen3.5.
- Ejecución y planificación de tareas de terminal basadas en texto, especialidad del ajuste fino.
- Razonamiento y generación de comandos de shell, orientados a flujos de trabajo de línea de comandos.
- Capacidad multimodal heredada del modelo base (etiqueta `image-text-to-text`), aunque los pesos de visión no se actualizaron durante el ajuste.
- Modo de razonamiento desactivable mediante `enable_thinking=False` en la plantilla de chat, que es la configuración recomendada para reproducir el entrenamiento.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Automatización de tareas de terminal: el modelo puede generar secuencias de comandos de shell para tareas repetitivas (gestión de ficheros, procesos, redes) gracias a su entrenamiento específico sobre trayectorias de terminal de hasta 16.384 tokens de contexto.
- Asistente de administración de sistemas: integrado en un bucle de agente que propone comandos, observa la salida y corrige la siguiente acción, aprovechando el formato de trayectorias de entrenamiento.
- Generación de scripts de despliegue y CI/CD: el modelo puede redactar y encadenar comandos de build, test y despliegue en pipelines, con la advertencia de revisar los comandos antes de ejecutarlos.
- Depuración interactiva de errores de shell: el modelo interpreta mensajes de error y propone comandos de diagnóstico o corrección en conversaciones multi-turno.
- Formación y documentación técnica: generación de ejemplos comentados de comandos de terminal para guías y tutoriales.
- Prototipado de agentes de línea de comandos: uso como política base en entornos aislados para evaluar estrategias de resolución de tareas de terminal antes de pasar a modelos mayores.
- Análisis de imágenes de terminal: gracias a la capacidad imagen-texto a texto heredada del modelo base, puede recibir capturas de pantalla de una terminal como entrada, aunque los pesos de visión no se ajustaron.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 55,6 GB en safetensors, lo que da una referencia del tamaño de los pesos en precisión de publicación (no se infiere el tamaño exacto de los pesos a partir del recuento de parámetros no verificado).
- GPU recomendadas: no disponible. Por el tamaño del repositorio, la inferencia en precisión completa requiere aceleradores de gama alta con memoria suficiente; no se dispone de datos concretos de VRAM por cuantización.
- Compatibilidad con GPU de consumo: no disponible; no se han publicado cuantizaciones GGUF ni AWQ que permitan estimar el ajuste en tarjetas de consumo.
- Opciones de despliegue: el modelo se publica con la librería `transformers` y la etiqueta `endpoints_compatible`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| locodoco/qwen3.5-27b-terminal-lego-deepseek-v3.2-epoch-3 | 27.000 millones (según modelo base) | 16.384 tokens (entrenamiento) | apache-2.0 | Hugging Face, safetensors |
| Qwen/Qwen3.5-27B (modelo base) | 27.000 millones | no disponible | apache-2.0 | Hugging Face |
| Alternativas especializadas en terminal de tamaño comparable | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base Qwen/Qwen3.5-27B, del que este checkpoint es un ajuste fino. No se dispone de datos de rendimiento comparativo ni de otros modelos especializados en terminal con los que contrastar parámetros, contexto o licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al heredar del modelo base, puede arrastrar los sesgos de este.
- Riesgo de alucinación: el modelo genera comandos de terminal que pueden ser incorrectos o peligrosos; la model card recomienda revisar los comandos generados antes de ejecutarlos y hacerlo en un entorno aislado.
- Limitaciones de contexto: la secuencia máxima de entrenamiento es de 16.384 tokens; el contexto nativo del modelo base no está documentado en la ficha.
- Limitaciones de idioma: no se especifican los idiomas soportados.
- Restricciones de licencia: Apache 2.0, heredada del checkpoint original de Qwen3.5; los pesos han sido modificados mediante ajuste fino supervisado.
- Caveat de producción: el modo de razonamiento debe desactivarse (`enable_thinking=False`) para alinearse con el formato de entrenamiento; el uso con modo de razonamiento activado puede degradar la calidad.
- El paquete no incluye el estado del optimizador ni los registros de entrenamiento, por lo que no permite reanudar el entrenamiento tal cual.
- Los pesos de visión y de predicción multi-token no se actualizaron, por lo que las capacidades multimodales no están especializadas en tareas de terminal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/locodoco/qwen3.5-27b-terminal-lego-deepseek-v3.2-epoch-3
- Modelo base Qwen/Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B/tree/81a287ca484a5e71148f5beb7f367bb5286d70f9
- Dataset de entrenamiento: https://huggingface.co/datasets/locodoco/terminal-lego-qwen35-matched-5296/tree/main/deepseek
- Dataset original Terminal-Lego-Traj-8k: https://huggingface.co/datasets/Lego-X/Terminal-Lego-Traj-8k/tree/02279e0bdcfde03ebdbddca4c9a7e696c941fe88
