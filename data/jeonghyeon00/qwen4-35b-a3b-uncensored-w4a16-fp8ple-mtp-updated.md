# jeonghyeon00/Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE-MTP-Updated

## Resumen

Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE-MTP-Updated es una cuantizacion comunitaria del modelo Qwen4-35B-A3B en su variante "uncensored", publicada por el usuario jeonghyeon00. Se trata de un transformer de tipo mezcla de expertos (MoE) con 56.823 millones de parametros totales y aproximadamente 3.000 millones activos por token (de ahi el sufijo A3B), derivado de la familia Qwen4 de Alibaba y modificado para eliminar los filtros de rechazo del modelo original. El checkpoint combina tres fuentes: la capa de cuantizacion W4A16 de Tech2wild, las ediciones "uncensored" de OpenUncensored y los pesos oficiales actualizados de prediccion multi-token (MTP) de Qwen.

El interes tecnico del modelo reside en su formato de despliegue: cuantizacion INT4 simetrica con grupo de tamano 32 para los expertos enrutados, atencion y normas en BF16, tabla PLE de n-gramas en FP8 y pesos MTP recien cuantizados para decodificacion especulativa. Segun el autor, esta actualizacion eleva la tasa de aceptacion del MTP del 48,1 % al 64,1 % y la velocidad media de decodificacion de 198,79 a 238,88 tokens por segundo en vLLM.

Es relevante porque demuestra un flujo de trabajo reproducible para re-cuantizar pesos oficiales FP8 a INT4 sin degradar las ediciones de un fine-tuning comunitario, y porque permite servir un MoE multimodal de ~57.000 millones de parametros con un consumo de VRAM de unos 31-32 GiB, es decir, en una unica GPU profesional de gama alta o en GPUs de consumo con 32 GiB o mas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion hibrida (self_attn y linear_attn) y vision integrada |
| Parametros totales | 56.823.261.843 |
| Parametros activos | ~3.000 millones (sufijo A3B del modelo base) |
| Longitud de contexto | 262.144 tokens (segun configuracion de vLLM del autor) |
| Tipos de cuantizacion | W4A16: expertos enrutados INT4 simetrico grupo 32 (MSE); atencion, normas, expertos compartidos y vision en BF16; tabla PLE en FP8; MTP en INT4 |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas; se verifican pruebas en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout compressed-tensors pack-quantized) |
| Tamano del repositorio | 45,7 GB |
| Pipeline | image-text-to-text |
| Fuente MTP | Qwen/Qwen4-35B-A3B-FP8 @ aeea6b31 |

## Arquitectura y entrenamiento

El modelo es un MoE de la familia Qwen4 con dos mecanismos de atencion combinados: capas de self-attention clasica y capas de atencion lineal (linear_attn), segun se desprende de los tensores editados (6 self_attn.o_proj y 20 linear_attn.out_proj en las capas 8 a 33). Incorpora expertos compartidos (shared_expert) ademas de los expertos enrutados, y una tabla PLE (probablemente "positional language embedding" o n-gram embedding) almacenada en FP8 que puede descargarse a disco. El modelo base incluye torre de vision, ya que el pipeline declarado es image-text-to-text y el autor verifica una prueba con una imagen PNG de 64x64.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original. Lo que si documenta la model card es el proceso de construccion del checkpoint: 52 tensores BF16 copiados byte a byte desde las variantes uncensored, los down_proj de los expertos enrutados de las capas 8 a 33 (26 x 256 expertos) re-cuantizados desde BF16 con la rutina MSE de Tech2wild, y 29 tensores MTP BF16 mas 768 tensores de expertos MTP dequantizados desde FP8 oficial (F8_E4M3 con escala por bloques de 128x128) y re-cuantizados a INT4. El error RMSE relativo global de esta ultima re-cuantizacion fue de 0,094633. Los shards 21 a 23 se reescribieron de forma atomica preservando el resto de tensores sin cambios (verify_bad = 0 sobre 1.565 tensores actualizados).

## Capacidades

