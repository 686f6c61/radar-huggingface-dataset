# ldd19/Qwen4-35B-A3B-W4A16-RTN

## Resumen

ldd19/Qwen4-35B-A3B-W4A16-RTN es una cuantizacion no oficial a int4 del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario ldd19. El objetivo declarado es ejecutar el modelo en dos GPUs Ampere de 20 GB (por ejemplo, RTX 3080 20 GB) utilizando los kernels Marlin int4 para MoE disponibles en vLLM y SGLang. No esta respaldada ni producida por Qwen.

La cuantizacion afecta unicamente a los expertos enrutados (routed experts) de las 40 capas del decoder: pesos int4 simetricos, group size 128, sin zero point, con activaciones en BF16 y formato `pack-quantized` de compressed-tensors. El resto del checkpoint (embeddings, lm_head, router, expertos compartidos, atencion, Gated DeltaNet, vision tower, capa MTP y la tabla n-gram PLE) se mantiene bit a bit en BF16 respecto a la revision `c06f0c19` del modelo base.

El repositorio ocupa 65,8 GB, de los cuales 38 GB corresponden a la tabla n-gram en BF16, que ambos motores mantienen en memoria host fijada (pinned) en lugar de en la GPU. La arquitectura subyacente es un transformer MoE con Gated DeltaNet, vision tower y capa MTP, con pipeline `image-text-to-text` y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con Gated DeltaNet, vision tower y capa MTP |
| Parametros totales | 35B segun el nombre del modelo (recuento sin verificar) |
| Parametros activos | A3B segun el nombre del modelo (recuento sin verificar) |
| Longitud de contexto | Hasta 262.144 tokens en vLLM (probado con 250K); configuracion de referencia a 32K |
| Tipos de cuantizacion | int4 W4A16 (pesos int4 simetricos, group size 128, sin zero point; activaciones BF16); expertos enrutados cuantizados, resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 40 capas de decoder, atencion con Gated DeltaNet, vision tower para entrada de imagen y video, capa MTP (multi-token prediction) para decodificacion especulativa y una tabla n-gram PLE (probablemente para decodificacion especulativa basada en n-gramas). Los detalles de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

Esta variante cuantizada aplica round-to-nearest (RTN) con busqueda de clipping por grupo (ratios de escala de 1,0 a 0,8) sobre los pesos de los expertos enrutados (`mlp.experts.*.{gate_proj,up_proj,down_proj}`), dividiendo el `gate_up_proj` fusionado por experto. No se uso datos de calibracion ni GPTQ/AWQ. El error cuadratico relativo medio sobre los pesos de los expertos es de 1,17e-2. Todo lo demas se copia bit a bit del checkpoint BF16 original (revision `c06f0c19`), incluida la capa MTP, que en esta version es BF16 y no incorpora la actualizacion de pesos MTP del 7 de diciembre de 2026 (commit e45bb95).

## Capacidades

