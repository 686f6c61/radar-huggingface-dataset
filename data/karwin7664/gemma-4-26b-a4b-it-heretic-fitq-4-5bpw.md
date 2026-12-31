# karwin7664/gemma-4-26b-a4b-it-heretic-FITQ-4.5bpw

## Resumen
`karwin7664/gemma-4-26b-a4b-it-heretic-FITQ-4.5bpw` es una cuantizacion publica generada con la herramienta FITQ 1.0 (Fewest-Instruction Trellis Quantization) sobre el modelo base `ynaru1203/gemma-4-26b-a4b-it-heretic`, un derivado "heretic" de la familia Gemma 4 de Google. Se distribuye con 4,50 bits por peso (bpw) efectivos y un taman o de repositorio de 15,9 GB, con el objetivo declarado de ejecutarse en 16 GiB de VRAM (referencia: NVIDIA Tesla V100 16GB, `sm_70`) manteniendo una ventana de contexto objetivo de 256k.

La relevancia practica del checkpoint es que traslada un modelo multimodal de 26B de parametros con arquitectura MoE (26B totales, 4B activos segun la nomenclatura "26b-a4b") a un presupuesto de memoria que cabe en GPUs de gama数据中心/Volta o en consumer GPUs de 16 GB, un salto habitual imposible en bf16 o fp8. El pipeline declarado es `image-text-to-text` con caracter conversacional ("it"), de modo que cubre texto e imagen de entrada.

La ficha se limita a los datos verificables en el repositorio y la model card publicada; muchos campos de arquitectura, entrenamiento y benchmarks no estan documentados por los autores y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (familia Gemma 4), segun el nombre del checkpoint (`26b-a4b`); detalles de capas y atencion no disponibles |
| Parametros totales | 26B (inferido del identificador del modelo base) |
| Parametros activos | 4B (inferido del identificador del modelo base) |
| Longitud de contexto | 256k objetivo declarado en la conversion; ventana nativa del base no disponible |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization), 4,50 bits por peso; KV cache `q8`; variante FITQ-128 mencionada para VoltaXceed/GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | FITQ 1.0 (`.fitq`); tamano 15,94 GB; hash de integridad SHA-256 iniciado en `7fa7f660564566e5520b7c2a...` |
| Modelo base | `ynaru1203/gemma-4-26b-a4b-it-heretic` |
| Libreria | `fitq` |
| Pipeline | `image-text-to-text` (conversacional) |
| Fecha de publicacion | 2026-12-14 (UTC) |
| Descargas / likes | 67 / 0 |

## Arquitectura y entrenamiento
El checkpoint deriva de un modelo Gemma 4 multimodal (`image-text-to-text`) con arquitectura de mezcla de expertos, 26B parametros totales y 4B activos por token, a tenor del esquema de nombres `gemma-4-26b-a4b-it`. El prefijo "it" indica un modelo instruido/exento conversacional y el sufijo "heretic" corresponde al proyecto de ablation/uncensoring del autor original `ynaru1203`, cuyos datos de entrenamiento no se publican en esta ficha.

La innovacion tecnica documentada es de cuantizacion, no de arquitectura: FITQ 1.0 (Fewest-Instruction Trellis Quantization) produce un único `.fitq` deterministico y "hardware-neutral", que segun la especificacion del formato se ejecuta identico en diferentes backends CUDA (`sm_70+`, `sm_80+`) y Metal. El proceso se describ dedicado con `fitq verify PASS` y un `--quality fast` en la conversion, orientado a un presupuesto de 16 GiB de VRAM con KV cache de 8 bits. Para Volta se recomienda ademas una version FITQ-128 GGUF ejecutada con el fork VoltaXceed. No se documentan datos de entrenamiento, corpus, numero de tokens ni metodo de alineamiento (RLHF/DPO) en la informacion disponible.

## Capacidades
- Generacion de texto conversacional multi-turno con ventana de contexto objetivo de 256k.
- Entrada multimodal de imagen y texto (`image-text-to-text`), aunque la model card no detalla tareas concretas de vision.
- Instrucciones y dialogo ("it"), por lo que se espera ejecucion de prompts de sistema y formato de chat estilo Gemma; la plantilla exacta no esta disponible.
- Soporte de ejecucion via CUDAXceed y sus forks por arquitectura CUDA (Volta, Ampere, Turing, Ada, Hopper, Blackwell).
- Compatibilidad declarada con KV cache `q8` y hardware neutralidad del formato `.fitq`.
- Tool calling, function calling, modo "thinking" y agentes multi-paso: no documentados en la informacion disponible.
- Idiomas: no disponibles.

## Casos de uso
- **Asistente multimodal en servidor de 16 GB**: ejecutar un dialogo imagen+texto en una Tesla V100 16GB con CUDAXceed o VoltaXceed, aprovechando los 4,5 bpw efectivos para no salir del presupuesto de VRAM; necesario cuando bf16 (mas de 50 GB para 26B) no cabe y se requiere conservar el modelo completo.
- **Razonamiento sobre documentos largos**: con 256k de contexto objetivo, resumir contratos, informes o expedientes extensos en una sola pasada sin trocear; util para prototipos de analisis documental con presupuesto limitado.
- **Búsqueda y QA visual en produccion ligera**: atender consultas sobre capturas o PDFs renderizados en aplicaciones internas donde el coste por GPU debe acotarse; el formato `.fitq` determinista facilita auditoria de hash en despliegues reproducibles.
- **Chat conversacional de larga duracion**: mantener sesiones multi-turno con historial amplio (hasta el objetivo de 256k) en entornos con una sola GPU; el KV cache cuantizado a `q8` reduzca la memoria frente a bf16.
- **Evaluacion comparativa de cuantizaciones**: usar el repo como checkpoint de referencia para medir degradacion FIDQ 4,5 bpw frente al base `heretic`, con `fitq verify` y `SHA256SUMS.txt` como garantia de integridad.
- **Procesamiento por lotes en clústeres con GPUs antiguas**: reutilizar V100 o T4 mediante TuringXceed/VoltaXceed, donde modelos 26B son inviables en fp16; util en instituciones con infraestructura CUDA legacy.
- **Prototipado de aplicaciones RAG con grounding multimodal**: combinar recuperacion externa y solicitudes de imagen en un mismo flujo sin cambiar de modelo, reduciendo el numero de servicios desplegados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K, tareas de vision ni comparativas numericas de throughput o latencia de ingenieria distinta de los presupuestos de memoria y contexto declarados.

