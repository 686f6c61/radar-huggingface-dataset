# HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q1

## Resumen

NemoChonk-Flash-422B-A24B-Preview-DT-Q1 es una cuantizacion comunitaria de tipo MoE (mixture of experts) derivada de la version Native de un checkpoint de Mistral, publicada por el usuario HCHs bajo el motor de inferencia doit. El modelo original cuenta con 422B parametros totales y 24B activos por token, con 18,432 expertos FFN enrutados en la capa principal. Esta variante aplica una cuantizacion agresiva a 1 bit (Q1) sobre los pesos W1 y W2 de esos expertos, manteniendo intactos el core (atencion, routing, expertos compartidos, pesos MTP y tokenizador) y el modulo de vision, byte a byte identicos a la version Native.

El formato Q1 almacena un bit de signo por peso y un selector de vector de magnitudes de cuatro elementos, con IDs de 6 bits para W1 y 2 bits para W2, logrando 2,119 bits por peso incluyendo metadatos. Los tres archivos del repositorio suman 150,21 GB, una reduccion sustancial frente a la version Native. Es relevante ahora porque demuestra que es posible ejecutar un modelo de 422B parametros en hardware de consumo como una Radeon 8060S (RDNA 3.5), aunque con latencias muy altas y dependencia de trafico SSD.

