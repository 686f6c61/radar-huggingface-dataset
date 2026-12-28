# foudryx/NemoChonk-Flash-422B-Preview-Pulse-Pro-109GiB

## Resumen

NemoChonk-Flash-422B-Preview-Pulse-Pro-109GiB es un checkpoint cuantizado y empaquetado en formato propietario Pulse del modelo Mistral NemoChonk Flash 422B Preview (arquitectura MoE multimodal de Mistral AI, con 422.000 millones de parametros totales y 24.000 millones activos). Lo publica el usuario foudryx en Hugging Face y su proposito principal es permitir ejecutar un modelo MoE de 422B en GPUs consumer de 16 GB de VRAM mediante streaming de expertos desde NVMe o RAM del host, en lugar de exigir un nodo con mas de 128 GiB de VRAM para residencia completa.

La relevancia tecnica reside en el empaquetado: reduce el checkpoint a 107,28 GiB en texto (108,86 GiB con vision incluida), un 6,66 % menos que los slabs originales sin perdida medible (delta BF16 de 4,8e-5), y logra arrancar en una RTX 4060 Ti de 16 GB con 14,15 GiB de VRAM en reposo y 14,59 GiB de pico. Incluye ademas un runtime propio (`pulse-runtime` v2.44.0) con servidor HTTP compatible con la API de OpenAI, endpoint de vision Pixtral de 30 capas y sesiones de memoria larga (HMLM) de hasta 1M de tokens.

El proyecto es experimental y de nicho: cero descargas, cero likes, licencia Mistral 5 Ecosystem Open Weight y verificacion end-to-end en GPU fisica pendiente para las rutas de vision, HMLM y contexto disperso de 128K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal con vision Pixtral de 30 capas e indice disperso Lightning Indexer (`dsa.topk = 2048`) |
| Parametros totales | 422B |
| Parametros activos | 24B |
| Longitud de contexto | 64K y 128K segun configuracion de KV cache (16 GB / 24-96 GB); 4K como baseline medido en texto; sesiones HMLM de 1M en `/v1/memory/*` |
| Tipos de cuantizacion | Empaquetado Pulse propietario con slabs de expertos cuantizados tipo MXFP4 heredados del base; vision en `vision_int8.pulse_bin` (INT8); KV cache INT8 |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open Weight License (`license: other`, fichero `LICENSE.md` en el repo) |
| Formato de pesos | Contenedor propietario Pulse (`pulse_bin`, slabs de expertos + `vision_int8.pulse_bin`); requiere `pulse-runtime` v2.44.0 |

## Arquitectura y entrenamiento

NemoChonk Flash 422B es un transformer MoE con enrutamiento disperso de 422B parametros totales y 24B activos, derivado del checkpoint Preview `mistralai/NemoChonk-Flash-422B-A24B-Preview`. Este repositorio no entrena el modelo: solo repaqueta los pesos del base en el formato Pulse para reducir tamano y permitir residencia parcial. El paquete incluye un modulo de vision Pixtral de 30 capas (`1,58 GiB`) y un Lightning Indexer nativo con `dsa.topk = 2048`, activable con `--dsa-mode sparse_topk` para atencion dispersa en contextos largos.

El mecanismo clave es la gestion hibrida de memoria: los pesos densos ocupan 8,13 GiB y los bancos completos de expertos en caliente (512/512) sumarian 120,33 GiB, dando 128,45 GiB antes de KV cache. Con `--k-hot 0` el runtime dimensiona automaticamente un banco de expertos "calientes" en VRAM (k_hot=24 en una GPU de 16 GB) y hace streaming de los fallos en frio desde NVMe SSD o desde RAM del host (192 GB o mas). Los slabs de expertos se reducen un 6,66 % (de 112,44 a 104,95 GB) con delta BF16 de evaluacion de 4,8e-5 y roundtrip sin discrepancias de bytes.

No constan datos de entrenamiento, composicion del dataset, tokens procesados ni uso de RLHF o DPO: el repository es un repackaging y no documenta el postentrenamiento del base.

## Capacidades

- Generacion de texto y razonamiento general en un MoE de 24B activos.
- Capacidad multimodal imagen-texto a texto (`image-text-to-text`) mediante vision Pixtral de 30 capas, expuesta en `/v1/vision` y en `/v1/chat/completions` con imagenes en base64 (`image_b64`).
- Contexto largo: 64K con 16 GB de VRAM, 128K con 24-96 GB de VRAM mediante cache KV en INT8, y sesiones HMLM de hasta 1M mediante `/v1/memory/*` y `.l24kv`.
- Servidor HTTP compatible con OpenAI: `/health`, `/v1/models`, `/v1/chat/completions`, `/v1/sessions/*`, utilizable desde Open WebUI, LM Studio, `curl` o el SDK `openai` de Python.
- Modo CLI interactivo (`--cli`) para chat en terminal.
- Atencion dispersa seleccionable (`--dsa-mode sparse_topk`) con kernels Triton `H_Q=32/H_IDX=8` verificados en GPU con coseno 0,999997.
- No consta soporte documentado de tool calling / function calling, agentes, audio ni idiomas distintos: no disponible.

## Casos de uso

- Experimentacion MoE de gran escala en hardware consumer: investigar el comportamiento de un MoE 422B/24B activos en una unica GPU de 16 GB, con streaming de expertos y sin auspiciar infraestructura de cluster.
- Comparativa de eficiencia de cuantizacion: usar el par `WT2-23 = 4,0806` y `WT2-128 = 2,5313` como referencia de ideal de calidad frente a los slabs originales (MXFP4 `3,6000`), evaluando trade-offs de empaquetado.
- Prototipado local de asistentes de documento con imagen: canalizar paginas escaneadas a `/v1/vision` y devolver extraccion o resumen en texto con un checkpoint que cabe en un portatil gaming.
- Aplicaciones de contexto largo en estacion de trabajo: con 128 GB de RAM y 24-96 GB de VRAM habilitar 128K tokens para analisis de contratos, logs o transcripciones sin recurrir a API en la nube.
- Servidor local para aplicaciones con SDK de OpenAI: ejecutar Open WebUI o LM Studio contra `http://127.0.0.1:8096/v1` en laboratorios aislados sin salida a internet.
- Investigacion de memoria de sesiones: usar `/v1/sessions/*` y `/v1/memory/*` (HMLM, 1M) para estudiar persistencia de estado entre turnos en tareas conversacionales largas.
- Evaluacion de kernels dispersos: reproducir el indice Lightning Indexer (`sparse_topk`) en Triton y comparar perplejidad entre modo denso y disperso en contextos de 64K o 128K.

## Benchmarks y rendimiento

Datos medidos en una RTX 4060 Ti de 16 GB con runtime v2.40.0 (baseline de texto 4K), sin NaNs. No se aportan benchmarks de conjuntos academicos (MMLU, HumanEval, GSM8K): no disponibles.

| Metrica | NemoChonk-Flash-422B-Preview-Pulse-Pro-109GiB | Referencia / Notas |
|---|---|---|
| Tamano en disco (texto / con vision) | 107,28 GiB / 108,86 GiB (115,19 / 116,89 GB) | Reduccion de slabs del 6,66 % (112,44 a 104,95 GB) |
| VRAM en reposo / pico en GPU de 16 GB | 14,15 / 14,59 GiB (k_hot=24) | `--k-hot 0` dimensiona cache automaticamente (tope 90 % VRAM) |
| Perplejidad `WT2-23` (holdout, N=23 tok) | 4,0806 (0 NaN) | Baseline MXFP4: 3,6000; delta BF16 vs slabs sin comprimir: 4,8e-5 |
| Perplejidad `WT2-128` (holdout, N=128 tok) | 2,5313 (0 NaN) | Roundtrip sin discrepancias de bytes; delta BF16: 2,4e-5 |
| Vision Pixtral 30L | 1,58 GiB (`vision_int8.pulse_bin`) | Contrato probado en CPU/HTTP; ejecucion en GPU fisica no verificada |
| Kernels Triton dispersos | cos = 0,999997 | H_Q=32/H_IDX=8 verificados en GPU |

## Requisitos de hardware

