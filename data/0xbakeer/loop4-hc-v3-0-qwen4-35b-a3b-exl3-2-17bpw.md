# 0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-EXL3-2.17bpw

## Resumen

Loop4-HC v3.0 es un bundle de cuantizacion EXL3 del modelo Qwen4-35B-A3B, un transformer MoE desarrollado por Qwen, al que se le ha acoplado un sidecar denominado Depth-AttnRes que introduce recurrencia de profundidad (looped-transformer) sobre un subconjunto de capas. El autor del bundle es 0xBakeer, que combina los pesos EXL3 sin modificar de turboderp/Qwen4-35B-A3B-exl3 (variante 2.17bpw_h3_ng8) con 76 tensores puente en BF16/FP32 que implementan la recurrencia. El resultado es un paquete listo para ejecutar con ExLlamaV3 v1.7.0 o superior mediante un runner incluido.

El modelo base es un MoE multimodal (pipeline image-text-to-text) con etiquetas qwen4 y qwen4-moe. El bundle cuantizado ocupa 32,4 GB en disco y declara 5.726.189.184 parametros en safetensors, un valor que no coincide con la nomenclatura "35B-A3B" del nombre: probablemente refleja solo los tensores efectivamente almacenados tras la cuantizacion EXL3 de 2,17 bits por peso, no el total del modelo original.

La relevancia de esta ficha es acotada: se trata de un artefacto de cuantizacion experimental con cero descargas y cero likes en el momento de la consulta, publicado en diciembre de 2026. Su interes tecnico reside en el mecanismo Depth-AttnRes (recurrencia de profundidad con hasta 3 pasadas) y en la preservacion bit a bit de los pesos EXL3 originales, no en un rendimiento validado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con recurrencia de profundidad (looped-transformer, Depth-AttnRes) sobre el modelo base Qwen4-35B-A3B |
| Parametros totales | 5.726.189.184 (segun safetensors del bundle cuantizado); el modelo base se denomina 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible (el runner expone max_num_tokens=8192 como valor de ejemplo) |
| Tipos de cuantizacion | EXL3 a 2.17 bits por peso (variante 2.17bpw_h3_ng8); sidecar en BF16 y FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3) + sidecar safetensors BF16/FP32 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE). Sobre el se aplica un sidecar Loop4-HC v3.0 que anade un mecanismo de recurrencia de profundidad: 76 tensores puente denominados Depth-AttnRes que operan sobre una "autopista residual" de 4 flujos en FP32 con forma (B, S, 4, 2048). Estos tensores se mantienen sin cuantizar (BF16 de 34,82 MB o FP32 de 69,64 MB) y nunca se fusionan con los pesos EXL3, que se preservan bit a bit desde la version de turboderp.

El runner loop4hc-exl3 permite ejecutar el modelo con num_passes de 1 a 3. Con 1 pasada se obtiene paridad exacta con ExLlamaV3 estandar; con 2 o 3 pasadas se activa la recurrencia del nucleo Depth-AttnRes. Existe un modo Prompt-Split (prefill a T=1 y decodificacion a T=3) y se documenta aislamiento por pasada de las caches KV e indexer QSA y de las caches recurrentes GDN en las capas L12..27. El autor reporta una diferencia maxima de logits de 0.000000 frente a ExLlamaV3 estandar a T=1, verificado en una RTX PRO 6000 (Blackwell). No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) segun el ejemplo de prompt de la model card.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text declarado en los metadatos).
- Razonamiento aritmetico y algebraico basico, segun los ejemplos de la model card (17 * 23 + 19, resolucion de ecuaciones lineales).
- Recurrencia de profundidad configurable (1, 2 o 3 pasadas) para aumentar el computo por token sin cambiar los pesos.
- Modo Prompt-Split para separar prefill y decodificacion con distintos numeros de pasadas.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.

## Casos de uso

