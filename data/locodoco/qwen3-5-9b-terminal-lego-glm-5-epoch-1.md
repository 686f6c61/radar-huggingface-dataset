# locodoco/qwen3.5-9b-terminal-lego-glm-5-epoch-1

## Resumen

`locodoco/qwen3.5-9b-terminal-lego-glm-5-epoch-1` es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario locodoco, orientado a tareas de terminal en modo texto. El entrenamiento utiliza el subconjunto `glm` de un conjunto de datos emparejado derivado de Lego-X/Terminal-Lego-Traj-8k, con trayectorias generadas por el profesor GLM-5. El resultado es un modelo de 9.000 millones de parametros (segun la denominacion del checkpoint base) especializado en la generacion y ejecucion simulada de comandos de terminal.

El modelo conserva la arquitectura y las capacidades multimodales del checkpoint base Qwen3.5-9B, aunque el ajuste solo actualizo los parametros de texto y la cabeza de salida; los pesos de vision y de prediccion multi-token permanecieron congelados. Se distribuye en formato safetensors con licencia Apache 2.0 y un tamano de repositorio de 19,3 GB. Su relevancia radica en ser un ejemplo de destilacion de trayectorias de agente de terminal desde un modelo profesor de mayor capacidad hacia un estudiante de 9B, con un regimen de entrenamiento documentado (662 pasos, 25,5 millones de tokens de entrada, 9,2 millones de tokens supervisados).

Este checkpoint corresponde a la epoca 1 de una serie que incluye las epocas 1, 3 y 7 dentro de una misma ejecucion de entrenamiento, con el estado del optimizador propagado entre checkpoints. La model card advierte de que las comandos generados deben revisarse antes de ejecutarse en un entorno aislado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5-9B; pesos de vision y prediccion multi-token congelados durante el SFT |
| Parametros totales | 9.000 millones (segun la denominacion del checkpoint base; no verificado) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 16.384 tokens (longitud maxima de secuencia durante el entrenamiento); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal con capacidad image-text-to-text. El ajuste fino supervisado actualizo todos los parametros del modelo de texto y la cabeza de salida, mientras que los pesos de vision y de prediccion multi-token se mantuvieron sin cambios. Solo los tokens de contenido del asistente y de fin de turno contribuyeron a la funcion de perdida.

Los datos de entrenamiento provienen del subconjunto `glm` del dataset `locodoco/terminal-lego-qwen35-matched-5296`, derivado de Lego-X/Terminal-Lego-Traj-8k, con trayectorias generadas por el profesor GLM-5. El regimen documentado es: 5.296 tareas por epoca, 1 epoca completada, 662 pasos de optimizador, 25.543.474 tokens de entrada y 9.210.726 tokens supervisados en total. Se uso el optimizador AdamW con β = (0,9; 0,95), sin decaimiento de peso, 34 pasos de calentamiento hasta una tasa de aprendizaje de 1e-5 y decaimiento coseno por epoca, con un tamano de lote global de 8 trayectorias y una longitud maxima de secuencia de 16.384 tokens.

## Capacidades

- Generacion de texto conversacional con la plantilla de chat de Qwen3.5.
- Ejecucion simulada y generacion de comandos de terminal (tareas tipo terminal-lego).
- Razonamiento multi-paso orientado a trayectorias de agente, aprendido de las trayectorias del profesor GLM-5.
- Capacidad multimodal image-text-to-text heredada del checkpoint base (pesos de vision congelados).
- Modo de razonamiento controlable: la model card indica usar `enable_thinking=False` para coincidir con el entrenamiento (etiquetas think).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de tareas de terminal en entornos aislados: el modelo genera secuencias de comandos para tareas de administracion de sistemas, adecuado porque fue entrenado especificamente con trayectorias de terminal y trae una longitud de secuencia de 16.384 tokens para mantener el contexto de la sesion.
- Agentes de linea de comandos: puede integrarse como cerebro de un agente que planifica y ejecuta comandos paso a paso, aprovechando el aprendizaje multi-paso de las trayectorias del profesor GLM-5.
- Generacion de scripts de shell en pipelines de desarrollo: util para proponer comandos de construccion, despliegue o diagnostico, revisando siempre la salida antes de ejecutarla.
- Asistencia a desarrolladores en depuracion: el modelo puede interpretar salidas de terminal y proponer comandos de diagnostico, con la advertencia de validacion manual.
- Investigacion en destilacion de agentes: sirve como caso de estudio de SFT desde un profesor (GLM-5) hacia un estudiante de 9B, con checkpoints en las epocas 1, 3 y 7 para analizar la evolucion.
- Prototipado de tareas multimodales ligeras: al conservar los pesos de vision del modelo base, puede recibir imagenes junto con texto, aunque el ajuste no modifico esa rama.
- Evaluacion comparativa de checkpoints: la serie de epocas permite medir el efecto del numero de epocas en tareas de terminal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repositorio es de 19,3 GB, lo que sugiere pesos en precision alta, pero no se confirma el tipo de cuantizacion de los pesos.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: el modelo usa la libreria transformers y la etiqueta `endpoints_compatible`; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| locodoco/qwen3.5-9b-terminal-lego-glm-5-epoch-1 | 9B (segun checkpoint base) | 16.384 tokens de entrenamiento | Apache 2.0 | SFT de Qwen3.5-9B sobre trayectorias de terminal de GLM-5 |
| Qwen/Qwen3.5-9B (modelo base) | 9B | No disponible | Apache 2.0 | Checkpoint original sin ajuste de terminal |
| Otros checkpoints de la misma serie (epocas 3 y 7) | 9B | 16.384 tokens de entrenamiento | Apache 2.0 | Misma ejecucion de entrenamiento con estado del optimizador propagado |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de comandos peligrosos: la model card advierte explicitamente de revisar los comandos generados antes de ejecutarlos en un entorno aislado.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; al ser un SFT sobre trayectorias de agente, puede generar comandos plausibles pero incorrectos.
- Limitaciones de contexto: la longitud maxima de entrenamiento fue de 16.384 tokens; el contexto nativo del modelo base no esta documentado.
- Limitaciones de idioma: los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con atribucion; los pesos han sido modificados mediante SFT respecto al checkpoint original.
- Caveats de produccion: el checkpoint corresponde a la epoca 1 de una serie; no se han publicado evaluaciones que confirmen su calidad frente a las epocas 3 y 7. El paquete excluye el estado del optimizador y los registros de entrenamiento.
- Uso del modo de razonamiento: debe usarse `enable_thinking=False` en la plantilla de chat para coincidir con el entrenamiento (etiquetas think).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/locodoco/qwen3.5-9b-terminal-lego-glm-5-epoch-1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Dataset de entrenamiento: https://huggingface.co/datasets/locodoco/terminal-lego-qwen35-matched-5296/tree/main/glm
- Dataset original: https://huggingface.co/datasets/Lego-X/Terminal-Lego-Traj-8k/tree/02279e0bdcfde03ebdbddca4c9a7e696c941fe88
