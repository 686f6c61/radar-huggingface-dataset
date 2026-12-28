# foudryx/NemoChonk-Nano-95B-Preview-Pulse-Pro-32GiB

## Resumen

NemoChonk-Nano-95B-Preview-Pulse-Pro-32GiB es una cuantizacion agresiva de un modelo multimodal de tipo Mixture of Experts (MoE) de 95.2B de parametros totales, con un checkpoint base de prevision de Mistral (`mistralai/NemoChonk-Nano-95B-A7B-Preview`). Lo publica el usuario foudryx en Hugging Face y se distribuye con la libreria propietaria `pulse-runtime` (version `v2.44.0`) bajo la licencia `mistral-5-ecosystem-open-weight-license`.

El objetivo del modelo es reducir el peso en disco del checkpoint base (58.94 GiB en MXFP4 sin procesar) hasta los 32.02 GiB con la vision de 30 capas de Pixtral incluidas (30.46 GiB solo texto), lo que representa una reduccion de 1.84x (-26.92 GiB). Con ello, el modelo puede ejecutarse en una unica GPU de 16 GB (RTX 4060 Ti) con un pico de VRAM de 13.49 GiB y velocidades de decodificacion de 24.5 tox/s (HumanEval) y 22.5 tox/s (GSM8K).

Es relevante porque demuestra una via practica para inferir modelos MoE de casi 100B de parametros totales en hardware de consumo, descargando expertos bajo demanda (`--expert-io ram`) y manteniendo el codigo de Pixtral como flujo bajo demanda con 0 MiB de VRAM persistente. Su checkpoint se ancla a una version Preview de Mistral, por lo que puede quedar obsoleto si el peso final cambia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal con encoder de vision Pixtral de 30 capas |
| Parametros totales | 95.2B |
| Parametros activos | A7B (segun el sufijo del base model, no disponible en la model card) |
| Longitud de contexto | no disponible (etiqueta general `long-context`) |
| Tipos de cuantizacion | MXFP4 comprimido (formato Pulse Pro 32GiB), capa Pixtral a 1.56 GiB CPU RAM |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (`other`) |
| Formato de pesos | Pulse runtime (wheels incluidos `pulse_runtime-2.44.0`), experts comprimidos lossless |
| Tamano repo | 34.4 GB |
| Tamano self-contained | 30.459 GiB (texto) / 32.017 GiB (con vision, 34.38 GB) |
| Pico VRAM medido | 13.4909 GiB (`k_hot=164`; 8.22 MiB tras limpieza) |
| Hardware objetivo | GPU NVIDIA 16 GB + 16-32 GB RAM (NVMe), GPU 24-32 GB, workstation 48-96 GB |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre el entrenamiento del checkpoint base mas alla del hecho de que `mistralai/NemoChonk-Nano-95B-A7B-Preview` es un modelo MoE previo de Mistral. La model card no indica numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. Los parametros activos aparecen implicitos en el sufijo `A7B` (7 mil millones activos sobre 95.2 mil millones totales), pero no se detalla el numero de expertos ni el top-k.

La innovacion tecnica reside en el formato de cuantizacion Pulse Pro: en lugar de guardar un vector MXFP4 convencional (55.83 GiB texto / 58.94 GiB con vision), almacena los expertos en forma comprimida sin perdida (`Packed Experts Size = 26.515 GiB`, descomprimido a ~28.1 GiB en RAM) y los descarga al dispositivo bajo demanda con la bandera `--k-hot 0` (cache variable) o `k_hot=164` (cache fija para la evaluacion). La vision de Pixtral de 30 capas se ejecuta como flujo `/v1/vision` on-demand, ocupando 1.56 GiB de RAM de CPU y 0.00 MiB de VRAM persistente, lo que permite un multimodal sin techo de VRAM adicional.

## Capacidades

- Generacion de texto y razonamiento general con modelo MoE de 95.2B totales.
- Generacion de codigo: 15/16 en `HumanEval[0:16]` (`thinkcap=256`), 93.8%.
- Razonamiento matematico: 14/16 (87.5%) en `GSM8K[768:784]` con match estricto.
- Vision por imagen: encoder Pixtral de 30 capas accesible via endpoint `/v1/vision`, con deteccion de imagenes en base64 PNG o JPEG.
- Conversacion multimodal image-text-to-text (pipeline declarado `image-text-to-text`).
- Soporte de contexto largo (etiqueta `long-context`, sin cifra oficial).
- Servidor compatible con OpenAI API (`/v1/chat/completions`) y `/v1/vision`.
- Capacidad de streaming de vision bajo demanda (`k_hot=0`, cache variable).
- No disponible: tool calling, function calling, uso de agentes, multilingue concreto, modo de pensamiento extendido o audio.

