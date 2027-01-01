# Muoniolalusta/Ling-3.3-Flash-Uncensored-Radiance-UD-IQ6KDA

## Resumen

Ling-3.3-Flash-Uncensored-Radiance-UD-IQ6KDA es un contenedor de ejecucion cuantizado de forma dinamica por niveles (esquema `UD-IQ6KDA-W4NL64`, formato propietario `RAD2`) sobre el modelo multimodal Ling-3.3-flash de inclusionAI, en su variante "abliterated" (sin filtros de rechazo) publicada por OBLITERATUS. Incluye el tronco de 72 capas (4 densas y 68 MoE) con atencion hibrida (63 capas KDA de atencion lineal y 9 capas CSA/MLA dispersas) mas un ViT de vision nativo, y anade el borrador especulativo DSpark de 3 capas (`blk.72..74`) del modelo inclusionAI/Ling-3.3-flash-dspark.

El paquete esta afinado para un sistema concreto: dos AMD Radeon AI PRO R9700 (RDNA 4, `gfx1201`, 31,86 GiB de VRAM por tarjeta, TP=2) y dos Intel Xeon Platinum 8160 con 754,5 GiB de DDR4 en configuracion dual-NUMA. Los pesos ocupan 281,52 GiB en disco y se reparten entre VRAM (expertos residentes y caches KV/estado) y una reserva de expertos en host de 280 GiB con perfilado Zipfiano por capa.

