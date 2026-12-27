# ciruai/Mistral-5-Flash-422B-A24B-Ciru-CROWN

## Resumen

Mistral 5 Flash 422B A24B Ciru CROWN es una cuantizacion de alta fidelidad del modelo MoE multimodal Mistral 5 Flash (422B parametros totales, 24B activos) publicado por ciruai, pensada para ejecutarse integramente en un unico AMD Strix Halo con 128 GB de memoria unificada sin descarga a SSD. El autor combina un cuantizador propietario CVQ-v3 (trellis, 1.85 bpw) para los expertos enrutados, capas densas y `lm_head` en 6-7 bits, torre de vision Pixtral en BF16 sin perdida y cache KV en F16 exacta, totalizando 107.74 GiB de pesos.

La relevancia reciente reside en que demuestra inferencia multimodal de un modelo de 422B en hardware consumer de gama alta (iGPU `gfx1151`) con decodificacion especulativa MTP-3, atencion dispersa DSA con Top-2048 y soporte de contexto que el autor documenta hasta 478K tokens de prompt en sesiones agente con capturas. Incluye runtime propio `hrx-loom 0.3.0+ciru.6` empaquetado en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de vision Pixtral (encoder FlashAttention-2) |
| Parametros totales | 422B |
| Parametros activos | 24B |
| Longitud de contexto | No especificada formalmente en la model card; verificado en pruebas hasta 478K tokens de prompt / 543K KV residentes |
| Tipos de cuantizacion | CVQ-v3 trellis (P4 1.85 bpw) en expertos enrutados; G6U/G7U (6-7 bits) en capas densas y `lm_head`; BF16 en torre de vision; KV cache F16 |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `license: other`) |
| Formato de pesos | Propietario Loom (`model.json` + safetensors; el repo incluye `m5flash-shortlist64k.safetensors`) |
| Tamano en disco | 115.8 GB de repo; 107.74 GiB de pesos (104.58 LLM + 3.16 vision) |
| Pipeline | image-text-to-text |
| Libreria / runtime | hrx-loom 0.3.0+ciru.6 |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de Mistral con 422B parametros totales y 24B activos por token, 512 expertos enrutados por capa segun la model card, mas una torre de vision Pixtral multimodal. La release de ciruai no reentrena el modelo: aplica cuantizacion post-entrenamiento con CVQ-v3 (trellis con LDLQ ponderado por Hessiano y asignacion dinamica de tasa por slab) sobre los expertos, manteniendo capas densas y `lm_head` en 6-7 bits y la torre de vision en BF16 sin perdida.

Incluye optimizaciones de inferencia especificas para `gfx1151`: decodificacion especulativa MTP-3 con shortlist argmax precalculada a 64K (`m5flash-shortlist64k.safetensors`) y fallback al head completo para OOV, atencion dispersa DSA Top-2048 con WMMA F16 sin spill, y kernels de scatter paralelo para prefill MoE. El runtime `hrx-loom` anade reutilizacion de prefijo multimodal y checkpoints de rollback previos a imagen para sesiones agente largas. No se documentan datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto multimodal (texto + imagen, pipeline `image-text-to-text`).
- Razonamiento, matematicas y generacion de codigo (HumanEval reportado 164/164 pass@1 con el runtime Loom).
- Soporte de tool calling y function calling (5/5 tool calls de Mistral v15 en la bateria de calidad del autor).
- Uso como agente multi-paso con contexto muy largo (sesiones verificadas de hasta 265 turnos, 53 capturas, 478K tokens de prompt).
- Multilingue en 10 idiomas: ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso y chino.
- Vision de alta resolucion con soporte de hasta 768 imagenes por conversacion segun la model card (encoder Pixtral en BF16).
- Decodificacion especulativa MTP-3 con paridad greedy bit-exacta frente a decodificacion autorregresiva.

## Casos de uso

- Agentes de programacion sobre repositorios grandes: con contexto verificado hasta 478K tokens y decodificacion MTP-3 de 16-20 t/s en ventanas de 50K-122K, el modelo puede mantener el repositorio y el historial de tool calls en una sola sesion sin offload.
- Automatizacion de navegador guiada por vision: la torre Pixtral en BF16 y el soporte de hasta 768 imagenes por conversacion permiten analizar capturas de pantalla de forma iterativa en tareas tipo Three.js/WebGL, como documenta el autor.
- Atencion al cliente multimodal multi-turno: la cache KV F16 y el cache de prefijo multimodal permiten conversaciones largas con imagenes adjuntas sin recomputar el prefijo.
- Generacion de codigo en pipelines CI/CD: soporta tool calling y se sirve por HTTP via `loom-serve`, integrable como endpoint local en un servidor Strix Halo dedicado.
- Analisis de documentos e imagenes tecnicas: el pipeline image-text-to-text con encoder BF16 evita perdida de calidad visual en OCR y comprension de diagramas.
- Evaluacion e investigacion de cuantizacion: la release publica metricas de KL y Top-1 frente al modelo nativo MXFP4+BF16, util para estudiar degradacion de modelos MoE de gran escala.
- Despliegue local privado en un unico equipo de escritorio con 128 GB de memoria unificada, sin GPU dedicada y sin transferencias a SSD.

## Benchmarks y rendimiento

Datos de fidelidad frente al modelo nativo (MXFP4 en expertos + BF16 en densas), evaluados sobre conjuntos de 65K tokens multidisciplinares segun el autor:

| Metrica | Ciru CROWN | Ciru MASTERCLASS | EXL3 1.75bpw |
|---|---:|---:|---:|
| Held-out KL | 0.051 | 0.055 | 0.094 |
| Held-out Top-1 match | 93.3% | 92.9% | 91.5% |
| Held-out Top-10 match | 99.9% | 99.9% | 99.6% |
| Reasoning KL | 0.106 | 0.111 | 0.137 |
| Reasoning Top-1 match | 91.6% | 91.1% | 90.1% |

| Tarea | Resultado |
|---|---|
| HumanEval (164 tareas, pass@1) | 164/164 (100.0%), frente a 163/164 (99.4%) en MASTERCLASS |
| Bateria de calidad rapida | 22/22 PASS: 5/5 tool calls, 10/10 math/code/JSON, 3/3 NIAH sin cache a 23K/47K/96K, 4/4 vision BF16 |
| Decodificacion 1 usuario (MTP-3, 64K) | 24-27 t/s (23.5 Python, 24.8 prosa, 26.9 matematicas) |
| Agente de codigo (2K/50K/122K, MTP-3) | 20.0 / 17.7 / 16.2 t/s |
| Decodificacion agregada (4/8/16 usuarios) | 42.4 / 56.4 / 62.4 t/s |
| Prefill sin cache (3.7K/7.4K/16K/65K) | 517 / 531 / 589 / 574 t/s |
| Resistencia agente | 265 turnos, 53 capturas, 478K prompt / 543K KV, 0 swap |

No se han publicado en la informacion disponible resultados de benchmarks estandar tipo MMLU, GSM8K o HumanEval comparados con otros modelos de la misma familia fuera de los aqui indicados.

## Requisitos de hardware

- VRAM/memoria estimada: 107.74 GiB de pesos mas cache KV; el perfil de arranque recomendado usa `--memory_bytes=122800000000` (~122.8 GB) en un Strix Halo de 128 GB. En equipos headless el autor indica que puede subirse algo mas.
- GPU recomendada: AMD Strix Halo con `gfx1151` (iGPU con 128 GB de memoria unificada), Linux x86-64. No hay soporte documentado para NVIDIA, CUDA ni GPUs consumer discretas de 24-48 GB: los pesos no caben en ellas.
- Cabe en consumer GPU: si, unicamente en Strix Halo de 128 GB. En RTX 4090 (24 GB) o A100 40 GB no es viable sin offload (no soportado por el runtime).
- Opciones de despliegue: exclusivamente `hrx-loom` (wheel `hrx_loom-0.3.0+ciru.6` incluida en el repo), servido con `loom-serve` y flags `--pool_backing=elastic`, `--heartbeat_ms=1000` y `--request_body_bytes=67108864`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion 24-27 t/s para un usuario y 42-62 t/s agregados con 4-16 usuarios; prefill de 517-589 t/s; MTP-3 mejora la decodificacion un 30-45% frente a decodificacion plana en ventanas largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mistral 5 Flash 422B A24B Ciru CROWN | 422B totales, 24B activos | Verificado hasta 478K prompt | mistral-5-ecosystem-open-weight-license | HF, runtime hrx-loom propio | 107.74 GiB, optimizado para Strix Halo; KL 0.051 |
| Mistral 5 Flash 422B A24B Ciru MASTERCLASS | 422B totales, 24B activos | No disponible | mistral-5-ecosystem-open-weight-license | HF (mismo autor) | 103.39 GiB; 27-35 t/s pero menor fidelidad (KL 0.055) |
| Cuantizacion EXL3 1.75bpw del modelo base | 422B totales, 24B activos | No disponible | No disponible | No disponible | KL 0.094, Top-1 91.5%: peor fidelidad que ambas Ciru |
| Modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales, 24B activos | No disponible | No disponible | HF | Referencia de fidelidad (MXFP4 expertos + BF16 densas), no optimizado para 128 GB |

## Limitaciones y advertencias

- Dependencia total de un runtime propietario (`hrx-loom`) y de una unica plataforma hardware (`gfx1151`, Linux x86-64). No hay compatibilidad documentada con CUDA, ROCm generico, vLLM ni llama.cpp.
- Licencia `mistral-5-ecosystem-open-weight-license` (etiqueta `other`): conviene revisar `LICENSE.md` antes de cualquier uso comercial, ya que las condiciones no se detallan en la informacion disponible.
- La cuantizacion introduce perdida medible: KL 0.051 en held-out y 0.106 en razonamiento, con Top-1 de 93.3% y 91.6% respectivamente frente al modelo nativo.
- Los benchmarks propios (HumanEval, NIAH, bateria 22/22) han sido generados por el propio autor con su runtime; no hay verificacion independiente en la informacion disponible.
- Riesgo de alucinacion y sesgos: no hay documentacion sobre evaluaciones de seguridad, sesgos o tasas de alucinacion del modelo base en la informacion proporcionada.
- Longitud de contexto oficial no declarada: las cifras de 478K/543K proceden de una prueba especifica del autor y no constituyen una garantia general.
- La decodificacion especulativa MTP-3 deja de ser ventajosa con 4 o mas usuarios concurrentes segun el autor; en ese regimen conviene decodificacion batched plana.
- El repositorio ocupa 115.8 GB, por lo que la descarga y el almacenamiento requieren planificacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/ciruai/Mistral-5-Flash-422B-A24B-Ciru-CROWN
- Variante MASTERCLASS: https://huggingface.co/ciruai/Mistral-5-Flash-422B-A24B-Ciru-MASTERCLASS
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Wheel runtime incluida en el repo: `engine/hrx_loom-0.3.0+ciru.6-py3-none-manylinux_2_39_x86_64.whl` (ver `engine/README.md`)
- Licencia: `LICENSE.md` en el repositorio de Hugging Face
