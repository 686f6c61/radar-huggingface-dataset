# mengwuzhuanshou/ninfer-windows-qwen4-35ba3b

## Resumen

`mengwuzhuanshou/ninfer-windows-qwen4-35ba3b` no es un modelo de pesos, sino un paquete de despliegue (puerto del motor de inferencia NInfer para Windows x64 con CUDA 13.3) afinado para ejecutar el modelo MoE Qwen4-35B-A3B en una unica GPU RTX 5090 de 32 GB. Incluye el binario `ninfer.exe`, sus DLLs de runtime, el codigo fuente del puerto y un lanzador `.bat` con control de presupuesto de VRAM y de memoria de commit. El repositorio pesa 0,6 GB y **no redistribuye los pesos**: estos se descargan del artefacto NInfer v3 publicado por el autor del motor en `neroued/Qwen4-35B-A3B-NInfer` (un unico fichero `.ninfer` de unos 34,2 GB).

El modelo subyacente, Qwen4-35B-A3B, es un transformer MoE con 35.000 millones de parametros totales y unos 3.000 millones activos por token, con una longitud de contexto de 262.144 tokens. El puerto aplica decodificacion especulativa DFlash2 (K=7), expertos enrutados cuantizados en NVFP4, cache KV en FP8 y una tabla PLE de aproximadamente 10,7 GiB residente en RAM del host, lo que permite encajar el modelo en los 32 GB de una RTX 5090 (arquitectura Blackwell, `sm_120a`).

