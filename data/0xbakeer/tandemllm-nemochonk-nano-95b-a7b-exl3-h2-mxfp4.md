# 0xBakeer/TandemLLM-NemoChonk-Nano-95B-A7B-EXL3-H2-MXFP4

## Resumen

TandemLLM NemoChonk-Nano-95B-A7B EXL3 H2 + MXFP4 Overlay es una cuantización de calidad sobre el modelo multimodal NemoChonk-Nano-95B-A7B-Preview de Mistral AI, publicado por el usuario 0xBakeer en Hugging Face. No es un modelo independiente, sino un "overlay" (capa adicional) de 3,27 GB que se monta sobre los pesos nativos MXFP4 del checkpoint original, cuantizando el tronco (trunk) de proyecciones lineales y la cabeza de salida, mientras se mantienen intactas las 28 capas MoE en formato MXFP4 oficial.

El objetivo del proyecto es ejecutar un MoE de 95B parámetros (7B activos) con capacidades de visión en hardware unificado como el NVIDIA DGX Spark GB10, combinando la fidelidad del formato MXFP4 nativo con la eficiencia de la cuantización EXL3 y la decodificación especulativa mediante MTP (Multi-Token Prediction). En las pruebas publicadas, esta variante "Quality" alcanza una divergencia KL media de 0,0182 frente al checkpoint nativo, la más baja de las tres variantes de la colección.

Es relevante ahora porque demuestra que modelos MoE grandes pueden ejecutarse en estaciones de trabajo de memoria unificada con tasas de decodificación de más de 70 tok/s en solitario y hasta 226 tok/s estables con 8 flujos concurrentes, manteniendo calidad prácticamente indistinguible del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con routed experts en MXFP4 nativo + trunk EXL3 |
| Parametros totales | 95B (aprox., heredado del modelo base) |
| Parametros activos | 7B (aprox., heredado del modelo base; MoE) |
| Longitud de contexto | 131072 tokens (configurable en TandemEngine; agujas verificadas a 64k) |
| Tipos de cuantizacion | MXFP4 (expertos MoE, 4,25 bits/peso), EXL3 4-bit y 6-bit (trunk), EXL3 5-bit (lm_head), NVFP4 (cabezas draft) |
| Idiomas soportados | no disponible (el benchmark multilingüe sugiere soporte multilingüe) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (overlay EXL3 sobre shards MXFP4 del checkpoint base) |

## Arquitectura y entrenamiento

El modelo base, NemoChonk-Nano-95B-A7B-Preview de Mistral AI, es un transformer de mezcla de expertos (MoE) con 28 capas de expertos enrutados, publicado originalmente en formato MXFP4 (4,25 bits por peso). Este repositorio no reentrena nada: conserva los shards MXFP4 originales sin modificar y añade tres componentes cuantizados. Primero, `exl3_h2_full.safetensors` contiene 313 proyecciones lineales del tronco en EXL3 con mezcla de 4-bit y 6-bit. Segundo, `lm_head_5b.safetensors` cuantiza la cabeza de salida de 262k vocabulario a 5-bit EXL3. Tercero, incluye dos cabezas de borrador (draft heads) en NVFP4 (48k y 32k de vocabulario) para decodificación especulativa secuencial MTP.

Sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), la información disponible no ofrece detalles; no disponible. La innovación técnica destacable de esta ficha es el enfoque de overlay: al no tocar los expertos MoE nativos, se minimiza el error de cuantización (KL media de 0,0182 en 4 dominios) y se reduce la descarga a 3,27 GB para quienes ya tienen el checkpoint base. El pipeline del modelo es image-text-to-text, lo que indica capacidades de visión.

## Capacidades

- Generación de texto de alta fidelidad: la variante Quality presenta la menor divergencia KL (0,0182 media) frente al checkpoint nativo entre las tres variantes publicadas.
- Razonamiento: el benchmark incluye un dominio "thinking" (KL 0,0218), lo que indica que el modelo maneja salidas de razonamiento (etiquetas think activadas en las pruebas).
- Generación de código: dominio "code" con KL de 0,0222 y decodificación de 78,9 tok/s en tareas de código.
- Capacidades multilingües: dominio "multilingual" evaluado (KL 0,0122, el mejor de los cuatro dominios).
- Visión: pipeline image-text-to-text y flag `--vision on` en el servidor; procesa entradas de imagen y texto.
- Decodificación especulativa MTP: dos cabezas draft en NVFP4 (48k y 32k vocabulario) para acelerar la generación secuencial.
- Concurrencia: hasta 8 flujos paralelos con escalado de throughput hasta 226,1 tok/s estables.
- Recuperación de contexto largo: 4 de 4 agujas (needles) recuperadas a 64k tokens.

