# ciruai/Muse-Glimmer-1.5-30B-Ciru-CROWN

## Resumen

Muse Glimmer 1.5 30B · Ciru CROWN es una redistribución cuantizada y multimodal del modelo base `meta-models/Muse-Glimmer-1.5-30B`, junto con su variante asistente `meta-models/Muse-Glimmer-1.5-30B-assistant`, publicada por el usuario `ciruai` bajo licencia Apache 2.0. El repo empaqueta el modelo para su ejecución en hardware AMD Strix Halo (`gfx1151`, Ryzen AI Max+ 395 / Radeon 8060S) mediante un motor propio en C++20/HIP denominado `muse15-halo` v2.2.

La parte de texto mantiene la arquitectura densa de 52 capas del modelo base (`H=6656`, `I=19968`, 32 cabezas de consulta y 2 de clave/valor), pero las 52 capas y el `lm_head` se han cuantizado en formato `G7U_Fscale` de 7,25 bits con rotación Hadamard `H_256` y calibración Col-GPTQ/LDLQ sobre 183.000 tokens. Los embeddings se conservan en BF16 exacto, el codificador de visión de 50 capas se mantiene en BF16 (3,58 GiB) y la caché KV es F16 paginada con soporte de hasta 1M de contexto nativo.

La relevancia de esta release radica en su perfil de compromiso entre fidelidad y rendimiento: según los datos del autor, logra 0,0040 de divergencia KL y un 99,01% de Top-1 frente a BF16 en ocho dominios, mientras alcanza 30,55 tok/s en decodificación voraz con decodificación especulativa DFlash-2 y 548 tok/s de prefill a 4K sobre una única máquina Strix Halo de 128 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + visión), 52 capas, `H=6656`, `I=19968`, 32Q/2KV |
| Parametros totales | 30B (según nombre del modelo; desglose exacto no disponible) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | Hasta 1M tokens nativo (caché KV F16 paginada) |
| Tipos de cuantizacion | `G7U_Fscale` a 7,25 bpw con rotación Hadamard `H_256`; calibración Col-GPTQ/LDLQ sobre 183K tokens; embeddings y codificador de visión en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos cuantizados propios (`G7U_Fscale`) para el motor `muse15-halo`; repo de 33,0 GB; GGUF no disponible en este repo |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de texto densa de 52 capas de `Muse-Glimmer-1.5-30B`, con dimensión de modelo 6656, dimensión intermedia 19968 y configuración de atención 32Q/2KV (GQA con 32 cabezas de consulta y 2 de clave/valor). La cuantización aplicada en esta release es un esquema propio de 7,25 bits por peso (`G7U_Fscale`) con rotación ortogonal Hadamard de tamaño 256 antes de cuantizar, lo que reduce el error de redondeo. La calibración combinada de GPTQ en columnas y LDLQ emplea 183.000 tokens de varios dominios. El codificador de visión, de 50 capas, permanece en BF16 sin pérdida y se carga de forma diferida (lazy load), ocupando 3,58 GiB.

Junto al modelo se distribuye un borrador especulativo DFlash-2 basado en Coupled Gumbel-Max, descrito como sin pérdida (0-ULP) y capturado de extremo a extremo en `hipGraph`. No se dispone de información sobre el procedimiento de entrenamiento del modelo base (número total de tokens, composición del dataset, fases de RLHF/DPO ni ajuste de instrucciones), más allá de que existe una variante `assistant` publicada por el autor original.

## Capacidades

- Generación de texto conversacional en pipeline `image-text-to-text`.
- Comprensión de imágenes mediante el codificador de visión de 50 capas en BF16.
- Procesamiento de contexto largo de hasta 1M tokens nativo (validado por el autor con prueba passkey needle hasta 131K, 9/9 aciertos).
- Decodificación especulativa integrada DFlash-2 con Coupled Gumbel-Max, con ganancias declaradas de 3,38× (voraz) y 3,24× (muestreo) sobre autorregresión simple `B=1`.
- Generación de código (el autor reporta 163/164 en HumanEvalSweep con `c=16`, primera muestra).
- Planificación de llamadas a herramientas (`tool_plan` aparece como dominio evaluado).
- Razonamiento matemático (dominio `math` evaluado, 68,7 tok/s voraz).
- Ejecución por lotes (`B=16`, 136,5 tok/s agregados).
- No se documentan capacidades de audio, ni modo de razonamiento extendido con etiquetas think, ni soporte de function calling en sentido estricto más allá de la etiqueta de dominio `tool_plan`.

## Casos de uso

