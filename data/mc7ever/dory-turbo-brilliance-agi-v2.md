# MC7ever/dory-turbo-brilliance-agi-v2

## Resumen

Dory1.0-4B es un modelo de lenguaje de 3.975 millones de parámetros (aproximadamente 4B) desarrollado por NVIDIA Labs dentro de la familia Nemotron. Su particularidad es que emplea una arquitectura *looped* (latente-recurrente) sobre una base GPT normalizada (nGPT), en la que un bloque compartido de capas se aplica varias veces entre un bloque de entrada y uno de salida. Esto permite escalar el cómputo de inferencia por token sin aumentar el número de parámetros, ajustando el número de bucles según la tarea.

El checkpoint publicado bajo el identificador `MC7ever/dory-turbo-brilliance-agi-v2` es un *fine-tune* comunitario del modelo base oficial `nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16`. El autor ha modificado la plantilla de chat (inspirada en el trabajo de DavidAU sobre "Turbo Brilliance AGI v2"), ha ajustado la ventana de atención deslizante a un rango de 1024-4096 y lo presenta como un modelo "abliterated/uncensored" con etiquetas de modos de razonamiento, constructos de agente y escritura creativa.

Es relevante porque demuestra dos tendencias actuales: por un lado, la apuesta de NVIDIA por arquitecturas recurrentes con cómputo elástico y entrenamiento nativo en NVFP4; por otro, la práctica comunitaria de reajustar plantillas y estilos sobre modelos pequeños para usos creativos y de rol. El contexto declarado alcanza hasta 256K tokens y el modelo solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT normalizado (nGPT) con bucle latente-recurrente y atención híbrida intercalada (ventana deslizante + atención completa) |
| Parametros totales | 3.975.229.440 (~4B) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | Hasta 256K tokens (ventana deslizante modificada a 1024-4096 en este fine-tune) |
| Tipos de cuantizacion | BF16, MXFP8, NVFP4 y Q5_K_M (según model card del base) |
| Idiomas soportados | Inglés |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura se divide en tres grupos de capas: un bloque de entrada (8 capas), un bloque recurrente compartido (20 capas) que se aplica varias veces, y un bloque de salida (8 capas). La entrada se reinyecta en cada bucle, de modo que el modelo puede dedicar más cómputo por token a "pensar" en espacio latente en lugar de generar secuencias más largas. La atención alterna capas de ventana deslizante con capas de atención completa, y el modelo soporta *last-loop KV caching*, que evita el crecimiento de memoria asociado al bucle al mantener una única caché por capa de atención recurrente.

El preentrenamiento se realizó de forma nativa en NVFP4 (formato de coma flotante de 4 bits de NVIDIA) y continuó en BF16. Los datos de preentrenamiento tienen fecha de corte en septiembre de 2025 y los de postentrenamiento en mayo de 2026, empleando los datasets `nvidia/nemotron-pre-training-datasets` y `nvidia/nemotron-post-training-v3`. No se especifica en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset, ni si se aplicaron técnicas concretas de RLHF o DPO. El fine-tune comunitario no documenta su propio proceso de entrenamiento más allá del cambio de plantilla de chat y del ajuste de la ventana deslizante.

## Capacidades

- Generación de texto general y razonamiento de propósito general en formato compacto (4B).
- Razonamiento con cómputo elástico: el número de bucles puede aumentarse para tareas difíciles sin cambiar de checkpoint.
- Modo "thinking" mediante etiquetas think, según las etiquetas de la model card.
- Generación de código y tareas de agente (etiquetas "coder", "Agent AI Construct").
- Escritura creativa, narrativa, ficción y roleplay (etiquetas "creative writing", "all genres", "roleplaying").
- Conversación multi-turno con contexto largo (hasta 256K tokens declarados).
- Modos de instrucción y razonamiento etiquetados por el autor (27 modos de razonamiento, 27 de instrucción, constructos AGI y "Super AI"), cuya implementación real depende de la plantilla de chat modificada.
- Capacidades multilingües: limitadas al inglés.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Razonamiento general con presupuesto de cómputo ajustable: en un pipeline de clasificación o extracción se puede usar 1 bucle para latencia baja y subir a 2 o 4 bucles en casos ambiguos, sin cambiar de modelo ni reentrenar.
- Generación de código en entornos con recursos limitados: sus 4B de parámetros permiten desplegarlo en una sola GPU de consumo para autocompletado, generación de tests o asistencia en IDE, con la ventaja de que el bucle adicional mejora tareas de razonamiento sin multiplicar el peso del modelo.
- Escritura creativa y narrativa: el fine-tune incorpora plantilla y estilos orientados a ficción, roleplay y "todos los géneros", adecuado para herramientas de escritura asistida o generación de borradores largos.
- Agentes conversacionales de contexto largo: con hasta 256K tokens de ventana puede mantener historiales extensos de conversación o documentos largos en memoria, útil en asistentes documentales o atención al cliente con base de conocimiento.
- Prototipado e investigación en arquitecturas recurrentes: sirve como banco de pruebas para estudiar el intercambio entre número de bucles, latencia y precisión en tareas concretas.
- Despliegue en el borde o en estaciones de trabajo: al caber en GPUs de consumo y ofrecer variantes Q5_K_M y NVFP4, es viable para demos locales, entornos sin conectividad o pruebas de concepto de bajo coste.
- Fine-tunes comunitarios sin restricciones de estilo: al ser un modelo "abliterated/uncensored", se usa en comunidades de rol y escritura que buscan menor rechazo en la generación, siempre asumiendo los riesgos asociados.

