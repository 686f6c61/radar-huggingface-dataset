# 0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-EXL3-2.65bpw

## Resumen

Loop4-HC v3.0 es un paquete de cuantización EXL3 de 2,65 bits por peso que combina los pesos del modelo Qwen4-35B-A3B (una arquitectura MoE de Qwen) con un "sidecar" de 76 tensores denominado Depth-AttnRes, que implementa una recurrencia de profundidad sobre las capas 12 a 27 del transformer. El autor es 0xBakeer, que publica este bundle como una variante "looped-transformer" del modelo base de Qwen, manteniendo los shards EXL3 intactos y añadiendo el sidecar en BF16/FP32 sin cuantizar.

El problema que aborda es el de aumentar la capacidad de razonamiento del modelo sin incrementar el número de parámetros: mediante múltiples pasadas (T=2 o T=3) sobre el núcleo recurrente, el modelo reutiliza cómputo para refinar la representación antes de generar la respuesta. El paquete incluye un runner propio (`loop4hc-exl3`) que gestiona las cachés KV e indexadores por pasada, con modos "Uniform T=3" y "Prompt-Split T=3".

Es relevante porque demuestra una vía práctica de "test-time compute" sobre un MoE ya existente, empaquetada para ExLlamaV3 en GPUs Blackwell, con licencia Apache-2.0 y paridad numérica verificada frente a ExLlamaV3 estándar cuando se usa una sola pasada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con recurrencia de profundidad (Depth-AttnRes) sobre capas L12-L27 |
| Parametros totales | 6.764.607.104 (según safetensors del repo EXL3) |
| Parametros activos | no disponible (el modelo base se denomina 35B-A3B, pero el recuento activo no se detalla en la información proporcionada) |
| Longitud de contexto | no disponible (el runner admite `max_num_tokens=8192` como parámetro de ejemplo) |
| Tipos de cuantizacion | EXL3 2,65 bpw (`2.65bpw_h4_ng8`); sidecar en BF16 y FP32 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3) + sidecar safetensors BF16/FP32 |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen (Qwen4-35B-A3B) cuantizado por turboderp a EXL3 con la configuración `2.65bpw_h4_ng8`. Sobre esa base, el autor añade un sidecar de 76 tensores (34,82 MB en BF16, 69,64 MB en FP32) que implementa un "highway" residual de cuatro flujos en FP32 con forma `(B, S, 4, 2048)`, gestionado nativamente por ExLlamaV3. La innovación es la recurrencia de profundidad: las capas 12 a 27 pueden ejecutarse varias veces (T=2 o T=3) reutilizando el mismo núcleo, con cachés QSA KV e indexadores aislados por pasada.

No se detalla en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO. El sidecar se describe como "zero_lora", lo que sugiere que se entrenó como adaptador de bajo rango que parte de cero, pero no se aportan más detalles sobre el proceso. El runner `loop4hc-exl3` requiere ExLlamaV3 v1.7.0 o superior y ha sido verificado en RTX PRO 6000 (Blackwell) con una diferencia máxima de logits de 0,000000 frente a ExLlamaV3 estándar a T=1.

## Capacidades

- Generación de texto conversacional con plantilla ChatML (`<|im_start|>` / `<|im_end|>`).
- Razonamiento multi-paso mediante recurrencia de profundidad (T=2, T=3) y modo "thinking" con etiquetas think.
- Razonamiento matemático: el ejemplo de la model card resuelve una ecuación lineal y una operación aritmética con formato `\boxed{}`.
- Procesamiento image-text-to-text (pipeline declarado), aunque no se detallan las capacidades de visión en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: implícito en el modo de múltiples pasadas, sin detalles adicionales.
- Capacidades multilingües: no disponible.
- Modos de inferencia: "Uniform T=3" (todas las pasadas con T=3) y "Prompt-Split T=3" (prefill a T=1, decodificación a T=3).

## Casos de uso

