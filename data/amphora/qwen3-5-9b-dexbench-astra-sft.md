# amphora/qwen3.5-9b-dexbench-astra-sft

## Resumen

`amphora/qwen3.5-9b-dexbench-astra-sft` es un ajuste fino supervisado de parámetros completos (SFT) de [Qwen/Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B), desarrollado por el usuario `amphora`. El objetivo es especializar el modelo base en robótica bimanual: controlar un robot de dos manos con dedos articulados en el entorno de simulación DexBench mediante dos herramientas (`observe` y `execute_goal`). El entrenamiento se realizó sobre las 547 episodios exitosos del dataset `amphora/dexbench-astra-success`, generados por el modelo propietario `gpt-6.3-astra` ejecutándose en Codex CLI.

El modelo es relevante como ejemplo de destilación de trayectorias agénticas de un modelo cerrado a un modelo abierto de 9B, con contexto muy largo (hasta 262.144 tokens) y entradas multimodales (cuatro imágenes por observación). Es un artefacto de investigación en estado de borrador: la model card indica explícitamente que no se ha evaluado en el simulador y que la licencia está pendiente de decisión, por lo que no debe asumirse su uso comercial ni su fiabilidad en producción.

El repositorio ocupa 18,8 GB y el pipeline declarado es `image-text-to-text`. El modelo se entrenó únicamente en el modelo de lenguaje, con el codificador visual y el merger congelados, y en modo sin razonamiento (etiquetas think vacías en cada turno del asistente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5; codificador visual y merger congelados durante el SFT) |
| Parametros totales | No disponible (el nombre del modelo indica 9B; no verificado en la información) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Pendiente de decisión por el propietario ("to be chosen"); el modelo base es Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal con entrada de imagen y texto. El SFT se realizó con `ms-swift 4.6.2`, `transformers 5.26.0`, DeepSpeed ZeRO-3, `flash-attn 2.8.3` y `flash-linear-attention 0.6.1`, sobre 8 GPU NVIDIA B200. Se empleó paralelismo de secuencia Ulysses sobre 4 GPU con 2 réplicas de paralelismo de datos, sin padding y con longitud máxima de 262.144 tokens. Solo se entrenó el modelo de lenguaje; el codificador visual y el merger permanecieron congelados.

El entrenamiento consistió en 6 épocas, 210 pasos de 16 muestras, learning rate 1e-5 con schedule coseno, 5 % de warmup, sin weight decay y gradient clipping de 1.0. La pérdida se calculó únicamente sobre los turnos del asistente (excluyendo resultados de herramientas y llamadas rechazadas). El dataset tiene 563 muestras: 547 episodios, 16 de ellos divididos en dos por superar los 262.144 tokens (la segunda pieza repite el prompt de usuario y las últimas 8 llamadas como contexto sin pérdida). La longitud mediana es de aproximadamente 100k tokens y la máxima de 261k. No se reservó ningún dato de validación. Las ramas `epoch-1` a `epoch-5` contienen los cierres de cada época para comparar en el simulador.

Cada muestra es un episodio completo con la secuencia de llamadas: mensaje de usuario (prompt de Codex más `controls.txt`), turnos del asistente con su mensaje visible y la llamada a herramienta, resultados de herramienta en JSON compacto con números redondeados a 3 decimales, y las cuatro imágenes de cada `observe` (head-left, head-right, wrist-left, wrist-right). Las llamadas rechazadas por el harness (campos de texto fuera de 500–1500 caracteres) permanecen en la conversación con su rechazo pero sin pérdida.

## Capacidades

- Generación de texto y razonamiento en modo sin thinking (etiquetas think vacías obligatorias).
- Llamada a herramientas (tool calling) con dos herramientas específicas: `observe` (tarea, estado, contactos, calibración y cuatro imágenes de 640×360) y `execute_goal` (objetivos de muñeca y punta de dedo más tres campos de texto: `status_quo`, `plan_goal`, `reason`).
- Razonamiento multi-paso y comportamiento agéntico: el modelo encadena observaciones y ejecuciones a lo largo de episodios de hasta 261k tokens.
- Comprensión de imagen y texto: procesa las cuatro vistas de cámara por observación.
- Control robótico bimanual de manos de cinco dedos en el simulador DexBench.
- Capacidades multilingües: no disponibles (no se documentan).
- Modo thinking: no soportado en la práctica; el modelo fue entrenado en modo no-thinking y requiere `enable_thinking=False`.

