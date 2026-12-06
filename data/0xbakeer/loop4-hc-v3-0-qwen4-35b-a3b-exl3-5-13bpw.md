# 0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-EXL3-5.13bpw

## Resumen

Loop4-HC v3.0 es un bundle de cuantización EXL3 a 5,13 bits por peso (bpw) construido sobre Qwen4-35B-A3B, un modelo MoE multimodal de la familia Qwen4. El autor, 0xBakeer, no modifica los pesos cuantizados del modelo base (procedentes de turboderp/Qwen4-35B-A3B-exl3), sino que añade un sidecar de 76 tensores en BF16/FP32 denominado Depth-AttnRes que implementa recurrencia de profundidad sobre las capas 12 a 27. El resultado es un transformer con pasadas recurrentes (looped transformer) que puede ejecutarse con T=1, T=2 o T=3 pasadas sobre el mismo núcleo.

El problema que aborda es la eficiencia del razonamiento: en lugar de generar más tokens de pensamiento, el modelo reutiliza el mismo bloque de capas varias veces, lo que según la model card mejora la precisión con menos tokens de salida. El bundle incluye un runner propio (`loop4hc-exl3`) sobre ExLlamaV3 v1.7.0 o superior, con soporte para modo uniforme T=3 y modo prompt-split (prefill a T=1, decodificación a T=3).

Es relevante para quien quiera evaluar técnicas de recurrencia de profundidad en producción con un modelo MoE multimodal de gran tamaño, ya que el sidecar permanece sin cuantizar y los pesos base se preservan bit a bit, lo que permite comparar el comportamiento con y sin recurrencia usando exactamente los mismos pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con recurrencia de profundidad (looped transformer, Depth-AttnRes) sobre Qwen4-35B-A3B; cuantización EXL3 a 5,13 bpw |
| Parámetros totales | 12.195.149.440 (según safetensors del repo); el nombre del modelo indica 35B-A3B en el modelo base |
| Parámetros activos | no disponible (el modelo base se denomina A3B, pero no se detalla el reparto exacto) |
| Longitud de contexto | no disponible (el runner admite `max_num_tokens=8192` como parámetro configurable) |
| Tipos de cuantización | EXL3 5,13 bpw (`5.13bpw_h6_ng8`); sidecar en BF16 y FP32 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3) más sidecar safetensors BF16/FP32 en `loop4hc/` |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un MoE multimodal con pipeline image-text-to-text. Sobre él, el autor aplica un sidecar de 76 tensores (34,82 MB en BF16, 69,64 MB en FP32) que actúa como puente de residuales de cuatro flujos en FP32 con forma `(B, S, 4, 2048)`, inyectando recurrencia de profundidad en las capas 12 a 27. Los pesos EXL3 del modelo base se mantienen bit a bit respecto a turboderp/Qwen4-35B-A3B-exl3, por lo que no hay reentrenamiento ni ajuste fino de los pesos cuantizados: la modificación es puramente arquitectónica en tiempo de inferencia.

