# locodoco/qwen3.5-27b-terminal-lego-qwen3.5-plus-epoch-7

## Resumen

`locodoco/qwen3.5-27b-terminal-lego-qwen3.5-plus-epoch-7` es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen3.5-27B, publicado por el usuario locodoco, orientado a tareas de terminal basadas en texto. El entrenamiento se realizo sobre el subconjunto `qwen` del dataset `locodoco/terminal-lego-qwen35-matched-5296`, derivado de las trayectorias de Lego-X/Terminal-Lego-Traj-8k y destiladas a partir del profesor Qwen3.5-Plus.

Se trata de un checkpoint del septimo epoca (epoch 7) de una ejecucion de entrenamiento que acumula 4.634 pasos de optimizador, 180.284.412 tokens de entrada y 65.829.246 tokens supervisados, con una longitud maxima de secuencia de 16.384 tokens. El modelo conserva la arquitectura y los pesos de vision del checkpoint base sin modificar, actualizando unicamente los parametros de texto y la cabeza de salida.

Su relevancia radica en que especializa un modelo multimodal de 27B en la generacion de comandos y flujos de trabajo de terminal, un dominio donde los modelos generalistas suelen requerir prompting extenso. El modelo se publica bajo licencia Apache 2.0, heredada del checkpoint original de Qwen3.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5-27B; no se detalla si es densa o MoE |
| Parametros totales | 27B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (longitud maxima de secuencia durante el entrenamiento); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales del repo: tamano aproximado de 55,6 GB, pipeline `text-generation`, 0 descargas y 0 likes en el momento de la consulta, creado el 2026-12-23.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-27B, un transformer multimodal de 27B parametros con soporte de entrada de imagen y texto. El ajuste fino supervisado actualiza todos los parametros del modelo de texto y la cabeza de salida; los pesos de vision y de prediccion multi-token permanecen congelados. Solo contribuyen a la funcion de perdida los tokens de contenido del asistente y los tokens de fin de turno.

Los hiperparametros documentados son: 5.296 tareas por epoca, 7 epocas completadas, 4.634 pasos de optimizador, batch global de 8 trayectorias, optimizador AdamW con beta = (0,9, 0,95) y weight decay cero, tasa de aprendizaje con 34 pasos de calentamiento hasta 1e-5 seguida de decaimiento coseno por epoca. La longitud maxima de secuencia fue de 16.384 tokens. Los checkpoints de las epocas 1, 3 y 7 comparten una misma ejecucion de entrenamiento con el estado del optimizador arrastrado entre ellos. El profesor utilizado para generar las trayectorias fue Qwen3.5-Plus.

## Capacidades

- Generacion de comandos y scripts de terminal a partir de instrucciones en lenguaje natural.
- Razonamiento multi-paso sobre trayectorias de terminal (planificacion de acciones, ejecucion y verificacion).
- Generacion de texto conversacional con plantilla de chat de Qwen3.5.
- Capacidad multimodal de entrada imagen-texto heredada del modelo base (pesos de vision sin modificar).
- Modo de razonamiento desactivado por defecto: la model card recomienda usar `enable_thinking=False` para coincidir con el entrenamiento (etiquetas think presentes en el modelo base).
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no listados).

## Casos de uso

- Automatizacion de tareas de administracion de sistemas: el modelo traduce instrucciones como "lista los procesos que consumen mas de 1 GB de RAM" en comandos de shell concretos, gracias al entrenamiento sobre trayectorias reales de terminal.
- Generacion de scripts de despliegue y CI/CD: puede producir secuencias de comandos encadenadas (git, docker, kubectl) a partir de descripciones de alto nivel, con contexto de hasta 16.384 tokens para incluir el estado del repositorio o los logs previos.
- Asistente interactivo de depuracion en terminal: dado un error de compilacion o un fallo de red, el modelo propone comandos de diagnostico y sugiere correcciones paso a paso.
- Agentes de terminal multi-paso: el ajuste sobre trayectorias de Terminal-Lego lo hace adecuado para bucles de observacion-accion donde el modelo recibe la salida de un comando y decide el siguiente.
- Generacion de documentacion operativa: a partir de una secuencia de comandos ejecutada, el modelo puede redactar un runbook o explicar que hace cada paso.
- Entrenamiento y evaluacion de agentes: al estar disponible el dataset y los checkpoints intermedios (epocas 1, 3 y 7), sirve como referencia para estudiar el efecto de la destilacion de trayectorias de un profesor (Qwen3.5-Plus) sobre un estudiante de 27B.
- Analisis de imagenes de terminal (capturas de pantalla): al conservar los pesos de vision del modelo base, puede interpretar capturas de una sesion de terminal y proponer el siguiente comando.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 27B en precision bf16 requiere del orden de 54 GB de VRAM solo para pesos, mas memoria para el KV cache; el repo ocupa 55,6 GB en safetensors.
- GPU recomendadas: no especificadas por el autor. Por tamano, encajan A100 80GB, H100 80GB o H200; en consumer GPU de 24 GB (RTX 4090) solo cabria con cuantizacion agresiva (4 bits), no publicada en el repo.
- Cabe en consumer GPU: no en precision completa; posible en GPUs de 24 GB solo con cuantizacion no disponible en este repositorio.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan documentados en la informacion proporcionada, aunque al ser safetensors de transformers son compatibles con frameworks que los soporten.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| locodoco/qwen3.5-27b-terminal-lego-qwen3.5-plus-epoch-7 | 27B | 16.384 (entrenamiento) | Tareas de terminal (SFT) | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-27B (base) | 27B | no disponible | Generalista multimodal | apache-2.0 | Hugging Face |
| Qwen3.5-Plus (profesor) | no disponible | no disponible | Generalista | no disponible | no disponible |

El modelo especializado comparte arquitectura y licencia con su base Qwen3.5-27B; la diferencia principal es el ajuste sobre 5.296 tareas de terminal durante 7 epocas. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- Riesgo de alucinacion en comandos: la propia model card advierte de revisar los comandos generados antes de ejecutarlos en un entorno aislado.
- Sesgos conocidos: no disponibles; hereda los del modelo base Qwen3.5-27B.
- Limitaciones de contexto: la longitud maxima usada en entrenamiento fue de 16.384 tokens; el contexto nativo del modelo base no se documenta.
- Idiomas: no se especifican; el dataset de entrenamiento esta orientado a trayectorias de terminal, mayoritariamente en ingles presumiblemente, pero no se confirma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los pesos derivan de Qwen3.5-27B y la model card indica que la licencia incluida proviene del checkpoint original.
- Modo de razonamiento: debe usarse `enable_thinking=False` con la plantilla de chat de Qwen3.5 para reproducir las condiciones de entrenamiento; usar el modo thinking puede degradar el comportamiento.
- El paquete contiene solo pesos de inferencia y tokenizer; no incluye estado del optimizador ni logs de entrenamiento.
- El recuento de parametros no esta verificado y el modelo tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de calidad en produccion.
- Los pesos de vision y de prediccion multi-token no se actualizaron, por lo que las capacidades de imagen son las del modelo base sin mejora especifica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/locodoco/qwen3.5-27b-terminal-lego-qwen3.5-plus-epoch-7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B/tree/81a287ca484a5e71148f5beb7f367bb5286d70f9
- Dataset de entrenamiento: https://huggingface.co/datasets/locodoco/terminal-lego-qwen35-matched-5296/tree/main/qwen
- Dataset de trayectorias original: https://huggingface.co/datasets/Lego-X/Terminal-Lego-Traj-8k/tree/02279e0bdcfde03ebdbddca4c9a7e696c941fe88
