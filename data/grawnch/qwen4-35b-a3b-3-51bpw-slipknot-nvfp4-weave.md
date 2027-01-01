# Grawnch/Qwen4-35B-A3B-3.51bpw-SlipKnot-NVFP4-Weave

## Resumen

Qwen4-35B-A3B-3.51bpw-SlipKnot-NVFP4-Weave es una cuantizacion especializada del modelo base Qwen/Qwen4-35B-A3B (56.820 millones de parametros totales en arquitectura MoE), publicada por el usuario Grawnch bajo el runtime propio `wv_runtime`. Su objetivo es reducir el uso de VRAM y aumentar la velocidad de decodificacion mediante una columna vertebral en NVFP4 (E2M1 con escalas de bloque FP8) combinada con cuantizacion QTIP-V3 Dual-Slab de 3.51 bits por peso (bpw) en los expertos enrutados del MoE.

La ficha tecnica incorpora dos innovaciones propietarias: un mecanismo "SlipKnot" elastico con una compuerta aprendida (Learned Cinch Gate) de 160 KB que permite degradar selectivamente el Slab-B de los expertos para ajustar el consumo de VRAM, y un drafter especulativo DFlash2 SWZ4 incluido en el repositorio. El modelo mantiene el pipeline image-text-to-text del original (torre de vision incluida) y se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en que ofrece inferencia de un MoE de ~57B parametros en GPUs de 8, 12 y 16 GB mediante presupuestos de VRAM configurables (`--vram-budget-gb`), algo inusual para este tamano, a cambio de una penalizacion medible de fidelidad (KLD de 0.10 frente al modelo sin cuantizar adicional).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (torre de vision + proyecciones GDN, QSA y expertos compartidos/enrutados) |
| Parametros totales | 56.820 millones (modelo base Qwen4-35B-A3B) |
| Parametros activos | ~3.000 millones (denotado "A3B") |
| Longitud de contexto | Hasta 32.768 tokens en la matriz de rendimiento verificada (`--max-seq 32768`); contexto maximo del base no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1 + escalas FP8) en columna densa; QTIP-V3 Dual-Slab 3.51 bpw (1.51 + 2.00) en expertos enrutados; SWZ8 en `lm_head` y torre de vision; SWZ4 en drafter DFlash2 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario del runtime `wv_runtime` (libreria `custom`); tamano de repo 29.9 GB |

## Arquitectura y entrenamiento

El modelo no es un entrenamiento nuevo, sino una cuantizacion post-entrenamiento del Qwen4-35B-A3B original. Sobre la arquitectura base (MoE multimodal con proyecciones GDN, QSA y expertos compartidos), Grawnch aplica un esquema hibrido de precision: las proyecciones densas (GDN, QSA y expertos compartidos) se almacenan en NVFP4 con escalas de bloque FP8, aprovechando las instrucciones nativas BF16xFP4 de 2 PRMT de las GPU Blackwell (sm120); los expertos enrutados se cuantizan a 3.51 bpw efectivos mediante QTIP-V3 Dual-Slab (Slab A a 1.51 bpw y Slab B a 2.00 bpw, sin escalas adicionales), y tanto `lm_head` como la torre de vision usan SWZ8, con una LUT `ple_amax_lut4` mapeada en memoria sin copia.