- VRAM minima medida: 16 GB de NVIDIA (RTX 4060 Ti) con `k_hot=24`; VRAM en reposo 14,15 GiB, pico 14,59 GiB.
- GPU consumer recomendadas: RTX 4060 Ti 16 GB (medido), RTX 4080/4090 o 3090 para mayor margen de contexto (64K-128K requieren 24-96 GB de VRAM en KV cache INT8).
- Workstation: tarjetas de 16-96 GB con 192 GB o mas de RAM del host (calculo no verificado en 192 GB), con `--expert-io ram --k-hot 0`.
- Residencia completa: exige mas de 128 GiB de VRAM (8,13 GiB densos + 120,33 GiB de expertos calientes + KV cache); no es viable en nodos consumer.
- Requiere NVMe SSD o 128-192 GB de RAM para streaming de expertos en frio; las recomendaciones para 16-32 GB de GPU exigen 64-128 GB de RAM con mmap.
- Opciones de despliegue: `pulse-serve` (Windows x64 y Linux x64, CUDA sm_75-sm_120, Python 3.11 o 3.14 en Windows, `cu130`; wheels `pulse_runtime-2.44.0`). No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo reporta perplejidad y consumo de VRAM; no publica tokens por segundo.
- Nota de verificacion: la ejecucion end-to-end en GPU fisica de las rutas de chat, vision, HMLM y 128K disperso de v2.44.0 no figura como completada; solo estan testeados contrato en CPU/HTTP.

## Comparativa con modelos similares

| Modelo | Parametros (totales/activos) | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-Preview-Pulse-Pro-109GiB | 422B / 24B MoE multimodal | 64K-128K (1M HMLM) | PPL 4,0806 (WT2-23) y 2,5313 (WT2-128); sin benchmarks academicos | Mistral 5 Ecosystem Open Weight | Hugging Face, runtime propietario `pulse-runtime` v2.44.0 |
| `mistralai/NemoChonk-Flash-422B-A24B-Preview` (base) | 422B / 24B MoE multimodal | No disponible | No disponible | Mistral 5 Ecosystem Open Weight | Hugging Face |
| Slabs MXFP4 sin comprimir (referencia de la model card) | 422B / 24B | No disponible | PPL 3,6000 (WT2-23) | No disponible | ~230 GB, no publicado como repo Pulse |

No se han identificado modelos comparables de terceros de la misma categoria en la informacion disponible. El base y los slabs MXFP4 son las unicas referencias explicitas y ambas provienen del mismo autor del repackaging.

## Limitaciones y advertencias

- Checkpoint Preview de Mistral: los pesos pueden cambiar cuando se publiquen los pesos finales de Mistral 5; el autor advierte que esta compilacion refleja exclusivamente el Preview y que habra actualizaciones Pulse tras el refresco upstream.
- Rutas sin verificar en hardware: vision, HMLM y 128K con `sparse_topk` estan probados solo por contrato en CPU y HTTP; la ejecucion viva en GPU de Flash no se ha ejecutado fisicamente.
- Runtime propietario: el modelo no funciona con ecosistemas estandar (vLLM, TGI, llama.cpp, Ollama). Queda atado a `pulse-runtime` v2.44.0, wheels especificos y a un entorno CUDA/Python muy particular (en Windows, `cu130` con Python 3.11.9 o 3.14.7).
- Licencia Mistral 5 Ecosystem Open Weight: restringe usos y requiere revisar `LICENSE.md` antes de cualquier despliegue comercial; no es una licencia permisiva tipo Apache o MIT.
- VRAM real frente a la etiqueta `16gb-vram`: solo se cumple con streaming activo de expertos desde NVMe o RAM del host; sin almacenamiento rapido o con RAM insuficiente la latencia puede dispararse.
- Alucinacion y sesgos: no hay evaluaciones academicas, ni de seguridad, ni de sesgo, ni multilingues; no se puede caracterizar su comportamiento fuera de las mediciones de perplejidad.
- Idiomas no disponibles: la model card no declara cobertura lingüistica, por lo que no se recomienda asumir soporte de castellano sin pruebas propias.
- Cero adopcion publica: 0 descargas y 0 likes en el momento de redactar la ficha, lo que implica ausencia de comunidad, issues y soporte.
- Vision con restriccion de ficheros: `image_path` local exige `--vision-allow-dir`; las imagenes deben enviarse preferentemente como `image_b64`.
- Contexto 1M mediante HMLM y PQC `.l24kv`: funcionalidad experimental sin verificar en GPU fisica; no usar en produccion sin validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/foudryx/NemoChonk-Flash-422B-Preview-Pulse-Pro-109GiB
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia (en el repo): https://huggingface.co/foudryx/NemoChonk-Flash-422B-Preview-Pulse-Pro-109GiB/blob/main/LICENSE.md
- PyTorch (index cu130 usado en la guia): https://download.pytorch.org/whl/cu130
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
