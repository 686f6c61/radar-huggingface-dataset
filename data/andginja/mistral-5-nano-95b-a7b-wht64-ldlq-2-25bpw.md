# andginja/Mistral-5-Nano-95B-A7B-WHT64-LDLQ-2.25bpw

## Resumen

Artefacto de cuantizacion extrema publicado por el usuario andginja para el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un transformer MoE de Mistral con 95.000 millones de parametros totales y 7.000 millones activos por token (segun la nomenclatura 95B-A7B del identificador). El repositorio no contiene el modelo completo, sino unicamente los pesos cuantizados de las 28 capas de expertos MoE enrutados (14.336 expertos) en un unico fichero de 23,63 GiB (`moe_wht64_ldlq_225.bin`) a 2,25 bits por peso efectivos, lo que supone aproximadamente un 47,1 % menos de memoria DRAM frente a los pesos nativos MXFP4.

La tecnica combina una transformada Bent-Walsh-Hadamard de 64 puntos, un codebook no lineal Lloyd-Max por grupos de 64 con escalas FP16 y un solucionador LDLQ con orden de activacion intra-grupo, calibrado con Hessians enrutados en FP64 sobre 131.072 tokens (1,31 millones de activaciones por capa). El objetivo declarado es ejecutar el modelo en una unica NVIDIA DGX Spark (GB10, `sm_121a`, 273 GB/s de ancho de banda) mediante el motor `spark.cu`, manteniendo una paridad funcional casi exacta con FP8/MXFP4 (99/100 en GSM8K-100).