## Casos de uso

- **Asistente de codigo local en portatil con GPU de 16 GB**: con `pulse-serve --expert-io auto --k-hot 0` y 24.5 tox/s medidos, un desarrollador puede generar y completar funciones Python en local sobre una RTX 4060 Ti, sin enviar codigo a APIs externas.
- **Razonamiento matematico en entornos educativos**: 14/16 (87.5%) en GSM8K sugiere utilidad para tutoria automatizada de problemas aritmeticos de primaria y secundaria con explicaciones paso a paso, usando el endpoint OpenAI-compatible.
- **Analisis de imagenes bajo demanda sin reservar VRAM**: gracias a que Pixtral ocupa 1.56 GiB en RAM y 0 MiB de VRAM persistente, se puede servir un endpoint `/v1/vision` en una GPU ya saturada por otra tarea de texto.
- **Despliegue en workstation con 48 GB de VRAM**: usando `--k-hot 512 --mode sam` con ~31.5 GiB de VRAM y ~29 GiB de RAM se obtiene un servidor de chat multimodal de 95B totales en hardware de un solo nodo, sin peticiones a la nube.
- **Chat interactivo por terminal**: la opcion `--cli` permite conversacion directa con el modelo desde linea de comandos, util para entornos de investigacion sin interfaz web.
- **Integracion en Open WebUI o LM Studio**: el endpoint `/v1` compatible con OpenAI permite conectar frontends existentes sin adaptar clientes, reutilizando el ecosistema de herramientas OpenAI (`openai` SDK, `curl`, etc.).
- **Benchmarking y auditoria reproducible**: la model card documenta los comandos exactos (`pulse-serve ... --k-hot 0 --port 8095`) y los logs que permiten reproducir las cifras en una RTX 4060 Ti, lo que resulta util para validar cuantizaciones de MoE en entornos academicos.

## Benchmarks y rendimiento

Medidos en single NVIDIA RTX 4060 Ti 16 GB, `v2.40.0` audit de 4K, 0 NaNs:

| Metrica | MXFP4 sin procesar (58.94 GiB) | Pulse Pro 32GiB (este modelo) | Delta |
|---|---:|---:|---:|
| Tamano self-contained (texto) | 55.83 GiB | 30.459 GiB | -1.84x |
| Tamano self-contained (texto + 30L vision) | 58.94 GiB | 32.017 GiB (34.38 GB) | -26.92 GiB |
| Packed Experts Size (comprimido lossless) | ~51.6 GiB | 26.515 GiB | ~2x |
| Pico VRAM (`k_hot=164`) | ~15.3 GiB | 13.4909 GiB (8.22 MiB tras limpieza) | -1.8 GiB |
| WikiText-2 PPL (256 tokens) | 8.0161 | 8.5553 | +0.539 |
| WikiText-2 PPL (1,024 tokens) | 4.6119 | 4.8349 | +0.223 |
| HumanEval[0:16] (N=16, thinkcap=256) | no disponible | 15/16 (93.8%) | — |
| GSM8K[768:784] (N=16, exact match) | no disponible | 14/16 (87.5%) | — |
| Velocidad decodificacion HumanEval | no disponible | 24.5 tok/s | — |
| Velocidad decodificacion GSM8K | no disponible | 22.5 tok/s | — |
| Vision 30L Pixtral | 3.11 GiB en BF16 | 1.56 GiB CPU RAM / 0.00 MiB VRAM | — |

La degradacion medida en PPL frente al MXFP4 sin procesar es de +0.223 en ventana de 1024 tokens, lo que el autor atribuye a la cuantizacion de Pulse Pro.

## Requisitos de hardware