No hay información sobre tool calling o function calling en la documentación disponible.

## Casos de uso

- Chatbot local de alta calidad en DGX Spark: con 70,8 tok/s en solitario y KL de 0,0182 frente al modelo nativo, es adecuado para asistentes conversacionales autoalojados donde la fidelidad al modelo original es prioritaria.
- Servicios de inferencia multiusuario: con 8 flujos concurrentes alcanza 180,6 tok/s de muro (226,1 estables), apto para un pequeño equipo compartiendo una única estación de trabajo.
- Asistencia de código con contexto largo: el prefill se mantiene plano entre 8k y 64k (3.376-3.447 tok/s), útil para analizar repositorios o ficheros grandes completos.
- Procesamiento de documentos multimodales: el pipeline image-text-to-text permite combinar imágenes y texto, por ejemplo extracción de información de capturas o diagramas.
- Generación con presupuesto de calidad estricto: al conservar los expertos MXFP4 sin modificar, es la opción recomendada cuando una degradación medible frente al checkpoint oficial no es aceptable.
- Experimentación con decodificación especulativa: las dos cabezas draft incluidas permiten comparar configuraciones MTP de 48k y 32k de vocabulario.
- RAG y búsqueda en corpus largos: la recuperación de 4/4 agujas a 64k tokens lo hace viable para sistemas de pregunta-respuesta sobre documentos extensos.

## Benchmarks y rendimiento

Datos medidos por el autor en un DGX Spark GB10 (128 GB de memoria unificada, 121,6 GiB utilizables) con TandemEngine v0.23.0, HTTP en puerto 8000, `--max-len 131072 --parallel 8 --drafter mtp --vision on`, thinking activado, T=1,0, top_p=1,0, min_p=0,005, prosa de 256 tokens salvo indicación:

| Métrica | Valor (tier Quality, este repo) |
|---|---|
| Carga GPU / pico a 64k | ~54,0 GB |
| Decodificación M=1 | 48,9 tok/s |
| Verify M=32 | 65,6 ms |
| x1 prosa / greedy / código | 70,8 / 70,5 / 78,9 tok/s |
| x2 | 103,3 tok/s |
| x3 | 125,2 tok/s |
| x4 prosa / greedy | 142,2 / 147,7 tok/s |
| x8 muro / estable | 180,6 / 226,1 tok/s |
| Prefill 8k / 32k / 64k | 3.431 / 3.447 / 3.376 tok/s |
| KL media (prosa / código / thinking / multilingüe) | 0,0182 (0,0165 / 0,0222 / 0,0218 / 0,0122) |
| self_check bit-exacto | 35/35 |
| Agujas a 64k | 4/4 |

Comparativa con las otras dos variantes de la colección (mismo hardware y configuración):

| Tier | Carga / pico 64k | M=1 | x8 muro | Prefill 64k | KL media | Agujas 64k |
|---|---|---|---|---|---|---|
| Quality (este repo) | ~54,0 GB | 48,9 tok/s | 180,6 tok/s | 3.376 tok/s | 0,0182 | 4/4 |
| Balanced (hybrid-3.14) | 42,7 / 47,9 GB | 50,9 tok/s | 208,4 tok/s | 2.926 tok/s | 0,0437 | 4/4 |
| Max speed (3.0) | 41,1 / 46,3 GB | 51,4 tok/s | 214,1 tok/s | 2.971 tok/s | 0,0489 | 4/4 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria: ~54 GB de carga del modelo (overlay + shards MXFP4 base), con pico de ~54 GB a contexto 64k. Diseñado para memoria unificada de 128 GB (DGX Spark GB10, 121,6 GiB utilizables).
- GPU recomendada: NVIDIA DGX Spark (GB10), plataforma de referencia de todos los benchmarks. No hay datos publicados para otras GPU.
- Consumer GPU: no disponible como dato verificado; una carga de ~54 GB excede la VRAM de GPU domésticas habituales (RTX 4090 con 24 GB), por lo que requeriría memoria unificada o configuraciones multi-GPU no documentadas aquí.
- Despliegue: exclusivamente mediante TandemEngine v0.23.0 o superior (no es compatible con vLLM, llama.cpp, Ollama o TGI según la documentación). Instalación con `ops/use-profile.sh nemochonk-exl3-h2-mxfp4` o manualmente mediante variables de entorno apuntando a los safetensors del overlay.
- Rendimiento: 48,9 tok/s en solitario, 70,8 tok/s prosa x1, hasta 226,1 tok/s estables con 8 flujos; prefill de ~3.400 tok/s entre 8k y 64k tokens.

