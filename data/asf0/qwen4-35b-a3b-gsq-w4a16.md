# asf0/Qwen4-35B-A3B-GSQ-W4A16

## Resumen

Qwen4-35B-A3B-GSQ-W4A16 es una cuantizacion mixta de precision del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario asf0 el 25 de diciembre de 2026. El modelo base es un MoE de 40 capas con 256 expertos enrutados mas 1 experto compartido, atencion MLA con atencion dispersa, Gated DeltaNet hibrido, hiper-conexiones de 4 flujos, una tabla PLE de n-gramas y un codificador de vision, con un tamano nominal de 35B parametros (A3B indica unos 3B activos por token).

El objetivo de esta cuantizacion es reducir el checkpoint BF16 de 106 GB a 46,6 GB manteniendo compatibilidad directa con vLLM estandar mediante `compressed-tensors` (`pack-quantized`), sin kernels personalizados. Ademas, incorpora las tablas PLE en FP8 (de 38 GB a 19 GB) y un cabezal MTP especulativo destilado de profundidad 5 ya integrado en los pesos, de modo que la decodificacion especulativa funciona sin ficheros adicionales.

Su relevancia radica en las cifras de fidelidad reportadas: BOS-KLD de 0,04286 frente a BF16, 91,60% de coincidencia top-1 y 240/250 (96,0%) en GSM8K emparejado frente a 243/250 (97,2%) del BF16, con p = 0,4531 en McNemar, lo que permite desplegar un modelo MoE multimodal de 35B en GPUs de 24-32 GB con offload de PLE a CPU o disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Gated DeltaNet + MLA con atencion dispersa, 4-stream hyper-connections, tabla PLE de n-gramas y codificador de vision |
| Parametros totales | 35B (denominacion del modelo base Qwen4-35B-A3B); numero exacto no disponible |
| Parametros activos | A3B, aproximadamente 3B por token (cifra nominal del nombre; desglose exacto no disponible) |
| Longitud de contexto | 131.072 tokens (segun el ejemplo de despliegue con `--max-model-len 131072`) |
| Tipos de cuantizacion | W4A16-g32 (uint4b8 simetrico, grupo 32) en expertos enrutados; W8A16-g128 (uint8b128, grupo 128) en backbone denso y 3 capas MoE; FP8 (float8_e4m3fn) en tablas PLE; BF16 en vision, embed_tokens, lm_head, MTP, hyper_connection, indexer, gates y GDN in_proj_a/b |
| Idiomas soportados | no disponible (la calibracion uso datos en ingles, frances y espanol, pero la model card no lista idiomas oficiales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (`pack-quantized`) |

## Arquitectura y entrenamiento

El modelo base combina 40 capas con 256 expertos enrutados y 1 experto compartido por capa MoE, atencion MLA con atencion dispersa, capas Gated DeltaNet, hiper-conexiones de 4 flujos y un codificador de vision para entrada image-text-to-text. La cuantizacion se estructura en tres etapas: GPTQ dinamico con suavizado SwiGLU sobre 256 secuencias de 1024 tokens de WikiText-103, codigo Python, GSM8K y Wikipedia en frances y espanol, calibrado desde el checkpoint BF16 original de 106 GB; promocion a W8A16-g128 de las 3 capas MoE con mayor error relativo normalizado por varianza (L22, L23 y L26, 768 expertos); y un ajuste final KL-QAD de 160 pasos con rejilla entera congelada que optimiza 43,88M parametros (escalas densas, pesos RMSNorm y escalas factorizadas de expertos) frente a las top-64 logprobs del profesor BF16, incluyendo un termino explicito de cola residual para evitar el sobreafilado observado en la version anterior.

Todas las 250 proyecciones lineales densas del backbone de texto se promueven a W8A16-g128. El cabezal MTP de profundidad 5 destilado sustituye a los pesos MTP originales dentro de `mtp.*`, con 26 tensores, y funciona con `--speculative-config '{"method": "mtp", "num_speculative_tokens": 2}'` en vLLM estandar. La cuantizacion no requiere kernels propios y es compatible con NVIDIA Marlin, AMD ROCm y GPUs de memoria unificada.

## Capacidades

- Generacion de texto y razonamiento en modo base, con soporte de modo thinking configurable mediante `--reasoning-parser qwen4`.
- Comprension de imagenes y texto (pipeline `image-text-to-text`), con codificador de vision mantenido en BF16.
- Tool calling y function calling con `--enable-auto-tool-choice` y parser `qwen4`.
- Razonamiento multi-paso orientado a agentes, con decodificacion especulativa MTP integrada.
- Generacion de codigo y resolucion de problemas matematicos, verificada en GSM8K.
- Capacidades multilingues parciales por la mezcla de calibracion (ingles, frances y espanol); lista oficial de idiomas no disponible.
- Ventana de contexto de 128K tokens, adecuada para documentos largos y conversaciones multi-turno.

## Casos de uso

- Atencion al cliente automatizada: con 128K tokens de contexto, el modelo sostiene conversaciones multi-turno con historial extenso y puede leer capturas o documentos adjuntos gracias al codificador de vision.
- Asistente de analisis documental multimodal: extraccion de datos de facturas, formularios y capturas mediante entrada image-text-to-text, desplegado en vLLM con `--max-model-len 131072` para documentos de varias decenas de paginas.
- Generacion de codigo en produccion: el soporte de tool calling y el parser `qwen4` permiten integrarlo en pipelines de CI/CD como agente que invoca herramientas y revisa parches.
- Agentes autonomos multi-paso: la decodificacion especulativa MTP reduce la latencia de generacion en bucles de razonamiento, y el modo thinking permite separar razonamiento de respuesta final.
- Despliegue en GPU de consumo: con offload de PLE a CPU, el modelo ocupa unos 22,6 GiB de VRAM, lo que permite servir un MoE de 35B en una RTX 4090 o en GPU de memoria unificada de 24-32 GB.
- Clasificacion y resumen de contenido multilingue: la calibracion incluye frances y espanol, por lo que es adecuado para tareas de resumen y extraccion en esos idiomas, aunque conviene validar la calidad por idioma.
- Sustitucion de un checkpoint FP8 por uno W4A16 en servidores con restricciones de VRAM: reduce el espacio en disco de 57 GB (FP8) a 46,6 GB con un BOS-KLD de 0,0429 frente a 0,0237 del FP8, trade-off cuantificable para entornos con memoria limitada.

## Benchmarks y rendimiento

Evaluado en vLLM V1 con WikiText-2 held-out a profundidad 2048 con `<bos>`, GSM8K greedy emparejado con n=250 y thinking desactivado:

| Checkpoint | Disco | VRAM (vLLM estandar) | BOS-KLD @2k | p95 KLD | Top-1 | Delta top-20 | PPL vs BF16 (3,762) | GSM8K emparejado (n=250) |
|---|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 106 GB | 74,05 GiB (+38 GB disco) | 0,00000 | 0,0000 | 100,0% | 0,0000 | 3,762 | 243/250 (97,2%) |
| Qwen4-35B-A3B-FP8 | 57 GB | 58,71 GiB | 0,02373 | 0,0906 | 94,91% | +0,0004 | 3,741 (-0,55%) | 244/250 (97,6%) |
| GSQ-W4A16 (MoE v2) | 42 GB | 40,49 GiB | 0,07986 | 0,2991 | 88,60% | +0,0099 | 3,725 (-0,98%) | 244/250 (97,6%) |
| GSQ-W4A16 (MoE v4, MTP-5) | 46,6 GB | ~22,6 GiB (PLE en CPU) / 41,18 GiB (PLE en GPU) | 0,04286 (strix) / 0,04378 (estandar) | 0,1645 | 91,60% (estandar) | -0,0012 | 3,746 (-0,44%) | 240/250 (96,0%) |

GSM8K emparejado: 240/250 frente a 243/250 del BF16, con 5 aciertos exclusivos de BF16 y 2 de GSQ, McNemar bilateral exacto p = 0,4531, lo que indica diferencia no significativa respecto al BF16. Frente a la version v2, el BOS-KLD baja un 46,3%, el error p95 un 45,0%, el top-1 sube 3,00 puntos y se elimina el sobreafilado top-20 (+0,0099 a -0,0012).

## Requisitos de hardware

- VRAM con PLE en GPU: aproximadamente 41,18 GiB (vLLM estandar); requiere GPU de 48 GB o mas, como A100 80GB, H100 80GB o L40S 48GB.
- VRAM con PLE en CPU o disco: aproximadamente 22,6 GiB, lo que permite ejecucion en GPUs de 24-32 GB, incluidas RTX 4090, RTX 5090, A6000 o GPUs de memoria unificada como AMD Strix Halo (Radeon 8060S).
- Espacio en disco: 46,6 GB para los pesos, mas 38 GB adicionales si se usa PLE desde disco.
- Opciones de despliegue: vLLM estandar (NVIDIA Marlin, AMD ROCm), con `--trust-remote-code`, `--engram-config` para controlar el offload de PLE y `--speculative-config` para MTP. Para Strix Halo existe la imagen `ghcr.io/asf0/strix-vllm:latest` con el kernel `moe_w4a16_decode`.
- Latencia y throughput: no se publican cifras concretas de tokens por segundo en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-W4A16 (este) | 35B MoE, ~3B activos | 131.072 | Apache 2.0 | Hugging Face, vLLM estandar | Top-1 91,60%, GSM8K 240/250, PPL -0,44% vs BF16 |
| Qwen4-35B-A3B (BF16) | 35B MoE, ~3B activos | 131.072 | Apache 2.0 | Hugging Face | Referencia, top-1 100%, GSM8K 243/250 |
| Qwen4-35B-A3B-FP8 | 35B MoE, ~3B activos | 131.072 | Apache 2.0 | Hugging Face | Top-1 94,91%, GSM8K 244/250, 58,71 GiB VRAM |
| GSQ-W4A16 v2 (MoE v2) | 35B MoE, ~3B activos | 131.072 | Apache 2.0 | Hugging Face | Top-1 88,60%, GSM8K 244/250, 40,49 GiB VRAM |

No se dispone de datos de modelos de otros fabricantes con la misma arquitectura para una comparativa mas amplia.

## Limitaciones y advertencias

- La calibracion se realizo sobre un conjunto limitado (WikiText-103, codigo Python, GSM8K y Wikipedia en frances y espanol), por lo que la fidelidad en otros dominios o idiomas no esta verificada.
- Riesgo de alucinacion inherente al modelo base; el modo thinking y las respuestas con tool calling deben validarse antes de uso en produccion.
- Los idiomas soportados no estan declarados oficialmente; no asumir cobertura multilingue completa.
- El top-1 cae a 91,60% frente al BF16, por lo que tareas muy sensibles a la distribucion exacta de tokens pueden degradarse.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen/Qwen4-35B-A3B y sus notificaciones.
- Requiere `--trust-remote-code` en vLLM; auditar el codigo remoto antes de desplegar.
- El offload de PLE a CPU o disco introduce latencia adicional y necesita 38 GB de almacenamiento rapido; no se han publicado mediciones de throughput en esa configuracion.
- El recuento de parametros no esta verificado y no debe usarse para estimar tamanos de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/asf0/Qwen4-35B-A3B-GSQ-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio libstrix (imagen vLLM para Strix Halo): https://github.com/asf0/libstrix