- Generacion de texto y razonamiento en modo thinking (el servidor vLLM usa `--reasoning-parser qwen4`).
- Entrada de imagen y video (pipeline `image-text-to-text`); requiere quitar `--language-model-only` en vLLM.
- Razonamiento matematico: evaluado en GSM8K (5-shot, strict) con 0,869 en vLLM y 0,875 en SGLang.
- Comprension de graficos: ChartQA con 0,825 (vLLM) y 0,798 (SGLang) en 200 items.
- Comprension de video: MVBench con 0,713 (vLLM) y 0,710 (SGLang) en 200 items.
- Contexto largo: en vLLM con `--max-model-len 262144` se recuperaron las 45 agujas en prompts de 8K a 250K y se respondieron correctamente seis preguntas sobre dos documentos reales de 52K y 93K.
- Decodificacion especulativa mediante capa MTP (un draft token, longitud de aceptacion 1,69 a 1,76).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Despliegue en GPUs de consumo: el modelo esta disenado para ejecutarse en dos GPUs Ampere de 20 GB con tensor parallel 2, ocupando 10,9 GiB de pesos por GPU en vLLM, lo que permite servir un modelo de 35B MoE en hardware no profesional.
- Procesamiento de documentos largos: con contexto de hasta 262.144 tokens y recuperacion verificada de agujas hasta 250K, es adecuado para analisis de contratos, informes o expedientes extensos; el time to first token es de 28,6 s a 127K y 58,4 s a 250K.
- Analisis de graficos y tablas en imagenes: ChartQA de 0,825 lo hace util para extraccion de datos de graficos en pipelines de informes financieros o cientificos.
- Comprension de video corto: MVBench de 0,713 con clips de hasta 20 s a 2 fps permite tareas de resumen o clasificacion de video en entornos con recursos limitados.
- Razonamiento matematico asistido: GSM8K de 0,869-0,875 con 5-shot permite usar el modelo en tutoria o resolucion de problemas aritmeticos con verificacion posterior.
- Servicio multi-usuario con alta concurrencia: en SGLang alcanza 1.037,8 tok/s de salida con 64 usuarios, adecuado para backends de atencion al cliente o generacion masiva sin MTP (el MTP limita la concurrencia a 32).
- Decodificacion especulativa para baja latencia: con MTP de un draft token alcanza 154,4 tok/s con un usuario en vLLM, util para aplicaciones interactivas de un solo usuario.

## Benchmarks y rendimiento

Rendimiento medido en 2x RTX 3080 20 GB (SM86), tensor parallel 2, sin P2P, contexto de 32K, comparado con RadixArk/Qwen4-35B-A3B-NVFP4:

| Metrica | vLLM NVFP4 | vLLM W4A16 (este) | SGLang NVFP4 | SGLang W4A16 (este) |
|---|---|---|---|---|
| Pesos por GPU | 11,6 GiB | 10,9 GiB | 12,2 GiB | 11,8 GiB |
| KV cache (tokens) | 214.481 | 268.101 | 200.704 | 246.528 |
| Salida tok/s, 1 usuario | 108 | 110 | 93,9 | 95,3 |
| Salida tok/s, 4 usuarios | 321 | 332 | 284,4 | 287,7 |
| Salida tok/s, 16 usuarios | 678 | 704-747 | 633,6 | 640,3 |
| Salida tok/s, 64 usuarios | 812 | 911 | 1.019,1 | 1.037,8 |
| TTFT, prompt 8K | 1,94 s | 1,92 s | 1,97 s | 1,97 s |
| Salida tok/s con MTP, 1 usuario | 152,7 | 154,4 | 128,3 | 128,0 |
| Salida tok/s con MTP, 16 usuarios | 719,8 | 734,3 | 645,3 | 655,2 |
| GSM8K (1.319 preguntas, 5-shot, strict) | 0,886 | 0,869 | 0,863 | 0,875 |
| ChartQA (200 items) | 0,825 | 0,825 | 0,830 | 0,798 |
| MVBench (200 items, media de 2 ejecuciones) | 0,662 | 0,713 | 0,680 | 0,710 |

Notas del autor: la diferencia de precision frente a NVFP4 esta dentro del ruido en GSM8K (-0,017 ± 0,010 en vLLM, +0,012 ± 0,010 en SGLang), es superior en MVBench (+0,05 ± 0,022 en vLLM, +0,030 ± 0,022 en SGLang) e inferior en ChartQA con SGLang (-0,033 ± 0,018). No hay referencia BF16 que quepa en estas GPUs, por lo que no se puede medir la cercania al modelo original. El MTP usa un draft token con longitud de aceptacion de 1,69 a 1,76 y limita la concurrencia a 32; la capa MTP en BF16 anade 0,85 GiB por GPU en vLLM y 1,72 GB en SGLang.

## Requisitos de hardware