- Razonamiento matemático asistido: el modelo puede resolver ecuaciones y operaciones aritméticas con formato de respuesta `\boxed{}`, útil en pipelines de verificación automática de resultados.
- Generación de respuestas con "thinking" controlado: el modo Prompt-Split T=3 permite prefill rápido y decodificación recurrente, adecuado para asistentes que necesitan equilibrar latencia y precisión.
- Despliegue en GPUs de gama alta con presupuesto de VRAM ajustado: la cuantización EXL3 a 2,65 bpw reduce el peso del modelo base, lo que permite servirlo en una sola GPU profesional (verificado en RTX PRO 6000).
- Evaluación comparativa de técnicas de test-time compute: investigadores pueden usar el runner para medir el efecto de T=1, T=2 y T=3 sobre las mismas preguntas y comparar con el modelo base sin sidecar.
- Experimentación con arquitecturas "looped-transformer": el bundle sirve como referencia reproducible para estudiar recurrencia de profundidad sobre un MoE ya entrenado.
- Integración en entornos ExLlamaV3: el runner standalone y la API Python (`Loop4HCExl3Runner`) permiten incorporar el modelo a servicios de inferencia existentes basados en ExLlamaV3.
- Tareas image-text-to-text: al declararse el pipeline correspondiente, podría emplearse en tareas que combinen imagen y texto, aunque no se detallan las capacidades concretas.

## Benchmarks y rendimiento

La model card incluye referencias a varias figuras de evaluación (comparativa multi-benchmark T=1/T=2/T=3, comparación de 8 suites frente a Qwen4-35B-A3B FP8 en vLLM, eficiencia de compresión de tokens y "thinking budget frontier"), pero no se proporcionan los valores numéricos en el texto. Por tanto:

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 34,5 GB, lo que da una cota inferior orientativa para cargar los pesos EXL3 más el sidecar.
- GPU recomendadas: verificadas en RTX PRO 6000 (Blackwell); no se confirman otras GPU en la información proporcionada.
- ¿Cabe en GPU consumer? No confirmado. El tamaño del repo (34,5 GB) y la necesidad de ExLlamaV3 v1.7.0+ con soporte Blackwell sugieren GPUs profesionales o consumer de gama alta con suficiente VRAM, pero no se especifica.
- Opciones de despliegue: ExLlamaV3 v1.7.0+ con el runner incluido `loop4hc-exl3` (CLI `python -m loop4hc_exl3` o API `Loop4HCExl3Runner`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este bundle.
- Latencia y throughput: no disponibles. El modo Prompt-Split T=3 está pensado para reducir el coste del prefill, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Loop4-HC v3.0 Qwen4-35B-A3B EXL3 2.65bpw | 6.764.607.104 (safetensors) | no disponible | EXL3 2,65 bpw + sidecar BF16/FP32 | Apache-2.0 | Recurrencia de profundidad T=2/T=3, runner propio |
| turboderp/Qwen4-35B-A3B-exl3 | no disponible | no disponible | EXL3 2,65 bpw | Apache-2.0 (heredada) | Base EXL3 sin sidecar, paridad a T=1 |
| Qwen/Qwen4-35B-A3B | 35B (denominación), A3B activos | no disponible | BF16 original | Apache-2.0 | Modelo base sin cuantizar ni recurrencia |

No se dispone de datos de rendimiento comparativo numérico entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros del safetensors (6,76 mil millones) no coincide con la denominación "35B" del modelo base; conviene verificar la integridad del repo antes de usarlo en producción.
- La recurrencia de profundidad (T=2, T=3) multiplica el coste computacional por pasada; el throughput real no está documentado.
- El runner requiere ExLlamaV3 v1.7.0 o superior y solo se ha verificado en Blackwell (RTX PRO 6000); otras arquitecturas de GPU no están confirmadas.
- No se detallan sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas del modelo base.
- El pipeline declarado es image-text-to-text, pero no se documentan las capacidades de visión ni su calidad.
- El sidecar se mantiene sin cuantizar en BF16/FP32; mezclar precisión entre shards EXL3 y sidecar puede complicar despliegues que no usen el runner oficial.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base Qwen4-35B-A3B por si impone condiciones adicionales.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-EXL3-2.65bpw
- Modelo base EXL3: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/2.65bpw_h4_ng8
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo previo del autor: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B
