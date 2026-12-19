# abdulaziz-almalki/Muse-Glimmer-1.5-30B-FP8

## Resumen

Muse-Glimmer-1.5-30B-FP8 es un checkpoint cuantizado en FP8 (formato e4m3, bloques de 128x128) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario abdulaziz-almalki. Se trata de una cuantizacion solo de pesos (weight-only) realizada con la libreria compressed-tensors, sin datos de calibracion, sin reentrenamiento y sin cambios en el codigo del modelo. El checkpoint resultante ocupa 34,39 GB frente a los 59,55 GB del original en BF16, una reduccion del 42,3% (1,73x mas pequeno).

El modelo base es un modelo de imagen-texto a texto con 29.776.626.688 parametros, compuesto por 52 capas de decodificador de texto y una torre de vision con adaptador y proyeccion. La cuantizacion afecta exclusivamente a los 416 tensores lineales 2-D del decodificador de texto, mientras que embeddings, lm_head, normas y toda la parte de vision se mantienen en BF16. Es relevante para desarrolladores que necesiten desplegar un modelo multimodal de ~30B con menor huella de memoria sin perder practicamente calidad: la perplejidad en wikitext-2 aumenta solo un 0,31% y la coincidencia top-1 es del 97,19%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto de 52 capas + torre de vision con adaptador y proyeccion) |
| Parametros totales | 29.776.626.688 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 e4m3 con bloques 128x128 (weight-only); resto en BF16 |
| Idiomas soportados | no disponible (la model card incluye una prueba de generacion en arabe, pero no hay lista oficial) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, layout FP8_BLOCK) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con un decodificador de texto de 52 capas y una torre de vision seguida de un adaptador (fc1/fc2) y una proyeccion. El vocabulario es de 202.048 tokens, con embed_tokens y lm_head no atados. La cuantizacion se aplica a los pesos lineales 2-D del decodificador de texto: q/k/v/o_proj, self_attn.gate_proj, mlp.gate_proj, mlp.up_proj y mlp.down_proj, en total 416 tensores.

El proceso de cuantizacion es puramente post-entrenamiento: por cada bloque de 128x128 se calcula scale = block_absmax / 448 (con clamp a 1e-12) y q = clamp(w / scale, +-448) en float8_e4m3fn, almacenando la escala en BF16 con forma [ceil(O/128), ceil(I/128)]. No hubo calibracion ni entrenamiento. El error relativo L2 medio por tensor frente al BF16 original es del 2,646% (minimo 2,635%, maximo 2,652%, n=416), uniforme en todas las capas. Se mantienen en BF16 embed_tokens, lm_head, todas las RMSNorm, la torre de vision completa, el adaptador y la proyeccion, con la misma lista de ignorados que la release FP8 de RedHatAI para la version 1.0.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (apply_chat_template).
- Comprension de imagenes y texto combinados (pipeline image-text-to-text): la model card verifica una prueba con una imagen dividida en rojo y azul.
- Razonamiento y matematicas: se han verificado generaciones greedy en matematicas, logica y aritmetica con respuestas identicas al modelo BF16.
- Generacion de codigo: incluida en las pruebas de paridad funcional.
- Capacidad multilingue al menos parcial: se verifica generacion en arabe, aunque no hay lista oficial de idiomas.
- No se menciona soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Despliegue multimodal con memoria reducida: el checkpoint permite cargar un modelo de ~30B en un espacio de 34,39 GB en lugar de 59,55 GB, lo que facilita ejecutarlo en GPUs con menos VRAM o con mayor margen para el contexto.
- Descripcion y analisis de imagenes en produccion: al mantener intacta la torre de vision en BF16, la calidad perceptiva no se degrada por la cuantizacion y el modelo puede usarse para tareas de image-text-to-text.
- Asistentes conversacionales multi-turno: soporta plantilla de chat y generacion conversacional; la paridad funcional verificada con el BF16 indica que las respuestas y el razonamiento se mantienen.
- Generacion de codigo y resolucion de problemas matematicos: las pruebas greedy en codigo, matematicas y logica muestran respuestas identicas al modelo original, por lo que es apto para pipelines de asistencia al desarrollo.
- Evaluacion de tecnicas de cuantizacion FP8: el repo incluye script de dequantizacion a BF16 y metricas de error, lo que lo convierte en una referencia practica para investigar cuantizacion weight-only en modelos multimodales.
- Integracion en entornos con transformers: se carga directamente con AutoModelForImageTextToText y compressed-tensors en transformers 5.27.1, adecuado para prototipado e investigacion.

