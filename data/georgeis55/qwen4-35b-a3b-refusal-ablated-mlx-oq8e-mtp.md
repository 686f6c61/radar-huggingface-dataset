# georgeis55/Qwen4-35B-A3B-refusal-ablated-MLX-oQ8e-mtp

## Resumen

Qwen4-35B-A3B-refusal-ablated-MLX-oQ8e-mtp es una cuantizacion MLX de 8 bits del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario georgeis55 para ejecucion en Apple Silicon mediante la libreria oMLX. El checkpoint combina la cuantizacion mixta oQ8e-mtp de mlx-community con 51 tensores BF16 transplantados desde Blackfrost-AI/Dark-Frost-35B-NVFP4 que aplican una ablacion direccional de rechazo y un ajuste del puente PLE de la capa 1.

El modelo es un MoE multimodal (image-text-to-text) con backbone de lenguaje de 35.038B parametros, una tabla de embeddings n-gram de 20.480B parametros, un codificador de vision de 0.447B y una cabeza MTP de 0.859B, para un total de 56.823B parametros logicos y 62.053 GB de pesos. Incluye decodificacion especulativa nativa mediante MTP, pensada para acelerar la inferencia en chips de Apple.

Su relevancia es acotada y experimental: no hay ejecucion de inferencia verificada de extremo a extremo en Apple Silicon para este checkpoint de 62.1 GB, tiene 0 descargas y 0 likes, y su proposito declarado es la investigacion de seguridad autorizada, OSINT e I+D. No es un modelo recomendado para despliegue en produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (qwen4_moe) con backbone de lenguaje, tabla de embeddings n-gram (PLE), codificador de vision y cabeza MTP para decodificacion especulativa |
| Parametros totales | 56.823B logicos (35.038B backbone + 20.480B n-gram + 0.447B vision + 0.859B MTP) |
| Parametros activos | No disponible (el nombre indica A3B, pero la model card no detalla el numero exacto de parametros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ8e mixta de 8 bits (affine, group_size 64 o 128 segun capa); tensores norm_* en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 62.1 GB en repo |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE multimodal con atencion lineal (linear_attn) y atencion estandar (self_attn) combinadas, expertos compartidos (shared_expert) y un puente PLE (probablemente positional/layer embedding) en la capa 1 con convolucion 1D. La cuantizacion oQ8e-mtp se genero con oMLX v0.8.5 a partir de BF16, con pesos MTP actualizados a 2026-12-07, codificador de vision y tabla n-gram PLE de 20B.

Sobre esa base se injertaron 51 tensores BF16 de Dark-Frost-35B-NVFP4: 6 tensores del puente PLE de la capa 1 (conv1d, key_proj, value_proj, norm_conv, norm_key, norm_query) y 45 tensores escritores del residual stream de las capas 10 a 34 (linear_attn.out_proj, self_attn.o_proj, mlp.shared_expert.down_proj). Los norm_* se copiaron en BF16, el conv1d se transpone de [8192, 1, 4] a [8192, 4, 1] y las 47 matrices lineales se cuantizan affine a 8 bits desde BF16 con el group_size exacto de cada capa. La verificacion estructural se hizo contra capas BF16 intactas y con hash de los shards parcheados, pero no se ejecuto inferencia de extremo a extremo en Apple Silicon. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text) en ingles.
- Codigo, SQL y tareas STEM objetivas, segun la validacion declarada sobre el equivalente NVFP4 (6/6 en comprobaciones STEM/code/SQL con T=0).
- Decodificacion especulativa nativa mediante cabeza MTP en oMLX.
- Ablacion direccional de rechazo: el autor advierte que el modelo produce contenido danino, ilegal o peligrosamente incorrecto con mayor facilidad que el modelo de instrucciones original.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion de seguridad autorizada: evaluar la robustez de filtros de rechazo comparando respuestas de este checkpoint con el modelo base Qwen4-35B-A3B en condiciones controladas.
- OSINT e investigacion oficial: analisis de imagenes y texto en entornos de laboratorio aislados, aprovechando el codificador de vision y el contexto de razonamiento.
- Pruebas de red teaming en entornos aislados: generacion de prompts adversarios y analisis de respuestas para calibrar moderacion, dado el comportamiento de rechazo reducido.
- Experimentacion con decodificacion especulativa en Apple Silicon: medir el rendimiento de la cabeza MTP y del offload de la tabla n-gram a SSD en oMLX con chips de memoria unificada grande.
- Estudio de tecnicas de ablacion direccional: reproducir el transplante de 51 tensores y comparar metricas de calidad y rechazo frente al modelo base.
- I+D en cuantizacion mixta: analizar el impacto de oQ8e con group_size 64/128 frente a BF16 en tareas STEM y de codigo.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni aplicaciones con usuarios finales sin moderacion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara una validacion cualitativa sobre el equivalente NVFP4: 6/6 en comprobaciones STEM/code/SQL con T=0 y 0 rechazos en prompts benignos y de red team, sin cifras de MMLU, HumanEval, GSM8K ni comparativas numericas.

