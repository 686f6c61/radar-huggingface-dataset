# HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Native

## Resumen
NemoChonk-Nano-95B-A7B-Preview-DT-Native es una conversion comunitaria "lossless" del checkpoint base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario HCHs el 27 de diciembre de 2026. El modelo base es un Mixture-of-Experts (MoE) multimodal de Mistral con 95 mil millones de parametros totales y unos 7 mil millones activos por token (de ahi el sufijo A7B). La conversion no reentrena ni recuantiza: preserva los tensores originales, incluidas las representaciones nativas MXFP4 de los expertos y sus escalas, y los reorganiza en tres ficheros propietarios `.dt` (nucleo, expertos y vision) para el runtime experimental **doit**.

Su relevancia inmediata es de nicho pero valiosa: permite ejecutar un MoE de 95B en un formato pensado para GPUs AMD RDNA 3/4 con ROCm, con offload de expertos a SSD y un runtime con decodificacion especulativa mediante MTP. El repo ocupa 63,3 GB y el modelo hereda la licencia de pesos abiertos de Mistral 5 (`mistral-5-ecosystem-open-weight-license`), que hay que revisar con atencion antes de cualquier uso comercial. No es un modelo para vLLM, llama.cpp ni Ollama: el formato es especifico de doit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con encoder de vision y cabezas MTP (decodificacion especulativa) |
| Parametros totales | 95B (segun ID del modelo base; el repo tiene 14.336 expertos enrutados en el modelo principal y 512 expertos MTP) |
| Parametros activos | ~7B (segun sufijo A7B del ID; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo en expertos enrutados (sin recuantizar en esta release); perfiles opcionales v2 Q3/Q2/Q1 por sensibilidad en repos hermanos |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | `.dt` propietario de doit (nano-core.dt, nano-experts.dt, nano-vision.dt); reconstruible a safetensors originales |

## Arquitectura y entrenamiento
La arquitectura subyacente es un transformer MoE de Mistral con mezcla de expertos enrutados, modulos compartidos, encoder de vision con patch merger y adaptador, y cabezas de prediccion multi-token (MTP) usadas como modelo borrador para decodificacion especulativa. La card indica que el modelo principal contiene 14.336 expertos enrutados y 512 expertos MTP, y que el nucleo incluye el router, los expertos compartidos, el tokenizer y los metadatos originales. Los expertos vienen ya en MXFP4 desde el colgamiento original de Mistral.

Esta release concreta no anade entrenamiento ni cuantizacion: es una conversion de almacenamiento. El verificador de doit reconstruye cada flujo safetensors original y compara su SHA-256 con el manifiesto upstream, lo que garantiza fidelidad de almacenamiento pero no paridad de inferencia. La card distingue explicitamente ambas cosas. Los perfiles Q3/Q2/Q1 (44,70 GB, 41,88 GB y 39,06 GB) sustituyen W1 y W2 de los 14.336 expertos enrutados por bits de signo y selectores vectoriales de cuatro elementos, con escalas comprimidas sin perdida, y mantienen intactos nucleo, vision y expertos MTP.

## Capacidades
- Generacion de texto autoregresiva con un MoE de ~7B activos sobre 95B totales, lo que permite densidad de conocimiento de un modelo grande con coste de inferencia de uno mediano.
- Comprension de imagenes e inferencia multimodal gracias al encoder de vision empaquetado en `nano-vision.dt`.
- Decodificacion especulativa nativa mediante los 512 expertos MTP, soportada por el runtime (priming de draft KV e indice y snapshots de prefijo).
- Reutilizacion de prefijos en el runtime (prefill y KV compartido entre modelo principal y MTP), verificada en BF16, FP8 E4M3FN y FP4 E2M1.
- Verificacion de integridad de pesos con `python -m doit_dt verify`.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.
- Modo pensamiento o razonamiento explicito: no disponible.

## Casos de uso
- Despliegue local en estaciones AMD RDNA 3/4: el runtime experimental esta pensado para ROCm PyTorch e HIP RTC, con offload de expertos a SSD. Resulta adecuado para quien quiera ejecutar un MoE de 95B en una Radeon con 16-48 GB de VRAM usando NVMe como respaldo.
- Procesamiento multimodal de documentos en infraestructura local: el encoder de vision mas un modelo de lenguaje grande permite analizar capturas, PDFs escaneados y figuras, aunque la memoria efectiva depende del ejemplo de offload a disco.
- Servidor experimental con API local: el runtime incluye un servidor (`python server.py`) y notas para una API local, util para prototipar agentes o endpoints internos sin dependencias de frameworks convencionales.
- Evaluacion comparativa de MoE en consumo y offload: el repo publica mediciones propias (ver benchmarks) que sirven de referencia para quien investigue throughput de prefill y reutilizacion de prefijos en arreglos con SSD.
- Recuperacion de pesos originales: esta release, al ser lossless y verificable por SHA-256, sirve como copia reconstruible del checkpoint Mistral 5 Nano Preview, util para auditar conversiones Q3/Q2/Q1.
- Laboratorio de decodificacion especulativa con MTP: el runtime implementa por separado el camino MTP y las actualizaciones de prefijo, lo que da un banco de pruebas para tecnicas de aceleracion de inferencia.
- Analisis de cuantizacion de expertos enrutados: los perfiles por sensibilidad v2 permiten estudiar impacto de reemplazar expertos MXFP4 por representaciones compactas comparando contra este Native de referencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La card publica unicamente mediciones de rendimiento del runtime, no del modelo:

| Medicion | Escenario | Antes | Despues |
|---|---|---|---|
| Prefill tok/s | Documento fijo de 4.044 tokens, Windows, Radeon 8060S + NVMe | 200,48 | 311,14 |
| Time to first token | Mismo escenario | 20,19 s | 13,02 s |
| Time to first token (documento repetido) | Tras un intercambio, prefijo reutilizado | - | 0,022 s |
| Time to first token (pregunta distinta, 4.029 tokens compartidos) | - | - | 0,789 s |

La card tambien cita que una version anterior del runtime (revision 985795f, fuera del escenario anterior) mejoro el planificador en arreglos fijos de 240 slots con NVMe interno de 315,90 a 457,47 PP tok/s y de 12,815 s a 8,855 s de primer token. Segun la card, Native, Q3, Q2 y Q1 pasaron controles de paridad de prefill y los Q3/Q2/Q1 pasaron 12 pruebas cortas de generacion.

## Requisitos de hardware
- VRAM estimada: el repo pesa 63,3 GB en `.dt`; con cuantizacion y offload parcial el runtime gestiona expertos en SSD, por lo que el pico de VRAM depende de cuantos expertos caben en cache. No hay cifras oficiales de VRAM por configuracion en la informacion disponible.
- GPU recomendadas: el runtime esta disenado para AMD RDNA 3/4 con ROCm, no para CUDA. La card cita como probado un Radeon 8060S (APU Strix Halo con memoria unificada).
- Consumer GPU: si cabe en una Radeon 8060S con offload a NVMe; otras RDNA 3/4 (7950X/7900 XTX, 9070 XT) no estan verificadas en la card.
- Opciones de despliegue: exclusivamente **doit** (formato propietario); no es compatible con vLLM, llama.cpp, Ollama ni TGI. El flujo de arranque es `hf download`, `python -m doit_dt verify` y `python server.py`.
- Latencia y throughput: ver medidos mas arriba (~311 PP tok/s en 4.044 tokens, 13 s de primer token con offload en Windows; 457,47 tok/s en NVMe interno en la configuracion previa). No se publica throughput de decodificacion por token.
- Almacenamiento: SSD NVMe interno recomendado para los expertos; el repo completo ocupa 63,3 GB y los perfiles Q3/Q2/Q1 bajan a 44,70/41,88/39,06 GB.
- Requisitos de software: ROCm PyTorch e HIP RTC; las compilaciones y kernels probados quedan documentados en `docs/benchmarks.md`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Runtime | Licencia | Notas |
|---|---|---|---|---|---|---|
| HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Native | 95B totales / ~7B activos | no disponible | `.dt` |
| doit (AMD RDNA 3/4) | Mistral 5 Ecosystem Open Weight | Release lossless; verifica SHA-256 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B / ~7B | no disponible | safetensors | cualquiera que soporte Mistral | Mistral 5 Ecosystem Open Weight | Checkpoint original; contiene MXFP4 en expertos |
| HCHs/...-DT-Q3 / Q2 / Q1 | 95B / ~7B | no disponible | `.dt` | doit | Mistral 5 Ecosystem Open Weight | 44,70 / 41,88 / 39,06 GB; expertos enrutados reemplazados por selectores v2 |
| Otros modelos de 90-100B MoE open weight | no disponible en la informacion | no disponible | - | - | - | No se ofrece comparativa con Qwen, DeepSeek u otros por no disponer de datos |

## Limitaciones y advertencias
- Runtime experimental y plataforma restringida: el soporte es AMD RDNA 3/4 con ROCm/HIP; no hay compatibilidad CUDA ni planes publicados para NVIDIA.
- No verificado por terceros: 0 descargas y 0 likes en el repo al momento de la actualizacion. La verificacion SHA-256 garantiza integridad de pesos originales, no calidad de generacion.
- La card advierte explicitamente que la verificacion de almacenamiento no equivale a paridad de inferencia respecto al checkpoint Mistral original.
- Licencia de pesos abiertos de Mistral 5: hay que revisar `LICENSE.md`; no es una licencia permisiva estandar y puede tener restricciones para uso comercial o redistribucion.
- Idiomas y contexto no documentados: no hay informacion sobre idiomas soportados ni longitud maxima de contexto.
- Riesgo de alucinacion propio de un modelo de lenguaje; sin benchmarks de calidad publicados no se puede acotar la magnitud.
- Dependencia de disco: el rendimiento depende de tener expertos en NVMe; con HDD o SSD lento el throughput de prefill y decodificacion se degrada.
- Formato propietario: introduce lock-in respecto a doit y limita la interoperabilidad con el ecosistema habitual.
- Datos de benchmark: los numeros publicados son mediciones de runtime del propio autor, no ensayos independientes.
- Nombres del proyecto: "NemoChonk-Nano" y "Mistral 5 Nano Preview" aparecen en la card con identidades cruzadas; conviene consultar el repo upstream de Mistral antes de citar capacidades del modelo base.
- Riesgo de no usar el modo texto/vision de forma fiable: sin pruebas de calidad y sin datos de idiomas, no se recomienda en produccion sin evaluacion previa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Native
- Checkpoint original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio doit: https://github.com/hanchangha1127/doit
- Guia de instalacion: https://github.com/hanchangha1127/doit/blob/main/agent.md
- Notas de benchmarks: https://github.com/hanchangha1127/doit/blob/main/docs/benchmarks.md
- Documentacion de cuantizacion v2: https://github.com/hanchangha1127/doit/blob/main/docs/quant.md
- Revision probada del motor: https://github.com/hanchangha1127/doit/tree/985795f7a2388fc8b613c02faaa734b3bf23f1fc
- Revision segun la card: https://github.com/hanchangha1127/doit/tree/0327379edbec85b297fbbe35eb9e3fc15ba3dfc1
- Informe de comparativa de prefill: https://github.com/hanchangha1127/doit/blob/main/reports/pp-wmma-comparison.json
- Selector de chat y modelo: https://github.com/hanchangha1127/doit#model-switching
- Monitor: https://github.com/hanchangha1127/doit#monitor
- Perfil Q3: https://huggingface.co/HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Q3
- Perfil Q2: https://huggingface.co/HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Q2
- Perfil Q1: https://huggingface.co/HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Q1
- Informe de reconstruccion y checksums: https://huggingface.co/HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Native/blob/main/nano-native.json
- Guia de instalacion (seccion de rendimiento): https://github.com/hanchangha1127/doit/blob/main/agent.md#6-verification-and-performance
- Mediciones de prefill y reutilizacion de prefijo: https://github.com/hanchangha1127/doit/blob/main/docs/benchmarks.md#prefill-and-prefix-reuse
- Mediciones de kernels y prefill WMMA: https://github.com/hanchangha1127/doit/blob/main/docs/benchmarks.md#wmma-prefill-and-vectorized-kernels
