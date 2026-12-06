# 0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-EXL3-3.17bpw

## Resumen

Loop4-HC v3.0 es un bundle de cuantización EXL3 de 3,17 bits por peso construido sobre el modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) con capacidades multimodales (image-text-to-text). Lo desarrolla el usuario 0xBakeer y no introduce pesos nuevos en el modelo base: los shards EXL3 se conservan bit a bit del repositorio turboderp/Qwen4-35B-A3B-exl3 (variante 3.17bpw_h4_ng8), mientras que el componente propio es un sidecar denominado Loop4-HC v3.0 que añade recurrencia de profundidad mediante 76 tensores Depth-AttnRes en BF16/FP32 sin cuantizar.

La propuesta técnica es un transformer con "looped depth": el núcleo del modelo puede ejecutarse varias pasadas (T=1, T=2 o T=3) sobre el mismo bloque de capas, reutilizando cachés KV e índices QSA aislados por pasada en el rango L12..27. El bundle incluye un runner propio (loop4hc-exl3) para ExLlamaV3 v1.7.0 o superior, con modos Uniform T=3 y Prompt-Split T=3, y verifica paridad exacta (diferencia máxima de logits 0.000000) frente a ExLlamaV3 estándar cuando se usa T=1.

Es relevante ahora porque demuestra una vía práctica de aumentar la capacidad de razonamiento de un MoE de 35B sin reentrenar los pesos base, aplicando recurrencia en tiempo de inferencia sobre un sidecar de apenas 34,82 MB en BF16. El coste es un mayor número de pasadas de cómputo por token generado, no un mayor uso de memoria de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con recurrencia de profundidad (looped-transformer, depth-attnres) |
| Parametros totales | 7.912.715.904 (tensores safetensors del repo); el modelo base se denomina Qwen4-35B-A3B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el runner expone max_num_tokens=8192 como valor de ejemplo) |
| Tipos de cuantizacion | EXL3 3.17bpw (h4_ng8); sidecar en BF16 y FP32 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3) + sidecar safetensors BF16/FP32 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen4 (35B totales, A3B indica aproximadamente 3B parámetros activos por token, aunque el dato exacto de parámetros activos no se detalla en la información disponible). Sobre él, Loop4-HC v3.0 añade un mecanismo de recurrencia de profundidad: el núcleo de capas L12..27 se ejecuta hasta tres veces (pasadas T=1, T=2, T=3), con cachés KV e índices QSA aislados por pasada y cachés recurrentes GDN independientes. Los 76 tensores puente Depth-AttnRes se mantienen en precisión completa (BF16 34,82 MB / FP32 69,64 MB) sobre el highway residual de cuatro flujos FP32 nativo de ExLlamaV3, con forma (B, S, 4, 2048).

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El sidecar se describe como "zero_lora", lo que sugiere una adaptación de bajo rango inicializada a cero, pero no se aportan detalles del procedimiento de entrenamiento. La innovación destacable es la ejecución multi-pasada en inferencia con verificación de paridad exacta frente al modelo sin recurrencia cuando T=1, y modos Uniform T=3 y Prompt-Split T=3 (prefill en T=1, decodificación en T=3).

## Capacidades

- Generación de texto conversacional con plantilla ChatML (etiquetas im_start/im_end y etiquetas think para razonamiento).
- Razonamiento multi-paso mediante recurrencia de profundidad configurable (1, 2 o 3 pasadas).
- Procesamiento image-text-to-text (pipeline declarado en Hugging Face), heredado del modelo base multimodal.
- Razonamiento matemático y resolución de ecuaciones (los ejemplos del README incluyen aritmética y álgebra lineal).
- Modo de pensamiento con presupuesto de tokens (thinking budget) según las gráficas de eficiencia incluidas.
- Ejecución en ExLlamaV3 con API Python (Loop4HCExl3Runner) y CLI (python -m loop4hc_exl3).
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Razonamiento matemático con verificación: usar T=3 para problemas aritméticos y algebraicos donde la recurrencia de profundidad mejora la precisión, como en el ejemplo del README (17 * 23 + 19 o 3x - 7 = 2x + 11).
- Despliegue en GPU de gama alta con memoria limitada: la cuantización EXL3 de 3,17 bpw reduce la huella de pesos del MoE de 35B, permitiendo servir el modelo en una sola GPU profesional (verificado en RTX PRO 6000 Blackwell).
- Investigación sobre recurrencia en inferencia: comparar T=1, T=2 y T=3 sobre el mismo checkpoint para estudiar el efecto del cómputo extra en calidad, sin reentrenar.
- Ajuste de latencia frente a precisión: usar Prompt-Split T=3 (prefill en T=1, decode en T=3) para reducir el coste de prefill en prompts largos manteniendo la calidad de decodificación.
- Compresión de cadenas de pensamiento: las gráficas de "Less Thinking, Higher Accuracy" sugieren uso en escenarios donde se busca reducir tokens de razonamiento manteniendo precisión.
- Evaluación comparativa de cuantizaciones: servir como referencia para medir la degradación de EXL3 3.17bpw frente a FP8 en vLLM sobre las mismas suites de benchmark.
- Prototipado multimodal: al declarar pipeline image-text-to-text, permite experimentar con entradas de imagen y texto en el mismo flujo conversacional.

