# CanadaApollo6/ERNIE-5.5-Flash-Preview-M3TiS-v2

## Resumen

ERNIE-5.5-Flash-Preview-M3TiS-v2 es un paquete de pesos preparado por CanadaApollo6 para ejecutar el modelo ERNIE-5.5-Flash-Preview de Baidu mediante el motor M3TiS, un runtime de inferencia orientado a GPU de consumo. El modelo base es un MoE de texto de aproximadamente 280.000 millones de parametros totales con unos 14.000 millones activos por token, distribuidos en 43 capas (1 densa y 42 MoE enrutadas). Este bundle no re-cuantiza ni modifica los tensores originales: empaqueta los expertos enrutados nativos en MXFP4 dentro del fichero `experts.m3tis` (formato `M3TISPK4`) y conserva el resto de pesos densos en FP8/BF16/FP32.

La relevancia de esta publicacion es practica: demuestra que un modelo de esa escala puede servirse en una unica RTX 3090 de 24 GiB combinando streaming de expertos desde VRAM, RAM del sistema y NVMe, junto con decodificacion especulativa mediante un drafter DSpark de 3 capas integrado. El autor publica mediciones concretas de throughput en esa configuracion, lo que permite evaluar el coste real de desplegar un MoE de 280B en hardware de consumo.

La licencia es Apache 2.0, heredada del modelo base, y el bundle incluye los scripts de tokenizacion y codificacion/decodificacion de chat de ERNIE-5.5. El repositorio ocupa 165,9 GB y esta pensado para Linux con una RTX 3090, 64 GiB de RAM y una unidad NVMe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer: 43 capas (1 densa + 42 MoE enrutadas), 512 expertos enrutados por capa con top-16, 37 capas de atencion jerarquica comprimida C128 (HCA), 6 capas de atencion dispersa MLA-DSA, hyper-conexiones manifold de 4 flujos (mHC), drafter MoE DSpark de 3 capas |
| Parametros totales | ~280.000 millones (modelo base); 9.648.948.806 tensores reportados en safetensors del bundle |
| Parametros activos | ~14.000 millones por token |
| Longitud de contexto | Hasta 65.536 tokens en la configuracion medida (`--max-ctx 65536`); el maximo nativo del modelo base no se detalla en la informacion disponible |
| Tipos de cuantizacion | MXFP4 nativo para expertos enrutados (pack `M3TISPK4` con escalas E8M0); FP8 por bloques 128x128 para proyecciones densas; BF16 y FP32 para tensores restantes |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8/BF16/FP32) + pack propietario `experts.m3tis` (MXFP4) + `flashindexer/flashindexer.safetensors` |

## Arquitectura y entrenamiento

El modelo base combina varias innovaciones de atencion y enrutamiento. Las 42 capas MoE usan 512 expertos enrutados por capa con enrutamiento top-16, lo que da lugar a 69.120 proyecciones MXFP4 enrutadas (42 capas principales mas 3 del drafter DSpark, con pesos `w1`, `w3` y `w2` y escalas E8M0). La atencion alterna 37 capas C128 de atencion jerarquica comprimida con 6 capas MLA-DSA de atencion dispersa, e incorpora hyper-conexiones manifold de 4 flujos para la mezcla entre capas. El drafter DSpark de 3 capas MoE habilita decodificacion especulativa integrada, con una tasa de aceptacion reportada del 81,0 % y 6,56 tokens por ronda en tareas de edicion de codigo.

El bundle M3TiS no reentrena ni recalibra: preserva byte a byte los tensores de Baidu (incluidos los 69.120 expertos MXFP4 y los tensores densos FP8/BF16/FP32) y anade metadatos de identidad SHA-256 por proyeccion. La inferencia densa se ejecuta en FP8 por bloques 128x128 sobre Tensor Cores BF16 de Ampere, con una divergencia declarada frente a BF16 de KL maxima 0,000125 en prefill y 0,000001 en decode, y 5/5 de coincidencia top-1. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto y decodificacion autoregresiva con ventana de hasta 65.536 tokens en la configuracion medida.
- Generacion y edicion de codigo: el autor reporta ediciones Rust que pasan 3/3 pruebas `rustc --test` y paridad greedy bit a bit 64/64 en modo `exact`.
- Razonamiento multi-paso mediante decodificacion especulativa con el drafter DSpark de 3 capas.
- Recuperacion exacta en contexto largo: prueba de aguja en 61.778 tokens con recall verbatim.
- Decodificacion por lotes con prefijo compartido (`B=4` y `B=8`) para servir varias peticiones concurrentes.
- Tokenizacion y plantillas de chat propias de ERNIE-5.5 incluidas en el bundle (`encoding_ernie.py`, `decoding_ernie.py`, `tokenization_ernie.py`).
- Soporte de tool calling, function calling y modo thinking: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible; el pipeline declarado es text-generation.

## Casos de uso

