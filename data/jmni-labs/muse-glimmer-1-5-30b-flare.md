# JMNI-Labs/Muse-Glimmer-1.5-30B-FLARE

## Resumen

Muse-Glimmer-1.5-30B-FLARE es un paquete de inferencia firmado para el runtime Flare, publicado por JMNI-Labs, que empaqueta el checkpoint multimodal `meta-models/Muse-Glimmer-1.5-30B-NVFP4` junto con el drafter oficial `Muse-Glimmer-1.5-30B-NVFP4-assistant` para servir inferencia completa de texto e imagen sobre una unica GPU de consumo RTX 5090 de 32 GiB (SM120, gb202).

El modelo base es un transformer multimodal de 30.000 millones de parametros cuantizado en precision mixta NVFP4 y MXFP8, con una torre de vision de 50 capas y una arquitectura de atencion dividida entre 39 capas de ventana deslizante y 13 capas globales. El paquete anade decodificacion especulativa DFlash2 de 5 capas, gestion nativa de cache KV en BF16 y NVFP4, y una ventana de contexto de 1.048.576 tokens.

Su relevancia actual radica en que demuestra un despliegue multimodal de 30B con contexto de 1M sobre hardware de consumo: el paquete carga en 22,77 GiB con `--memory-limit 30G` y reporta 646,3 tokens/s agregados a concurrencia 8 en contexto 0. La licencia es Apache 2.0, aunque el acceso practico esta atado al runtime Flare.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (encoder de vision de 50 capas + LM) con atencion hibrida: 39 capas sliding-window y 13 capas globales |
| Parametros totales | 30.000 millones (segun el nombre del modelo; no se detalla desglose) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 W4A4 (MLP SwiGLU), NVFP4 W4A16 (proyecciones de atencion, embeddings, lm_head), MXFP8 (attention/fc2 de vision), W4A16 NVFP4 (fc1 de vision), BF16 en patch embedding, adapter y proyeccion; KV en BF16 y NVFP4 `nvfp4_4o6k` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint NVFP4/MXFP8 nativo con escalas de bloque E4M3; tamano del repo 21,4 GB |

## Arquitectura y entrenamiento

El modelo combina un language model con MLP SwiGLU cuantizado en W4A4 NVFP4 con escalas de activacion estaticas calibradas y proyecciones de atencion en W4A16 NVFP4. La torre de vision es un encoder cuantizado de 50 capas con atencion y fc2 en MXFP8, fc1 en W4A16 NVFP4, y patch embedding, adapter y proyeccion en BF16. La atencion usa ventana deslizante en 39 capas (anillos circulares BF16 en la cache KV) y atencion global en 13 capas, con cache KV NVFP4 `nvfp4_4o6k` de 479.232 bytes por pagina, un 43,75% menor que FP8.

El pipeline multimodal aplica `smart_resize` con factor 28, ventanas de patch de 32x32, fusion 2x2 mediante pixel-shuffle, adapter GELU e inyeccion de proyeccion en el token `<|patch|>`, con hasta 4 imagenes y 4.096 tokens de vision por imagen. La decodificacion especulativa DFlash2 usa un assistant de 5 capas W4A16 NVFP4 con anillos de features BF16, propuestas de shortlist con bloques de propuesta broadcast y verificacion empaquetada adaptativa de hasta 15 tokens draft (anchura 16). El core compilado contiene 98 grafos y 10.664 kernels, con `token_capacity=128` y `graph_budget=64`.

No se dispone de informacion publicada sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni sobre el proceso de cuantizacion mas alla de la descripcion del checkpoint. Si se documenta un modo de razonamiento con niveles `low`, `medium`, `high` y `xhigh` (por defecto `xhigh`), ademas de tool calling ATEM y cabeceras de destinatario.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`low`, `medium`, `high`, `xhigh`).
- Comprension de imagen y texto (pipeline `image-text-to-text`), con hasta 4 imagenes simultaneas y 4.096 tokens de vision por imagen.
- Tool calling mediante ATEM y cabeceras de recipient, con soporte para peticiones compatibles con OpenAI de texto e imagen.
- Razonamiento multidano y contenido de razonamiento separado en la respuesta.
- Cache de prefijo y gestion de slots de imagen concurrentes (4 slots).
- Contexto largo de hasta 1.048.576 tokens, validado con una prueba de needle de 8k tokens.
- Decodificacion especulativa DFlash2 con hasta 15 tokens draft por paso.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas, tickets o fotos junto con el historial de conversacion, manteniendo contexto de hasta 1M tokens para hilos largos y usando tool calling para consultar sistemas internos via ATEM.
- Analisis documental con imagenes: extraccion y resumen de informacion de documentos escaneados en lotes de hasta 4 imagenes por peticion, aprovechando la ventana de 1M tokens para procesar expedientes completos.
- Asistente de codigo con contexto de repositorio: la ventana de 1M tokens permite cargar grandes porciones de codigo y usar tool calling para invocar herramientas de compilacion o pruebas en pipelines de CI/CD.
- Razonamiento de largo alcance sobre registros: analisis de logs o trazas extensas (mas alla de 128k tokens) con el modo de razonamiento `xhigh`, aunque el rendimiento a 128k cae a 88,2 tokens/s a concurrencia 1.
- Servicio multisuario en una unica GPU: con concurrencia 8 el modelo sostiene 476-646 tokens/s agregados segun contexto, adecuado para despliegues internos de equipos pequenos en una RTX 5090.
- Prototipado de agentes con vision: combinacion de razonamiento, tool calling y entrada de imagen para agentes que inspeccionan interfaces graficas o resultados de pruebas visuales.
- Evaluacion de tecnicas de decodificacion especulativa: el paquete incluye datos de aceptacion del drafter (26,8% a 55,3%) y sirve como banco de pruebas para estudiar DFlash2 en produccion.

