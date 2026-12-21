# amphora/qwen3.5-9b-dexbench-astra-sft

## Resumen

`amphora/qwen3.5-9b-dexbench-astra-sft` es un ajuste fino supervisado (SFT) de parámetros completos sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario amphora. El objetivo es especializar al modelo en robótica de manipulación bimanual: controlar un robot de dos brazos con manos de cinco dedos en el entorno de simulación DexBench mediante dos herramientas, `observe` y `execute_goal`.

El entrenamiento se realizó sobre 547 episodios exitosos (563 muestras tras dividir 16 episodios largos) generados por `gpt-6.3-astra` ejecutándose en Codex CLI. Los datos incluyen observaciones multimodales (cuatro imágenes de 640×360 por observación) y llamadas a herramientas con objetivos de muñeca y punta de dedo. El modelo se entrena en modo no-thinking, con bloques think vacíos al inicio de cada turno del asistente.

Es relevante porque demuestra un caso concreto de destilación de trayectorias de un agente comercial (gpt-6.3-astra) a un modelo abierto de 9B con capacidades de visión y uso de herramientas, orientado a control robótico. No obstante, el propio autor advierte de que el modelo no ha sido evaluado en el simulador y de que la licencia está pendiente de decidir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.5-9B; encoder de visión congelado durante el SFT |
| Parametros totales | No disponible (el nombre del modelo indica 9B, pero el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | Hasta 262.144 tokens en entrenamiento (longitud máxima de secuencia); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible ("to be chosen by the owner"; el modelo base es Apache-2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal con encoder de visión. Durante el SFT solo se entrenó el modelo de lenguaje; el encoder de visión y el merger permanecieron congelados. El entrenamiento se realizó con ms-swift 4.6.2, transformers 5.26.0, DeepSpeed ZeRO-3, flash-attn 2.8.3 y flash-linear-attention 0.6.1 sobre 8× NVIDIA B200, con paralelismo de secuencia Ulysses sobre 4 GPUs × 2 de paralelismo de datos, padding-free y longitud máxima de 262.144 tokens.

El dataset consta de 563 muestras derivadas de 547 episodios exitosos de `gpt-6.3-astra` en DexBench. Cada muestra es un episodio completo con el orden real de llamadas: mensaje de usuario (prompt de Codex más `controls.txt`), turnos del asistente con llamadas a herramientas, resultados de herramientas en JSON compacto con números redondeados a 3 decimales acompañados de cuatro imágenes (head-left, head-right, wrist-left, wrist-right) y mensaje de cierre. Las llamadas rechazadas por el harness (campos de texto fuera de 500-1500 caracteres) se mantienen en la conversación pero sin pérdida. El razonamiento del modelo original estaba cifrado y no está en los datos, por lo que el modelo se entrena en modo no-thinking con bloques think vacíos. La pérdida se calcula solo sobre los turnos del asistente. Se entrenaron 6 épocas con 210 pasos de 16 muestras, learning rate 1e-5 con coseno y 5% de warmup, sin weight decay y gradient clip 1.0. La pérdida bajó de ~1.0 a 0.46 y la precisión de siguiente token en los turnos del modelo pasó de 0.74 a 0.84. El entrenamiento duró 4 h 19 min. No se reservó ningún dato de validación.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imágenes y texto).
- Uso de herramientas (tool calling) con dos herramientas específicas: `observe` (tarea, estado, contactos, calibración y cuatro imágenes 640×360) y `execute_goal` (objetivos de muñeca y punta de dedo más tres campos de texto: `status_quo`, `plan_goal`, `reason`).
- Control de un robot bimanual con manos de cinco dedos en el simulador DexBench.
- Razonamiento multi-paso dentro de un episodio: el modelo encadena observaciones y ejecuciones en el orden real de la trayectoria.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Modo thinking: no; el modelo se entrena explícitamente en modo no-thinking con bloques think vacíos.
- Visión: sí, mediante el encoder de visión congelado del modelo base, con cuatro imágenes por observación en el orden head-left, head-right, wrist-left, wrist-right.

## Casos de uso

- Control robótico en simulación DexBench: el modelo recibe el estado del robot, contactos, calibración y cuatro imágenes por observación, y emite llamadas a `execute_goal` con objetivos de muñeca y punta de dedo. Es adecuado porque fue entrenado exactamente con ese formato de episodio y esas dos herramientas.
- Destilación de trayectorias de agentes comerciales a modelos abiertos: sirve como referencia metodológica para convertir episodios de un agente propietario (gpt-6.3-astra) en un modelo abierto de 9B con uso de herramientas y visión.
- Investigación en agentes multimodales con tool calling: el modelo ilustra el formato de conversación con resultados de herramientas en JSON compacto y números redondeados a 3 decimales, útil para estudiar la sensibilidad al formato de entrada.
- Generación de planes de manipulación en lenguaje natural: los campos `status_quo`, `plan_goal` y `reason` de `execute_goal` producen texto estructurado que puede usarse para explicar o auditar decisiones de control.
- Evaluación comparativa de épocas de SFT: las ramas `epoch-4` y `epoch-5` permiten comparar el efecto del número de épocas en el simulador, dado que no hay datos de validación reservados.
- Base para ajustes posteriores en robótica: al ser un SFT de parámetros completos sobre un modelo multimodal de 9B con contexto de hasta 262k tokens, puede servir de punto de partida para RL o SFT adicional en tareas de manipulación relacionadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el modelo no ha sido evaluado en el simulador y que nada en la model card afirma con qué frecuencia tiene éxito. Los únicos datos de rendimiento son de entrenamiento: pérdida de ~1.0 a 0.46 y precisión de siguiente token en los turnos del modelo de 0.74 a 0.84 sobre los propios datos de entrenamiento (sin conjunto de validación).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamaño del repo es de 56,5 GB, lo que sugiere pesos en precisión alta (posiblemente bf16/fp32); el autor advierte que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponibles. El entrenamiento se realizó en 8× NVIDIA B200.
- Cabe en GPU de consumo: no disponible; no se han publicado cuantizaciones (GGUF, AWQ, GPTQ) que permitan estimarlo.
- Opciones de despliegue: vLLM con `--reasoning-parser qwen3 --tool-call-parser qwen3_coder --enable-auto-tool-choice` y `"chat_template_kwargs": {"enable_thinking": false}`. Para ejecutarlo en DexBench se necesita un harness que llame al modelo en lugar de Codex, que el autor indica que aún no está incluido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amphora/qwen3.5-9b-dexbench-astra-sft | No verificado (nombre indica 9B) | Hasta 262.144 en entrenamiento | SFT multimodal para robótica y tool calling en DexBench | Pendiente de decidir | Hugging Face (48 descargas) |
| Qwen/Qwen3.5-9B (base) | 9B (según nombre) | No disponible | Modelo multimodal generalista | Apache-2.0 | Hugging Face |
| Alternativas de robótica multimodal | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos comparables de robótica multimodal en la documentación proporcionada; la única comparación directa posible es con el modelo base Qwen/Qwen3.5-9B, del que este SFT hereda arquitectura y encoder de visión.

## Limitaciones y advertencias

- No evaluado: el modelo no se ha ejecutado en el simulador DexBench; no hay evidencia de tasa de éxito.
- Sin datos de validación: no se reservó ningún dato; las métricas de entrenamiento (pérdida 0.46, precisión 0.84) son sobre los propios datos de entrenamiento y no indican generalización.
- Formato de entrada muy estricto: el autor advierte de que hay que reproducir exactamente el formato de entrenamiento (modo no-thinking, descripciones de las dos herramientas y esquema `goal.json`, primer mensaje de usuario con el prompt y `controls.txt`, resultados en JSON compacto con números redondeados a 3 decimales y cuatro imágenes en orden head-left, head-right, wrist-left, wrist-right) o el modelo verá entradas para las que no fue entrenado.
- Modo no-thinking obligatorio: el razonamiento del modelo original estaba cifrado y no está en los datos; el modelo no ha aprendido a razonar en modo thinking.
- Licencia sin decidir: la model card marca la licencia como "to be chosen by the owner". La licencia del dataset de entrenamiento también está pendiente; las imágenes muestran activos de DexBench bajo CC BY 4.0 y tres scene packs bajo Fab Standard License.
- Riesgo legal por los datos de entrenamiento: los objetivos de entrenamiento son salidas de OpenAI `gpt-6.3-astra`; el autor advierte de comprobar los términos del proveedor sobre el uso de salidas para entrenar otros modelos antes de elegir licencia o usar el modelo.
- Sesgos e idiomas: no disponibles; no se especifican idiomas soportados ni sesgos conocidos.
- Harness no incluido: para ejecutar el modelo en DexBench hace falta un harness que llame al modelo en lugar de Codex, que el autor indica que aún no está incluido.
- Model card en estado de borrador: contiene elementos marcados como TODO pendientes de resolver por el propietario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amphora/qwen3.5-9b-dexbench-astra-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/amphora/dexbench-astra-success
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Scripts de conversión y entrenamiento: carpeta `sft/` del repositorio del modelo (incluye `sft/episodes_to_chat.py`)