## Comparativa con modelos similares

Comparativa entre las tres variantes EXL3 de la misma colección para el mismo modelo base:

| Variante | Descarga | Carga | Bits/peso expertos | KL media | M=1 | x8 muro | Licencia |
|---|---|---|---|---|---|---|---|
| EXL3-H2-MXFP4 (este repo) | 3,27 GB (overlay) | ~54 GB | 4,25 (MXFP4 nativo) | 0,0182 | 48,9 tok/s | 180,6 tok/s | Apache-2.0 |
| EXL3-Hybrid-3.14 | 42,7 GB | 42,7 GB | 3,14 | 0,0437 | 50,9 tok/s | 208,4 tok/s | Apache-2.0 |
| EXL3-3.0 | 41,1 GB | 41,1 GB | 3,00 | 0,0489 | 51,4 tok/s | 214,1 tok/s | Apache-2.0 |

El checkpoint base, mistralai/NemoChonk-Nano-95B-A7B-Preview, es la referencia de calidad (KL 0 por definición) pero sin las optimizaciones de trunk y draft heads de TandemEngine. Comparativas con otros MoE de tamaño similar de otros fabricantes: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de TandemEngine: el overlay solo funciona con TandemEngine v0.23.0 o superior; no es un checkpoint standalone ejecutable en otros runtimes.
- Requiere el modelo base: hay que descargar mistralai/NemoChonk-Nano-95B-A7B-Preview (~50 GB adicionales) si no se dispone de él.
- Mayor huella de memoria que las variantes standalone: ~54 GB frente a ~41-43 GB de las otras dos variantes de la colección.
- Modelo en fase Preview: el checkpoint base de Mistral AI es una vista previa, sujeto a cambios sin garantía de estabilidad.
- Sesgos conocidos: no disponible; no se documenta auditoría de sesgos ni safety del modelo base en la información proporcionada.
- Alucinaciones: no se publican métricas de alucinación; la baja divergencia KL indica fidelidad a la distribución del original, no ausencia de alucinaciones.
- Idiomas: no se especifica la lista de idiomas soportados; solo se sabe que el benchmark incluye un dominio multilingüe.
- Tool calling / agentes: no documentado en esta model card.
- Licencia: Apache-2.0, sin restricciones de uso comercial heredadas conocidas, aunque conviene revisar los términos del checkpoint base de Mistral AI.
- Los benchmarks proceden del autor del repositorio, medidos en un único hardware específico; los resultados pueden variar en otras plataformas.

## Enlaces

- Repositorio del modelo: https://huggingface.co/0xBakeer/TandemLLM-NemoChonk-Nano-95B-A7B-EXL3-H2-MXFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Colección completa de variantes EXL3: https://huggingface.co/collections/0xBakeer/nemochonk-nano-95b-a7b-exl3-for-tandemllm-6b255072b7c63ab4a5b0a106
- Variante Balanced (standalone): https://huggingface.co/0xBakeer/TandemLLM-NemoChonk-Nano-95B-A7B-EXL3-Hybrid-3.14
- Variante Max speed (standalone): https://huggingface.co/0xBakeer/TandemLLM-NemoChonk-Nano-95B-A7B-EXL3-3.0
- Motor de inferencia TandemEngine: https://github.com/TandemLLM/TandemEngine