El runner `loop4hc-exl3` implementa cachés KV e indexador QSA aisladas por pasada, así como cachés recurrentes GDN independientes en el rango L12..27. Soporta dos modos: uniforme T=3 (tres pasadas completas) y prompt-split T=3 (prefill con T=1 y decodificación con T=3). El autor reporta una diferencia máxima de logits de 0,000000 frente a ExLlamaV3 estándar con T=1, lo que garantiza paridad exacta cuando la recurrencia está desactivada. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) en el prompt de ejemplo.
- Razonamiento matemático y resolución de ecuaciones (el quickstart incluye ejemplos de aritmética y álgebra).
- Procesamiento multimodal image-text-to-text, heredado del pipeline del modelo base.
- Recurrencia de profundidad configurable (1, 2 o 3 pasadas) para ajustar el coste computacional al presupuesto de razonamiento.
- Modo prompt-split para separar el coste de prefill del de decodificación recurrente.
- Compatibilidad con ExLlamaV3 v1.7.0 o superior y API Python (`Loop4HCExl3Runner`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento matemático con presupuesto controlado: usar T=3 en problemas de álgebra o aritmética para obtener más profundidad de cómputo sin generar cadenas de pensamiento más largas, según el enfoque de compresión de tokens que defiende la model card.
- Evaluación comparativa de recurrencia de profundidad: al preservar los pesos EXL3 bit a bit, permite medir el efecto del sidecar Depth-AttnRes frente al modelo base con T=1 en las mismas condiciones de hardware.
- Despliegue en GPUs Blackwell: el runner está verificado en RTX PRO 6000, por lo que encaja en entornos de inferencia con esa generación de GPU.
- Servicio de chat multimodal: el pipeline image-text-to-text del modelo base permite construir asistentes conversacionales que reciben imagen y texto, con la recurrencia ajustable según la latencia objetivo.
- Prefill de prompts largos con decodificación recurrente: el modo prompt-split permite procesar contextos extensos con T=1 y reservar las pasadas adicionales solo a la generación, reduciendo el coste total.
- Investigación en arquitecturas looped transformer: el sidecar y el runner sirven como banco de pruebas para estudiar Attention Residuals de profundidad y cachés recurrentes aisladas en un MoE de gran tamaño.
- Integración en pipelines propios de inferencia: la API Python `Loop4HCExl3Runner` permite incorporar el modelo a servicios existentes sobre ExLlamaV3 sin reescribir el stack.

## Benchmarks y rendimiento

La model card incluye varias figuras de evaluación (benchmark_grid_t1_t2_t3.png, vllm_fp8_8suite_grid.png, vllm_fp8_thinking_efficiency.png, less_thinking_proof.png) que comparan T=1, T=2 y T=3, y el sidecar frente a Qwen4-35B-A3B FP8 en vLLM sobre ocho suites. Sin embargo, los valores numéricos no están transcritos en el texto disponible.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 45,4 GB en total, incluyendo pesos EXL3 a 5,13 bpw y sidecar; se requiere VRAM suficiente para cargar los shards EXL3 más el sidecar BF16/FP32 y las cachés KV e indexador por pasada.
- GPU verificada: RTX PRO 6000 (Blackwell), según la model card.
- GPU recomendadas: no disponible más allá de la verificación en Blackwell; por tamaño, cabría esperar GPUs de 48 GB o más, pero no se confirma en la información.
- ¿Cabe en GPU consumer? No disponible; el tamaño del repo (45,4 GB) sugiere que no en GPUs de 24 GB sin offloading.
- Opciones de despliegue: ExLlamaV3 v1.7.0 o superior con el runner `loop4hc-exl3` incluido; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este bundle.
- Latencia y throughput: no disponibles; el coste escala con el número de pasadas (T=1, T=2, T=3).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Recurrencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loop4-HC v3.0 Qwen4-35B-A3B EXL3 5.13bpw | 12,2 B en safetensors (base 35B-A3B) | no disponible | Sí, T=1/2/3 | Apache-2.0 | Hugging Face |
| turboderp/Qwen4-35B-A3B-exl3 | base 35B-A3B | no disponible | No | Apache-2.0 (heredada) | Hugging Face |
| Qwen/Qwen4-35B-A3B | base 35B-A3B | no disponible | No | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado en la información proporcionada.

## Limitaciones y advertencias

- El bundle depende de ExLlamaV3 v1.7.0 o superior y de un runner específico (`loop4hc-exl3`); no es un modelo estándar cargable con transformers, vLLM o llama.cpp sin adaptación.
- El sidecar no está cuantizado (BF16/FP32), lo que añade memoria y puede requerir ajustes en despliegues de VRAM ajustada.
- La recurrencia T=3 multiplica el coste de cómputo respecto a T=1; no hay datos publicados de latencia para calibrar el impacto.
- La model card no documenta sesgos, tasas de alucinación ni comportamiento multilingüe; se desconoce su fiabilidad fuera de los benchmarks mostrados.
- Los benchmarks se presentan solo como imágenes sin valores numéricos en el texto, lo que impide verificar las afirmaciones de mejora.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B y de la cuantización de turboderp antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-EXL3-5.13bpw
- Modelo base EXL3: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/5.13bpw_h6_ng8
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base del sidecar: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B