- VRAM estimada: 10,9 GiB de pesos por GPU en vLLM y 11,8 GiB en SGLang con tensor parallel 2 sobre 2x RTX 3080 20 GB; el KV cache ocupa el resto hasta el limite configurado (`--gpu-memory-utilization 0.92` o 0.94 con MTP).
- Memoria host: la tabla n-gram PLE en BF16 (38 GB) se mantiene en memoria host fijada, no en GPU; es necesario disponer de RAM suficiente para alojarla.
- GPUs recomendadas: el autor valida 2x RTX 3080 20 GB (SM86); los kernels Marlin int4 MoE de vLLM y SGLang son el requisito. No hay datos de rendimiento en A100, H100 u otras GPUs en la informacion proporcionada.
- Cabe en GPU de consumo: si, en dos RTX 3080 20 GB con tensor parallel 2 y sin P2P (`NCCL_P2P_DISABLE=1`, `--disable-custom-all-reduce`).
- Opciones de despliegue: vLLM (PR #71659, no en release; probado con head `dae9b505`) y SGLang (build desde main, PR #55674 y PR #54445; correcciones abiertas PR #54686 para decode en SM86/SM89 y PR #46336 para capas compressed-tensors no listadas en `targets` ni `ignore`).
- Latencia y throughput: TTFT de 1,92 s con prompt de 8K en vLLM; 110 tok/s con un usuario y 911 tok/s con 64 usuarios en vLLM sin MTP; 154,4 tok/s con un usuario usando MTP.
- Contexto largo: TTFT de 28,6 s a 127K y 58,4 s a 250K con `--max-model-len 262144` en vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (vLLM) | MVBench (vLLM) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ldd19/Qwen4-35B-A3B-W4A16-RTN | 35B (A3B, sin verificar) | hasta 262.144 | 0,869 | 0,713 | Apache 2.0 | Hugging Face, 362 descargas |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B (A3B, sin verificar) | no disponible | 0,886 | 0,662 | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 35B (A3B, sin verificar) | no disponible | no disponible | no disponible | Apache 2.0 (segun el modelo base) | Hugging Face (oficial) |

El modelo NVFP4 sirve como referencia directa del autor: ocupa 11,6 GiB por GPU frente a 10,9 GiB de esta variante, con precision similar en GSM8K y menor en MVBench en vLLM. El checkpoint BF16 original no cabe en las GPUs de prueba, por lo que no hay comparativa de rendimiento frente a el en la informacion disponible.

## Limitaciones y advertencias

- Cuantizacion no oficial: no esta producida ni respaldada por Qwen; el autor lo indica explicitamente.
- Solo se cuantizan los expertos enrutados; el resto permanece en BF16, por lo que el ahorro de memoria es parcial (38 GB de tabla n-gram siguen en RAM host).
- El error de cuantizacion (RTN sin calibracion) es de 1,17e-2 de error cuadratico relativo medio en los pesos de expertos; no hay referencia BF16 en las GPUs de prueba para medir la degradacion real frente al modelo original.
- ChartQA en SGLang empeora 0,033 ± 0,018 frente a NVFP4; GSM8K varia dentro del ruido.
- Las salidas greedy varian entre arranques del servidor en este hardware, segun el autor.
- El MTP limita la concurrencia a 32; para 64 usuarios hay que servir sin MTP. La actualizacion de pesos MTP del 7 de diciembre de 2026 (commit e45bb95) no esta incluida.
- Requiere versiones no publicadas de vLLM y SGLang (PRs abiertos); SGLang necesita ademas correcciones abiertas para SM86/SM89 y para capas compressed-tensors.
- Sesgos conocidos, riesgo de alucinacion, idiomas soportados y restricciones adicionales de licencia: no disponible en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero al ser una cuantizacion de terceros conviene verificar la licencia y condiciones del modelo base Qwen/Qwen4-35B-A3B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ldd19/Qwen4-35B-A3B-W4A16-RTN
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de comparacion NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- PR de vLLM para soporte Qwen4: https://github.com/vllm-project/vllm/pull/71659
- PR de SGLang para soporte Qwen4: https://github.com/sgl-project/sglang/pull/55674
- PR de SGLang para correccion de memoria de imagen y video: https://github.com/sgl-project/sglang/pull/54445
- PR de SGLang para decode con atencion dispersa en SM86/SM89: https://github.com/sgl-project/sglang/pull/54686
- PR de SGLang para capas compressed-tensors: https://github.com/sgl-project/sglang/pull/46336