Su relevancia es practica: demuestra que un MoE de 35B puede servirse en local en Windows con endpoints compatibles con OpenAI (`/v1/chat/completions` y `/v1/responses`) y con un rendimiento agregado medido de 2.898 tok/s en una carga estructurada de 16.384 tokens con aceptacion del 92,7 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); motor de inferencia NInfer v3 |
| Parametros totales | 35B (segun el nombre del modelo base) |
| Parametros activos | 3B (segun el nombre del modelo base, sufijo A3B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 en expertos enrutados; FP8 en cache KV; tabla PLE en RAM del host en precision sin especificar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefacto NInfer v3 de fichero unico (`.ninfer`), no redistribuido en este repo |
| Repositorio | 0,6 GB (binario `ninfer.exe` de 583.475.712 bytes, DLLs, fuente y lanzador) |
| Plataforma | Windows 10/11 x64, CUDA 13.3, `sm_120a` (solo RTX 5090) |
| Libreria | `ninfer` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con dos geometrias de experto presentes en el artefacto (`h2560/i640/e512/k10` y `h2048/i512/e256/k8`), lo que indica capas con diferentes dimensiones ocultas/intermedias y numero de expertos activos. El paquete no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; esos detalles corresponden al modelo base y no estan en la informacion disponible.

La innovacion tecnica del paquete esta en el motor y su port a Windows: decodificacion especulativa DFlash2 con K=7 y C=4; expertos enrutados en NVFP4 con kernels `routed_swiglu` para CPU que cubren ambas geometrias (con test unitario contra oraculo FP64); cache KV en FP8; tabla PLE de ~10,7 GiB en RAM del host con asignacion alineada a pagina; capa de I/O Win32 con IOCP en lugar de `io_uring` y lecturas directas de 4 KiB alineadas con `FILE_FLAG_NO_BUFFERING`; topologia y afinidad de CPU via `GetLogicalProcessorInformationEx` y `SetThreadAffinityMask`; build MSVC 19.38 / CUDA 13.3 con runtime CUDA estatico y fallbacks de dot fp8 y AVX-512 BF16. El binario es un busybox con subcomandos `serve`, `chat` y `perplexity`.

## Capacidades

- Generacion de texto con ventana de contexto de 262.144 tokens.
- Razonamiento multi-paso y modo de razonamiento parcial: el transporte Responses acepta `reasoning.summary` e `include: ["reasoning.encrypted_content"]` pero los ignora; `reasoning.context`, `reasoning.generate_summary` y `reasoning.mode` se rechazan porque modifican el prompt.
- Endpoints compatibles con OpenAI: `/v1/chat/completions` y `/v1/responses`.
- Integracion con clientes de agentes (probado con Qoder BYOK) apuntando a `http://127.0.0.1:8080/v1` con modelo `Qwen4-35B-A3B`.
- Decodificacion especulativa DFlash2 (K=7) para acelerar la generacion.
- Metricas por peticion: `/metrics` en el mismo puerto y registro JSONL opcional con `NINFER_EXTRA=--request-log-jsonl`.
- Soporte multilingue: no disponible (los idiomas no estan declarados en el repo).
- Capacidades de vision, audio o tool calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local sobre Windows: el motor expone una API compatible con OpenAI en `127.0.0.1:8080`, de modo que un IDE o cliente tipo Qoder BYOK puede consumir el modelo sin salida a la nube, con 262.144 tokens de contexto para repositorios grandes.
- Agentes autonomicos con contexto largo: la ventana de 262.144 tokens y el endpoint `/v1/responses` permiten mantener historiales extensos de herramientas y observaciones en una sola GPU de escritorio.
- Procesamiento por lotes de documentos largos: con 2.898 tok/s agregados en una carga estructurada de 16.384 tokens, es viable resumir o extraer JSON de ficheros extensos en local.
- Generacion estructurada (JSONL): el caso medido por el autor es precisamente una onda estructurada JSONL de 16.384 tokens, adecuada para extraccion de datos y pipelines ETL.
- Servidor de inferencia personal para desarrolladores: `launch/start-qwen4.bat` arranca el servidor con control de VRAM y reintentos de boot, util como backend privado en una estacion de trabajo con RTX 5090.
- Evaluacion de perplexity y comparativas de cuantizacion: el subcomando `perplexity` del binario permite medir calidad del artefacto NVFP4 frente a otras configuraciones.
- Prototipado de decodificacion especulativa: el paquete permite reproducir y medir la aceptacion de DFlash2 (92,7 % en el caso documentado) para investigar tecnicas de aceleracion.

## Benchmarks y rendimiento

Datos medidos por el autor en una RTX 5090 con ~5 GB de VRAM ocupados por otros procesos de escritorio:

| Caso | Resultado |
|---|---|
| DFlash2 K=7, C=4, onda JSONL estructurada de 16.384 tokens (greedy) | 2.898 tok/s agregados, 92,7 % de aceptacion |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El texto de la model card se corta tras el dato de aceptacion, por lo que no hay mas cifras de rendimiento.

## Requisitos de hardware

- VRAM: solo RTX 5090 (32 GB, `sm_120a`); las GPU anteriores a Blackwell no estan soportadas por este build. El boot reserva ~26,4 GiB en dispositivo (19,96 GiB de pesos + ~6,0 GiB de pool compartido de KV/State) y exige al menos 26.624 MiB de VRAM libre.
- RAM del host: la tabla PLE de ~10,7 GiB reside en RAM del host, mas una cache fijada de 2 GiB; se requieren >= 28 GB de memoria fisica libre y >= 46 GB de commit libre (el commit privado del boot es ~46 GB).
- GPU recomendadas: RTX 5090 exclusivamente para este build; no cabe en GPU de consumo anteriores por el requisito de `sm_120a` y el tamano del artefacto.
- Una sola instancia por GPU: el lanzador se niega a arrancar si hay otro proceso `ninfer*` residente; una segunda instancia degrada el decode entre 12 y 28 veces.
- Despliegue: `launch/start-qwen4.bat` (por defecto `127.0.0.1:8080`, modelo `Qwen4-35B-A3B`, sobrescribible con `NINFER_PORT`, `NINFER_HOST`, `NINFER_MODEL`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Throughput medido: 2.898 tok/s agregados en el caso DFlash2 K=7, C=4 con 92,7 % de aceptacion. Latencia por token no disponible.
- Requisitos de sistema: Windows 10/11 x64, driver NVIDIA con soporte CUDA 13.x (probado con driver API 13.5) y Microsoft Visual C++ 2015-2022 Redistributable x64 (`MSVCP140_ATOMIC_WAIT.dll` no se incluye).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (NInfer Windows, este paquete) | 35B totales / 3B activos | 262.144 | 2.898 tok/s agregados (DFlash2 K=7, RTX 5090) | Apache 2.0 | Solo Windows x64 + RTX 5090 |
| Qwen4-35B-A3B-NInfer (upstream) | 35B / 3B | 262.144 | no disponible | Apache 2.0 | Artefacto `.ninfer` de ~34,2 GB, motor NInfer original |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B / 3B | 262.144 | no disponible | Apache 2.0 | Pesos del modelo base en Hugging Face |

No se dispone de datos de rendimiento de las alternativas en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- **No es un modelo, es un motor**: el repositorio no contiene pesos; hay que descargar el artefacto de ~34,2 GB desde `neroued/Qwen4-35B-A3B-NInfer` y colocarlo en `models\qwen4_35b_a3b.ninfer`.
- **Hardware muy restringido**: solo RTX 5090 (32 GB, `sm_120a`) y Windows 10/11 x64 con CUDA 13.x. No funciona en GPU anteriores a Blackwell ni en Linux.
- **Sensibilidad al headroom de memoria**: si no hay >= 46 GB de commit libre, >= 28 GB de RAM fisica libre y >= 26.624 MiB de VRAM libre, WDDM respalda las asignaciones del motor en memoria del sistema y el decode cae entre 6 y 25 veces, simulando una regresion de rendimiento. El lanzador rechaza arrancar por debajo de 24 GiB de presupuesto de dispositivo.
- **Una instancia por GPU**: un segundo proceso `ninfer*` degrada el decode entre 12 y 28 veces.
- **Compatibilidad parcial con el protocolo Responses**: los campos `reasoning.context`, `reasoning.generate_summary` y `reasoning.mode` se rechazan; `reasoning.summary` e `include: ["reasoning.encrypted_content"]` se aceptan pero se ignoran.
- **Idiomas no declarados**: no hay informacion sobre cobertura multilingue.
- **Riesgo de alucinacion y sesgos**: no documentados en la informacion disponible; son los propios del modelo base Qwen4-35B-A3B.
- **Licencia**: Apache 2.0 en este repo y en el modelo base; conviene verificar la licencia del artefacto upstream `neroued/Qwen4-35B-A3B-NInfer` antes de uso comercial.
- **Revision upstream**: probado con la revision `9d2d7d030a6266a15daec5eb447374420c244a95`; la revision actual `1aecb886299af09513dd714caf5c608ea836c24c` (2026-12-07, actualizacion de pesos MTP) deberia cargar pero no esta verificada.
- **Model card truncada**: el texto disponible se corta en la seccion de mediciones, por lo que pueden faltar advertencias adicionales del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mengwuzhuanshou/ninfer-windows-qwen4-35ba3b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Artefacto NInfer upstream (pesos): https://huggingface.co/neroued/Qwen4-35B-A3B-NInfer
- Motor NInfer (GitHub): https://github.com/Neroued/ninfer