La innovacion clave es la capa SlipKnot: una compuerta aprendida de 40 capas y 160 KB que decide, por token, si cargar el Slab-B de los expertos enrutados o saltarlo, reduciendo el ancho de banda y la VRAM ocupada con un umbral `tau` ajustable. El autor reporta que a igual tasa de carga de Slab-B (29.2% frente a 29.0% estatica) la compuerta aprendida mejora la KLD global de 0.18274 a 0.17499. El repositorio incluye ademas un drafter especulativo DFlash2 SWZ4 para decodificacion especulativa. No se detalla el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset ni etapas de RLHF o DPO).

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text) con la torre de vision integrada.
- Razonamiento multi-paso y cadena de pensamiento heredados del modelo base (no se documenta si la cuantizacion preserva el modo thinking del original).
- Capacidades de codigo y matematicas segun el modelo Qwen4-35B-A3B original; no se aportan evaluaciones especificas de la cuantizacion.
- Decodificacion especulativa nativa con drafter DFlash2 SWZ4 incluido (factor de aceptacion medio de 2.797 frente a la decodificacion sin especulacion).
- Modo "Cinch Gate" elastico que permite ajustar dinamicamente la precision de los expertos enrutados por token.
- Ajuste de presupuesto de VRAM en carga mediante `--vram-budget-gb 8|12|16|24`.
- Aceleracion en GPU Blackwell (sm120) mediante instrucciones BF16xFP4.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un MoE de ~57B parametros en GPUs de consumo de 16 GB: con `--vram-budget-gb 16` el modelo se sirve en 15.88 GiB con 182.2 tok/s de decodificacion, habilitando asistencia conversacional local en equipos de gama entusiasta.
- Inferencia local en GPUs de 8 GB: con `--vram-budget-gb 8` (7.79 GiB, 102.6 tok/s, hasta 126.5 tok/s con `--turbo-offload`) se puede ejecutar un modelo de este tamano en portatiles con GPU dedicada, aceptando una KLD de 0.135-0.175 segun la tasa de Slab-B.
- Servicio de alto throughput en Blackwell: en `full_default` con DFlash2 el modelo alcanza 374.7 tok/s y 23.341 tok/s de prefill a 4K (1.501 ms/round), adecuado para endpoints de chat o generacion masiva en una sola GPU RTX PRO 6000.
- Analisis de imagenes con descripcion y preguntas abiertas: el pipeline image-text-to-text permite clasificar, describir y hacer preguntas sobre imagenes en entornos con presupuesto de VRAM reducido, aprovechando la torre de vision en SWZ8.
- Prototipado e investigacion con modelos MoE granddes en estacion local: la combinacion de cuantizacion NVFP4 + SlipKnot permite experimentar con un MoE de 57B sin acceder a un cluster de A100/H100, a cambio de evaluar la degradacion de calidad con la metrica KLD publicada.
- Evaluacion de decodificacion especulativa: el drafter DFlash2 SWZ4 incluido sirve como banco de pruebas para medir ganancias de especulacion (aceptacion media 2.797) sin entrenamiento adicional.
- Razonamiento multimodal de contexto largo: la ventana verificada de 32.768 tokens permite tareas de analisis de documentos e imagenes con historiales extensos dentro de un presupuesto de 21.71 GiB en la configuracion `cap24`.

## Benchmarks y rendimiento

El autor publica una evaluacion de fidelidad (KLD) sobre un conjunto ciego de 10 dominios y una matriz de velocidad/VRAM en una RTX PRO 6000 Blackwell con `wv_runtime >= v2.0.1`.

| Modo de operacion | Tasa Slab-B | ALL-10 KLD | Core-4 KLD | OOD-6 KLD | ALL-10 p95 |
|---|---:|---:|---:|---:|---:|
| Full 3.51 bpw (tau = 0.0) | 100.0% | 0.10313 | 0.09758 | 0.11146 | 0.4260 |
| Light Cinch (tau = 0.3827) | 78.1% | 0.11538 | 0.10832 | 0.12598 | 0.4794 |
| Static Cinch (tau = 0.7383) | 29.0% | 0.18274 | 0.16609 | 0.20770 | 0.7783 |
| Learned Cinch Gate (delta_b = +0.25) | 29.2% | 0.17499 | 0.1610 | 0.19527 | 0.7361 |
| Learned Cinch Gate (delta_b = +1.00) | 49.9% | 0.13875 | 0.12939 | 0.15278 | 0.5838 |
| Slab A only (1.51 bpw, tau = 1.01) | 0.0% | 0.37055 | 0.33430 | 0.42494 | 1.5627 |

| Perfil | VRAM pico | Decodificacion (media 5 dominios) | Prefill 4K | ms/round | Aceptacion media |
|---|---:|---:|---:|---:|---:|
| full_default (DFlash2) | 34.74 GiB | 374.7 tok/s | 23.341 tok/s | 7.42 | 2.797 |
| full_nospec (M=1) | 33.36 GiB | 267.4 tok/s | 23.418 tok/s | 3.74 | 1.000 |
| cap24 | 21.71 GiB | 372.5 tok/s | 20.603 tok/s | 7.46 | 2.797 |
| cap16 | 15.88 GiB | 182.2 tok/s | 7.030 tok/s | 15.80 | 2.851 |
| cap12 | 12.05 GiB | 138.6 tok/s | 4.987 tok/s | 20.79 | 2.851 |
| cap8 | 7.79 GiB | 102.6 tok/s | 1.118 tok/s | 9.75 | 1.000 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor indica que la variante SWZ8 (`Qwen4-35B-A3B-3.51bpw-Weave`) alcanza ALL-10 KLD = 0.07146 frente a 0.10313 de esta variante NVFP4.