- Edicion de codigo en local sobre una RTX 3090: el modelo alcanza 29,22 tok/s en ediciones Rust de 256 tokens con el preset `warp`, suficiente para iteraciones interactivas en un IDE sin depender de la nube.
- Generacion de codigo nuevo en pipelines de desarrollo: 21,31 tok/s en generacion novel de Rust permite integrar el modelo en tareas de scaffolding o generacion de tests dentro de un flujo CI local.
- Analisis de documentos largos: con 65.536 tokens de contexto y recall verbatim verificado a 61.778 tokens, es adecuado para resumir o consultar contratos, informes o bases de codigo extensas.
- Servicio de chat multiusuario en una sola GPU: la decodificacion por lotes con prefijo compartido alcanza 42,87 tok/s agregados con `B=4` y 49,48 tok/s con `B=8`, lo que permite atender varias sesiones concurrentes en un unico nodo.
- Prototipado de agentes con razonamiento largo: el drafter DSpark y la ventana de 64K facilitan cadenas de razonamiento multi-paso con verificacion de resultados en local.
- Evaluacion e investigacion de modelos MoE de gran escala: el bundle permite estudiar el comportamiento de un MoE de 280B con cuantizacion MXFP4 nativa sin infraestructura de centro de datos.
- Despliegue de API local: el servidor `metis run` expone un endpoint HTTP en `127.0.0.1:8080` utilizable por herramientas internas que requieran privacidad de datos.

## Benchmarks y rendimiento

Mediciones del autor en una RTX 3090 (24 GiB), Intel i5-13600K, 64 GiB DDR5 (`--ram-gib 32.0`) y Samsung 990 PRO NVMe:

| Carga de trabajo | Configuracion | Rendimiento |
|---|---|---|
| Edicion de codigo Rust (256 tok) | `--preset warp`, DSpark 3L, CUDA Graphs | 29,22 tok/s mediana en caliente (29,74 pico; 25,43 en frio; 6,56 tok/rd; 81,0 % aceptacion) |
| Generacion novel de Rust (256 tok) | `--preset warp`, DSpark 3L | 21,31 tok/s mediana en caliente (21,60 pico; 17,40 en frio) |
| Decodificacion de prosa (160 tok) | `--preset warp`, DSpark 3L | 16,49 tok/s mediana en caliente (18,08 pico; 14,90 en frio) |
| Codigo exacto sin perdida (128 tok) | `--preset exact`, DSpark 3L | 10,39 tok/s en caliente (7,07 en frio; 64/64 paridad greedy) |
| Decodificacion por lotes con prefijo compartido | `--preset warp --no-drafter --temp 0.7` | `B=4`: 42,87 tok/s agregados; `B=8`: 49,48 tok/s agregados |
| Prefill de aguja a 61.778 tok | `--preset exact --max-ctx 65536 --prefill-batch 4096` | 162,18 tok/s en frio (179,99 tok/s a 16K); TTFT 0,448 s con recarga NVMe |
| Arranque en caliente (`M3TISWGT` v1) | Cache de pesos por defecto (8,95 GB) | 10,61-12,96 s en `exact`; 16,79-18,42 s en `warp` |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 24 GiB en una RTX 3090, con aproximadamente 19,1 GiB libres al 0 % de carga de fondo. El motor distribuye expertos entre VRAM, RAM fijada y NVMe.
- RAM del sistema: 64 GiB recomendados; el autor usa `--ram-gib 32.0` en sus pruebas.
- Almacenamiento: unos 155 GiB en NVMe para el bundle completo (165,9 GB de repositorio); el pack de expertos ocupa 143,44 GiB.
- GPU: disenado para una unica RTX 3090 (Ampere, Tensor Cores BF16). El uso en A100, H100 u otras GPU no se documenta en la informacion disponible.
- Despliegue: motor M3TiS (`metis pull`, `metis run`), con servidor HTTP local en el puerto 8080. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 0,448 s con recarga desde NVMe en contexto de 61.778 tokens; throughput de 10,39 a 29,22 tok/s en decodificacion individual segun preset y carga.
- Arranque: 3,45-4,27 s con acierto de cache NVMe frente a 26,44 s en frio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue en GPU de consumo |
|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-M3TiS-v2 | ~280B totales, ~14B activos | 65.536 en la configuracion medida | Apache 2.0 | Si, RTX 3090 24 GiB con streaming NVMe |
| Modelo base baidu/ERNIE-5.5-Flash-Preview | ~280B totales, ~14B activos | No disponible | Apache 2.0 | No documentado en esta informacion |
| Alternativas de tamano similar | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El bundle esta disenado y medido exclusivamente para Linux con una RTX 3090; el rendimiento en otras GPU o sistemas operativos no esta documentado.
- Requiere el motor M3TiS, un runtime propietario del autor; no es compatible con stacks estandar como vLLM, llama.cpp u Ollama segun la informacion disponible.
- El rendimiento depende criticamente del NVMe: el streaming de expertos desde disco introduce latencia y limita el throughput a decenas de tokens por segundo.
- El modo `exact` reduce el throughput a 10,39 tok/s; el modo `warp` prioriza velocidad con una divergencia numerica declarada frente a BF16.
- No se detallan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad del modelo base en la informacion proporcionada.
- Los idiomas soportados no estan disponibles; no se puede confirmar cobertura multilingue.
- El repositorio tiene 34 descargas y 0 likes, por lo que la validacion comunitaria es practicamente inexistente.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad o idoneidad del bundle para produccion.
- El contexto maximo nativo del modelo base no se especifica; las mediciones se limitan a 65.536 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CanadaApollo6/ERNIE-5.5-Flash-Preview-M3TiS-v2
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Revision del modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview/tree/32b76b6af10728554292bfc0f53e5dbb827109b4
- Motor M3TiS: https://github.com/CanadaApollo6/M3TiS