Es relevante ahora porque muestra que es posible comprimir pesos MoE enrutados a 2,25 bpw sin colapso de calidad si se aplica calibracion Hessiana por capa y transformadas ortogonales, abriendo la puerta a inferencia de modelos de ~95B en hardware de escritorio con 128 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base: `mistralai/NemoChonk-Nano-95B-A7B-Preview`) |
| Parametros totales | 95.000 millones (segun nomenclatura 95B) |
| Parametros activos | 7.000 millones (segun nomenclatura A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2,25 bpw (grupo-64 Lloyd-Max no lineal + escalas FP16), transformada Bent-Walsh-Hadamard 64 puntos, LDLQ con ActOrder intra-grupo |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (modelo base); motor `spark.cu` bajo MIT |
| Formato de pesos | Fichero binario propietario `moe_wht64_ldlq_225.bin` (25.367.181.120 bytes); requiere los pesos del modelo base para el resto de capas |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion post-entrenamiento (PTQ) de las 28 capas de expertos MoE enrutados del modelo base, que es un transformer con mezcla de expertos de 95B totales y 7B activos. No se ha reentrenado ningun peso: la calibracion consiste en calcular Hessians enrutados en FP64 por capa sobre 131.072 tokens (1,31 millones de activaciones por capa) y aplicar un solucionador LDLQ con orden de activacion intra-grupo, que segun el autor aporta +1,62 dB de SQNR frente a LDLQ plano y alcanza una similitud coseno `W1 hcos` de 0,991-0,994.

Cada grupo de 64 pesos pasa por una transformada Bent-Walsh-Hadamard (constante `0x8777788878887888ULL`) que dispersa la energia antes de aplicar un codebook no lineal Lloyd-Max de 2,25 bits por peso con escalas FP16. El resultado es un unico fichero de 23,63 GiB que sustituye a los pesos MXFP4 nativos de los expertos enrutados; el resto de tensores (atencion, embeddings, router, capas densas) se toman del modelo base sin modificar. El autor indica compatibilidad identica con la variante `Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked`, porque esa variante no modifica ningun tensor MoE enrutado.

## Capacidades

- Generacion de texto autoregresiva con el modelo base NemoChonk Nano 95B-A7B.
- Razonamiento matematico: 99/100 en GSM8K-100 con el perfil `v4-crown99` sobre DGX Spark.
- Soporte de vision Pixtral segun el perfil de lanzamiento `v4-crown99` (mencionado en la model card).
- Decodificacion especulativa mediante MTP (multi-token prediction) en BF16 en el perfil `v4-crown99`.
- Ejecucion en un unico acelerador GB10 (`sm_121a`) con el motor `spark.cu`.
- Compatibilidad con el modelo base oficial y con la variante Derisked de Blackfrost-Research.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, audio ni idiomas concretos.

## Casos de uso

- Inferencia local de un modelo MoE de ~95B en una DGX Spark: el fichero de 23,63 GiB sustituye a los expertos MXFP4 y permite cargar el modelo completo en los 128 GB de memoria unificada del GB10 con margen para el resto de tensores y KV cache.
- Servicio de generacion de texto con latencia interactiva: 103,7-107,6 tok/s en decodificacion de un solo usuario con `v4-crown99`, adecuado para asistentes de codigo o chat en tiempo real.
- Servir cargas concurrentes en un solo nodo: 150,4 tok/s agregados a C4, 201,0 tok/s a C8 y 263,1 tok/s a C16 con `v4-crown99`; hasta 299,4 tok/s a C16 con `v4-turbo`.
- Evaluacion de tecnicas de cuantizacion extrema: el artefacto sirve como referencia reproducible de PTQ a 2,25 bpw con Hessians por capa y transformadas Hadamard, con SHA-256 publicado y benchmarks comparativos frente a vLLM.
- Prototipado de modelos Derisked: al ser compatible con `Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked`, permite evaluar la variante sin riesgo sin recalibrar los expertos.
- Investigacion en decodificacion especulativa: los perfiles `v4-crown99` (con MTP BF16) y `v4-lexi3` (con LExI-3) ofrecen puntos de comparacion entre calidad y throughput sobre el mismo fichero de pesos.

## Benchmarks y rendimiento

Resultados verificados por el autor en 1x DGX Spark (GB10 `sm_121a`):

| Perfil | Tech2Wild C1 | C4 agg | C8 agg | C16 agg | Cold 8K / Warm 8K | GSM8K-100 |
|---|---:|---:|---:|---:|---:|---:|
| Tech2Wild E32 (referencia vLLM) | 71,9 tok/s | 126,0 tok/s | no disponible | no disponible | 3.208 / no disponible | 48/50 (96,0 %) |
| `v4-crown99` (W3-g32 + 2,25 bpw LDLQ + k=6 + BF16 MTP) | 103,7-107,6 tok/s | 150,4 tok/s | 201,0 tok/s | 263,1 tok/s | 3.472 / 121,9 ms | 99/100 (99,0 %) |
| `v4-lexi3` (W3-g32 + 2,25 bpw LDLQ + LExI-3) | 106,2 tok/s | 159,0 tok/s | 207,5 tok/s | no disponible | 3.472 / 121,9 ms | 98/100 (98,0 %) |
| `v4-turbo` (Q3_NL TC + 2,25 bpw LDLQ + LExI-3) | 109,9 tok/s | 164,8 tok/s | 218,9 tok/s | 299,4 tok/s | 3.472 / 121,9 ms | 97/100 (97,0 %) |

El autor reporta +52,9 % de throughput en decodificacion C1 frente a la mejor receta vLLM y 3,8x frente a vLLM estandar, con un kernel que alcanza 482,1 tok/s. Tambien indica que la cuantizacion RTN ingenua a 2,25 bpw baja a 90/100 en GSM8K-100, frente al 99/100 del solucionador LDLQ. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el fichero cuantizado ocupa 23,63 GiB; el modelo completo requiere ademas los tensores no MoE del base NemoChonk Nano 95B-A7B, cuyo tamano exacto no esta disponible en la informacion proporcionada.
- GPU objetivo declarada: 1x NVIDIA DGX Spark (GB10, `sm_121a`, 273 GB/s de ancho de banda, 128 GB de memoria unificada).
- No se documenta soporte en GPUs consumer (RTX 4090, etc.) ni en A100/H100; el motor `spark.cu` esta orientado a `sm_121a`.
- Despliegue: motor `spark.cu` (MIT, sin dependencias de Python ni Docker, requiere CUDA 13 y g++). Los scripts `launch.sh` aceptan los perfiles `v4-crown99`, `v4-lexi3` y `v4-turbo`.
- Latencia y throughput: 103,7-109,9 tok/s en decodificacion C1 segun perfil; 121,9 ms de warm 8K; 3.472 ms de cold 8K; 150,4-299,4 tok/s agregados entre C4 y C16.
- No se documentan requisitos de VRAM para cuantizaciones alternativas ni opciones de despliegue en vLLM, llama.cpp, Ollama o TGI con este fichero.

## Comparativa con modelos similares

| Modelo / artefacto | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `andginja/Mistral-5-Nano-95B-A7B-WHT64-LDLQ-2.25bpw` | 95B totales / 7B activos | no disponible | 99/100 GSM8K-100; 103,7-107,6 tok/s C1 en GB10 | mistral-5-ecosystem-open-weight-license | Hugging Face (0 descargas, 0 likes en la fecha de creacion) |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (base, MXFP4) | 95B totales / 7B activos | no disponible | referencia de paridad FP8/MXFP4; 48/50 GSM8K-100 con vLLM E32 | mistral-5-ecosystem-open-weight-license | Hugging Face |
| `Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked` | 95B totales / 7B activos | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo autonomo: contiene solo los pesos de las 28 capas MoE enrutadas y requiere descargar el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` para funcionar.
- El formato `moe_wht64_ldlq_225.bin` es propietario del motor `spark.cu`; no es compatible con vLLM, llama.cpp, Ollama ni TGI sin conversion.
- La cuantizacion a 2,25 bpw es agresiva: el autor reporta una caida a 90/100 en GSM8K-100 con RTN ingenuo, lo que indica sensibilidad al metodo de cuantizacion; no hay datos publicados de degradacion en otras tareas (codigo, multilingue, vision).
- Los benchmarks declarados estan medidos exclusivamente en 1x DGX Spark (GB10 `sm_121a`); no hay mediciones en A100, H100 ni GPUs consumer.
- La licencia `mistral-5-ecosystem-open-weight-license` impone condiciones de uso comercial y atribucion ("2026 - Mistral"); es necesario revisar `LICENSE.md` antes de uso en produccion.
- El artefacto tiene 0 descargas y 0 likes en la fecha de creacion (2026-12-19), sin validacion independiente de la comunidad.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto del modelo base en la informacion proporcionada.
- Riesgo de alucinacion no evaluado en la model card; el unico benchmark de calidad reportado es GSM8K-100.

## Enlaces

- Hugging Face: https://huggingface.co/andginja/Mistral-5-Nano-95B-A7B-WHT64-LDLQ-2.25bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante Derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Motor `spark.cu` (MIT): https://github.com/andginja/spark.cu
- Licencia: LICENSE.md en el repositorio de Hugging Face
