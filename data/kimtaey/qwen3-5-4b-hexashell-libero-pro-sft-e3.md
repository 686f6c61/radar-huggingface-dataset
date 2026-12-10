# kimtaey/Qwen3.5-4B-HexaShell-LIBERO-PRO-SFT-e3

## Resumen

Qwen3.5-4B-HexaShell-LIBERO-PRO-SFT-e3 es un ajuste fino supervisado (SFT) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario kimtaey. El modelo está entrenado para actuar como agente de control de un brazo robótico simulado dentro del arnés HexaShell, donde el modelo escribe celdas de Python (una llamada a herramienta `python` por turno) que manipulan el robot. Es, por tanto, un artefacto de investigación orientado a medir el efecto de este tipo de ajuste, no un modelo de propósito general.

El entrenamiento se realizó sobre 129 episodios exitosos generados por Claude Opus 5.5 operando el arnés sobre el benchmark LIBERO-PRO, lo que produjo 1.010 turnos de decisión. Cada fila de entrenamiento corresponde a un turno del asistente, con la conversación previa y las imágenes de cámara como contexto. Los turnos cuya celda de Python producía un error se usaron solo como contexto, no como objetivos de entrenamiento.

Con 4.659.865.088 parámetros reales (según safetensors) y un repositorio de 9,3 GB, el modelo hereda la arquitectura y el tokenizador de Qwen3.5-4B. Se sirve con vLLM desactivando el modo de razonamiento (thinking off), ya que los turnos de entrenamiento no son de tipo thinking, y con soporte de tool calling. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen3.5-4B); vision tower congelado durante el ajuste |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo de servicio con `--max-model-len 131072`) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal de tipo image-text-to-text con torre de visión. En este ajuste se realiza un fine-tuning completo del modelo de lenguaje, manteniendo congelada la torre de visión. El entrenamiento usa el código de supervised fine-tuning de Fast-RUA (`sft/`) con los siguientes hiperparámetros: learning rate 1e-5, schedule coseno, warmup del 3 %, sin weight decay, gradient clipping de 1.0, 32 turnos de decisión por actualización, 3 épocas (96 actualizaciones), bf16 con pesos maestros en fp32 y DeepSpeed ZeRO-2.

Los datos provienen de 129 episodios exitosos de Claude Opus 5.5 ejecutando el arnés HexaShell sobre LIBERO-PRO (estado inicial 20 de cada tarea), con 1.010 turnos de decisión en total. Cada ejemplo de entrenamiento es un turno del asistente con la conversación y las imágenes de cámara previas como contexto; los turnos con error en la celda de Python se incluyen solo como contexto. No se documentan fases de RLHF o DPO. El repositorio contiene únicamente pesos, configuración, tokenizador y ficheros del procesador (sin estado de optimizador ni de entrenador); todo excepto los pesos es el original del modelo base.

## Capacidades

- Generación de código Python en formato de celda, con una llamada a herramienta `python` por turno, orientada al control de un brazo robótico simulado.
- Tool calling / function calling: el ejemplo de servicio habilita `--enable-auto-tool-choice` con parser `qwen3_coder`.
- Razonamiento multi-paso dentro de un episodio: el modelo encadena turnos de decisión usando el historial de conversación y las imágenes de cámara como contexto.
- Comprensión de imágenes: entrada image-text-to-text, con límite de 128 imágenes por prompt en el ejemplo de servicio.
- Modo de razonamiento desactivado: los turnos de entrenamiento son non-thinking, por lo que se recomienda servir con `enable_thinking: false`.
- Capacidades multilingües: no disponible (no se documentan idiomas).
- Capacidades generales de texto, matemáticas o visión fuera del dominio robótico: no evaluadas en la información disponible.

## Casos de uso