## Benchmarks y rendimiento

| Metrica | BF16 original | FP8 (decuantizado a BF16) | Delta |
|---|---|---|---|
| Perplejidad (wikitext-2-raw-v1, 8192 tokens, ventanas 1024/512) | 8,6501 | 8,6771 | +0,31% |
| Coincidencia top-1 | — | — | 97,19% |
| KL media (fuente frente a cuantizado) | — | — | 0,00565 |
| Error relativo L2 medio por tensor | — | 2,646% (n=416) | — |
| Logits con entrada fija (2 prompts) | — | coseno 0,99992 / 0,99974, top-1 100% | — |
| Generaciones greedy de 64 tokens (matematicas, codigo, arabe, logica, aritmetica) | — | coincidencia de prefijo 43 / 55 / 3 / 51 / 3 tokens; respuestas identicas | — |
| Prueba de imagen (mitad izquierda roja, derecha azul) | — | "Image: left half red, right half blue" | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 34,4 GB para los pesos FP8, mas overhead de activaciones y contexto; el BF16 original requiere unos 59,6 GB.
- GPU recomendadas: A100 80GB, H100 80GB o GPUs con al menos 40-48 GB para cargar el checkpoint FP8 con margen. No cabe en RTX 4090 (24 GB) sin cuantizacion adicional a 4 bits o descarga a CPU.
- Opciones de despliegue: transformers 5.27.1 verificado (via compressed-tensors, manteniendo pesos en float8_e4m3fn). vLLM y SGLang son compatibles a nivel de layout (mismo FP8_BLOCK que la release 1.0 de RedHatAI) pero no estan verificados para la arquitectura 1.5; los PRs de soporte (vLLM #75696, SGLang #59492, llama.cpp #35153/#35154) aun no han aterrizado. Para motores sin soporte FP8 se incluye dequant_to_bf16.py para reconstruir un checkpoint BF16 estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| abdulaziz-almalki/Muse-Glimmer-1.5-30B-FP8 | 29,78B | no disponible | FP8 e4m3, bloques 128x128 | Apache-2.0 | Cuantizacion weight-only, 34,39 GB |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | 29,78B | no disponible | BF16 safetensors | Apache-2.0 | Modelo base, 59,55 GB |
| RedHatAI/Muse-Glimmer-30B-FP8-block | no disponible | no disponible | FP8_BLOCK (compressed-tensors) | no disponible | Release FP8 de la version 1.0, mismo layout e ignore list |

## Limitaciones y advertencias

- Soporte de motores incompleto: el soporte upstream de Muse Glimmer 1.5 no ha aterrizado; vLLM, SGLang y llama.cpp no estan verificados para esta arquitectura y la cobertura de kernels FP8 para 1.5 no se ha probado.
- La cuantizacion introduce un error relativo L2 medio del 2,646% por tensor y un aumento de perplejidad del 0,31%; en generaciones largas la redaccion puede divergir tras los primeros tokens aunque el razonamiento y las respuestas se mantengan.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; como cualquier LLM, existe riesgo, y la cuantizacion puede amplificarlo ligeramente.
- Idiomas: no hay lista oficial; solo se verifica arabe en una prueba.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; el modelo base tambien es Apache-2.0.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es un artefacto recien publicado sin validacion de la comunidad.
- La model card original esta truncada al final, por lo que puede faltar informacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/abdulaziz-almalki/Muse-Glimmer-1.5-30B-FP8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Release FP8 de referencia (1.0): https://huggingface.co/RedHatAI/Muse-Glimmer-30B-FP8-block
- PR vLLM: #75696
- PR SGLang: #59492
- PR llama.cpp: #35153 y #35154