- Generacion de texto y razonamiento en modo normal y modo thinking (la model card menciona etiquetas think y un reasoning-parser qwen4).
- Generacion de codigo: el autor mide velocidad especifica en tareas de codigo en ingles (240,61 tok/s).
- Matematicas: verificacion de aritmetica simple en coreano superada (17 + 25 = 42).
- Vision: entrada de imagenes (pipeline image-text-to-text); prueba con PNG rojo de 64x64 devuelve "red".
- Tool calling / function calling: soportado en vLLM mediante --enable-auto-tool-choice y --tool-call-parser qwen4.
- Decodificacion especulativa con MTP: hasta 3 tokens especulativos por paso, con tasa de aceptacion del 64,1 % y longitud media de aceptacion de 2,924 tokens por paso.
- Multilingue: se verifican pruebas en ingles y coreano; no hay lista oficial de idiomas.
- Comportamiento "uncensored": las ediciones eliminan los rechazos del modelo alineado original, lo que amplia el rango de peticiones que el modelo respondera.
- Cache de prefijos (--enable-prefix-caching) y KV cache en FP8.

## Casos de uso

- Servicio de inferencia multimodal en una sola GPU: con ~31-32 GiB de VRAM (4 GiB de KV cache y tabla PLE descargada a disco) puede convivir con otras cargas como ComfyUI en una GPU de 80 GiB, lo que permite montar un endpoint de chat con vision sin dedicar el acelerador por completo.
- Generacion de codigo en produccion: el soporte de tool calling y el parser qwen4 en vLLM permiten integrarlo en pipelines de CI/CD o asistentes de IDE que necesitan llamadas a funciones y contexto largo de repositorio (hasta 262.144 tokens).
- Procesamiento de documentos largos con imagenes: informes escaneados, facturas o articulos con figuras pueden enviarse como image-text-to-text aprovechando la ventana de 256K y la torre de vision.
- Investigacion sobre alineacion y seguridad: al ser una variante uncensored, sirve para estudiar el comportamiento de modelos sin rechazo, medir tasas de cumplimiento de peticiones sensibles o comparar contra el modelo base alineado.
- Atencion al cliente multi-turno: la ventana de 256K y la cache de prefijos permiten mantener historiales largos y reutilizar contexto entre peticiones, con un throughput de ~239 tok/s medido en hardware Ampere.
- Generacion de texto creativo sin restricciones editoriales: el fine-tuning uncensored resulta adecuado para ficcion, guiones o contenido donde el modelo alineado aplicaria rechazos, siempre que el operador asuma la responsabilidad editorial.
- Prototipado de agentes con razonamiento multi-paso: el modo thinking, el parser de razonamiento y la decodificacion especulativa MTP reducen la latencia en cadenas de razonamiento largas.

## Benchmarks y rendimiento

La model card no incluye benchmarks academicos (MMLU, HumanEval, GSM8K). Los unicos datos numericos publicados son metricas de velocidad y aceptacion del MTP medidas con vLLM (temperature=0, max_tokens=512, enable_thinking=false, num_speculative_tokens=3, KV cache FP8, contexto 256K, PLE descargada a disco):

| Metrica | MTP antiguo (Tech2wild W4A16 @ ee8dacf4) | MTP actualizado (este repo) |
|---|---:|---:|
| Velocidad media de decodificacion | 198,79 tok/s | 238,88 tok/s |
| Codigo (EN) | 202,54 tok/s | 240,61 tok/s |
| Prosa (EN) | 186,93 tok/s | 227,58 tok/s |
| Prosa (KO) | 206,90 tok/s | 248,44 tok/s |
| Tasa de aceptacion MTP global | 48,1 % | 64,1 % |
| Longitud media de aceptacion | 2,444 tok/paso | 2,924 tok/paso |
| Aceptacion posicion 0 / 1 / 2 | 82,2 % / 45,4 % / 16,9 % | 81,7 % / 61,5 % / 49,1 % |

