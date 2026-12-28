# foudryx/NemoChonk-Flash-422B-Preview-Pulse-Mini-81GiB

## Resumen

NemoChonk-Flash-422B-Preview-Pulse-Mini-81GiB es un checkpoint cuantizado y empaquetado de un modelo MoE multimodal de 422B parametros totales (24B activos) desarrollado por el usuario foudryx sobre el checkpoint de vista previa `mistralai/NemoChonk-Flash-422B-A24B-Preview`. El paquete incluye los pesos de texto y un encoder de vision Pixtral de 30 capas, y esta disenado para ejecutarse en una unica GPU consumer de 16 GB mediante el runtime propietario `pulse-runtime` en su version `v2.44.0`.

Su relevancia radica en la reduccion del peso: el repo ocupa unos 86,5 GB frente a aproximadamente 230 GB del checkpoint MXFP4 sin comprimir (unas 2,7 veces menos), mediante "slabs" de expertos sin perdida y streaming de expertos en frio desde NVMe o RAM host. La model card reporta cifras auditadas de perplexidad y VRAM medidas en una RTX 4060 Ti de 16 GB, aunque la ejecucion GPU de extremo a extremo de la vision y del modo disperso de 128K no ha sido verificada en hardware Flash fisico.

El modelo se distribuye bajo la licencia `mistral-5-ecosystem-open-weight-license` y el formato de pesos es propietario (`pulse_bin`), no safetensors ni GGUF. Los idiomas soportados no estan documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (texto + vision Pixtral de 30 capas); modelo base de Mistral 5 Preview |
| Parametros totales | 422B |
| Parametros activos | 24B |
| Longitud de contexto | Hasta 128K con KV INT8 (documentado en 64K / 16 GB y 128K / 24-96 GB); sesiones HMLM de hasta 1M via `/v1/memory/*` |
| Tipos de cuantizacion | Pesos empaquetados en slabs de experts `pulse_bin` (origen MXFP4), vision INT8 (`vision_int8.pulse_bin`, 1,58 GiB), KV INT8 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (`other`) |
| Formato de pesos | `pulse_bin` (runtime propietario `pulse-runtime`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente, segun la model card, corresponde al checkpoint de vista previa de Mistral 5 con mezcla de expertos (422B totales, 24B activos) e incorpora un Lightning Indexer disperso nativo con `dsa.topk = 2048` (`--dsa-mode sparse_topk`), junto con un modulo de vision Pixtral de 30 capas. Sobre ese checkpoint, el repositorio aplica un empaquetado propio: slabs de expertos con reduccion del 7,53% (`80,60 → 74,54 GB` en expertos), bancos de expertos "hot" con padding `512/512` (`86,49 GiB`) mas pesos densos (`8,13 GiB`), lo que suma `94,62 GiB` antes de KV cache y workspaces. La model card declara que el roundtrip de slabs no produce discrepancias de bytes y que el delta en evaluacion BF16 frente a slabs sin comprimir es de `2,1e-5` a `4,9e-5`.

No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF, DPO u otras tecnicas de alineamiento posteriores. Si se menciona que los kernels dispersos Triton (`H_Q=32/H_IDX=8`) estan verificados en GPU con una similitud coseno de `0,999997`, y que los endpoints HTTP de vision y HMLM tienen pruebas de contrato en CPU, pero la ejecucion GPU de extremo a extremo de vision, HMLM y sparse-128K en `v2.44.0` no se ha ejecutado en hardware Flash fisico.

## Capacidades

- Generacion de texto y razonamiento sobre una ventana de hasta 128K tokens (64K en perfiles de 16 GB).
- Procesamiento de imagen y texto (`pipeline: image-text-to-text`) mediante el encoder Pixtral de 30 capas, expuesto en `/v1/vision` y en `/v1/chat/completions` multimodal con consumo declarado de `0` VRAM para el modulo de vision.
- Sesiones de memoria lazy HMLM de hasta 1M tokens con PQC (`.l24kv`) a traves de `/v1/memory/*` y `/v1/sessions/*`.
- API compatible con OpenAI (`/v1/models`, `/v1/chat/completions`) y servidor HTTP local (`/health`), lo que permite enganchar Open WebUI, LM Studio, `curl` y el SDK de Python.
- Modo de chat interactivo por terminal con `--cli`.
- Compresion de pesos sin perdida y streaming de expertos con `--k-hot 0` para ajustar el consumo de VRAM al 90% de la memoria disponible.
- No se documentan capacidades de tool calling, function calling, agentes ni audio.

## Casos de uso

- Asistente multimodal local con privacidad: el paquete incluye el encoder Pixtral y expone `/v1/vision` y chat multimodal en un servidor local, de modo que el analisis de imagenes y texto puede hacerse sin enviar datos a servicios externos en un equipo con una GPU de 16 GB y un SSD NVMe.
- Chat de contexto largo en estaciones de trabajo pequenas: con KV INT8 de 64K en 16 GB y 128K en configuraciones de 24-96 GB, el modelo permite resumir o consultar documentos extensos con streaming de expertos en frio, ajustando `--k-hot 0` al limite del 90% de VRAM.
- Despliegue en un servidor de 96 GB de VRAM con cache de expertos calientes: con `--expert-io auto --k-hot 0` en una RTX PRO 6000 de 96 GB, la model card calcula unos 460 de 512 expertos calientes en VRAM, lo que reduce los accesos a disco en cargas de inferencia sostenida.
- Prototipado de agentes con memoria persistente: los endpoints `/v1/memory/*` y `/v1/sessions/*` permiten mantener sesiones HMLM de hasta 1M tokens para recuperar contexto previo entre turnos de una tarea multi-paso.
- Evaluacion comparativa de cuantizaciones: con los tres tiers del mismo autor (Mini 81GiB con `WT2-128 = 3,4696`, Core 90GiB con `3,1271` y Pro 109GiB con `2,5313`), un equipo de investigacion puede medir el compromiso entre perplexidad y huella de disco/VRAM en la misma arquitectura base.
- Integracion en CLIs de desarrollo y notebooks: el servidor compatible con OpenAI en `http://127.0.0.1:8096/v1` permite conectar clientes existentes del SDK `openai` o Open WebUI sin adaptar codigo de cliente, util para pruebas controladas con pesos confinados a un disco local.
- Despliegue en Windows con CUDA: la model card verifica la instalacion con `cu130` sobre Python 3.11 y 3.14, lo que facilita montar entornos de demostracion en estaciones Windows con GPUs NVIDIA `sm_75` a `sm_120`.

## Benchmarks y rendimiento

La model card incluye metricas auditadas medidas en vivo en una unica RTX 4060 Ti de 16 GB (perplexidad y VRAM). No se publican resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

| Metrica | NemoChonk-Flash-422B-Preview-Pulse-Mini-81GiB | Referencia |
|---|---|---|
| Tamano autocontenido (texto / con vision) | 78,95 / 80,53 GiB (84,77 / 86,47 GB) | Reduccion sin perdida del 7,53% (`80,60 → 74,54 GB` en expertos) |
| VRAM pico / en reposo (GPU de 16 GB) | 13,21 / 13,65 GiB con `k_hot=28` | `--k-hot 0` selecciona cache variable al 90% de VRAM |
| PPL `WT2-23` en held-out (`N = 23` tok) | 6,0419 (0 NaN) | Linea base MXFP4 sin comprimir: 3,6000; delta BF16 vs slabs sin comprimir: `4,9e-5` |
| PPL `WT2-128` en held-out (`N = 128` tok) | 3,4696 (0 NaN) | Roundtrip de slabs sin discrepancias; delta BF16: `2,1e-5` |
| Vision Pixtral 30L empaquetada | 1,58 GiB (`vision_int8.pulse_bin`) | Integrada en `/v1/vision` y chat multimodal de `v2.44.0` (pruebas en CPU/HTTP; no verificada en GPU Flash) |
| Precision del kernel disperso Triton (`H_Q=32/H_IDX=8`) | cos = 0,999997 | Verificado en GPU |

Los datos corresponden, segun la propia model card, a una linea base historica de texto 4K medida con `v2.40.0`; las cifras de `v2.44.0` sobre vision, HMLM y sparse-128K estan pendientes de verificacion en GPU Flash fisica.

## Requisitos de hardware

- VRAM estimada: 13,21 GiB en reposo y 13,65 GiB de pico con `k_hot=28` en una GPU de 16 GB; con `--expert-io ram` y `--k-hot 0`, entre 13,7 y 29 GiB de VRAM con unos 86 GiB de RAM host; en una GPU de 96 GB, hasta aproximadamente 86,4 GiB de VRAM con unos 460 expertos calientes.
- GPU recomendadas segun la model card: RTX 4060 Ti de 16 GB (perfil medido), GPU NVIDIA de 16-32 GB con 128 GB o mas de RAM host (calculado, sin verificar), RTX PRO 6000 de 96 GB (calculado, sin verificar). No se mencionan A100 ni H100.
- Cabe en GPU consumer: si, verificado en una RTX 4060 Ti de 16 GB, con soporte declarado para CUDA `sm_75` a `sm_120`.
- Almacenamiento: el repo ocupa 86,5 GB, con recomendacion de NVMe SSD para el streaming de expertos en frio en perfiles de 16 GB.
- Opciones de despliegue: `pulse-runtime` `v2.44.0` mediante `pulse-serve`, con interfaz compatible con OpenAI en el puerto 8096; la model card indica compatibilidad con Open WebUI, LM Studio, `curl` y el SDK de Python `openai`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de software medidos: PyTorch `cu130` y `triton-windows` en Windows 11 x64 con Python 3.11.9 o 3.14.7; en Linux x64, PyTorch CUDA sin `triton-windows`. Tambien se mencionan `pulse-doctor`, `pulse-selftest` y `pip check`.
- Latencia y throughput: no disponibles; no se publican mas metricas que perplexidad y uso de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (PPL `WT2-128`) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-Preview-Pulse-Mini-81GiB (este) | 422B / 24B activos | 64K-128K | 3,4696 | mistral-5-ecosystem-open-weight-license | Repo de 86,5 GB en Hugging Face, 0 descargas |
| NemoChonk-Flash-422B-Preview-Pulse-Core-90GiB | 422B / 24B activos | 64K-128K | 3,1271 | mistral-5-ecosystem-open-weight-license | Mismo autor (mencionado en la model card) |
| NemoChonk-Flash-422B-Preview-Pulse-Pro-109GiB | 422B / 24B activos | 64K-128K | 2,5313 | mistral-5-ecosystem-open-weight-license | Mismo autor (mencionado en la model card) |
| `mistralai/NemoChonk-Flash-422B-A24B-Preview` (checkpoint base) | 422B / 24B activos | no disponible | Linea base MXFP4 sin comprimir: 3,6000 (`WT2-23`) | Licencia Mistral 5 de pesos abiertos | Publico en Hugging Face (modelo base) |

Fuera del ecosistema Mistral 5, no se proporcionan datos que permitan comparar con modelos equivalentes de otros fabricantes; esa comparacion queda como no disponible.

## Limitaciones y advertencias

- Checkpoint de vista previa: el modelo base es un build Preview y Mistral puede publicar pesos finales distintas; este paquete no refleja cambios posteriores del upstream.
- Formato y runtime propietarios: los pesos estan en `pulse_bin` y requieren `pulse-runtime` `v2.44.0`, no compatibles con safetensors, GGUF, vLLM, llama.cpp u Ollama.
- Verificacion incompleta: la model card admite que la ejecucion GPU de extremo a extremo de vision, HMLM y sparse-128K de `v2.44.0` no se ha ejecutado en hardware Flash fisico; esas partes solo tienen pruebas de contrato en CPU y HTTP y los cálculos de 96 GB y 128 GB de RAM estan sin verificar.
- Perfil de 16 GB limitado: la ventana verificada en ese hardware es de 4K de texto; las ventanas de 64K y 128K dependen de configuraciones de 16 GB a 96 GB de VRAM y estan sin medir a fondo.
- Rendimiento dependiente del almacenamiento: en perfiles con `--expert-io direct`, las fallas de cache de expertos se resuelven leyendo de disco, por lo que la latencia puede degradarse sin NVMe SSD.
- Riesgo de alucinacion y sesgos: no disponible; no se publican evaluaciones de alineamiento, seguridad ni sesgo del checkpoint base ni del empaquetado.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingue concreto.
- Uso comercial: la licencia `mistral-5-ecosystem-open-weight-license` es de tipo `other`; deben revisarse sus terminos en `LICENSE.md` antes de cualquier despliegue productivo.
- Repositorio sin validacion comunitaria: 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia externa de reproducibilidad ni auditoria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foudryx/NemoChonk-Flash-422B-Preview-Pulse-Mini-81GiB
- Checkpoint base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia (`LICENSE.md` en el repo): https://huggingface.co/foudryx/NemoChonk-Flash-422B-Preview-Pulse-Mini-81GiB/blob/main/LICENSE.md
- Wheels de `pulse-runtime` `v2.44.0`: incluidas en la carpeta `wheels/` del propio repositorio
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada
