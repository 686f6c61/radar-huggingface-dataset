# kimtaey/Qwen3.5-4B-HexaShell-LIBERO-PRO-SFT-e2

## Resumen

Qwen3.5-4B-HexaShell-LIBERO-PRO-SFT-e2 es un ajuste fino supervisado (SFT) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario kimtaey. El modelo está entrenado para actuar como agente del arnés HexaShell, un entorno en el que el modelo controla un brazo robótico simulado escribiendo celdas de Python (una llamada a la herramienta `python` por turno). No es un modelo de propósito general, sino un artefacto de investigación orientado a medir el efecto de este tipo de ajuste sobre un benchmark concreto de robótica, LIBERO-PRO.

El entrenamiento se realizó sobre 129 episodios exitosos generados por Claude Opus 5.5 ejecutando el arnés HexaShell, que producen 1.010 turnos de decisión. Cada fila de entrenamiento corresponde a un turno del asistente, con la conversación previa y las imágenes de cámara como contexto. Este repositorio contiene el checkpoint tras la época 2 de 3; las épocas 1 y 3 se publican como repositorios separados (`-e1`, `-e3`).

El modelo tiene 4.659.865.088 parámetros (aproximadamente 4,66 mil millones) y un tamaño de repositorio de 9,3 GB. Es relevante como caso de estudio de ajuste fino multimodal con tool calling en el dominio de la robótica simulada, no como modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5-4B |
| Parametros totales | 4.659.865.088 (~4,66 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (configurado en el comando de servicio con `--max-model-len 131072`) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16/fp32 maestro durante entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal con torre de visión, y aplica un ajuste fino completo (full fine-tuning) del modelo de lenguaje mientras congela la torre de visión. El entrenamiento usa el código de SFT de Fast-RUA (`sft/`) con los siguientes hiperparámetros: tasa de aprendizaje 1e-5, schedule coseno, warmup del 3 %, sin weight decay, gradient clipping de 1.0, 32 turnos de decisión por actualización, 3 épocas (96 actualizaciones), precisión bf16 con pesos maestros en fp32 y DeepSpeed ZeRO-2.

Los datos de entrenamiento son 129 episodios exitosos de Claude Opus 5.5 ejecutando el arnés HexaShell sobre LIBERO-PRO (estado inicial 20 de cada tarea), lo que da 1.010 turnos de decisión. Cada turno del asistente es una fila de entrenamiento con la conversación y las imágenes de cámara previas como contexto. Los turnos cuya celda de Python produjo un error se usan solo como contexto, no como objetivos. Los turnos de entrenamiento son de tipo no-thinking, por lo que el modelo debe servirse con el modo de razonamiento desactivado. No se documenta el uso de RLHF o DPO.

## Capacidades

- Generación de código Python como acción de control: el modelo escribe celdas de Python que actúan sobre un brazo robótico simulado, una llamada a la herramienta `python` por turno.
- Tool calling / function calling, con parser `qwen3_coder` en vLLM.
- Razonamiento multimodal: procesa imágenes de cámara junto con el texto de la conversación (pipeline image-text-to-text).
- Ejecución de agentes multi-turno dentro del arnés HexaShell.
- Capacidad de corregir a partir de errores previos: los turnos con celdas erróneas se incluyen como contexto, aunque no como objetivos.
- Modo de razonamiento desactivable; el autor recomienda servirlo con thinking off.
- Capacidades multilingües: no disponible.
- Capacidades de visión general, audio o thinking mode nativo: no disponible más allá de lo indicado.

## Casos de uso

- Investigación sobre ajuste fino de agentes robóticos: sirve para medir cuánto mejora un SFT sobre Qwen3.5-4B en tareas de manipulación simulada de LIBERO-PRO, comparando las épocas 1, 2 y 3.
- Reproducción de experimentos de control de brazo robótico por código: el modelo genera celdas Python que el arnés HexaShell ejecuta contra el simulador, lo que permite replicar el pipeline de evaluación.
- Estudio de tool calling en dominios de acción: al emitir una única llamada `python` por turno, es un banco de pruebas para analizar la fiabilidad de function calling en agentes que actúan sobre el entorno.
- Evaluación comparativa de modelos como agentes: al estar entrenado sobre episodios de Claude Opus 5.5, permite contrastar el comportamiento de un modelo pequeño ajustado frente al profesor que generó los datos.
- Docencia y divulgación sobre SFT multimodal: el repositorio documenta hiperparámetros, composición del dataset y comandos de servicio, lo que lo hace útil como ejemplo didáctico de un ajuste fino completo con DeepSpeed ZeRO-2.
- Análisis de robustez ante errores de ejecución: los turnos erróneos como contexto permiten estudiar cómo un modelo pequeño aprende (o no) a recuperarse de fallos en celdas previas.
- Prototipado de pipelines de agente con vLLM: el comando de servicio con `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder` y `--limit-mm-per-prompt '{"image": 128}'` sirve como plantilla para desplegar agentes multimodales con tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,66 mil millones de parámetros, en bf16 se requieren aproximadamente 9,3 GB solo para pesos; en cuantización de 8 bits, unos 4,7 GB; en 4 bits, unos 2,4 GB. Estas cifras son estimaciones por tamaño y no están confirmadas por el autor.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría en GPUs de 24 GB (RTX 4090, A10G) en bf16 con margen para el contexto, y en GPUs de 16 GB con cuantización.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) en bf16 y en GPUs de 16 GB con cuantización; no confirmado por el autor.
- Opciones de despliegue: vLLM, según el comando del autor (`vllm serve ... --reasoning-parser qwen3 --enable-auto-tool-choice --tool-call-parser qwen3_coder --limit-mm-per-prompt '{"image": 128}' --max-model-len 131072 --default-chat-template-kwargs '{"enable_thinking": false}'`). Otras opciones (llama.cpp, Ollama, TGI) no están documentadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-HexaShell-LIBERO-PRO-SFT-e2 | ~4,66 mil M | 131.072 | apache-2.0 | Hugging Face (0 descargas, 1 like) | Ajuste fino de investigación sobre LIBERO-PRO |
| Qwen/Qwen3.5-4B (base) | no disponible | no disponible | no disponible | Hugging Face | Modelo base sin ajuste de agente |
| Qwen3.5-4B-HexaShell-LIBERO-PRO-SFT-e1 | ~4,66 mil M | 131.072 | apache-2.0 | Hugging Face (repo separado) | Checkpoint tras época 1 |
| Qwen3.5-4B-HexaShell-LIBERO-PRO-SFT-e3 | ~4,66 mil M | 131.072 | apache-2.0 | Hugging Face (repo separado) | Checkpoint tras época 3 |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El propio autor lo describe como un artefacto de investigación: está entrenado sobre las tareas de un único benchmark a partir de 129 episodios y no está pensado para uso general.
- Riesgo de sobreajuste al benchmark LIBERO-PRO y al arnés HexaShell; el comportamiento fuera de ese entorno no está caracterizado.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado en la información disponible; al generar código de control, una celda incorrecta puede producir acciones erróneas en el simulador.
- Limitaciones de idioma y contexto: los idiomas soportados no se documentan; el contexto de 131.072 tokens está configurado en el comando de servicio, pero no se valida su comportamiento efectivo.
- El modelo debe servirse con thinking off; servirlo con razonamiento activado puede degradar el comportamiento, ya que los turnos de entrenamiento son no-thinking.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener sus propias condiciones que conviene revisar.
- Solo se publican pesos, configuración, tokenizer y processor; no hay estado de optimizador ni de entrenador, lo que limita la reanudación del entrenamiento.
- El repositorio tiene 0 descargas y 1 like, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/kimtaey/Qwen3.5-4B-HexaShell-LIBERO-PRO-SFT-e2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Código de SFT de Fast-RUA: https://github.com/roboterax/Fast-RUA
