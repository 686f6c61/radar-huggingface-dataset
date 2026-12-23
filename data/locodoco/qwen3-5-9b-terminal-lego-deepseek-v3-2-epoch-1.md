# locodoco/qwen3.5-9b-terminal-lego-deepseek-v3.2-epoch-1

## Resumen

`locodoco/qwen3.5-9b-terminal-lego-deepseek-v3.2-epoch-1` es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario locodoco, orientado a tareas de terminal basadas en texto. Se ha entrenado sobre el subconjunto `deepseek` de un conjunto de datos emparejado derivado de Lego-X/Terminal-Lego-Traj-8k, empleando trayectorias generadas por el modelo profesor DeepSeek-V3.2.

El modelo resuelve la necesidad de un asistente especializado en la generacion y ejecucion de comandos de shell, con capacidad de razonamiento multi-paso en entornos de terminal. Su relevancia radica en que parte de un modelo multimodal de 9B (etiquetado como image-text-to-text) y lo especializa en tareas de terminal en una sola epoca de entrenamiento, con 662 pasos de optimizador y 12,7 millones de tokens supervisados.

Es un checkpoint intermedio (epoca 1 de una serie que incluye las epocas 1, 3 y 7), por lo que representa el estado inicial del proceso de ajuste y no necesariamente el mejor rendimiento de la serie.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), multimodal image-text-to-text |
| Parametros totales | 9B (segun nombre del modelo y base Qwen/Qwen3.5-9B; no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; secuencia maxima de entrenamiento: 16.384 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal con capacidad de procesamiento de imagen y texto. El ajuste fino supervisado actualizo todos los parametros de texto y la cabeza de salida, mientras que los pesos de vision y de prediccion multi-token permanecieron congelados. Solo los tokens de contenido del asistente y de fin de turno contribuyeron a la funcion de perdida.

El entrenamiento se realizo sobre 5.296 tareas por epoca, con 662 pasos de optimizador, 32.700.138 tokens de entrada y 12.794.652 tokens supervisados en una epoca. Se uso AdamW con beta = (0.9, 0.95), sin decaimiento de peso, tasa de aprendizaje de 1e-5 tras 34 pasos de calentamiento y decaimiento coseno por epoca. El lote global fue de 8 trayectorias y la secuencia maxima de entrenamiento de 16.384 tokens. Las trayectorias provienen del profesor DeepSeek-V3.2 sobre el subconjunto `deepseek` del dataset emparejado.

## Capacidades

- Generacion de comandos y scripts de terminal basados en texto.
- Razonamiento multi-paso para resolver tareas de shell.
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque los pesos de vision no se actualizaron en el ajuste.
- Conversacion multi-turno mediante plantilla de chat de Qwen3.5.
- Soporte de modo de razonamiento: la model card indica usar `enable_thinking=False` para coincidir con el entrenamiento (etiquetas think).
- Generacion de texto general y codigo, heredada del modelo base.
- Tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades de agente: orientado a tareas de terminal, sin detalles adicionales sobre soporte de agentes.

## Casos de uso

- Automatizacion de tareas de administracion de sistemas: el modelo puede generar secuencias de comandos de shell a partir de instrucciones en lenguaje natural, aprovechando el entrenamiento sobre trayectorias de terminal.
- Asistente de depuracion en entornos de desarrollo: dado un error o un estado del sistema, el modelo propone comandos de diagnostico paso a paso, con razonamiento multi-paso.
- Generacion de scripts de automatizacion en CI/CD: puede producir comandos para pipelines, aunque requiere revision humana antes de ejecutarlos en produccion.
- Educacion y formacion en linea de comandos: el modelo explica y sugiere comandos para usuarios que aprenden a usar la terminal.
- Integracion en entornos aislados de pruebas: la model card recomienda revisar los comandos generados antes de ejecutarlos en un entorno aislado, lo que encaja con sandboxes de evaluacion.
- Procesamiento de documentacion tecnica con imagenes: al conservar la capacidad image-text-to-text del modelo base, puede analizar capturas de terminal o diagramas junto con texto.
- Evaluacion comparativa de ajustes finos: al ser un checkpoint de epoca 1, sirve como referencia para medir la evolucion del entrenamiento frente a las epocas 3 y 7.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El tamano del repositorio es de 19,3 GB, lo que sugiere pesos en precision alta (probablemente bf16/fp16) para un modelo de 9B; la VRAM necesaria dependeria de la cuantizacion elegida.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card indica `transformers` como libreria; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Nota: el recuento de parametros no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| locodoco/qwen3.5-9b-terminal-lego-deepseek-v3.2-epoch-1 | 9B (no verificado) | no disponible (entrenamiento 16.384) | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| locodoco/qwen3.5-9b-terminal-lego-deepseek-v3.2-epoch-3 | 9B (no verificado) | no disponible | no disponible | Apache 2.0 | Hugging Face (mencionado en la model card) |
| locodoco/qwen3.5-9b-terminal-lego-deepseek-v3.2-epoch-7 | 9B (no verificado) | no disponible | no disponible | Apache 2.0 | Hugging Face (mencionado en la model card) |

## Limitaciones y advertencias

- Es un checkpoint de epoca 1 de un entrenamiento de varias epocas; su rendimiento puede ser inferior al de las epocas 3 y 7 del mismo proceso.
- La model card advierte explicitamente de revisar los comandos generados antes de ejecutarlos en un entorno aislado, dado el riesgo de comandos destructivos.
- Riesgo de alucinacion en la generacion de comandos y rutas inexistentes, inherente a los modelos de lenguaje.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; el entrenamiento se realizo sobre trayectorias de terminal, mayoritariamente en ingles, lo que puede limitar el rendimiento en otros idiomas.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero los pesos han sido modificados mediante ajuste fino sobre el dataset enlazado; la licencia procede del checkpoint original de Qwen3.5.
- Los pesos de vision y de prediccion multi-token no se actualizaron, por lo que las capacidades multimodales no se han especializado para tareas de terminal.
- El paquete excluye el estado del optimizador y los registros de entrenamiento.
- El recuento de parametros no esta verificado; no se deben inferir requisitos de VRAM a partir del mismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/locodoco/qwen3.5-9b-terminal-lego-deepseek-v3.2-epoch-1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Dataset de entrenamiento: https://huggingface.co/datasets/locodoco/terminal-lego-qwen35-matched-5296/tree/main/deepseek
- Dataset origen: https://huggingface.co/datasets/Lego-X/Terminal-Lego-Traj-8k/tree/02279e0bdcfde03ebdbddca4c9a7e696c941fe88