- Inferencia local en equipos con APU AMD Strix Halo: el paquete está optimizado específicamente para `gfx1151` con el motor `muse15-halo`, por lo que desplegar este modelo en una Ryzen AI Max+ 395 con 128 GB de memoria unificada evita la dependencia de GPUs NVIDIA dedicadas.
- Análisis de documentos largos con imágenes: la combinación de 1M de contexto y codificador de visión permite procesar informes extensos acompañados de figuras o capturas sin trocear el contenido.
- Generación de código en flujo interactivo: la combinación de 30,55 tok/s voraz y un 99,4% en HumanEvalSweep lo hace viable para autocompletado y refactorización en entornos locales con baja latencia.
- Agentes con planificación de herramientas: el dominio `tool_plan` está evaluado de forma específica (28,1 tok/s voraz), lo que sugiere un uso orientado a orquestación de pasos y llamadas a API.
- Evaluación y benchmarking de cuantizaciones: la publicación incluye métricas de KL, Top-1 y PPL frente a BF16 en ocho dominios, lo que convierte este repo en una referencia reproducible para comparar esquemas de cuantización de 4 y 7 bits.
- Servicio de chat por lotes en un solo nodo: 136,5 tok/s agregados con `B=16` permiten atender varios usuarios concurrentes en una única máquina de gama APU.
- Investigación sobre decodificación especulativa: al incluir un borrador DFlash-2 con métricas por dominio y tasas de aceptación (`tok/rd`), es útil para estudiar el equilibrio entre velocidad, temperatura de muestreo y calidad.

## Benchmarks y rendimiento

Los resultados provienen únicamente de las mediciones publicadas por el autor en la model card, ejecutadas sobre un único nodo Strix Halo de 128 GB con `muse15-halo` v2.2. No hay datos publicados de benchmarks estándar tipo MMLU, GSM8K o HumanEval completos más allá del HumanEvalSweep reportado.

| Metrica (vs BF16 o vs alternativas) | Ciru CROWN (este repo) | Ciru MASTERCLASS | llama.cpp ROCm 17 GB (4-bit GGUF) |
|---|---|---|---|
| Peso en disco / GPU | 27,16 / 27,80 GiB | 17,87 / 18,51 GiB | no disponible |
| Divergencia KL (8 dominios, 1216 filas) | 0,004026 (mediana 0,000091) | 0,048371 (W4A8) / 0,125946 (W4A4) | no disponible |
| Top-1 (8 dominios) | 99,01% (+0,06% PPL) | 92,35% (W4A8) / 86,76% (W4A4) | no disponible |
| DFlash-2 T=0 voraz (4 dominios) | 30,55 tok/s (3,95 tok/rd, 3,38× AR) | 44,58 tok/s (3,98 tok/rd) | no comparable |
| DFlash-2 T=1 muestreo | 29,27 tok/s (3,83 tok/rd) | 39,89 tok/s (3,62 tok/rd) | no comparable |
| Prefill 4K sin caché (PP4096) | 548,0 tok/s | 552,0 (W4A8) / 792,9 (W4A4) | 417,2 tok/s |
| Decodificación `B=1` plana | 110,8 ms (9,02 t/s) | 74,0 ms (13,51 t/s) | no disponible |
| Decodificación `B=16` | 136,5 tok/s agregados | 199,1 tok/s agregados | no disponible |
| HumanEvalSweep (c=16, primera muestra) | 163/164 (99,4%) | 163/164 (W4A8) / 164/164 (W4A4) | no disponible |
| Passkey Needle (8K/32K/131K) | 9/9 (100%) | 9/9 (100%) | no disponible |

| Dominio (DFlash-2, 160 tok/prompt) | T=0 voraz (tok/rd · tok/s) | T=1 muestreo (tok/rd · tok/s) |
|---|---|---|
| `code` | 2,76 · 21,3 | 2,86 · 21,8 |
| `math` | 8,89 · 68,7 | 6,67 · 50,9 |
| `tool_plan` | 3,64 · 28,1 | 3,64 · 27,8 |
| `prose` | 3,81 · 29,5 | 3,72 · 28,4 |

## Requisitos de hardware

