# ankitsamaddar/kevala-wasm-packs

## Resumen

`kevala-wasm-packs` es una coleccion de packs de modelos preconvertidos al formato binario `.kevala` (v1, cabecera `KVLA` + metadatos JSON UTF-8 + payload de tensores alineado) pensados para ejecutarse en el navegador, en Electron y en Android WebView sin GPU. El repositorio lo mantiene `ankitsamaddar` como complemento de su fork `ankitsamaddar/kevala-wasm` (rama `custom/offline-wasm`), derivado del runtime `bvolpato/kevala`. Cada pack incluye un `.manifest.json` adyacente con recuento exacto de bytes, SHA-256 completo, numero de tensores, arquitectura, cuantizacion y resumen de configuracion.

El conjunto cubre dos roles dentro de una pipeline offline: modelos de decision/reranking compactos (Vela 3.1 Pico 150M y Crivo 150M/68M en Q8) y modelos generativos de escenario (Gemma 3 270M en Q4_0 split y Q8, LFM2.5 350M en Q4_K_M y Q8). Los packs suman 1.5 GB en el repositorio, van desde 75,02 MiB hasta 380,52 MiB por fichero y se ejecutan sobre kernels Rust compilados a `wasm32-unknown-unknown` con `relaxed-simd` y multihilo via `SharedArrayBuffer` (`COOP`/`COEP`), con caida automatica a un solo hilo. La relevancia actual reside en que permiten inferencia generativa de 150-350 M de parametros completamente offline en WebView movil, con 23,5-28,5 tok/s de decodificacion E2E medidos en Android 15 sin WebGPU ni Emscripten.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de arquitecturas segun pack: `gemma3_text` (Gemma 3 270M), `vela3` (Vela 3.1 Pico 150M), `crivo` (Crivo 150M/68M), `lfm2` (LFM2.5 350M). Runtime de inferencia WASM en Rust |
| Parametros totales | 68 M (Crivo 68M), 150 M (Crivo 150M, Vela 3.1 Pico), 270 M (Gemma 3 270M), 350 M (LFM2.5 350M) |
| Parametros activos | no disponible (no se indica que ningun pack sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `q4_0_split`, `q8`, `q4_k_m` |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | Apache-2.0 (sujeta a las licencias de los modelos upstream y a la licencia del runtime `bvolpato/kevala`) |
| Formato de pesos | `.kevala` binario v1 (cabecera `KVLA`), acompanado de `<file>.manifest.json` y `SHA256SUMS.txt` |

Contenido del repositorio (7 packs):

| Fichero | Modelo | Arquitectura | Cuantizacion | Tamano | Rol |
|---|---|---|---|---:|---|
| `gemma3-270m-q4_0.kevala` | Gemma 3 270M | `gemma3_text` | `q4_0_split` | 160,02 MiB | Generativo principal / RAG (Stage 3) |
| `vela3.1-pico-150m-q8.kevala` | Vela 3.1 Pico 150M | `vela3` | `q8` | 169,78 MiB | Decision / reranker (Stage 2) |
| `crivo-150m-q8.kevala` | Crivo 150M | `crivo` | `q8` | 163,08 MiB | Decision / scoring compacto |
| `crivo-68m-q8.kevala` | Crivo 68M | `crivo` | `q8` | 75,02 MiB | Decision / scoring ultrac compacto |
| `lfm25-350m-q4km.kevala` | LFM2.5 350M | `lfm2` | `q4_k_m` | 216,43 MiB | Baseline alternativo generativo (Stage 3) |
| `gemma3-270m-q8.kevala` | Gemma 3 270M | `gemma3_text` | `q8` | 287,82 MiB | Baseline Q8 de referencia |
| `lfm25-350m-q8.kevala` | LFM2.5 350M | `lfm2` | `q8` | 380,52 MiB | Baseline Q8 de referencia |

## Arquitectura y entrenamiento

El repositorio no publica detalles de entrenamiento de los modelos subyacentes (tokens, composicion del dataset, RLHF/DPO): esos datos corresponden a las fichas upstream de Gemma 3 270M, Vela 3.1 Pico, Crivo y LFM2.5, que no se incluyen en la informacion proporcionada. Lo aportado por este repositorio es la capa de distribucion y ejecucion: los pesos se serializan en el formato `kevala` v1 y se consumen con un runtime en Rust compilado a `wasm32-unknown-unknown`, sin WebGPU, sin Emscripten y sin `.so` nativo de NDK.

La innovacion tecnica documentada esta en los kernels de la ruta WASM. Los packs Q4_0 usan kernels `relaxed-simd` con decodificacion tiled de 4 tokens y un bucle fusionado que agrupa el calculo de capas y el `lm_head`. El runtime explota multihilo con `SharedArrayBuffer` cuando el entorno satisface `COOP`/`COEP` y aplica caida automatica a ejecucion mono-hilo cuando no (`crossOriginIsolated: false`). Los ficheros son binarios planos compatibles con peticiones HTTP `Range`, lo que habilita carga por trozos en paralelo y persistencia en Cache API. La paridad numerica entre el camino `simd128` y el camino `relaxed-simd` es de `1.16e-6` de delta. Ademas se expone una ruta de clasificacion especifica, `q4_classify_rows`, que evalua etiquetas sobre filas cuantizadas en microsegundos.

## Capacidades

- Generacion de texto autoregresiva con modelos de 150-350 M de parametros en formato cuantizado (`q4_0_split`, `q4_k_m`, `q8`).
- Clasificacion y scoring de etiquetas mediante `q4_classify_rows` (ruta Q4_0), con coste medido de 1,0 µs para 2 etiquetas, 1,2 µs para 4, 1,6 µs para 8 y 2,2 µs para 16.
- Reranking y decision en dos etapas: los packs Vela 3.1 Pico y Crivo estan etiquetados como modelos de "Stage 2 decision / reranker".
- Ejecucion 100% offline en navegador, Electron y Android WebView, sin dependencia de WebGPU, Emscripten ni bibliotecas nativas.
- Multihilo en WASM con `SharedArrayBuffer` cuando el contexto esta aislado (`COOP`/`COEP`), con caida automatica a un solo hilo.
- Carga perezosa por rangos HTTP (`Range`) y almacenamiento en Cache API.
- Verificacion de integridad por SHA-256 en dos niveles: `SHA256SUMS.txt` y manifiesto por fichero.

No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento explicito; los packs son modelos de texto de parametros reducidos.

## Casos de uso

- Clasificacion offline en cliente web o movil: cargando `crivo-68m-q8.kevala` (75,02 MiB) en un WebView se pueden puntuar categorias localmente con la ruta `q4_classify_rows` en microsegundos por fila, sin enviar datos al servidor, util para triaje de formularios o moderacion previa.
- RAG en el navegador: `gemma3-270m-q4_0.kevala` (160,02 MiB) combinado con `vela3.1-pico-150m-q8.kevala` como reranker forma una pipeline de dos etapas que recupera y reordena pasajes y despues genera la respuesta, todo dentro del WebView con los ficheros servidos por HTTP `Range`.
- Asistente integrado en aplicaciones Electron: al ejecutarse sobre `wasm32-unknown-unknown` sin GPU ni binarios nativos por plataforma, el mismo pack funciona en instalaciones de escritorio Windows, macOS y Linux sin compilar modulos nativos.
- Prototipado de generacion en Android sin infraestructura: con 23,5 tok/s E2E (42,50 ms por token) en un WebView Android 15 de 8 nucleos, el pack Q4_0 de 270 M es viable para respuestas cortas y autocompletado en movil de gama media.
- Preprocesado y enrutado de consultas en el cliente: usar Crivo 150M o Vela 3.1 Pico para decidir que consulta requiere recuperacion, que idioma o que intencion tiene, antes de invocar al modelo generativo, reduciendo el numero de llamadas al modelo grande.
- Despliegue en entornos con red restringida o air-gapped: los packs se distribuyen como ficheros estaticos verificables por `SHA256SUMS.txt`, lo que permite auditar integridad y servir inferencia sin conexion en una intranet.
- Comparacion de calidad/coste entre cuantizaciones: los pares Q4_0/Q8 de Gemma 3 270M y Q4_K_M/Q8 de LFM2.5 350M permiten medir el impacto de la cuantizacion en la misma aplicacion cambiando un fichero.

## Benchmarks y rendimiento

Los unicos resultados publicados corresponden a `gemma3-270m-q4_0` (160 MiB en DRAM en frio, 1 hilo) sobre Android 15 WebView, 8 nucleos, `crossOriginIsolated: false`, `relaxed-simd: true`.

| Kernel | Matvec | Decode E2E | Prefill (4 tok) | Warm L2 peak | `q4_classify_rows` (4 etiquetas) |
|---|---:|---:|---:|---:|---:|
| `simd128` (fallback) | 77,50 ms (12,9 tok/s, 2,16 GB/s) | 82,05 ms (12,2 tok/s) | 38,9 tok/s | 13,5 tok/s | — |
| `relaxed-simd` | 38,56 ms (25,9 tok/s, 4,34 GB/s) | 42,50 ms (23,5 tok/s) | 101,1 tok/s | 32,8 tok/s | 1,2 µs |
| `relaxed-simd` (bucle fusionado) | 14,37 ms capas + 20,70 ms `lm_head` | 35,07 ms (28,5 tok/s) | — | — | 1,00 µs |

Ganancias de `relaxed-simd` frente a `simd128`: 2,01x en matvec, 1,93x en decode E2E y 2,60x en prefill tiled de 4 tokens. Delta de paridad numerica entre ambos caminos: `1.16e-6`.

Comparativa en el mismo dispositivo:

| Modelo | Decodificacion E2E |
|---|---:|
| `gemma3-270m-q4_0` v1 | 8,1 tok/s |
| `LFM2.5-350M-Q4_K_M` | 4,6 tok/s (216,75 ms/tok) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: 0 GB; la ejecucion es exclusivamente CPU, sin WebGPU.
- Memoria residente: el tamano del fichero es una cota practica del peso en memoria (de 75,02 MiB para Crivo 68M Q8 a 380,52 MiB para LFM2.5 350M Q8); el benchmark de referencia se midio con 160 MiB en DRAM en frio.
- GPU: no se requiere ninguna; los datos disponibles no incluyen pruebas en A100, H100 ni RTX 4090 porque el runtime no usa aceleracion GPU.
- Hardware objetivo: CPU de 8 nucleos en Android 15 WebView; funciona tambien en navegadores de escritorio con soporte de `wasm32-unknown-unknown`, `relaxed-simd` y, opcionalmente, `SharedArrayBuffer` bajo `COOP`/`COEP`.
- Cabe en movil de gama media: si, los packs de 75-216 MiB son los mas adecuados; los de 287-380 MiB requieren mas margen de memoria.
- Despliegue: runtime `ankitsamaddar/kevala-wasm` (rama `custom/offline-wasm`), servido como ficheros estaticos con soporte de HTTP `Range` y, opcionalmente, Cache API. No aplica vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.kevala` v1 no es GGUF ni safetensors.
- Latencia y throughput medidos (Android 15 WebView, mono-hilo, `relaxed-simd`): 42,50 ms/token en decode E2E (23,5 tok/s), bajando a 35,07 ms/token (28,5 tok/s) con bucle fusionado; prefill de 4 tokens a 101,1 tok/s; pico en cache L2 caliente de 32,8 tok/s.

## Comparativa con modelos similares

| Aspecto | `gemma3-270m-q4_0` (este repo) | `lfm25-350m-q4km` (este repo) | `gemma3-270m-q8` (este repo) | `crivo-68m-q8` (este repo) |
|---|---:|---:|---:|---:|
| Parametros | 270 M | 350 M | 270 M | 68 M |
| Cuantizacion | `q4_0_split` | `q4_k_m` | `q8` | `q8` |
| Tamano del fichero | 160,02 MiB | 216,43 MiB | 287,82 MiB | 75,02 MiB |
| Decode E2E medido | 23,5-28,5 tok/s | 4,6 tok/s | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible | no disponible |
| Licencia | Apache-2.0 (con licencia upstream) | Apache-2.0 (con licencia upstream) | Apache-2.0 (con licencia upstream) | Apache-2.0 (con licencia upstream) |
| Formato | `.kevala` v1 | `.kevala` v1 | `.kevala` v1 | `.kevala` v1 |
| Rol declarado | Generativo / RAG (Stage 3) | Baseline generativo alternativo | Baseline Q8 de referencia | Scoring ultrac compacto |

Frente a alternativas de la misma categoria en otros formatos (por ejemplo, los mismos modelos servidos en GGUF con llama.cpp o en runtime nativo con NDK), la informacion disponible no incluye comparativas de rendimiento ni de calidad; los unicos datos cruzados son la comparativa interna de la tabla anterior. Los modelos upstream concretos (Gemma 3 270M, Vela 3.1 Pico, Crivo, LFM2.5 350M) no tienen aqui contexto, licencia ni benchmarks detallados, por lo que no se ofrece comparativa adicional.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la informacion proporcionada no describe evaluaciones de sesgo ni de seguridad.
- Riesgo de alucinacion: los modelos generativos de 150-350 M de parametros tienen capacidad limitada de verificacion factual; no hay evaluaciones publicadas en esta ficha.
- Limitaciones de contexto e idioma: ni la longitud de contexto ni los idiomas soportados estan declarados. No asumas cobertura multilingue ni ventanas largas sin verificar los modelos upstream.
- Licencia: Apache-2.0 en el repositorio, pero la model card remite explicitamente a "upstream model licenses" y a la licencia de `bvolpato/kevala`. Un uso comercial puede estar sujeto a terminos adicionales de Gemma 3 u otros modelos upstream; verifica cada licencia antes de produccion.
- Formato propietario: `.kevala` v1 solo es utilizable con el runtime Kevala/WASM; no hay convertidor documentado a GGUF ni soporte en servidores de inferencia estandar.
- Dependencia de runtime: el rendimiento depende de `relaxed-simd`; sin ese soporte se cae a `simd128`, con una penalizacion de 1,93x en decode E2E y 2,01x en matvec. Sin `crossOriginIsolated: true` no hay multihilo `SharedArrayBuffer`.
- Los benchmarks publicados son de un solo dispositivo (Android 15 WebView, 8 nucleos, 1 hilo); no hay datos de escritorio, iOS ni otros SoC.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un proyecto recien creado, sin validacion de la comunidad.
- Los manifiestos y `SHA256SUMS.txt` son la unica garantia de integridad; verifica los hashes antes de servir los ficheros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ankitsamaddar/kevala-wasm-packs
- Runtime WASM del autor: https://github.com/ankitsamaddar/kevala-wasm (rama `custom/offline-wasm`)
- Runtime upstream: https://github.com/bvolpato/kevala