## Casos de uso

- Investigación en destilación de trayectorias agénticas: usar el modelo como referencia para estudiar cómo se transfieren políticas de un modelo cerrado (`gpt-6.3-astra`) a un modelo abierto de 9B con contexto largo y entradas multimodales.
- Control robótico en simulación DexBench: integrar el modelo en un harness que sustituya a Codex CLI y llame a `observe` y `execute_goal` para ejecutar tareas bimanuales, comparando las ramas `epoch-1` a `epoch-5` frente a `main`.
- Evaluación de planificación a largo horizonte: el contexto de hasta 262.144 tokens permite mantener el historial completo de un episodio con decenas de llamadas e imágenes, útil para medir degradación con la longitud.
- Generación de datos sintéticos de robótica: muestrear trayectorias del modelo para ampliar datasets de entrenamiento, siempre que se respeten las condiciones de licencia del dataset y del proveedor de los targets.
- Estudio de formatos de tool calling multimodal: el modelo es un caso concreto de conversación con resultados JSON compactos y cuatro imágenes por observación, útil para validar parsers y plantillas de chat.
- Prototipado de agentes con herramientas restringidas: el esquema de dos herramientas con campos de texto acotados (500–1500 caracteres) sirve como banco de pruebas para validación de argumentos y rechazos del harness.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el modelo no se ha evaluado en el simulador y que no hay datos sobre su tasa de éxito.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información. Como referencia orientativa no verificada, un modelo de 9B en bf16 requiere del orden de 18–20 GB de VRAM solo para pesos, más el coste de un contexto de hasta 262.144 tokens, que puede ser muy elevado.
- GPU recomendadas: no disponible. El entrenamiento se realizó en 8× NVIDIA B200.
- Cabe en GPU de consumo: no disponible; no se publican cuantizaciones. En bf16 un 9B no cabe en GPU de consumo de 16 GB sin cuantizar.
- Opciones de despliegue: vLLM con `--reasoning-parser qwen3 --tool-call-parser qwen3_coder --enable-auto-tool-choice` y `"chat_template_kwargs": {"enable_thinking": false}`. No se documentan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles.
- Nota: ejecutar el modelo en DexBench requiere un harness que llame al modelo en lugar de Codex, no incluido todavía.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amphora/qwen3.5-9b-dexbench-astra-sft | 9B (según nombre, no verificado) | 262.144 | Robótica bimanual DexBench, tool calling | Pendiente de decisión | Hugging Face, borrador |
| Qwen/Qwen3.5-9B (base) | 9B (según nombre, no verificado) | No disponible | Generalista multimodal | Apache-2.0 | Hugging Face |
| gpt-6.3-astra (profesor) | No disponible | No disponible | Agente en Codex CLI | Propietaria | No disponible como pesos abiertos |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo no ha sido evaluado en el simulador; no hay evidencia de su tasa de éxito en DexBench.
- La licencia está sin decidir. Los targets de entrenamiento son salidas de `gpt-6.3-astra` (OpenAI) y el dataset de entrenamiento tampoco tiene licencia elegida; hay que revisar los términos del proveedor antes de usar el modelo o redistribuirlo.
- Los datos de entrenamiento incluyen imágenes de activos de DexBench bajo CC BY 4.0 y tres paquetes de escenas bajo Fab Standard License.
- El modelo solo funciona correctamente si se reproduce exactamente el formato de entrenamiento: modo no-thinking, las dos herramientas con sus descripciones y el esquema `goal.json`, el prompt de usuario con `controls.txt`, resultados JSON compactos con números a 3 decimales y las cuatro imágenes en el orden head-left, head-right, wrist-left, wrist-right.
- No se reservó ningún dato de validación, por lo que no hay métricas de generalización.
- El razonamiento del modelo profesor no está en los datos (estaba cifrado), de modo que el modelo no aprende cadenas de razonamiento explícitas.
- Las llamadas rechazadas por el harness permanecen en las conversaciones sin pérdida; el modelo puede reproducir patrones de llamadas inválidas.
- Sesgos conocidos, riesgo de alucinación y limitaciones de idioma: no disponibles.
- El repositorio es un borrador con elementos marcados como TODO en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amphora/qwen3.5-9b-dexbench-astra-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/amphora/dexbench-astra-success
