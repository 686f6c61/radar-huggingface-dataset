# locodoco/qwen3.5-9b-terminal-lego-glm-5-epoch-7

## Resumen

`locodoco/qwen3.5-9b-terminal-lego-glm-5-epoch-7` es un ajuste fino supervisado (SFT) de Qwen/Qwen3.5-9B, desarrollado por el usuario locodoco, especializado en tareas de terminal basadas en texto. El modelo se entrena sobre el subconjunto `glm` de un conjunto de trayectorias derivado de Lego-X/Terminal-Lego-Traj-8k, cuyas respuestas objetivo fueron generadas por el profesor GLM-5. El resultado es un modelo de 9.000 millones de parametros orientado a la ejecucion de comandos y la resolucion de tareas de linea de comandos en un bucle de agente.

El modelo conserva la arquitectura multimodal de Qwen3.5-9B (etiqueta `image-text-to-text`), pero el ajuste solo actualizo los parametros de texto y la cabeza de salida, manteniendo congelados los pesos de vision y de prediccion multi-token. Se publica en formato safetensors bajo licencia Apache 2.0 y con la plantilla de chat de Qwen3.5, recomendando `enable_thinking=False` para reproducir las condiciones de entrenamiento.

Su relevancia radica en ser un ejemplo de destilacion de trayectorias de agente de un modelo profesor (GLM-5) hacia un modelo abierto de 9B, con un volumen de entrenamiento documentado de 178,8 millones de tokens de entrada y 64,5 millones de tokens supervisados a lo largo de 7 epocas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), con modulo de vision y prediccion multi-token congelados durante el SFT |
| Parametros totales | 9B (segun el nombre del modelo base Qwen/Qwen3.5-9B; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (longitud maxima de secuencia durante el entrenamiento); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (el repo solo publica pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal con capacidad de entrada imagen-texto. El ajuste fino supervisado actualizo todos los parametros del modelo de texto y la cabeza de salida, mientras que los pesos de vision y de prediccion multi-token permanecieron sin cambios. La perdida se calculo unicamente sobre el contenido del asistente y los tokens de fin de turno.

El entrenamiento uso el subconjunto `glm` del dataset locodoco/terminal-lego-qwen35-matched-5296, derivado de Lego-X/Terminal-Lego-Traj-8k, con respuestas generadas por el profesor GLM-5. Se completaron 7 epocas sobre 5.296 tareas por epoca, con 4.634 pasos de optimizador, 178.804.318 tokens de entrada y 64.475.082 tokens supervisados en total. La secuencia maxima de entrenamiento fue de 16.384 tokens, con un batch global de 8 trayectorias. Se uso el optimizador AdamW (beta = 0,9 y 0,95) sin decaimiento de peso, con 34 pasos de calentamiento hasta una tasa de aprendizaje de 1e-5 y decaimiento coseno en cada epoca. Los checkpoints de las epocas 1, 3 y 7 comparten una misma ejecucion de entrenamiento con el estado del optimizador propagado.

## Capacidades

- Generacion de texto y comandos de terminal en el contexto de tareas de linea de comandos.
- Ejecucion de tareas de agente de multiples pasos: el modelo esta entrenado sobre trayectorias completas de terminal, lo que le permite razonar sobre secuencias de comandos.
- Soporte de conversacion multi-turno mediante la plantilla de chat de Qwen3.5.
- Capacidad multimodal heredada del modelo base (entrada imagen-texto), aunque los pesos de vision no se ajustaron y no hay datos de evaluacion de esta capacidad.
- Etiquetas think disponibles en la plantilla de chat de Qwen3.5, con `enable_thinking=False` recomendado para coincidir con el entrenamiento.
- Soporte de tool calling y function calling: no disponible (no se documenta en la model card).
- Capacidades multilingues: no disponible (no se especifican idiomas).

## Casos de uso

- Automatizacion de tareas de administracion de sistemas: el modelo puede generar secuencias de comandos de shell para operaciones repetitivas (gestion de ficheros, monitorizacion, despliegue) gracias a su entrenamiento sobre trayectorias reales de terminal.
- Agentes de depuracion en entornos aislados: integrado en un bucle de agente, el modelo propone comandos, interpreta la salida y corrige el siguiente paso; el autor recomienda revisar los comandos generados antes de ejecutarlos.
- Asistente de linea de comandos para desarrolladores: puede explicar y generar comandos de git, docker, kubectl o herramientas de compilacion dentro de una conversacion multi-turno con contexto de hasta 16.384 tokens.
- Generacion de scripts de automatizacion en CI/CD: el modelo puede producir scripts de shell o Makefile a partir de descripciones en lenguaje natural, aunque requiere validacion previa en pipelines de produccion.
- Destilacion de trayectorias de agente: sirve como referencia para investigacion sobre SFT de modelos abiertos de 9B a partir de trayectorias generadas por profesores de mayor tamano como GLM-5.
- Evaluacion de tecnicas de ajuste fino: los checkpoints de las epocas 1, 3 y 7 permiten estudiar la evolucion del rendimiento durante el entrenamiento con un mismo estado de optimizador.
- Investigacion sobre prediccion multi-token: al mantener congelados los pesos de prediccion multi-token, el modelo puede usarse como linea base para estudiar el efecto del SFT en ese componente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa para un modelo de 9B en safetensors, la inferencia en bf16 requiere del orden de 18-20 GB de VRAM, aunque este dato no esta confirmado por el autor.
- GPU recomendadas: no disponible. Por tamano, un modelo de 9B en bf16 encaja en A100 40GB, H100 80GB y L40S 48GB; en consumer GPU solo cabria en configuraciones de 24 GB (RTX 3090/4090) con cuantizacion, no publicada por el autor.
- Cabe en consumer GPU: no disponible (depende de cuantizacion, que no se ofrece en el repo).
- Opciones de despliegue: transformers (libreria declarada). No se documentan vLLM, llama.cpp, Ollama ni TGI; el repo incluye la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| locodoco/qwen3.5-9b-terminal-lego-glm-5-epoch-7 | 9B | 16.384 tokens (entrenamiento) | SFT para tareas de terminal | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Modelo multimodal generalista | Apache 2.0 | Hugging Face |
| Otros modelos de agente de terminal de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: el modelo genera comandos de terminal que pueden ser incorrectos o peligrosos; el autor recomienda revisar los comandos generados antes de ejecutarlos en un entorno aislado.
- Limitaciones de contexto: la longitud maxima de entrenamiento fue de 16.384 tokens; el contexto nativo del modelo base no se documenta.
- Limitaciones de idioma: no se especifican idiomas soportados.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial; los pesos derivan de Qwen/Qwen3.5-9B y han sido modificados mediante SFT.
- Caveats para produccion: el modelo es un checkpoint intermedio (epoca 7 de una ejecucion de entrenamiento), con 0 descargas y 0 likes en el momento de la consulta, sin evaluacion publicada; el paquete excluye el estado del optimizador y los registros de entrenamiento.
- Capacidad multimodal: los pesos de vision no se ajustaron, por lo que el rendimiento en tareas de imagen no esta evaluado.
- Modo de razonamiento: se recomienda `enable_thinking=False` con la plantilla de chat de Qwen3.5 para coincidir con las condiciones de entrenamiento; usar otro modo puede degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/locodoco/qwen3.5-9b-terminal-lego-glm-5-epoch-7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Dataset de entrenamiento: https://huggingface.co/datasets/locodoco/terminal-lego-qwen35-matched-5296/tree/main/glm
- Dataset original de trayectorias: https://huggingface.co/datasets/Lego-X/Terminal-Lego-Traj-8k/tree/02279e0bdcfde03ebdbddca4c9a7e696c941fe88