- Razonamiento matematico con presupuesto de computo ajustable: usar num_passes=3 para problemas aritmeticos o algebraicos donde interese mas precision que latencia, y num_passes=1 para consultas triviales con paridad exacta respecto al modelo base.
- Investigacion sobre looped-transformers: el bundle permite comparar directamente T=1, T=2 y T=3 sobre los mismos pesos EXL3, lo que facilita estudios de recurrencia de profundidad sin reentrenar.
- Despliegue en una sola GPU de gama alta: los 32,4 GB del bundle a 2,17 bpw caben en GPUs de 48 GB o mas, permitiendo servir un MoE multimodal en hardware unico.
- Evaluacion de cuantizacion extrema: util para medir la degradacion de un MoE a 2,17 bits por peso frente a FP8 u otras variantes, con el sidecar en precision completa como control.
- Prototipado de asistentes con cadena de pensamiento: el formato de prompt con etiquetas think y el modo Prompt-Split permiten experimentar con prefill rapido y decodificacion recurrente.
- Reproducibilidad de artefactos: los checksums SHA256 publicados del sidecar permiten verificar la integridad del paquete en pipelines de CI o en entornos de investigacion.

## Benchmarks y rendimiento

La model card referencia cuatro imagenes de evaluacion (benchmark_grid_t1_t2_t3.png, vllm_fp8_8suite_grid.png, vllm_fp8_thinking_efficiency.png y less_thinking_proof.png) que comparan Loop4-HC v3.0 frente a Qwen4-35B-A3B en FP8 con vLLM en ocho suites, pero los valores numericos no estan incluidos en la informacion proporcionada. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 32,4 GB para los pesos EXL3, mas el sidecar (34,82 MB en BF16 o 69,64 MB en FP32) y las caches KV, QSA y GDN por pasada. Con 3 pasadas el consumo de cache se multiplica, por lo que conviene reservar margen adicional.
- GPU recomendadas: el autor verifico el runner en una NVIDIA RTX PRO 6000 (Blackwell). Por capacidad, encajan GPUs de 48 GB o mas (RTX 6000 Ada, L40S, A6000, A100 80 GB, H100).
- GPU de consumo: no cabe en GPUs de 24 GB o menos sin offloading; en una RTX 4090 de 24 GB requeriria descarga parcial a RAM o CPU.
- Opciones de despliegue: ExLlamaV3 v1.7.0 o superior con el runner loop4hc-exl3 incluido. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La recurrencia a 3 pasadas implica aproximadamente el triple de computo por token que T=1, aunque el autor sugiere una reduccion del numero de tokens de pensamiento que podria compensar parte del coste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loop4-HC v3.0 Qwen4-35B-A3B EXL3 2.17bpw (este) | 5.726.189.184 en safetensors; base 35B-A3B | no disponible | EXL3 2,17 bpw + sidecar BF16/FP32 | Apache-2.0 | Hugging Face, 0 descargas |
| turboderp/Qwen4-35B-A3B-exl3 | 35B-A3B (base) | no disponible | EXL3 2.17bpw_h3_ng8 | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos (segun nombre) | no disponible | BF16 original | Apache-2.0 | Hugging Face |

La diferencia principal frente a las dos alternativas es la presencia del sidecar Depth-AttnRes y del runner con recurrencia; los pesos EXL3 son identicos bit a bit a los de turboderp. No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto experimental sin adopcion: cero descargas y cero likes en el momento de la consulta, sin validacion independiente conocida.
- El recuento de parametros de safetensors (5.726.189.184) no cuadra con la denominacion 35B-A3B; conviene verificar la composicion real del bundle antes de asumir capacidades del modelo base.
- La cuantizacion a 2,17 bits por peso es extremadamente agresiva y puede degradar la calidad respecto al modelo original en BF16 o FP8; no hay datos publicados que cuantifiquen esa perdida.
- La recurrencia a 3 pasadas multiplica el coste computacional y el consumo de cache; el rendimiento real depende del hardware y no esta medido de forma publica.
- Dependencia estricta de ExLlamaV3 v1.7.0 o superior y del runner incluido; no hay soporte documentado para otros motores de inferencia.
- Idiomas soportados no declarados; no se puede garantizar un comportamiento multilingue concreto.
- Riesgo de alucinacion y sesgos del modelo base: no se documentan evaluaciones de seguridad, sesgo ni toxicidad en la informacion disponible.
- La licencia Apache-2.0 se declara tanto para los pesos como para el codigo adaptador, pero el uso comercial deberia verificarse contra la licencia del modelo base Qwen4-35B-A3B.

## Enlaces

- Bundle en Hugging Face: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-EXL3-2.17bpw
- Modelo base sin cuantizar del sidecar: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B
- Pesos EXL3 originales: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/2.17bpw_h3_ng8
- Modelo Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