- **16 GB NVIDIA GPU + 16-32 GB RAM (NVMe SSD)**: medido, `--expert-io auto --k-hot 0`, pico de VRAM 13.49 GiB con cache fijo `k_hot=164`; `--k-hot 0` auto-dimensiona la cache de forma variable. RAM estimada 3.1-22 GiB. Estado: **medido**.
- **16 GB NVIDIA GPU + 48-64 GB RAM**: medido, `--expert-io ram --k-hot 0 --mode sam`, 13.49 GiB pico de VRAM, ~31 GiB de RAM, 22.5-24.5 tok/s. Estado: **medido**.
- **24-32 GB GPU (RTX 3090 / 4090 / 5090) + 48-64 GB RAM**: calculado y no verificado, `--expert-io ram --k-hot 0 --mode sam`, ~21.8-29.8 GiB de VRAM + ~29 GiB de RAM.
- **Workstation 48-96 GB (RTX A6000 / PRO 6000) + 64 GB+ RAM**: calculado y no verificado, `--k-hot 512`, ~31.5 GiB de VRAM (512/512 residentes) + ~29 GiB de RAM.
- **GPU objetivo**: NVIDIA CUDA `sm_75-sm_120`; wheels para Linux x86_64 (manylinux 2014) y Windows x64. Requiere Python 3.11 o 3.14 (Windows, verificado).
- **Despliegue**: unicamente `pulse-runtime` (con `pulse-doctor`, `pulse-selftest` y `pulse-serve`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la model card.
- **Endpoint OpenAI-compatible**: `/v1/chat/completions`, `/v1/vision` en `http://127.0.0.1:8095/v1`. Telemetria de latencia o throughput fuera de las cifras arriba: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Tamano en disco | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-Preview-Pulse-Pro-32GiB | 95.2B (MoE, ~7B activos) | no disponible (`long-context`) | 34.38 GB (32.02 GiB) | HumanEval 15/16, GSM8K 14/16 | mistral-5-ecosystem-open-weight-license | HF, runtime propietario `pulse-runtime` |
| Mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95.2B (MoE) | no disponible | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | HF (checkpoint Preview) |
| MXFP4 sin procesar del mismo base | 95.2B (MoE) | no disponible | 58.94 GiB | WikiText-2 PPL 4.6119 (1024 tok) | idem | derivable del base |
| No disponible en la informacion | — | — | — | — | — | — |

## Limitaciones y advertencias

- **Checkpoint Preview**: derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview` (version Preview), por lo que puede quedar obsoleto si Mistral publica pesos finales; la model card advierte de que las actualizaciones Pulse seguiran al upstream.
- **Licencia**: `mistral-5-ecosystem-open-weight-license` (no es Apache/MIT); las condiciones para uso comercial no aparecen detalladas en la informacion disponible y deben revisarse en `LICENSE.md`.
- **Runtime propietario**: requiere `pulse-runtime` (wheels `2.44.0` para Windows y Linux) y no es compatible con vLLM, llama.cpp, Ollama o TGI segun la informacion disponible, lo que limita su portabilidad.
- **Regresion de calidad**: +0.223 PPL en WikiText-2 (1024 tokens) frente al MXFP4 sin procesar; en HumanEval el modelo declara 15/16 y en GSM8K 14/16, es decir, un 6% y 12% de fallos respectivamente en las muestras auditadas.
- **Riesgo de alucinacion**: no se han publicado tasas especificas de alucinacion; cualquier sistema en produccion debe asumir el riesgo inherente a un modelo base sin alineamiento documentado.
- **Idiomas**: no disponible; la model card no declara idiomas soportados, lo que impide garantizar cobertura multilingue sin evaluacion propia.
- **Vision**: el acceso a imagenes locales por ruta esta desactivado por defecto (requiere `--vision-allow-dir <dir>` para optar); las imagenes entran en base64.
- **Limitaciones por `k_hot=0`**: con cache variable la VRAM es impredecible; el pico medido de 13.49 GiB corresponde al modo `k_hot=164` fijo, no al modo automatico.
- **No verificado en hardware de 24-96 GB**: las cifras para RTX 3090/4090/5090 y A6000/PRO 6000 son calculadas, no medidas.
- **Cero adopcion publica**: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foudryx/NemoChonk-Nano-95B-Preview-Pulse-Pro-32GiB
- Checkpoint base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia (archivo del repo): `LICENSE.md` en el repositorio de Hugging Face
- Wheels de runtime: `wheels/pulse_runtime-2.44.0-py3-none-win_amd64.whl` y `wheels/pulse_runtime-2.44.0-py3-none-manylinux_2_17_x86_64.whl` dentro del repo
- PyTorch CUDA 13.0: https://download.pytorch.org/whl/cu130