No se han publicado resultados de benchmarks de calidad (razonamiento, codigo, matematicas) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~31-32 GiB en total con 4 GiB de KV cache FP8 y tabla PLE descargada a disco, segun la configuracion de referencia del autor.
- GPU del autor: NVIDIA CMP 170HX (Ampere sm_80, 80 GiB HBM2e desbloqueados, 112 SM), con limite de 190 W y offset de nucleo de +200 MHz; HBM2e a 1728 MHz (~2,0 TB/s) y PCIe Gen3 x4.
- GPU recomendadas: cualquier GPU con 32 GiB o mas de VRAM. Encajan A100 40/80 GB, H100, L40S 48 GB y RTX 6000 Ada 48 GB. En consumo, una RTX 5090 de 32 GiB queda al limite y exige reducir KV cache o contexto; GPUs de 24 GiB no son suficientes con esta configuracion.
- Despliegue: vLLM con la imagen indicada (vllm/vllm-openai@sha256:63a160da...), flags --trust-remote-code, --kv-cache-dtype fp8, --enable-prefix-caching, --speculative-config con method mtp y num_speculative_tokens 3, y --engram-config '{"disk_offload":true}' para descargar la tabla PLE. No se documenta soporte para llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 238,88 tok/s de media en decodificacion con MTP de 3 tokens; el throughput agregado dependera del numero de secuencias concurrentes (la configuracion de referencia usa --max-num-seqs 1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este checkpoint (Qwen4-35B-A3B-Uncensored W4A16 MTP) | 56,8 B totales / ~3 B activos | 262.144 | W4A16 + FP8 PLE + MTP INT4 | Apache 2.0 | Variante uncensored, vision, MTP actualizado, ~239 tok/s |
| Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE | 56,8 B totales / ~3 B activos | 262.144 (heredado) | W4A16 + FP8 PLE | Apache 2.0 | Mismo layout sin ediciones uncensored; MTP antiguo (198,79 tok/s) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 56,8 B totales / ~3 B activos | No disponible | BF16 (formato original) | Apache 2.0 | Fuente de las ediciones uncensored; mayor huella de VRAM |
| Qwen/Qwen4-35B-A3B-FP8 | 56,8 B totales / ~3 B activos | No disponible | FP8 | Apache 2.0 (presumible) | Modelo oficial alineado; fuente de los pesos MTP actualizados |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento cognitivo frente a estas alternativas; la comparacion disponible se limita a formato, licencia y velocidad de decodificacion.

## Limitaciones y advertencias

- Alucinacion: no hay evaluaciones de veracidad publicadas; como todo modelo generativo, puede inventar hechos, citas o APIs, y la ausencia de benchmarks de calidad impide cuantificar el riesgo.
- Contenido sin filtros: las ediciones uncensored eliminan los rechazos del modelo alineado, por lo que puede producir contenido sensible, ofensivo o inseguro. Requiere moderacion externa si se expone a usuarios finales.
- Sesgos: no se documentan evaluaciones de sesgo; los sesgos del dataset original de Qwen4 se heredan y las ediciones comunitarias pueden alterarlos de forma no medida.
- Idiomas: la lista oficial de idiomas no esta disponible; solo se verifican pruebas en ingles y coreano, por lo que el rendimiento en castellano no esta validado.
- Licencia: Apache 2.0 permite uso comercial, pero el operador asume la responsabilidad legal del contenido generado por una variante sin alineacion.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-07; no hay validacion independiente de los pesos.
- Dependencia de vLLM: el formato compressed-tensors pack-quantized y las flags engram y MTP estan pensados para una version concreta de vLLM (0.1.dev26393+gf247de72b); otras versiones o runtimes pueden no cargar el checkpoint.
- Contexto efectivo: aunque se configura max-model-len 262.144, la calidad mas alla de decenas de miles de tokens no esta evaluada, y con 4 GiB de KV cache el numero de secuencias concurrentes es muy limitado (--max-num-seqs 1 en la referencia).
- Hardware exotico: las mediciones se hicieron en una CMP 170HX desbloqueada, una GPU no estandar; el rendimiento en GPUs comerciales puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jeonghyeon00/Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE-MTP-Updated
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Variante FP8 uncensored: https://huggingface.co/cloud19/Qwen4-35B-A3B-Uncensored-FP8
- Layout W4A16 de referencia: https://huggingface.co/Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE
- Modelo oficial FP8 con MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio de cuantizacion de Tech2wild: https://huggingface.co/tonyd2wild/Qwen4-35B-A3B-RTX3090
- Imagen de vLLM usada: vllm/vllm-openai@sha256:63a160daa7b2c7eac713d2097c6d84d52d4ccf9a935788acdd610a563d39d286
