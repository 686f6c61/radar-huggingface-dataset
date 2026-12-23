# locodoco/qwen3.5-27b-terminal-lego-opus-4.6-epoch-1

## Resumen

`locodoco/qwen3.5-27b-terminal-lego-opus-4.6-epoch-1` es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-27B, orientado a tareas de terminal basadas en texto. Lo publica el usuario locodoco en Hugging Face y se ha entrenado sobre el subconjunto `opus` de un conjunto de datos emparejado derivado de Lego-X/Terminal-Lego-Traj-8k, con trayectorias generadas por Claude Opus 4.6 como profesor.

El modelo resuelve el problema de adaptar un modelo generalista de 27.000 millones de parámetros a la ejecución de comandos y flujos de trabajo en terminal, un dominio donde la precisión sintáctica y el razonamiento paso a paso son críticos. La relevancia actual radica en que demuestra un pipeline de destilación de trayectorias de un profesor propietario (Opus 4.6) hacia un estudiante abierto con licencia Apache 2.0.

El repositorio ocupa 55,6 GB y se distribuye en formato safetensors para la librería `transformers`, con pipeline `text-generation` y soporte declarado de `image-text-to-text` en las etiquetas, aunque el entrenamiento solo actualizó los pesos de texto y la cabeza de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), con pesos de visión y multi-token prediction congelados durante el SFT |
| Parametros totales | 27.000 millones (según el nombre del modelo base; recuento no verificado en la información disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (longitud máxima de secuencia usada en entrenamiento; el contexto nativo del modelo base no está disponible) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se listan variantes GGUF o cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada del checkpoint original de Qwen3.5) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-27B y aplica un ajuste fino supervisado que actualiza todos los parámetros de texto y la cabeza de salida; los pesos de visión y de multi-token prediction permanecen sin cambios. El entrenamiento usó el subconjunto `opus` del dataset `locodoco/terminal-lego-qwen35-matched-5296`, derivado de Lego-X/Terminal-Lego-Traj-8k, con trayectorias generadas por Claude Opus 4.6 como profesor.

Los detalles de entrenamiento son: 5.296 tareas por época, 1 época completada, 662 pasos de optimizador, 20.455.890 tokens de entrada y 6.581.980 tokens supervisados en total, con longitud máxima de secuencia de 16.384 tokens y batch global de 8 trayectorias. El optimizador fue AdamW con β = (0,9; 0,95), sin weight decay, 34 pasos de warmup hasta una tasa de aprendizaje de 1e-5 y decaimiento coseno por época. Solo contribuyeron a la pérdida el contenido del asistente y los tokens de fin de turno. Existen checkpoints en las épocas 1, 3 y 7 que comparten una misma ejecución de entrenamiento con el estado del optimizador arrastrado entre ellos.

## Capacidades

- Generación de texto orientada a tareas de terminal: comandos de shell, scripts y flujos de trabajo paso a paso.
- Razonamiento multi-paso sobre trayectorias de interacción con terminal.
- Ajuste específico para seguir el formato de conversación de Qwen3.5 con `enable_thinking=False`, que es la configuración recomendada para reproducir el comportamiento de entrenamiento.
- Soporte de conversación multi-turno mediante la plantilla de chat de Qwen3.5.
- Capacidad multimodal declarada en las etiquetas (`image-text-to-text`), aunque los pesos de visión no se actualizaron durante el SFT; su comportamiento efectivo en tareas visuales no está documentado.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Automatización de operaciones en terminal: el modelo puede generar secuencias de comandos para tareas de administración de sistemas, ya que ha sido entrenado específicamente con trayectorias de terminal de 16.384 tokens de contexto, lo que permite mantener el estado de una sesión larga.
- Asistente de depuración interactiva: puede proponer comandos de diagnóstico y corregir su propia salida a partir de los errores devueltos por la shell, gracias al entrenamiento sobre trayectorias multi-paso.
- Generación de scripts de despliegue y CI/CD: el ajuste sobre trayectorias de Opus 4.6 lo hace adecuado para producir comandos reproducibles que luego se revisan antes de ejecutarse en un entorno aislado.
- Formación y evaluación de agentes de terminal: sirve como estudiante de referencia en experimentos de destilación de trayectorias, dado que el conjunto de datos y los checkpoints de las épocas 1, 3 y 7 están documentados.
- Prototipado de asistentes de línea de comandos: puede integrarse en herramientas CLI que traduzcan lenguaje natural a comandos, con la precaución de revisar la salida antes de ejecutarla.
- Investigación sobre SFT con datos de profesores propietarios: el modelo documenta un pipeline completo (profesor Opus 4.6, 5.296 tareas, 662 pasos) que puede replicarse o compararse con otros estudiantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio pesa 55,6 GB en safetensors, lo que da una referencia del orden de magnitud para pesos en precisión completa; no se infieren cifras exactas de VRAM a partir del tamaño del repo.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; no se listan cuantizaciones que permitan estimar si cabe en tarjetas como RTX 4090.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles según la etiqueta `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| locodoco/qwen3.5-27b-terminal-lego-opus-4.6-epoch-1 | 27.000 M (según nombre) | 16.384 tokens en entrenamiento | apache-2.0 | SFT sobre trayectorias de terminal de Opus 4.6 |
| Qwen/Qwen3.5-27B | 27.000 M | no disponible | apache-2.0 | Modelo base sin ajuste específico de terminal |
| Lego-X/Terminal-Lego-Traj-8k | no aplica (dataset) | no disponible | no disponible | Conjunto de trayectorias de terminal del que deriva el entrenamiento |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo hereda los sesgos del checkpoint base de Qwen3.5 y del conjunto de trayectorias de Opus 4.6.
- Riesgo de alucinación: el propio autor advierte de revisar los comandos generados antes de ejecutarlos en un entorno aislado, lo que implica que pueden contener errores o comandos peligrosos.
- Limitaciones de contexto o idioma: la longitud máxima de entrenamiento fue de 16.384 tokens; los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 heredada del checkpoint original, con la advertencia de que los pesos han sido modificados mediante SFT sobre el conjunto de datos enlazado.
- Caveats para producción: el paquete contiene solo pesos de inferencia y activos del tokenizador; excluye el estado del optimizador y los registros de entrenamiento. Es un checkpoint de época 1, por lo que existen épocas 3 y 7 en la misma ejecución que podrían comportarse de forma distinta. Se recomienda usar la plantilla de chat de Qwen3.5 con `enable_thinking=False` para reproducir el entrenamiento. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/locodoco/qwen3.5-27b-terminal-lego-opus-4.6-epoch-1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B/tree/81a287ca484a5e71148f5beb7f367bb5286d70f9
- Dataset de entrenamiento: https://huggingface.co/datasets/locodoco/terminal-lego-qwen35-matched-5296/tree/main/opus
- Dataset de origen: https://huggingface.co/datasets/Lego-X/Terminal-Lego-Traj-8k/tree/02279e0bdcfde03ebdbddca4c9a7e696c941fe88
