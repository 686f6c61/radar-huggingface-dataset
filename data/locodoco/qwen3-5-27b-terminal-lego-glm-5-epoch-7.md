# locodoco/qwen3.5-27b-terminal-lego-glm-5-epoch-7

## Resumen

`locodoco/qwen3.5-27b-terminal-lego-glm-5-epoch-7` es un ajuste fino supervisado (SFT) de Qwen/Qwen3.5-27B orientado a tareas de terminal basadas en texto. Lo publica el usuario locodoco y se entrena sobre el subconjunto `glm` de un conjunto de datos emparejado derivado de Lego-X/Terminal-Lego-Traj-8k, cuyas trayectorias fueron generadas por el profesor GLM-5.

El modelo parte de una arquitectura Qwen3.5 de 27.000 millones de parametros con capacidad multimodal de entrada (image-text-to-text), aunque el ajuste solo actualiza los parametros de texto y la cabeza de salida: los pesos de vision y de prediccion multi-token permanecen congelados. El entrenamiento cubre 7 epocas sobre 5.296 tareas por epoca, con 178,8 millones de tokens de entrada y 64,5 millones de tokens supervisados, y una longitud maxima de secuencia de 16.384 tokens.

Su relevancia es acotada pero concreta: es un checkpoint especializado en ejecucion y razonamiento sobre terminal, util para evaluar como se transfieren trayectorias de un profesor de mayor capacidad (GLM-5) a un estudiante de 27B, y para prototipar agentes de linea de comandos. La licencia es Apache 2.0, heredada del checkpoint original de Qwen3.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de Qwen3.5 (image-text-to-text); ajuste solo de texto y cabeza de salida |
| Parametros totales | 27B (segun identificador del modelo base Qwen/Qwen3.5-27B; recuento de parametros del repo sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (longitud maxima de entrenamiento: 16.384 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-27B, un transformer multimodal con soporte de prediccion multi-token. El ajuste supervisado actualiza todos los parametros del modelo de texto y la cabeza de salida, mientras que los pesos de vision y de prediccion multi-token quedan sin cambios. La perdida se calcula unicamente sobre el contenido del asistente y los tokens de fin de turno.

Los datos provienen del subconjunto `glm` del dataset `locodoco/terminal-lego-qwen35-matched-5296`, derivado de Lego-X/Terminal-Lego-Traj-8k, con trayectorias generadas por GLM-5. El entrenamiento usa AdamW (beta = 0,9 y 0,95, sin weight decay), 34 pasos de calentamiento hasta una tasa de aprendizaje de 1e-5 y decaimiento coseno por epoca. Se ejecutaron 7 epocas completas con 4.634 pasos de optimizador, lote global de 8 trayectorias y 178.804.318 tokens de entrada acumulados (64.475.082 tokens supervisados). Los checkpoints de las epocas 1, 3 y 7 comparten una misma ejecucion de entrenamiento con el estado del optimizador propagado.

## Capacidades

- Generacion de texto y razonamiento orientado a tareas de terminal: planificacion de comandos, interpretacion de salidas y correccion de errores.
- Ejecucion de tareas de linea de comandos en multiples pasos, al estilo de un agente de terminal.
- Capacidad multimodal de entrada heredada del modelo base (image-text-to-text), aunque los pesos de vision no se actualizaron durante el ajuste.
- Soporte de conversacion multi-turno mediante la plantilla de chat de Qwen3.5.
- Modo de razonamiento desactivable: la model card recomienda `enable_thinking=False` para replicar las condiciones de entrenamiento (etiquetas think del modelo base).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no documentado especificamente para este ajuste.

## Casos de uso

- Agente de terminal para tareas de administracion: el modelo puede recibir un objetivo en lenguaje natural y generar secuencias de comandos de shell, interpretando la salida de cada paso para decidir el siguiente. Es adecuado porque el ajuste se realizo precisamente sobre trayectorias de terminal.
- Automatizacion de diagnostico de sistemas: dado un fallo o un mensaje de error, el modelo propone comandos de inspeccion (logs, procesos, red) y razona sobre los resultados. La ventana de entrenamiento de 16.384 tokens permite incluir historiales de comandos y salidas extensas.
- Generacion de scripts de shell en pipelines de CI/CD: se puede integrar como generador de pasos de build o de comprobaciones, revisando siempre los comandos antes de ejecutarlos en un entorno aislado.
- Asistente interactivo de linea de comandos: conversacion multi-turno para resolver dudas sobre flags, rutas y herramientas del sistema, usando la plantilla de chat de Qwen3.5 con el modo de razonamiento desactivado.
- Evaluacion de destilacion de trayectorias: sirve como referencia para estudiar como se transfieren comportamientos de un profesor GLM-5 a un estudiante de 27B, comparando con los checkpoints de las epocas 1 y 3.
- Prototipado de agentes con entrada visual: aunque los pesos de vision no se ajustaron, la arquitectura base permite alimentar capturas de terminal o diagramas junto a texto, util para experimentos de agentes que interpretan interfaces.
- Investigacion sobre ajuste fino selectivo: el modelo documenta un caso de SFT que congela vision y prediccion multi-token, util como punto de partida para replicar el metodo en otros dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repositorio es de 55,6 GB en safetensors, lo que da una referencia del espacio en disco de los pesos sin cuantizar; no se debe inferir de ahi la VRAM exacta.
- GPU recomendadas: no disponible. Por el tamano del checkpoint (27B en precision completa), la inferencia en una sola GPU consumer no es viable sin cuantizacion; se requeririan GPU de centro de datos (A100, H100 o similares) o configuraciones multi-GPU.
- Cabe en GPU consumer: no disponible; no se han publicado cuantizaciones GGUF ni AWQ.
- Opciones de despliegue: transformers (libreria declarada), con compatibilidad de endpoints indicada en los tags (`endpoints_compatible`). No se documentan recetas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| locodoco/qwen3.5-27b-terminal-lego-glm-5-epoch-7 | 27B | no disponible | SFT de terminal sobre trayectorias GLM-5 | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-27B | 27B | no disponible | Modelo base multimodal generalista | apache-2.0 | Hugging Face |
| Checkpoints epoch 1 y epoch 3 del mismo autor | 27B | no disponible | Mismo ajuste, menos epocas | apache-2.0 | Mencionados en la model card |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion en comandos: la model card recomienda revisar los comandos generados antes de ejecutarlos en un entorno aislado; no debe usarse en produccion sin validacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados ni longitud de contexto de inferencia; la longitud maxima de entrenamiento fue de 16.384 tokens, por lo que el comportamiento mas alla de ese rango no esta garantizado.
- Restricciones de licencia: Apache 2.0 heredada del checkpoint de Qwen3.5; los pesos han sido modificados mediante ajuste supervisado sobre el dataset enlazado.
- El paquete contiene solo pesos de inferencia y tokenizer; excluye estado del optimizador y registros de entrenamiento.
- Es un checkpoint intermedio de una ejecucion de 7 epocas; no hay evidencia publicada de que la epoca 7 sea la mejor.
- El ajuste congela vision y prediccion multi-token: el rendimiento multimodal no se ha optimizado para tareas de terminal.
- Uso de la plantilla de chat: debe emplearse la plantilla de Qwen3.5 con `enable_thinking=False` para coincidir con el entrenamiento.
- Popularidad nula (0 descargas, 0 likes) y recuento de parametros sin verificar: conviene validar el modelo antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/locodoco/qwen3.5-27b-terminal-lego-glm-5-epoch-7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B/tree/81a287ca484a5e71148f5beb7f367bb5286d70f9
- Dataset de entrenamiento: https://huggingface.co/datasets/locodoco/terminal-lego-qwen35-matched-5296
- Subconjunto `glm` del dataset: https://huggingface.co/datasets/locodoco/terminal-lego-qwen35-matched-5296/tree/main/glm
- Dataset origen: https://huggingface.co/datasets/Lego-X/Terminal-Lego-Traj-8k/tree/02279e0bdcfde03ebdbddca4c9a7e696c941fe88
