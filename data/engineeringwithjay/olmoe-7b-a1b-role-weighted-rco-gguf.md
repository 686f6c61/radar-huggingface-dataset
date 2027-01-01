# EngineeringWithJay/OLMoE-7B-A1B-Role-Weighted-RCO-GGUF

## Resumen

OLMoE-7B-A1B-Role-Weighted-RCO-GGUF es un repositorio de cuantizaciones GGUF experimentales del modelo MoE abierto allenai/OLMoE-1B-7B-0924, publicado por el usuario EngineeringWithJay. No es un modelo nuevo, sino un ejercicio de cuantizacion mixed-precision: se aplica la etapa de asignacion de tipos por tensor del pipeline Role-Weighted RCO (programacion dinamica con multiplicadores de Lagrange bajo un presupuesto de bytes, usando una tabla de error cuadratico basada en el hessiano) para producir tres builds GGUF con objetivos de 2,0, 2,5 y 3,0 bits por peso (bpw) sobre el cuerpo del modelo, ademas de un Q4_K_M de linea base.

El interes practico es evaluar hasta donde se puede comprimir un MoE de 7B parametros totales (aproximadamente 1,1B activos, 64 expertos con top-8, 16 capas) manteniendo la perplejidad controlada, y hacerlo con artefactos reproducibles: tabla de errores, imatrix, scripts y logs. Los resultados reportados muestran que a bpw 2,86 (dp-rel 3,00) la perplejidad sube un 13,25 % respecto al ancla BF16, mientras que a bpw 1,86 (dp-rel 2,00) sube un 64 %. La licencia del modelo base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) denso en atencion y FFN disperso; 16 capas, hidden 2048, 64 expertos top-8; 195 tensores |
| Parametros totales | 6.919.161.856 (metadatos Hub y denominador del presupuesto de asignacion) |
| Parametros activos | aproximadamente 1,1B (segun model card) |
| Longitud de contexto | no disponible en la informacion proporcionada (la evaluacion uso ventana de 512 tokens) |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q2_K, Q3_K, Q4_K (candidatos de la tabla de error); Q4_K_M de linea base; routers en F32; output.weight en Q6_K/Q5_K |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 10,4 GB con varios ficheros GGUF, tabla de error JSONL, imatrix y scripts) |

## Arquitectura y entrenamiento

El modelo subyacente es allenai/OLMoE-1B-7B-0924, un Mixture-of-Experts con 256 dimensiones de atencion y 195 tensores, en el que cada token activa 8 de los 64 expertos por capa. Este repositorio no entrena el modelo: solo cuantiza el checkpoint BF16 a GGUF (ancla de 13.844.565.984 bytes, 16,00 bpw) con `convert_hf_to_gguf.py --outtype bf16`.

El procedimiento de asignacion es el siguiente: se capturan activaciones con un `llama-imatrix` parcheado (32 chunks x 2048 de contexto, 4096 filas por tensor, una pasada para `ffn_*` y otra para `attn_*`) y se construye una matriz hessiana H = X^T X / N + 0,1 * mean(diag H) * I (identidad para `token_embd` y `output.weight`). Se generan presets de `llama-quantize` con la imatrix para obtener la tabla de error por (tensor, tipo) con E = sum (q-w)^T H (q-w) y error relativo E/Ew; quedan 783 filas cubriendo 113 de 130 tensores con ndim >= 2. Los 16 routers y `output.weight` se tratan como fijos. La asignacion se resuelve con DP y multiplicadores de Lagrange bajo un presupuesto de bytes con denominador 6.919.161.856. El texto de evaluacion y calibracion es un fichero de 102.400 bytes con texto de tipo codigo, no wikitext, y la metrica es perplejidad con `llama-perplexity -f eval-100k.txt -c 512 --chunks -1` (50 chunks) en CPU con 12 hilos.

Es importante senalar que este despliegue es solo la etapa de asignacion: no se aplicaron los pesos de rol (embedding x10, FFN x2) derivados en un ensayo previo con Qwen3-0.6B, ni GSQ-lite ni el pulido discreto MACaQ-R. Tampoco se aplico RLHF/DPO en este repositorio, que no entrena pesos.

## Capacidades

- Generacion de texto autoregresiva y razonamiento en general, heredados del checkpoint base OLMoE-1B-7B-0924.
- Capacidad de codigo y matematicas heredadas del modelo base (no verificadas con benchmarks de tarea en este repositorio).
- No se documenta soporte de tool calling o function calling en la informacion disponible.
- No se documenta comportamiento de agente o razonamiento multi-paso en la informacion disponible.
- Idiomas soportados: no disponibles; el modelo base es principalmente ingles, pero este dato no consta en la ficha.
- Sin capacidades multimodales (vision o audio) documentadas.
- El fichero GGUF es compatible con endpoints (tag `endpoints_compatible`) y con el ecosistema llama.cpp/GGUF.

## Casos de uso