## Requisitos de hardware

- VRAM estimada: entre 7.79 GiB (cap8) y 34.74 GiB (full_default) segun el perfil; el ajuste se hace con `--vram-budget-gb` (8, 12, 16, 24) y la carga del Slab-B con `--slipknot-elastic auto`.
- GPU recomendadas: RTX PRO 6000 Blackwell (matriz verificada, sm120); en principio cualquier GPU Blackwell sm120 se beneficia de las instrucciones BF16xFP4.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB y 12 GB con los perfiles cap8 y cap12, y en 16 GB con cap16. No hay datos verificados de consumo en GeForce RTX 4090 (memoria insuficiente para full_default, probablemente viables cap24 y cap16 sin medicion publicada).
- Opciones de despliegue: exclusivamente `wv-serve` del runtime `wv_runtime >= v2.0.1` (libreria `custom`); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados (RTX PRO 6000 Blackwell): 267.4 tok/s en M=1 sin especulacion (3.74 ms/token), 374.7 tok/s con DFlash2 (7.42 ms/round), 23.341 tok/s de prefill a 4K; en cap8 se degrada a 102.6 tok/s y 1.118 tok/s de prefill.
- El autor recomienda el modelo base SWZ8 si se dispone de 24 GB o mas y se prioriza fidelidad (KLD 0.07146 frente a 0.10313).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-3.51bpw-SlipKnot-NVFP4-Weave (este) | 56.82B (3B activos) | 32.768 verificado | ALL-10 KLD 0.10313; 267.4 tok/s M=1 | Apache 2.0 | Hugging Face, runtime `wv_runtime` |
| Qwen4-35B-A3B-3.51bpw-Weave (SWZ8) | 56.82B (3B activos) | no disponible | ALL-10 KLD 0.07146; 254.3 tok/s M=1 segun -5.2% | Apache 2.0 | Hugging Face, runtime `wv_runtime` |
| Qwen/Qwen4-35B-A3B (base) | 56.82B (3B activos) | no disponible | referencia sin cuantizar | Apache 2.0 | Hugging Face |

No hay datos publicados en la informacion proporcionada sobre modelos equivalentes de terceros.

## Limitaciones y advertencias

- La cuantizacion NVFP4 conduce a una degradacion medible de fidelidad: ALL-10 KLD 0.10313 (NVFP4) frente a 0.07146 (SWZ8), y hasta 0.37055 en modo Slab-A solo.
- El modelo depende de un runtime propietario (`wv_runtime`, libreria `custom`); no es exportable a GGUF ni a ecosistemas estandar como vLLM, llama.cpp u Ollama.
- La aceleracion BF16xFP4 esta orientada a GPU Blackwell (sm120); en arquitecturas anteriores el rendimiento y la VRAM medidos no aplican.
- El contexto verificado se limita a 32.768 tokens; el contexto real maximo del modelo base no esta documentado.
- Los idiomas soportados y los sesgos preentrenamiento del base no se describen; las evaluaciones publicadas son solo de KLD, no de tareas, por lo que el impacto de la cuantizacion en razonamiento, codigo o vision es desconocido.
- El repositorio tiene una actividad muy baja (30 descargas, 1 like) y es reciente (29/12/2026), sin validacion independiente.
- La licencia Apache 2.0 permite uso comercial, pero el runtime `wv_runtime` y el formato propietario pueden imponer condiciones adicionales no documentadas en la model card.
- No hay informacion sobre tool calling, function calling ni comportamiento de agentes; no presuponerlos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-3.51bpw-SlipKnot-NVFP4-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante SWZ8 de referencia: https://huggingface.co/Grawnch/Qwen4-35B-A3B-3.51bpw-Weave
- Binarios y requisitos del runtime: https://huggingface.co/Grawnch/wv-runtime-binaries/resolve/main/requirements.txt