- Investigación sobre ajuste fino de agentes robóticos: usar el modelo como referencia para medir cómo un SFT sobre episodios de un benchmark concreto altera el comportamiento de un agente que escribe código de control.
- Reproducción de experimentos HexaShell/LIBERO-PRO: desplegar el checkpoint con la configuración de vLLM indicada y comparar los resultados con las épocas 1 y 2 (`-e1`, `-e2`), publicadas como repositorios separados.
- Estudio de destilación de trayectorias: analizar cómo se destilan 129 episodios exitosos de un modelo mayor (Claude Opus 5.5) en un modelo de 4B para una tarea de manipulación simulada.
- Evaluación de tool calling en entornos de agente: probar el bucle de llamada a herramienta `python` con parser `qwen3_coder` en pipelines de evaluación de agentes.
- Análisis de errores en celdas de código: examinar la tasa de celdas que fallan al ejecutarse, dado que el autor separa explícitamente los turnos con error de los objetivos de entrenamiento.
- Base para experimentos de continuación de entrenamiento: al ser un checkpoint intermedio de una serie de tres épocas, sirve como punto de partida para estudiar el efecto de más datos o de otras tareas del mismo benchmark.
- Prototipado de control visual de robots en simulación: usar las imágenes de cámara como contexto para generar comandos de manipulación en entornos LIBERO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4,66 mil millones de parámetros, en bf16 los pesos ocupan aproximadamente 9,3 GB, por lo que se necesita margen adicional para KV cache y activaciones; en cuantizaciones de 8 o 4 bits el requisito sería menor, aunque no se documentan cuantizaciones para este checkpoint.
- GPU recomendadas: no disponible. El ejemplo de servicio usa vLLM con `--max-model-len 131072` y hasta 128 imágenes por prompt, lo que exige memoria considerable para el contexto visual.
- Cabe en GPU de consumo: no confirmado en la información disponible; por tamaño de pesos (unos 9,3 GB en bf16) podría caber en GPUs de consumo con suficiente VRAM, pero el contexto largo y las imágenes elevan el requisito.
- Opciones de despliegue: vLLM es la opción documentada por el autor, con `--reasoning-parser qwen3`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder`, `--limit-mm-per-prompt '{"image": 128}'`, `--max-model-len 131072` y `--default-chat-template-kwargs '{"enable_thinking": false}'`. Otras opciones (llama.cpp, Ollama, TGI) no están documentadas para este checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-HexaShell-LIBERO-PRO-SFT-e3 | 4.659.865.088 | 131.072 tokens (configurado) | SFT para agente robótico HexaShell/LIBERO-PRO | apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3.5-4B (base) | no disponible en la informacion | no disponible en la informacion | Modelo multimodal generalista image-text-to-text | no disponible en la informacion | Hugging Face |
| Qwen3.5-4B-HexaShell-LIBERO-PRO-SFT-e1 / -e2 | mismos que el modelo base | mismos que el modelo base | Mismos datos, épocas 1 y 2 | apache-2.0 | Hugging Face (repositorios separados del autor) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El propio autor indica que es un artefacto de investigación entrenado sobre las tareas de un único benchmark a partir de 129 episodios, pensado para medir el efecto de este ajuste fino y no para uso general.
- Riesgo de sobreajuste al dominio: al entrenarse solo con turnos de HexaShell/LIBERO-PRO, es esperable un comportamiento degradado fuera de ese entorno, aunque no se cuantifica en la información disponible.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado en la información disponible; en un agente que genera código, los errores se manifiestan como celdas de Python que fallan al ejecutarse.
- Limitaciones de idioma: no se documentan idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no está pensado para producción general; conviene revisar también la licencia del modelo base Qwen3.5-4B.
- El modo de razonamiento debe desactivarse al servir (`enable_thinking: false`), ya que los turnos de entrenamiento son non-thinking.
- El repositorio no incluye estado de optimizador ni de entrenador, solo pesos, configuración, tokenizador y procesador.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que refleja una validación comunitaria nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kimtaey/Qwen3.5-4B-HexaShell-LIBERO-PRO-SFT-e3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Código de SFT de Fast-RUA: https://github.com/roboterax/Fast-RUA
- Checkpoints de épocas anteriores: repositorios `-e1` y `-e2` del mismo autor en Hugging Face (no se proporcionan URL directas en la información disponible)