## Benchmarks y rendimiento

La model card incluye gráficas de evaluación (benchmark_grid_t1_t2_t3.png, vllm_fp8_8suite_grid.png, vllm_fp8_thinking_efficiency.png, less_thinking_proof.png) que comparan T=1/T=2/T=3 y Loop4-HC v3.0 frente a Qwen4-35B-A3B original en FP8 con vLLM sobre ocho suites. Sin embargo, no se proporcionan los valores numéricos en la información disponible.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 36,8 GB; con cuantización EXL3 de 3,17 bpw los pesos del MoE de 35B caben en torno a esa cifra, más el sidecar (34,82 MB BF16 o 69,64 MB FP32) y las cachés KV/QSA por pasada, que crecen con T.
- GPU verificada: RTX PRO 6000 (Blackwell), según la model card.
- GPU recomendadas: GPU profesionales con al menos ~48 GB de VRAM para T=1 con contexto moderado; T=3 multiplica las cachés por pasada y exige más memoria.
- GPU de consumo: no se confirma que quepa en RTX 4090 (24 GB) dado el tamaño del repo; no disponible.
- Despliegue: ExLlamaV3 v1.7.0 o superior con el runner loop4hc-exl3 incluido; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; T=3 implica aproximadamente el triple de cómputo del núcleo recurrente frente a T=1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Loop4-HC v3.0 Qwen4-35B-A3B EXL3 3.17bpw | 35B (MoE, A3B) | no disponible | EXL3 3.17bpw | Apache-2.0 | Recurrencia T=1/2/3, runner propio |
| turboderp/Qwen4-35B-A3B-exl3 | 35B (MoE, A3B) | no disponible | EXL3 3.17bpw | Apache-2.0 | Base sin sidecar; paridad exacta a T=1 |
| Qwen/Qwen4-35B-A3B | 35B (MoE, A3B) | no disponible | BF16/FP8 (original) | Apache-2.0 | Modelo base sin cuantizar |

No se dispone de datos de rendimiento numéricos para establecer una comparación cuantitativa entre estas variantes.

## Limitaciones y advertencias

- El sidecar de recurrencia solo está validado con ExLlamaV3 v1.7.0+ y el runner loop4hc-exl3; no hay soporte documentado en otros motores de inferencia.
- T=2 y T=3 incrementan el coste computacional y las cachés por pasada; el rendimiento en producción puede degradarse frente a T=1.
- Solo se ha verificado en una GPU Blackwell (RTX PRO 6000); el comportamiento en otras arquitecturas no está documentado.
- No se especifican idiomas soportados ni evaluación multilingüe.
- Riesgo de alucinación inherente al modelo base Qwen4-35B-A3B; no se aportan evaluaciones de fidelidad.
- Sesgos conocidos: no documentados en la información disponible.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validación comunitaria muy limitados.
- Los parámetros reportados por safetensors (7.912.715.904) no coinciden con la denominación "35B" del modelo base; posiblemente reflejen solo parte de los tensores o la estructura del bundle, por lo que la cifra de parámetros totales debe tratarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-EXL3-3.17bpw
- Modelo base cuantizado: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/3.17bpw_h4_ng8
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo intermedio: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