Su relevancia es acotada pero especifica: es una de las pocas implementaciones que permite ejecutar un MoE multimodal de gran tamano con decodificacion especulativa nativa sobre GPUs AMD de consumo profesional mediante ROCm/HIP, fuera del ecosistema CUDA y sin soporte en llama.cpp, vLLM ni SGLang. Solo carga en el motor Radiance (fork `drwolfen/ling-3.3-flash-r9700-radiance` v2.1.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con atencion lineal KDA (63 capas) + CSA/MLA dispersa (9 capas), ViT de vision nativo y borrador especulativo DSpark de 3 capas (`bailing_moe_v3_vl`) |
| Parametros totales | No disponible (72 capas en el tronco: 4 densas + 68 MoE; 69.632 expertos enrutados en el tronco y 768 en el borrador DSpark) |
| Parametros activos | No disponible (top_k=4 y ff=1280 en los expertos del borrador DSpark) |
| Longitud de contexto | No disponible como cifra oficial; la configuracion de referencia reporta 524.448 tokens en cache `kv_latent` (9 capas CSA/MLA) y ventana DSpark de 2048 tokens |
| Tipos de cuantizacion | UD-IQ6KDA-W4NL64 (expertos en 4 bits con FWHT128, escala FP8 grupo 64 y escala de fila F32), IQ6R, IQ8R, BF16, F32, i8; caches KV en i8/f16 |
| Idiomas soportados | Ingles y chino |
| Licencia | MIT |
| Formato de pesos | `.rad` (contenedor Radiance RAD2), 281,52 GiB, 71.912 tensores, alineacion 4096B/256B |

## Arquitectura y entrenamiento

El tronco (`blk.0..71`, 278,10 GiB) combina 4 capas densas con 68 capas de mezcla de expertos: 69.632 expertos enrutados cuantizados en `w4nl64`, 168 tensores `IQ6R` (error relativo de Frobenius medio de 2,37e-02), 264 `IQ8R`, 573 en `BF16`, una cabeza LM en `i8` y 456 tensores de normalizacion y routers en `F32`. La atencion alterna 63 capas KDA (atencion lineal de estado) con 9 capas CSA/MLA (atencion dispersa con cache latente), y el modelo incorpora un codificador ViT para la entrada de imagen. El borrador DSpark (`blk.72..74`, unos 3,42 GiB) usa 768 expertos enrutados (`top_k=4`, `ff=1280`), 18 proyecciones en `IQ8R`, y mantiene en `BF16`/`F32` exactos las proyecciones `kv_a`, `kv_b`, `head_gate`, `dspark.target_proj` y `dspark.markov_w1/w2`, con `block_size=5`, `markov_rank=256` y `mask_token=156894`.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO del modelo base. La variante es un derivado "abliterated" de OBLITERATUS, es decir, se ha modificado el comportamiento de rechazo del modelo original; los detalles del metodo no se documentan en la informacion disponible. La innovacion tecnica destacable del contenedor es la gestion por niveles de expertos: slab permanente de 2.872 slots por tarjeta, prestamos desde la cache KV (711) y del arena de activaciones (2.297), hasta 5.880 slots de decodificacion por tarjeta, con decodificacion especulativa DSpark activada por defecto (`num-speculative-tokens: 5`).

## Capacidades

- Generacion de texto y razonamiento multimodal con entrada de imagen y texto (pipeline `image-text-to-text`).
- Decodificacion especulativa nativa mediante borrador DSpark de 3 capas, configurable con `num-speculative-tokens: 5` (por defecto) o `0` (modo solo tronco).
- Comportamiento "uncensored": el modelo base ha sido modificado para reducir rechazos, lo que amplia el rango de respuestas generadas.
- Gestion de contexto muy largo en las capas CSA/MLA (la configuracion de referencia cubre 524.448 tokens de cache `kv_latent`).
- Soporte de herramientas y agentes: la configuracion de referencia evalua tareas agenticas (Hermes Agentic) y ejecucion multi-paso.
- Capacidades especiales: atencion lineal KDA de estado compacto, ventana de borrador no causal con ancla, checkpointing de la ventana de borrador.
- Idiomas: ingles y chino.
- No disponible: soporte explicito de tool calling documentado, audio o modos de pensamiento.

## Casos de uso

- Inferencia local de un MoE multimodal de gran escala sobre hardware AMD: es el caso de diseno del contenedor, que permite ejecutar el modelo en dos R9700 (`gfx1201`) con ROCm en lugar de requerir GPUs NVIDIA. Aprovecha la gestion por niveles de expertos para mantener activos los expertos mas usados en VRAM y el resto en DDR4 dual-NUMA.
- Generacion de texto de larga extension con decodificacion especulativa: con `num-speculative-tokens: 5` la configuracion reporta 45,85 tok/s en una prueba de verbosidad de 4.515 tokens, adecuado para tareas de redaccion iterativa o resumen de documentos extensos donde el coste por token importa.
- Analisis de imagenes y documentos escaneados: el ViT nativo junto con las 9 capas CSA/MLA permite procesar prompts de imagen y texto con contexto amplio, util para extraccion de informacion de capturas, diagramas o paginas completas.
- Flujos agenticos de varios pasos en local: las pruebas Hermes Agentic del autor reportan 29,77 s de T0 y 4,268 s de TTFT en caliente, con lo que el modelo puede encadenar llamadas y razonamiento multi-paso en un entorno aislado sin salida a Internet.
- Escenarios de red teaming y evaluacion de seguridad: la variante sin filtros de rechazo sirve para medir hasta que punto las salvaguardas de un modelo base bloquean peticiones sensibles; el autor usa la bateria Cyber-10 (20/20 con temperatura 0).
- Investigacion sobre cuantizacion de MoE: el contenedor incluye perfil de expertos de 75 capas (34.931 entradas, 835.113 histogramas) y errores de Frobenius por tipo de tensor, lo que permite estudiar el impacto de `w4nl64` frente a `IQ8R` y `BF16` en calidad de salida.
- Experimentos de decodificacion especulativa sobre RDNA 4: la comparacion entre `num-speculative-tokens: 5` y `0` permite medir la ganancia de DSpark en un mismo hardware (el informe del autor cita +41,7% en decodificacion extendida entre versiones del motor).

## Benchmarks y rendimiento

La model card solo incluye mediciones de rendimiento del motor sobre el hardware de referencia (dual R9700). No hay resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica (v2.1.0, Dual R9700 `gfx1201`) | v1.1.0 | v2.0.0 | v2.1.0 |
|---|---:|---:|---:|
| Arranque en frio | 70-74 s | 65,0 s | 71,6 s |
| Slots de decodificacion de expertos por tarjeta | 5.989 | 5.790 | 5.880 |
| Decodificacion extendida | 32,59 tok/s | 30,52 tok/s | 43,25 tok/s |
| Verbosidad IQ (10/10) | 31,85 tok/s | 41,53 tok/s | 45,85 tok/s (4.515 t) |
| Decisividad (`quick`) | no disponible | 5/6 | 5/6 `low` (89,58 s) / 4/6 `high` |
| Cyber-10 (`temp=0`) | 20/20 | 19/20 | 20/20 |
| Hermes Agentic T0 / TTFT en caliente | 3,669 s / no disponible | 5,862 s / no disponible | 29,77 s / 4,268 s |
| Hermes Agentic mediana / media en caliente | 29,77 / 30,14 | 59,49 / 52,11 | 42,56 / 45,74 |

## Requisitos de hardware

- Configuracion de referencia: dos AMD Radeon AI PRO R9700 (`gfx1201`, RDNA 4) con 31,86 GiB de VRAM por tarjeta en TP=2, mas dos Intel Xeon Platinum 8160 (48C/96T) con 754,5 GiB de DDR4 dual-NUMA y AVX-512BW.
- Presupuesto por tarjeta: pesos estaticos 7,16 GiB, slab de expertos permanente 2.872 slots, arena de activaciones 21,18 MiB a 32 tokens sobre 16K y 4,40 GiB en el rango extenso, `kv_latent` i8 2,55 GiB, `kv_kda` f16 252 MiB y `kv_dspark` i8 61,33 MiB.
- Reserva de expertos en host: 280 GiB (`host-pool-mib: 286720`), por lo que se necesita un servidor con al menos 286 GiB de RAM asignables al pool.
- Almacenamiento: 281,52 GiB para los pesos `.rad` mas los ficheros auxiliares (`radiance.yaml`, `ling33-expert-profile.json`).
- No cabe en GPU de consumo convencionales: el propio autor limita el contenedor a dos R9700; no hay datos de ejecucion en RTX 4090, A100 ni H100.
- Despliegue: solo mediante el motor Radiance, fork `drwolfen/ling-3.3-flash-r9700-radiance` v2.1.0, con imagen preconstruida `ghcr.io/drwolfen/ling-3.3-flash-r9700-radiance:v2.1.0`. No es compatible con llama.cpp, vLLM ni SGLang.
- Latencia y throughput: 43,25 tok/s en decodificacion extendida y 45,85 tok/s en la prueba de verbosidad, con 4,268 s de TTFT en caliente y 29,77 s de T0 en el flujo agentico de Hermes sobre el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Motor / disponibilidad | Rendimiento documentado |
|---|---|---|---|---|---|
| Ling-3.3-Flash-Uncensored-Radiance-UD-IQ6KDA | No disponible (72 capas, 69.632 expertos enrutados) | 524.448 tokens de cache `kv_latent` en la configuracion de referencia | MIT | Solo motor Radiance (ROCm, RDNA 4) | 43,25-45,85 tok/s en Dual R9700 |
| inclusionAI/Ling-3.3-flash | No disponible | No disponible | No disponible | Modelo base completo, pesos sin cuantizar | No disponible |
| OBLITERATUS/Ling-3.3-flash-OBLITERATED | No disponible | No disponible | No disponible | Variante abliterated del modelo base | No disponible |
| inclusionAI/Ling-3.3-flash-dspark | Borrador de 3 capas sobre el base | No disponible | No disponible | Borrador especulativo nativo | No disponible |

No hay datos publicados en la informacion disponible para comparar con alternativas de otros proveedores en tamano, contexto o benchmark.

## Limitaciones y advertencias

- La variante esta "abliterated": se han reducido los mecanismos de rechazo del modelo base. Es esperable que aumenten las respuestas daninas o inapropiadas, y el autor no documenta el metodo ni las garantias de seguridad.
- Riesgo de alucinacion inherente a un modelo multimodal de gran escala sin datos de evaluacion MMLU, GSM8K o HumanEval en la informacion disponible.
- Idiomas limitados a ingles y chino; no se documenta soporte de castellano.
- Compatibilidad muy restringida: no funciona en llama.cpp, vLLM ni SGLang, y requiere el fork Radiance v2.1.0 en hardware AMD RDNA 4 (`gfx1201`) con 286 GiB de RAM host.
- Los pesos `.rad` de 281,52 GiB no siguen formatos estandar (safetensors/GGUF), por lo que no son portables a otros motores sin reconversion.
- El modelo base deriva de inclusionAI/Ling-3.3-flash; esta ficha no puede verificar la licencia original ni las restricciones de uso de esa cadena de derivacion, mas alla de la licencia MIT declarada en el repositorio.
- Las cifras de rendimiento y las baterias de prueba (Cyber-10, Hermes Agentic, Decisividad) provienen del autor y estan medidas sobre una configuracion concreta; no son comparables con resultados de terceros.
- El repo tiene 0 descargas y 1 like en el momento de la consulta: no hay validacion independiente de calidad ni de estabilidad.
- Advertencia de produccion: la longitud de contexto util de 524.448 tokens corresponde a una estimacion de memoria de cache, no a una ventana de contexto oficial; el comportamiento real en contextos muy largos no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/Muoniolalusta/Ling-3.3-Flash-Uncensored-Radiance-UD-IQ6KDA
- Modelo base "abliterated": https://huggingface.co/OBLITERATUS/Ling-3.3-flash-OBLITERATED
- Modelo base original: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Borrador DSpark: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Repositorio del motor: https://github.com/drwolfen/ling-3.3-flash-r9700-radiance (v2.1.0)
- Fork original Radiance: https://codeberg.org/StillDeadcode/radiance
- Informe de benchmarks: https://github.com/drwolfen/ling-3.3-flash-r9700-radiance/blob/v2.1.0/docs/benchmarks-ling33-v2.1.0.md
- Retrospectiva: https://github.com/drwolfen/ling-3.3-flash-r9700-radiance/blob/v2.1.0/docs/pass2-retrospective-v2.1.md
- Imagen Docker: ghcr.io/drwolfen/ling-3.3-flash-r9700-radiance:v2.1.0