## Benchmarks y rendimiento

La model card del base incluye una tabla de benchmarks con resultados por número de bucles (1, 2 y 4) frente a Qwen3.5-4B, Qwen3.5-9B, Gemma 4 26B A4B y Qwen3.6-35B-A3B. El fragmento disponible solo muestra la fila de SciCode:

| Tarea | Dory 1 loop | Dory 2 loops | Dory 4 loops | Qwen3.5-4B | Qwen3.5-9B | Gemma 4 26B A4B | Qwen3.6-35B-A3B |
|---|---|---|---|---|---|---|---|
| SciCode | 27,3 | 34,94 | no disponible en el fragmento | no disponible en el fragmento | no disponible en el fragmento | no disponible en el fragmento | no disponible en el fragmento |

No se han publicado en la información disponible el resto de resultados (MMLU, HumanEval, GSM8K u otros) ni benchmarks del fine-tune comunitario. No se deben extrapolar cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 8 GB solo para pesos, más caché KV; con contexto largo la memoria crece de forma notable.
- Cuantizaciones: Q5_K_M reduce el peso a aproximadamente 3 GB, apta para GPUs de consumo de 8 GB; NVFP4 y MXFP8 requieren soporte de hardware y software específico (GPUs NVIDIA recientes con soporte de FP4).
- GPU recomendadas: A100, H100 o L40S para despliegue en BF16 con contexto largo; RTX 4090, RTX 4080 o RTX 3090 para inferencia en cuantización y contextos moderados.
- Cabe en GPU de consumo: sí, en cuantización Q5_K_M o NVFP4 en GPUs con 8-16 GB de VRAM, con contexto reducido.
- Opciones de despliegue: transformers (librería nativa del repo), llama.cpp/Ollama para GGUF, vLLM o TGI si se adapta la arquitectura recurrente; el soporte de vLLM para arquitecturas *looped* debe verificarse, no está confirmado en la información disponible.
- Latencia y throughput: no disponibles. El coste por token escala con el número de bucles, por lo que 4 bucles implican aproximadamente 4 veces el cómputo del bloque recurrente respecto a 1 bucle.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dory1.0-4B (este fine-tune) | ~4B | 256K | OpenMDW 1.1 | Hugging Face |
| Qwen3.5-4B | ~4B | no disponible | no disponible | Hugging Face |
| Qwen3.5-9B | ~9B | no disponible | no disponible | Hugging Face |
| Gemma 4 26B A4B | 26B totales (MoE, ~4B activos) | no disponible | no disponible | Hugging Face |
| Qwen3.6-35B-A3B | 35B totales (MoE, ~3B activos) | no disponible | no disponible | Hugging Face |

Los modelos comparables citados en la model card son los que aparecen en la tabla de benchmarks; no se dispone de sus especificaciones completas (contexto, licencia) en la información proporcionada. El rasgo diferencial de Dory es el cómputo elástico por bucles y el entrenamiento nativo en NVFP4, frente a los MoE de Qwen y Gemma, que escalan por parámetros activos.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- El fine-tune comunitario modifica la plantilla de chat y la ventana deslizante respecto al base; los resultados pueden diferir de los benchmarks oficiales.
- Riesgo de alucinación inherente a un modelo de 4B; no debe usarse como fuente de verdad sin verificación.
- Las etiquetas "uncensored/abliterated/heretic" implican menor rechazo en la generación y mayor probabilidad de contenido sensible; requiere moderación en producción.
- Las etiquetas de "27 modos de razonamiento", "constructos AGI" y similares son descriptivas del autor y no garantizan un comportamiento estructurado verificable.
- Licencia OpenMDW 1.1: permite uso comercial, pero conviene revisar sus términos exactos antes de desplegar.
- El soporte de la arquitectura *looped* en frameworks de serving (vLLM, TGI) no está confirmado; puede requerir transformers con código personalizado.
- La fecha de creación del repo (noviembre de 2026) y la del base (octubre de 2026) son posteriores a la fecha de referencia habitual; verificar la vigencia de los artefactos.
- No se documentan sesgos específicos ni evaluaciones de seguridad del fine-tune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MC7ever/dory-turbo-brilliance-agi-v2
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Página de desarrollador Nemotron: https://developer.nvidia.com/nemotron
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Plantilla de chat de referencia (DavidAU): https://huggingface.co/DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI/blob/main/README.md?code=true
- Dataset de postentrenamiento: https://huggingface.co/datasets/nvidia/nemotron-post-training-v3
- Dataset de preentrenamiento: https://huggingface.co/datasets/nvidia/nemotron-pre-training-datasets