- VRAM/unificada estimada: 27,16 GiB en disco y 27,80 GiB cargados en GPU para texto y borrador DFlash-2; más 3,58 GiB en carga diferida para el codificador de visión en BF16. Total práctico de alrededor de 31,4 GiB durante inferencia multimodal.
- GPU probada: AMD Strix Halo (`gfx1151`, Ryzen AI Max+ 395 / Radeon 8060S) con 128 GB de memoria unificada, en los nodos de referencia «Sozo» y «Ciru».
- Cabe en GPU de consumo: sí, en APUs Strix Halo con 64 GB o más de memoria unificada. No hay datos sobre ejecución en RTX 4090 (24 GB) porque el total supera esa cifra; la variante Ciru MASTERCLASS (18,51 GiB) sí encajaría.
- Opciones de despliegue: el flujo oficial es el motor propio `muse15-halo` v2.2 en C++20/HIP sobre ROCm/HIP; `llama.cpp` ROCm se usa en la publicación únicamente como línea base con un GGUF del modelo anterior, no con este paquete `G7U_Fscale`. No se documenta soporte de vLLM, TGI ni Ollama.
- Latencia y throughput estimados: con `B=1` plano, 111,0 ms por token y 217 GB/s de ancho de banda efectivo (94,3% del techo del kernel); con DFlash-2, 30,55 tok/s voraz en cuatro dominios y hasta 68,7 tok/s en matemáticas; prefill a 4K de 548 tok/s; por lotes `B=16`, 136,5 tok/s agregados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Peso de inferencia | Licencia | Rendimiento declarado | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B · Ciru CROWN (este repo) | 30B denso | 1M nativo | 27,80 GiB (texto) + 3,58 GiB (visión) | Apache 2.0 | 30,55 tok/s DFlash-2 voraz; 99,01% Top-1 vs BF16 | Hugging Face, motor `muse15-halo` |
| Muse Glimmer 1.5 30B · Ciru MASTERCLASS | 30B denso | 1M nativo | 17,87 GiB en disco / 18,51 GiB en GPU | Apache 2.0 | 44,58 tok/s voraz; 92,35% Top-1 (W4A8) | Hugging Face |
| Muse Glimmer 1.5 30B (base `meta-models`) | 30B denso | 1M (heredado) | BF16, mucho mayor que la versión cuantizada | Apache 2.0 (según este repo) | Línea base de calidad; no es un paquete optimizado para Strix Halo | Hugging Face |
| `muse-glimmer-30B-kquant-17gb.gguf` sobre `llama.cpp` ROCm | 30B denso, 4 bits | no disponible | alrededor de 17 GB | no disponible | 417,2 tok/s en prefill 4K | GGUF para llama.cpp |

No se dispone de comparaciones con modelos de otros fabricantes del mismo rango (30B multimodal) ni de resultados de benchmarks estándar de terceros para este repo.

## Limitaciones y advertencias

- Los datos de calidad y rendimiento proceden exclusivamente del autor del repo y de un único entorno de hardware (AMD Strix Halo de 128 GB). No hay reproducciones independientes.
- El paquete no es un formato estándar: requiere el motor `muse15-halo` v2.2 con kernels HIP específicos para `gfx1151`. No se documenta compatibilidad con vLLM, TGI, Ollama ni llama.cpp para estos pesos.
- La licencia declarada es Apache 2.0, pero el repo deriva de `meta-models/Muse-Glimmer-1.5-30B`, cuyo detalle de licencia original no se muestra en la información disponible; conviene verificar el `NOTICE.md` del repo antes de uso comercial.
- Los idiomas soportados no están documentados, por lo que no es posible garantizar calidad en castellano ni en otros idiomas distintos del inglés sin evaluación propia.
- No se publican tarjetas de modelo para el modelo base que describan sesgos conocidos; se presume el riesgo habitual de alucinación en modelos de 30B y no hay evaluaciones de robustez adversaria en la información disponible.
- La decodificación especulativa DFlash-2 se presenta como sin pérdida en calidad (0-ULP), pero las pruebas de aceptación se miden solo en cuatro dominios y con prompts de 160 tokens, lo que puede no extrapolarse a todos los flujos.
- El contexto nativo de 1M está respaldado por pruebas passkey hasta 131K; no hay datos de calidad a 1M completo.
- El repo ocupa 33,0 GB en disco, lo que exige almacenamiento considerable y memoria unificada abundante en la plataforma objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ciruai/Muse-Glimmer-1.5-30B-Ciru-CROWN
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base asistente: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Variante MASTERCLASS: https://huggingface.co/ciruai/Muse-Glimmer-1.5-30B-Ciru-MASTERCLASS
- Guía del motor y CLI: engine/README.md (en el repositorio)
- Demos interactivas: https://llm.ciru.ai/pixeltest/enhanced-pagoda/
- Receipts de benchmarks: benchmarks/ (en el repositorio)
- Sumas de verificación: SHA256SUMS (en el repositorio)
- Créditos y licencias: NOTICE.md (en el repositorio)
