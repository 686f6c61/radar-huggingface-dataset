# Avifenesh/Qwen4-35B-A3B-NVFP4-Flare

## Resumen

Qwen4-35B-A3B-NVFP4-Flare es una cuantizacion NVFP4 del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Avifenesh. El objetivo es ejecutar un modelo MoE de gran tamano en una GPU de 24 GB manteniendo la mayor fidelidad posible respecto al modelo BF16 original. La estrategia es selectiva: solo los expertos enrutados (40 capas x 256 expertos) y la tabla de embeddings n-gram se almacenan en NVFP4 de 4 bits (W4A16, grupo 16), mientras que atencion, Gated DeltaNet, expertos compartidos, router, normas, torre de vision y cabeza de salida permanecen en BF16.

El modelo base es un MoE multimodal con arquitectura hibrida (atencion mas Gated DeltaNet) y capacidad image-text-to-text, con 56.800 millones de parametros totales segun los safetensors y aproximadamente 3.000 millones activos por token (denominacion A3B). Incorpora una cabeza MTP (multi-token prediction) que habilita decodificacion especulativa. La cuantizacion se genero con el cuantizador NVFP4 de llama.cpp y se reempaqueto al esquema de ModelOpt para el motor Flare de NVIDIA.

Es relevante porque demuestra que un MoE de 56.800 millones puede servirse en hardware consumer Blackwell (RTX 5090, 24 GB) con una divergencia medida frente a BF16 de KL 0,0494 en prosa y 0,0421 en codigo, y un throughput agregado de 175 tok/s con cuatro sesiones. La licencia Apache-2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con Gated DeltaNet, atencion, hiper-conexiones y cabeza MTP; multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | ~3.000 millones por token (denominacion A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible (la evaluacion usa prompts de hasta 120.000 tokens) |
| Tipos de cuantizacion | NVFP4 W4A16 (grupo 16) en expertos enrutados y tabla n-gram; BF16 en el resto; existe variante MXFP8 dense del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (61 shards, 36,8 GB), esquema ModelOpt con MIXED_PRECISION |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de atencion con Gated DeltaNet e hiper-conexiones, y un MoE con 40 capas de 256 expertos enrutados mas expertos compartidos. Incluye una torre de vision para entrada image-text-to-text y una cabeza MTP para decodificacion especulativa. La tabla de embeddings n-gram contiene 20.500 millones de valores. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base.

Esta publicacion no reentrena el modelo: es una cuantizacion. Los expertos enrutados se cuantizaron desde BF16 con el cuantizador NVFP4 de llama.cpp, usando busqueda de escalas por bloque (NVFP4_SCALE_SEARCH=12) y una importance matrix construida con 400 fragmentos de 512 tokens de wikitext-2 train y codigo C/C++. Se aplica una escala de peso potencia de dos por experto para que cada escala de bloque de 16 valores caiga en el rango normal de E4M3. Los codigos y escalas se copian bit a bit desde el GGUF a los tensores por experto de ModelOpt (weight U8, weight_scale F8_E4M3 cada 16 valores, weight_scale_2 F32), de modo que cada peso decodifica exactamente al valor del GGUF. El pipeline de cuantizacion es solo CPU y esta publicado en el repositorio del autor.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de mensajes gestionada por `encoding_qwen4.py` en lugar de Jinja.
- Razonamiento y generacion de codigo; el autor recomienda este checkpoint (frente a la variante MXFP8) para tareas de codigo por su menor divergencia.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de vision en BF16.
- Decodificacion especulativa nativa a traves de la cabeza MTP.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking: la model card no lo menciona; no disponible.

## Casos de uso

- Inferencia local de un MoE grande en GPU consumer: con 12 GiB de expertos en la GPU y offload por niveles en una RTX 5090 de 24 GB, permite servir un modelo de 56.800 millones en una estacion de trabajo sin cluster.
- Asistente de codigo en local: la divergencia medida frente a BF16 es de KL 0,0421 en codigo con top-1 del 96,6%, lo que lo hace adecuado para autocompletado y generacion en entornos con requisitos de privacidad donde no se puede llamar a una API externa.
- Prototipado de aplicaciones multimodales: al aceptar imagen y texto, sirve para experimentar con pipelines de descripcion de imagenes o extraccion de informacion de documentos antes de escalar a hardware mayor.
- Servicio multi-sesion de bajo coste: con 175 tok/s agregados en cuatro sesiones, puede atender a un equipo pequeno mediante la API compatible con OpenAI y Anthropic que expone Flare en localhost.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye el arnes de medida (KL, top-1, tok/s) y los scripts de exportacion, util para investigadores que comparen NVFP4, MXFP8 y W4A4 sobre el mismo modelo.
- Procesamiento de prompts largos en local: la evaluacion incluye prompts de 120.000 tokens con tiempo hasta el primer token de 40,9 s en BF16 dense, lo que habilita resumen y analisis de documentos extensos en una sola GPU.

## Benchmarks y rendimiento

Medido en una RTX 5090 Laptop (24 GB) con Flare, 4 sesiones y offload por niveles. KL(BF16 || servido) sobre 1.116 posiciones fijas (744 de wikitext-2 test, 372 de codigo C++) tras 2.112 a 4.095 tokens de contexto. No se ejecutaron benchmarks de tareas.

| Checkpoint | KL prosa | KL codigo | top-1 prosa | top-1 codigo | Decode 1 sesion | 4 sesiones agregado |
|---|---|---|---|---|---|---|
| NVFP4, BF16 dense (este) | 0,0494 +- 0,0009 | 0,0421 +- 0,0020 | 92,1% | 96,6% | 94 tok/s | 175 tok/s |
| NVFP4, MXFP8 dense | 0,0587 +- 0,0009 | 0,0818 +- 0,0047 | 91,2% | 95,8% | 120 tok/s | 203 tok/s |
| W4A4, MXFP8 dense | 0,0835 +- 0,0020 | 0,0917 +- 0,0080 | 89,2% | 95,5% | 117 tok/s | 224 tok/s |

Tiempo hasta el primer token en frio con prompt de 120.000 tokens: 40,9 s (BF16 dense) y 34,2 s (MXFP8 dense). El autor advierte que las cifras de velocidad provienen de un unico arranque de servidor por checkpoint y de un unico perfil de energia.

## Requisitos de hardware

- VRAM: disenado para 24 GB; la receta coloca 12 GiB de expertos en la GPU y el resto en offload por niveles.
- GPU recomendadas: RTX 5090 (Blackwell, requisito para NVFP4) y GPUs Blackwell de datacenter (B200, GB200); no se ha probado en otras.
- GPU consumer: si, en RTX 5090; las tarjetas Ada o Ampere no soportan NVFP4 nativo.
- Despliegue: motor Flare (hyperflare-inference) con la receta del autor, que fija un fork con offload por niveles para expertos W4A16 y proyecciones densas BF16. No probado con este directorio en vLLM ni SGLang; SGLang 0.5.24 no puede leer la tabla n-gram NVFP4 almacenada aqui.
- Latencia y throughput: 94 tok/s en una sesion y 175 tok/s con cuatro sesiones en RTX 5090 Laptop; primer token en frio de 40,9 s con 120.000 tokens de prompt.
- Tamano en disco: 36,8 GB repartidos en 61 shards.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Flare (este) | 56,8 B totales, ~3 B activos | NVFP4 W4A16 + BF16 dense | no disponible | Apache-2.0 | KL codigo 0,0421; 175 tok/s a 4 sesiones |
| Qwen4-35B-A3B-NVFP4-MXFP8 | 56,8 B totales, ~3 B activos | NVFP4 W4A16 + MXFP8 dense | no disponible | Apache-2.0 | ~25% mas rapido en decode, el doble de divergencia en codigo |
| Qwen4-35B-A3B (BF16) | 56,8 B totales, ~3 B activos | BF16 | no disponible | Apache-2.0 | Referencia de calidad; no cabe en 24 GB sin offload agresivo |

## Limitaciones y advertencias

- Solo se ha validado con el motor Flare; otros motores no estan probados con este layout y SGLang 0.5.24 no lee la tabla n-gram NVFP4.
- Requiere GPU Blackwell para NVFP4; no es portable a generaciones anteriores sin reconvertir pesos.
- La evaluacion de fidelidad se hizo en una sola maquina, un solo perfil de energia y un unico arranque por checkpoint; las cifras de velocidad tienen baja significacion estadistica.
- El KL reportado es una cota inferior porque Flare solo devuelve los 1.024 tokens mas probables.
- No se ejecutaron benchmarks de tareas (MMLU, HumanEval, GSM8K); no hay datos publicados de rendimiento en tareas para esta cuantizacion.
- No hay plantilla de chat Jinja: la codificacion de mensajes depende de `encoding_qwen4.py`, lo que puede romper integraciones que esperan plantillas estandar.
- La cuantizacion de 4 bits en expertos introduce divergencia respecto a BF16; para codigo de produccion conviene validar con evaluacion propia.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion disponible.
- Idiomas soportados no declarados; conviene verificar el comportamiento en castellano antes de desplegar.
- Licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4-Flare
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MXFP8: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4-MXFP8
- Repositorio de la receta: https://github.com/avifenesh/qwen4-flare-recipe
- Motor Flare: https://github.com/NVIDIA/hyperflare-inference
- Recetas de Flare: https://github.com/local-inference-lab/hyperflare-recipes
- Pull request de offload por niveles: https://github.com/local-inference-lab/hyperflare-recipes/pull/169
- Pull request de proyecciones densas BF16: https://github.com/local-inference-lab/hyperflare-recipes/pull/165
- Pull request adicional: https://github.com/local-inference-lab/hyperflare-recipes/pull/167
- Cuantizador NVFP4 de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/25153