La cuantizacion es experimental y lossy: no se realizo fine-tuning, y la model card advierte explicitamente de que no se ha establecido paridad de calidad general ni de contexto largo. Las pruebas de generacion cortas pasaron, pero los diagnosticos sinteticos muestran un 77,63% de acuerdo con Native y una KL media de 0,24296 nats.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer con MTP y vision encoder |
| Parametros totales | 422B |
| Parametros activos | 24B (A24B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q1 (1 bit + vector de magnitudes) con MXFP4 original en 512 expertos draft; KV cache BF16, FP8 E4M3FN y FP4 E2M1 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | `.dt` (formato propietario del motor doit); tres archivos: flash-core.dt, flash-experts.dt, flash-vision.dt |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con 18,432 expertos FFN enrutados en la capa principal. Esta cuantizacion solo recuantiza los pesos W1 y W2 de esos 18,432 expertos; el core (expertos compartidos, atencion, routing, pesos comunes MTP y tokenizador) y el vision encoder con su adaptador permanecen identicos a la version Native. Los 512 expertos MTP (multi-token prediction) conservan sus bytes MXFP4 originales. El formato Q1 almacena un bit de signo por peso y un selector de vector de magnitudes de cuatro elementos, con IDs de 6 bits para W1 y 2 bits para W2, y comprime las escalas E8M0 originales sin perdidas a un flujo de codigos de dos bits con excepciones. Los pesos enrutados principales ocupan 2,119 bits por peso incluyendo metadatos; los tres archivos suman 150,21 GB.

No se realizo fine-tuning ni entrenamiento adicional: la cuantizacion es puramente post-entrenamiento. La validacion reportada incluye comprobaciones de checksums de todos los archivos, digests de cada registro de experto y SHA-256 del flujo de escalas. Las pruebas de generacion cortas (aritmetica y prompts de ciudades en ingles) pasaron con MTP3 en una Windows Radeon 8060S. El diagnostico sintetico de siguiente token mixto midio 77,63% de acuerdo y KL media de 0,24296 nats respecto a Native. El motor doit ha recibido revisiones que anaden tiles WMMA RDNA 3 para prefill, FlashAttention BF16 en dos terminos con Split-K FlashDecoding, reduccion indexada fusionada y actualizaciones GDP multicanal.

## Capacidades

- Generacion de texto autoregresiva con soporte de MTP (multi-token prediction, MTP3 en pruebas).
- Vision: el archivo flash-vision.dt contiene el vision encoder y adaptador, cargados bajo demanda.
- Razonamiento y matematicas basicas (verificadas en pruebas de aritmetica).
- Capacidad multilingue: no disponible (idiomas no declarados).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- KV cache configurable en BF16, FP8 E4M3FN y FP4 E2M1 para main y MTP de forma independiente.
- Prefijos de contexto reutilizables mediante snapshots adaptativos con presupuesto de memoria (segunda peticion sobre un documento de 1.246 tokens redujo el time-to-first-token de 138,34 s a 0,019 s).
- Verificacion de protocolo: etiquetas think no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion de cuantizacion extrema a 1 bit: permite evaluar el impacto de Q1 sobre un MoE de 422B parametros, comparando el diagnostico sintetico (77,63% de acuerdo, KL 0,24296) con la version Native para estudiar limites de compresion.
- Ejecucion en hardware de consumo: modelos de este tamano pueden probarse en GPUs integradas como la Radeon 8060S (RDNA 3) descargando pesos desde SSD bajo demanda, aunque a 1,27-1,32 tok/s y con tiempos de primer token de 9-10 s.
- Desarrollo de kernels y runtime: el formato .dt y el motor doit sirven como banco de pruebas para kernels WMMA en RDNA 3, FlashAttention BF16 en dos terminos, Split-K FlashDecoding y rutas de prefill agrupadas.
- Servicio de chat local experimental: el motor incluye un servidor HTTP con interfaz de chat y monitor en el puerto 8080 (ID de API `doit-flash-q1`), util para validar integraciones en local.
- Reutilizacion de contexto largo con snapshots: en escenarios con documentos repetidos, los snapshots de prefijo reducen el tiempo total de peticion de 139,85 s a 2,02 s, adecuado para prototipos de Q&A sobre documentos fijos.
- Vision experimental: el encoder de vision permite procesar imagenes bajo demanda, aunque la model card indica que la precision en vision no se ha establecido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Unicos diagnosticos publicados (sinteticos, no comparables a benchmarks estandar):

| Metrica | Valor | Referencia |
|---|---|---|
| Acuerdo de siguiente token mixto | 77,63% | vs. Native |
| KL media | 0,24296 nats | vs. Native |
| Tok/s (greedy, MTP3, SSD externo) | 1,32 y 1,27 tok/s | Radeon 8060S, 512 draft + 240 main expertos en GPU |
| Time-to-first-token | 9,117 s y 10,702 s | mismos prompts |
| Time-to-first-token con snapshot de prefijo | 0,019 s | documento de 1.246 tokens, segunda peticion |
| Tiempo total de peticion con snapshot | 2,02 s | frente a 139,85 s sin reutilizacion |
| Primera vision de documento (1.246 tokens) | 138,09 s | sin snapshot previo |

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. Los tres archivos suman 150,21 GB; los pesos enrutados en Q1 ocupan 2,119 bits/peso. La model card menciona sistemas de 64 GiB con trafico intensivo de SSD y ejecuciones con 512 expertos draft y 240 expertos main residentes en GPU.
- GPU recomendadas: ROCm con HIP RTC. Se verifico en Windows Radeon 8060S; en el benchmark de prefill parcial-resident Q3 con 40 expertos draft y 967 main en GPU. No se mencionan A100, H100 ni RTX 4090, que ademas requieren CUDA y el motor solo documenta ROCm.
- Caben en GPU de consumo: si, al menos en Radeon 8060S (RDNA 3.5), con descarga parcial de expertos desde SSD.
- Opciones de despliegue: motor doit (`python server.py --model-dir ... --model doit-flash-q1`), con servidor local en 127.0.0.1:8080 y endpoint de monitor. No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 1,27-1,32 tok/s con MTP3 y SSD externo; time-to-first-token de 9,1-10,7 s; 138 s para un documento de 1.246 tokens la primera vez y 0,019 s con snapshot.
- Requisitos adicionales: dependencias del repositorio doit en la revision 985795f; KV cache por defecto en BF16 (opciones FP8 E4M3FN y FP4 E2M1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-DT-Q1 (este) | 422B totales / 24B activos | no disponible | mistral-5-ecosystem-open-weight-license | .dt (Q1, 150,21 GB) | HF, motor doit (ROCm) |
| NemoChonk-Flash-422B-A24B-Preview-DT-Native | 422B / 24B activos | no disponible | mistral-5-ecosystem-open-weight-license | .dt (Native) | HF, motor doit (ROCm) |
| NemoChonk-Flash-422B-A24B-Preview (Mistral) | 422B / 24B activos | no disponible | mistral-5-ecosystem-open-weight-license | safetensors | HF (checkpoint Mistral) |

No se dispone de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion lossy: la model card advierte explicitamente de que puede causar salidas incorrectas o repetitivas; los diagnosticos sinteticos muestran 77,63% de acuerdo con Native y KL 0,24296 nats.
- No se ha establecido paridad de calidad general, de contexto largo ni de precision en vision.
- La cuantizacion solo se ha validado con pruebas de generacion cortas (aritmetica y prompts de ciudades en ingles) en una Windows Radeon 8060S.
- Licencia "other" (mistral-5-ecosystem-open-weight-license): restricciones de uso comercial no detalladas en la informacion proporcionada; revisar LICENSE.md antes de uso en produccion.
- Inferencia de texto experimental con tráfico intensivo de SSD en sistemas de 64 GiB; throughput de ~1,3 tok/s y latencias de primer token de 9-10 s con descarga parcial.
- Dependencia exclusiva de ROCm con HIP RTC y del motor doit; no hay soporte documentado para CUDA ni para vLLM, llama.cpp u Ollama.
- Idiomas soportados no declarados; contexto maximo no disponible.
- Se recomienda conservar la version Native para recuperacion sin perdidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q1
- Modelo base Native: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Native
- Checkpoint original de Mistral: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/tree/5941d164b2d55751022d52304750b9878eafac29
- Motor doit (repositorio): https://github.com/hanchangha1127/doit
- Guia de configuracion: https://github.com/hanchangha1127/doit/blob/main/agent.md
- Documentacion del formato de cuantizacion: https://github.com/hanchangha1127/doit/blob/main/docs/quant.md
- Mediciones de WMMA prefill y kernels vectorizados: https://github.com/hanchangha1127/doit/blob/main/docs/benchmarks.md#wmma-prefill-and-vectorized-kernels
- Mediciones de prefill y reutilizacion de prefijos: https://github.com/hanchangha1127/doit/blob/main/docs/benchmarks.md#prefill-and-prefix-reuse
- Informe Flash Q1: https://github.com/hanchangha1127/doit/blob/main/reports/pp-wmma-flash-q1-smoke.json
- Revision del motor 985795f: https://github.com/hanchangha1127/doit/tree/985795f7a2388fc8b613c02faaa734b3bf23f1fc
- Revision del motor 0327379: https://github.com/hanchangha1127/doit/tree/0327379edbec85b297fbbe35eb9e3fc15ba3dfc1
- Archivos del modelo: https://huggingface.co/HCHs/NemoChonk-Flash-422B-A24B-Preview-DT-Q1/tree/main