## Requisitos de hardware

- Memoria en carga por defecto (tabla n-gram en memoria): 62.1 GB / 57.8 GiB de pesos, mas KV cache y buffers de runtime.
- Memoria con SSD N-gram Offload en oMLX: 39.0 GB / 36.3 GiB de pesos en memoria; la tabla n-gram de 23.0 GB permanece en SSD.
- GPU recomendadas: no disponible. El checkpoint esta disenado para Apple Silicon (memoria unificada) mediante oMLX; no se documenta soporte en A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no disponible; por el tamano de pesos (62.1 GB) no cabe en GPUs consumer de 24 GB ni en configuraciones de memoria unificada por debajo de 64 GB sin offload.
- Opciones de despliegue: oMLX en Apple Silicon con decodificacion especulativa MTP; no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. No se ha ejecutado inferencia de extremo a extremo en este checkpoint.
- Requiere Trust Remote Code: el tokenizer y el renderizado de chat ejecutan codigo Python incluido en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-refusal-ablated-MLX-oQ8e-mtp | 56.823B logicos (35.038B backbone + 20.480B n-gram + 0.447B vision + 0.859B MTP) | No disponible | Sin benchmarks publicados; validacion cualitativa 6/6 STEM/code/SQL en el equivalente NVFP4 | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face (modelo base) |
| mlx-community/Qwen4-35B-A3B-oQ8e-mtp | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face (base de la cuantizacion) |
| Blackfrost-AI/Dark-Frost-35B-NVFP4 | No disponible | No disponible | No disponible | No disponible | Hugging Face (fuente de los 51 tensores) |
| nvidia/Qwen4-35B-A3B-NVFP4 | No disponible | No disponible | No disponible | No disponible | Hugging Face (referencia NVFP4) |

No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Ablacion de rechazo: el modelo genera contenido danino, ilegal o peligrosamente incorrecto con mayor facilidad que el modelo de instrucciones original; el operador es responsable del cumplimiento legal y de los controles de moderacion.
- Sin inferencia verificada: no se ha ejecutado inferencia de extremo a extremo en Apple Silicon para este checkpoint de 62.1 GB; solo hay verificacion estructural y de hash.
- Requiere Trust Remote Code: ejecuta codigo Python del repositorio para tokenizer y chat, con el riesgo de seguridad asociado.
- Solo ingles declarado; no se documenta soporte multilingue.
- Longitud de contexto no disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones; el linaje de ablacion incrementa el riesgo de respuestas incorrectas sin filtro.
- Uso comercial: la licencia Apache-2.0 lo permite formalmente, pero el proposito declarado es investigacion de seguridad autorizada, OSINT e I+D; el uso en produccion con usuarios finales no esta recomendado.
- Cero adopcion: 0 descargas y 0 likes; sin validacion de la comunidad.
- Memoria elevada: 62.1 GB de pesos en carga por defecto, o 39.0 GB con SSD N-gram Offload, mas KV cache y buffers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/georgeis55/Qwen4-35B-A3B-refusal-ablated-MLX-oQ8e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion MLX de partida: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp
- Fuente de los 51 tensores: https://huggingface.co/Blackfrost-AI/Dark-Frost-35B-NVFP4
- Referencia NVFP4: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Repositorio oMLX: https://github.com/jundot/omlx