## Requisitos de hardware
- **VRAM objetivo declarado**: 16 GiB, con KV cache en `q8`; el repositorio pesa 15,94 GB, por lo que el margen real para KV y activaciones es estrecho.
- **GPU recomendadas**: NVIDIA Tesla V100 16GB (`sm_70`) es la referencia explicita; amplican las familias Ampere (A100, RTX 30), Turing (T4, Quadro RTX 6000), Ada (RTX 40, L40S), Hopper (H100, H200) y Blackwell (B200, RTX 50) mediante los forks correspondientes de CUDAXceed.
- **Consumer GPU**: cabe teoricamente en GPUs de 16 o mas GB de VRAM (p. ej. RTX 4080/4090 con 16-24 GB) siempre que el runtime soporte el formato `.fitq`; es necesaria una version GGUF o VoltaXceed para una aceleracion nativa en Volta.
- **Motores de despliegue**: CUDAXceed y sus forks (AmpereXceed, TuringXceed, AdaXceed, HopperXceed, VoltaXceed, BlackwellXceed) y el cuantizador `fitq-Volta`. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- **Latencia y throughput**: no disponibles; el autor enlaza discussions de benchmarks en el repositorio CUDAXceed sin cifras en esta ficha.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato | VRAM objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `karwin7664/gemma-4-26b-a4b-it-heretic-FITQ-4.5bpw` | 26B / 4B (nombre) | 256k objetivo | FITQ 1.0, 4,5 bpw | 16 GiB | apache-2.0 | HF, 67 descargas |
| `ynaru1203/gemma-4-26b-a4b-it-heretic` (base) | 26B / 4B (nombre) | no disponible | pesos sin cuantizar | no disponible | apache-2.0 | HF |
| Gemma 4 26B A4B oficial | 26B / 4B (nombre) | no disponible | safetensors originales | no disponible | Gemma Terms (a verificar) | HF |
| Cuantizaciones GGUF/Q4_K_M equivalete | 26B / 4B | no disponible | GGUF | ~16-18 GiB | apache-2.0 | no confirmado en la informacion |

La ventaja principal de este checkpoint frente al base es el presupuesto de VRAM (16 GiB) y un formato determinista verificable; frente a GGUF, el `.fitq` es más declaradamente hardware-neutral, pero su ecosistema de runtimes es propio (CUDAXceed/forks) y no esta integrado en las herramientas habituales.

## Limitaciones y advertencias
- **Origen "heretic"**: el modelo evaluado proviene de una eliminacion o ablation de mecanismos de rechazo sobre un instruct base; cabe esperar menor alineacion de seguridad y mayor tarifa de respuestas no filtradas, sin documentacion de mitigaciones.
- **Datos tecnicos no documentados**: no hay informacion sobre el numero de tokens de entrenamiento, composicion del dataset, alineamiento ni evaluaciones; no es posible inferir el impacto de la cuantizacion a 4,5 bpw sin benchmarking propio.
- **Riesgo de alucinacion**: inherente a modelos generativos de este tamano y agravado por una cuantizacion agresiva; no se aportan mediciones (p. ej. falsas referencias en el contexto de 256k).
- **Ventana de contexto**: 256k es un "objetivo" de conversion; no existe confirmacion de calidad efectiva ni de longitud nativa del modelo base, por lo que textos cercanos al limite deben validarse.
- **Idiomas**: no disponibles; no hay listado oficial y no se recomienda asumir cobertura de lenguas minoritarias (incluido el castellano) sin pruebas.
- **Compatibilidad de herramientas**: el formato `.fitq` solo se ejecuta documentada en CUDAXceed y sus forks; no existe soporte known en vLLM, llama.cpp, Ollama ni TGI, lo que limita su integracion en infraestructura estandar.
- **Licencia**: apache-2.0 declarada en el raid de repositorio derivado, pero el base es un modelo Gemma (Google) con terminos propios; conviene verificar la coherencia con los Gemma Terms antes de un uso comercial.
- **Soporte comunitario limitado**: 67 descargas y 0 likes; la mayoria de los enlaces de la model card (CUDAXceed, Vast.ai, RunPod) pertenecen al ecosistema del autor y no constituyen validacion independiente.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/gemma-4-26b-a4b-it-heretic-FITQ-4.5bpw
- Modelo base: https://huggingface.co/ynaru1203/gemma-4-26b-a4b-it-heretic
- Repositorio principal CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discussions y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- VoltaXceed (fork para V100): https://github.com/wjsghk7664/VoltaXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Especificacion FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Plantilla de despliegue en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2Fgemma-4-26b-a4b-it-heretic-FITQ-4.5bpw
- RunPod: https://runpod.io?ref=f5b5tjov
- Repositorio de plantillas cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- Perfil de X: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