## Benchmarks y rendimiento

Rendimiento medido en una RTX 5090 de 32 GiB (SM120) con core compilado `gb202-tp1-202612190406`, DFlash2 activo, KV nativo BF16/NVFP4, `--memory-limit 30G`, concurrencia 8 y 4 slots de imagen. La metrica de generacion es tokens/s agregados (incluye todos los tokens generados):

| Contexto \ Concurrencia | C=1 | C=2 | C=4 | C=8 |
|---|---:|---:|---:|---:|
| 0 | 161,2 | 296,0 | 422,9 | 646,3 |
| 8k | 223,8 | 240,8 | 381,7 | 625,9 |
| 32k | 128,9 | 179,5 | 339,5 | 598,3 |
| 128k | 88,2 | 169,0 | 309,0 | 476,3 |

Velocidad de prefill:

| Contexto | Tokens | TTFT | Tokens/s cliente |
|---|---:|---:|---:|
| 8k | 8.201 | 1,00 s | 8.161 |
| 32k | 31.925 | 3,52 s | 9.075 |
| 64k | 63.555 | 7,32 s | 8.682 |
| 128k | 126.796 | 18,09 s | 7.009 |

Otros datos reportados: pico en tarea de coding con mediana de 320,9 tokens/s, media de 313,8 y maximo de 337,1 (5/5 ejecuciones); aceptacion del drafter a C=1 del 26,8% (longitud aceptada 2,32) en contexto 0, 43,3% (3,79) en 8k, 38,9% (2,36) en 32k y 55,3% (2,74) en 128k; a C=8 la longitud aceptada oscilo entre 2,32 y 4,80.

No se publican resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son mediciones de inferencia, no de calidad de tarea.

## Requisitos de hardware

- VRAM: el paquete carga en 22,77 GiB con `--memory-limit 30G` y planifica 13.952 paginas KV (1.785.856 tokens, 47 slots de snapshot compartidos). Repo de 21,4 GB en disco.
- GPU objetivo: una unica NVIDIA RTX 5090 de 32 GiB (SM120, gb202), con 4 slots de imagen y concurrencia 8.
- No se documenta soporte en A100, H100 ni otras GPU; el paquete esta compilado especificamente para gb202 (`gb202-tp1`).
- Opciones de despliegue: runtime Flare de `NVIDIA/hyperflare-inference` (rama main combinada con el PR #229 de WindowedPatch, commit `67631ba4`); requiere una build con `WINDOWED_PATCH` y `WINDOWED_IMAGE_LAYOUT`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 1,00 s a 8k, 3,52 s a 32k, 7,32 s a 64k y 18,09 s a 128k; throughput agregado de 88,2 a 646,3 tokens/s segun contexto y concurrencia.
- Parametros de exportacion del contrato: `--gpus 0 --max-concurrency 8 --image-concurrency 4 --prefill-chunk-size 4096 --mtp-draft-tokens 15 --speculative-token-capacity 128 --speculative-graph-budget 64 --autotune-effort default`.

## Comparativa con modelos similares

No se proporcionan datos de otros modelos comparables en la informacion disponible. Los unicos terminos de referencia documentados son sus propios modelos base:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FLARE (este) | 30B | 1.048.576 | Hasta 646,3 tokens/s C=8 en RTX 5090 | Apache 2.0 | Paquete Flare para gb202 |
| Muse-Glimmer-1.5-30B-NVFP4 | 30B | No disponible | No disponible | No disponible en la ficha | Checkpoint NVFP4 en Hugging Face |
| Muse-Glimmer-1.5-30B-NVFP4-assistant | No disponible (drafter de 5 capas) | No disponible | Aceptacion del 26,8% al 55,3% como drafter | No disponible en la ficha | Checkpoint drafter en Hugging Face |

## Limitaciones y advertencias

- Las metricas de rendimiento son mediciones de criba de una sola ejecucion de 30 s por celda; el propio autor recomienda ejecuciones repetidas emparejadas para diferencias pequenas.
- No cualificado: A/B de throughput sin especulacion (el core compilado es solo MTP), prefill de 1M tokens en una sola peticion ni estres de contexto largo mas alla de 128k.
- La paridad de referencia del KV nativo a nivel de modelo completo sigue abierta; la tolerancia heredada no se ha recalibrado para la division BF16/NVFP4.
- La paridad canonica de la torre de vision completa contra una referencia mixta MXFP8/NVFP4 no se ha cerrado; solo se verificaron operadores cuantizados individuales y respuestas de imagen en vivo.
- El paquete esta atado al runtime Flare y a una build concreta (`main` + PR #229, commit `67631ba4`) con soporte `WINDOWED_PATCH`; no hay rutas de despliegue estandar documentadas.
- Requiere una RTX 5090 (32 GiB, gb202) para el core compilado; no se documenta compatibilidad con otras GPU.
- Riesgo de alucinacion y sesgos: no se publica informacion sobre evaluaciones de sesgo, seguridad o tasas de alucinacion.
- Idiomas soportados: no disponibles; no consta evaluacion multilingue.
- La model card no documenta la composicion del dataset de entrenamiento ni las condiciones de uso comercial mas alla de la licencia Apache 2.0 del repositorio.
- El servidor admite 4 slots de imagen concurrentes y un maximo de 4 imagenes por peticion; las cargas con mas imagenes requieren escalado horizontal.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica validacion comunitaria practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/JMNI-Labs/Muse-Glimmer-1.5-30B-FLARE
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Drafter DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Runtime Flare: https://github.com/NVIDIA/hyperflare-inference
- Licencia: LICENSE.md en el repositorio de Hugging Face