- Evaluacion de metodos de cuantizacion: sirve como caso reproducible de asignacion por tensor para investigadores que quieran replicar o comparar DP con presupuestos de bytes frente a presets estandar de `llama-quantize`.
- Despliegue en entornos con memoria muy limitada: el build dp-rel 2,0 ocupa aproximadamente 1,61 GB, por lo que puede ejecutarse en un portatil sin GPU, aceptando una degradacion notable de perplejidad (+64 %) para tareas no criticas.
- Punto intermedio para servidores de inferencia: el build dp-rel 3,0 (2,47 GB, +13,25 % de perplejidad) es un compromiso razonable para prototipos en CPU o en GPUs de gama baja con llama.cpp.
- Experimentos de analisis de sensibilidad por capa: la tabla `error-table.jsonl` y los `alloc/types.txt` permiten inspeccionar que capas y expertos absorben mas bits y disenar politicas de cuantizacion propias.
- Base de linea para pipelines de destilacion o ajuste sobre OLMoE: al ser GGUF, se puede integrar en llama.cpp como referencia de calidad antes de aplicar tecnicas adicionales (GSQ-lite, MACaQ-R) que el autor no ejecuto aqui.
- Investigacion sobre el texto de calibracion: el repo incluye `eval-100k.txt` y `olmoe-imatrix.dat`, utiles para estudiar como afecta un dominio de calibracion de codigo a la perplejidad de un MoE.

## Benchmarks y rendimiento

Los unicos datos publicados son de perplejidad con el protocolo indicado (50 chunks, contexto 512, CPU 12 hilos). No hay benchmarks de tareas (MMLU, HumanEval, GSM8K).

| Modelo | Bytes | bpw (fichero completo) | PPL | Ratio frente a BF16 |
|---|---:|---:|---:|---:|
| BF16 anchor | 13.844.565.984 | 16,00 | 7,3634 +/- 0,17770 | 1,0000 |
| Q4_K_M (stock + imatrix) | 4.213.515.648 | 4,871 | 7,4573 +/- 0,18043 | 1,0128 |
| dp-rel 3,00 | 2.474.925.440 | 2,8615 | 8,3389 +/- 0,20226 | 1,1325 |
| dp-rel 2,50 | 2.042.486.144 | 2,3615 | 9,3782 +/- 0,23299 | 1,2736 |
| dp-rel 2,00 | 1.609.971.072 | 1,8615 | 12,0756 +/- 0,30461 | 1,6400 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,61 GB para dp-rel 2,00, 2,04 GB para dp-rel 2,50, 2,47 GB para dp-rel 3,00 y 4,21 GB para Q4_K_M, mas la memoria de contexto y del runtime de llama.cpp.
- GPU recomendadas: el modelo cabe en GPUs de consumo como RTX 3060/4060 (8-12 GB) en cualquiera de los builds; en A100/H100 se ejecutaria con holgura, pero el modelo es pequeno para esas GPUs.
- Ejecucion en CPU: la medicion publicada se hizo en CPU con 12 hilos y ventana de 512 tokens, por lo que es viable sin GPU.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama y cualquier runtime GGUF compatible; vLLM y TGI no estan verificados en la informacion disponible.
- Latencia y throughput: no disponibles; solo consta que la evaluacion de perplejidad se ejecuto en CPU con 12 hilos sobre 50 chunks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento reportado |
|---|---|---|---|---|---|
| Este repo (dp-rel 2,00-3,00) | 6,92B totales, ~1,1B activos | no disponible | Apache 2.0 | Hugging Face, GGUF | PPL 8,34-12,08 frente a 7,36 del BF16 anchor |
| OLMoE-1B-7B-0924 (base BF16) | 6,92B totales, ~1,1B activos | no disponible | Apache 2.0 | Hugging Face | PPL 7,3634 (ancla en este protocolo) |
| OLMoE Q4_K_M (stock + imatrix) | 6,92B totales, ~1,1B activos | no disponible | Apache 2.0 | Hugging Face | PPL 7,4573, 4,87 bpw |
| Mixtral 8x7B (alternativa MoE de otra escala) | ~47B totales, ~13B activos | no disponible | Apache 2.0 | Hugging Face | no disponible en esta informacion |

## Limitaciones y advertencias

- La evaluacion es de perplejidad sobre un fichero de 100 KB de texto tipo codigo (no wikitext), no de tareas reales; las cifras no permiten extrapolar calidad de razonamiento o generacion de codigo.
- La asignacion produzco bpw de 1,8615, 2,3615 y 2,8615 en lugar de los objetivos 2,0, 2,5 y 3,0, porque el presupuesto supuso los tensores fijos en BF16 y `llama-quantize` emitio `output.weight` en Q6_K.
- No se aplicaron los pesos de rol (embedding x10, FFN x2), ni GSQ-lite, ni MACaQ-R: los renders son solo etapa de asignacion.
- Las cuantizaciones de 2,0 y 2,5 bpw tienen degradaciones de perplejidad del 64 % y del 27,4 %, respectivamente, frente al BF16; no son recomendables para uso en produccion sensible a calidad.
- Sesgo y riesgo de alucinacion: no documentados en la ficha; heredados del modelo base, que no incluye aqui datos de evaluacion de sesgos.
- Idiomas y contextos: no disponibles; el contexto maximo del modelo base no se indica en la informacion proporcionada y la ventana de evaluacion fue de 512 tokens.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del checkpoint base allenai/OLMoE-1B-7B-0924.
- Repo con 0 descargas y 0 likes: no hay validacion comunitaria, y los hashes sha256 se publican para los cuatro GGUF, lo que permite verificar integridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EngineeringWithJay/OLMoE-7B-A1B-Role-Weighted-RCO-GGUF
- Modelo base: https://huggingface.co/allenai/OLMoE-1B-7B-0924
- Repositorio llama.cpp (herramientas `llama-imatrix`, `llama-quantize`, `llama-perplexity`): https://github.com/ggerganov/llama.cpp
- Documentacion de OLMoE (modelo abierto de AI2): no se han encontrado enlaces adicionales en la informacion proporcionada.
