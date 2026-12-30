# ciruai/Mistral-5-Flash-422B-A24B-Ciru-MASTERCLASS

## Resumen

Mistral 5 Flash 422B A24B · Ciru MASTERCLASS es una cuantizacion comunitaria publicada por ciruai sobre el modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, un modelo MoE multimodal de 422.000 millones de parametros totales y 24.000 millones activos. Se distribuye en formato propietario Loom (hrx-loom) con un peso total de 103,39 GiB, disenado de forma explicita para ejecutarse integramente en una unica APU AMD Strix Halo de 128 GB de RAM unificada (gfx1151) sin offload a SSD.

La propuesta tecnica combina cuantizacion CVQ-v3 de 1,85 bits por peso en los 512 expertos enrutados de cada capa MoE, tronco denso y lm_head en G3/G4/G6U (3-4 bits), vision encoder Pixtral en BF16 sin perdida (3,16 GiB) y cache KV en F16 exacta. Frente a la variante CROWN del mismo autor, sacrifica una fraccion minima de fidelidad (KL 0,055 frente a 0,051) a cambio de un ~20 % mas de velocidad de decodificacion y 4,35 GiB adicionales de contexto KV.

Es relevante porque demuestra que un modelo de escala 422B/24B activos con vision, soporte multilingue en 10 idiomas y decodificacion especulativa MTP-3 puede operar en hardware consumer de gama alta (APU AMD) con decodificacion de 27-35 tokens/s en un solo usuario, algo impensable hace un ano en esta clase de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision, vision encoder Pixtral) |
| Parametros totales | 422B |
| Parametros activos | 24B |
| Longitud de contexto | No disponible de forma explicita; verificado con NIAH hasta 96K y decodificacion medida hasta 122K |
| Tipos de cuantizacion | CVQ-v3 P4 1,85 bpw (expertos enrutados), G3/G4/G6U (tronco denso y lm_head), BF16 (vision encoder), F16 (cache KV) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en HF) |
| Formato de pesos | Loom (hrx-loom 0.3.0+ciru.7), safetensors con shortlist especulativo (`m5flash-shortlist64k.safetensors`) |
| Tamano del repo | 111,1 GB (103,39 GiB de pesos efectivos) |
| Tarea / pipeline | image-text-to-text (VLM) |
| Modelo base | mistralai/NemoChonk-Flash-422B-A24B-Preview (relacion: quantized) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) multimodal: un transformer con 512 expertos enrutados por capa, de los cuales se activan 24B parametros por token, mas un vision encoder Pixtral en BF16 que procesa imagenes hasta un maximo de 768 imagenes por conversacion. No consta informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion disponible; esos datos corresponderian al modelo base de Mistral, no al release cuantizado de ciruai.

La innovacion principal de este release es la cuantizacion CVQ-v3 con trellis y LDLQ ponderado por Hessiano aplicada a los expertos enrutados a 1,85 bpw, junto con decodificacion especulativa MTP-3 (multi-token prediction con shortlist de 64K con fallback OOV) y kernels especificos para gfx1151: scatter paralelo de MoE en prefill, cinco pools de scratch con aliasing disjunto (-2,62 GB de GTT) y atencion DSA Top-2048 en F16 WMMA sin spills. El runtime hrx-loom 0.3.0+ciru.7 incluye reutilizacion de prefix cache multimodal y checkpoints de rollback previos a imagen para sesiones de agente largas.

## Capacidades

- Generacion de texto en 10 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Capacidad multimodal: comprension de imagen + texto con encoder Pixtral en BF16, hasta 768 imagenes por conversacion.
- Razonamiento: evaluado con bateria de razonamiento; KL 0,111 y Top-1 91,1 % frente a la referencia MXFP4+BF16.
- Codigo: HumanEval 163/164 (99,4 % pass@1).
- Matematicas y JSON estructurado: 10/10 en la bateria de calidad del autor.
- Tool calling / function calling: 5/5 en herramientas Mistral v15.
- Razonamiento multi-step y uso como agente de codigo con contexto largo (replay de coding agent medido hasta 122K).
- Decodificacion especulativa MTP-3 con paridad greedy bit-exacta frente a decodificacion autoregresiva (`AR == MTP-3`).
- Recuperacion de informacion en contexto largo: NIAH sin cache 3/3 a 23K, 47K y 96K.
- Atributos tecnicos de despliegue: prefix cache multimodal, batching multiplazar con escalado monotonico hasta C=16 tras la actualizacion del 2026-12-26.

## Casos de uso

- Agente de codigo interactivo en estacion de trabajo: el modelo mantiene conversaciones largas con codigo y herramientas (tool calling verificado 5/5) y logra 25,3 / 21,8 / 20,3 tokens/s en contextos de 2K / 50K / 122K, lo que permite iterar sobre repositorios grandes en una unica APU Strix Halo sin offload.
- Asistente de analisis de imagenes y documentos escaneados: el encoder Pixtral en BF16 procesa hasta 768 imagenes por hilo conversacional, adecuado para revision de capturas, diagramas o paginas de PDF en bucle de agente.
- Servicio multi-usuario local para equipos pequenos (4-8 personas): el batching escala de 50,5 tokens/s con 4 usuarios a 63,3 con 8 y 71,1 con 16 en la misma maquina, con prefix cache en disco (`--prefix_cache_dir`) para reutilizar conversaciones.
- Atencion al cliente en 10 idiomas: cubre en, fr, de, es, pt, it, ja, ko, ru, zh con funcionamiento local, sin enviar datos a terceros, lo que ayuda en requisitos de privacidad.
- Generacion y completado de codigo asistido: HumanEval 163/164 y soporte de tool calling permiten integrarlo en pipelines internos de generacion de tests, revision o refactorizacion automatizada.
- Analisis de informes y matematicas aplicadas: los 10/10 en math/JSON y la NIAH hasta 96K facilitan extraccion de cifras en documentos largos con salida JSON estructurada.
- Investigacion de cuantizacion y kernels AMD: el repo incluye `engine/`, `model.json.lock` (schema_version 2) e `info.json` (loom-card/3), util como referencia reproducible para medir CVQ-v3 y MTP-3 en gfx1151.
- Prototipos de vision-lenguaje sobre hardware sin NVIDIA: al estar orientado a gfx1151, sirve como base para aplicaciones de VLM en APUs AMD sin depende de GPUs dedicadas.

## Benchmarks y rendimiento

Metricas del autor frente a la referencia nativa (expertos MXFP4 + capas densas BF16) en conjuntos multi-dominio de 65K tokens (codigo, matematicas, chat con tool calling, prosa):

| Metrica | MASTERCLASS | Ciru CROWN | EXL3 1,75 bpw |
|---|---:|---:|---:|
| KL held-out | 0,055 | 0,051 | 0,094 |
| Top-1 match held-out | 92,9 % | 93,3 % | 91,5 % |
| Top-10 match held-out | 99,9 % | 99,9 % | 99,6 % |
| KL razonamiento | 0,111 | 0,106 | 0,137 |
| Top-1 razonamiento | 91,1 % | 91,6 % | 90,1 % |
| HumanEval (164 tareas, pass@1) | 163/164 (99,4 %) | 164/164 (100 %) | no disponible |

Rendimiento medido en Strix Halo de 128 GB (un usuario salvo indicacion):

| Escenario | MASTERCLASS | CROWN |
|---|---:|---:|
| Decode 1 usuario (prompt corto, MTP-3 64K) | 27-35 t/s (27,0 Python; 28,1 prosa; 35,5 mates) | 24-27 t/s (23,5; 24,8; 26,9) |
| Coding agent 2K / 50K / 122K | 25,3 / 21,8 / 20,3 t/s | 20,0 / 17,7 / 16,2 t/s |
| Agregado 4 / 8 / 16 usuarios | 50,5 / 63,3 / 71,1 t/s | 42,4 / 56,4 / 62,4 t/s |
| Prefill sin cache 3,7K / 7,4K / 16K / 65K | 491 / 524 / 580 / 567 t/s | 517 / 531 / 589 / 574 t/s |

Replay de coding agent con MTP off -> MTP-3: 18,6 -> 25,3 t/s a 2K, 17,0 -> 21,8 t/s a 50K, 15,2 -> 20,3 t/s a 122K (+30-36 % sobre decodificacion sin MTP). Bateria de calidad rapida: 22/22 PASS (5/5 tool calls Mistral v15, 10/10 math/code/JSON, 3/3 NIAH sin cache a 23K/47K/96K, 4/4 comprobaciones de vision Pixtral en BF16).

## Requisitos de hardware

- VRAM/RAM: 103,39 GiB de pesos totales (100,23 GiB LLM + 3,16 GiB vision) mas cache KV en F16; el autor recomienda 128 GB de RAM unificada y lanzar con `--memory_bytes=121000000000` (unos 121 GB). No cabe en GPUs consumer de 24 GB ni 48 GB.
- GPU recomendada: una unica APU AMD Strix Halo (gfx1151) con 128 GB de memoria unificada. No hay soporte documentado para A100, H100 ni RTX 4090.
- Cabe en consumer GPU? No en dedicadas: solo en APU AMD Strix Halo de 128 GB. En tarjetas de 24/48 GB no es viable sin offload, y este release esta pensado para "zero SSD offload".
- Despliegue: runtime Loom (`loom-serve`) con la wheel incluida `hrx-loom 0.3.0+ciru.7` (manylinux_2_39_x86_64), Linux x86-64 obligatorio. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Ajustes relevantes del servidor: `--preset=chat`, `--device='amdgpu://?completion_spin_ns=4294967295'`, `--pool_backing=elastic`, `--prefix_cache_dir`, `--heartbeat_ms=1000`.
- Latencia y throughput estimados: decodificacion 27-35 t/s por usuario, prefill 491-580 t/s segun longitud, agregado 50-71 t/s con 4-16 usuarios concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Flash Ciru MASTERCLASS (este) | 422B totales / 24B activos | hasta 96K verificado (decodificacion hasta 122K) | KL 0,055; HumanEval 99,4 %; 27-35 t/s 1 usuario | mistral-5-ecosystem-open-weight-license | Hugging Face (371 descargas, 9 likes) |
| Mistral 5 Flash Ciru CROWN | 422B / 24B activos | idem | KL 0,051; HumanEval 100 %; 24-27 t/s | idem | Hugging Face |
| EXL3 1,75 bpw (referencia de cuantizacion) | sobre el mismo base | idem | KL 0,094; Top-1 91,5 % | no disponible | no disponible |
| Mistral NemoChonk Flash 422B A24B Preview (base) | 422B / 24B activos | no disponible | linea base MXFP4+BF16 de las metricas | mistral-5-ecosystem-open-weight-license | Hugging Face |

No se dispone de comparativas con modelos de escala equivalente fuera del ecosistema Mistral.

## Limitaciones y advertencias

- Hardware exclusivo: solo funciona en AMD Strix Halo (gfx1151) con Linux x86-64 y 128 GB de RAM unificada; no hay puerto a CUDA ni soporte para vLLM, llama.cpp u Ollama.
- Licencia: `mistral-5-ecosystem-open-weight-license` con campo `license` como "other"; revisar `LICENSE.md` antes de cualquier uso comercial, ya que no es una licencia permisiva estandar.
- Fidelidad: la cuantizacion a 1,85 bpw introduce una deriva medible (KL 0,055; Top-1 92,9 %) frente al modelo nativo en MXFP4+BF16; en tareas sensibles al detalle puede ser apreciable.
- Repositorio de autor comunitario (ciruai) con 371 descargas y 9 likes en la fecha de la ficha: la validacion es del propio autor y conviene reproducir las metricas en el entorno propio.
- Contexto: la longitud maxima oficial no esta declarada; las verificaciones se detienen en 96K (NIAH) y 122K (decodificacion). No extrapolar mas alla sin pruebas propias.
- Decodificacion especulativa: segun el autor, con 4 o mas usuarios concurrentes conviene desactivar MTP-3 y usar batching simple para evitar caidas de rendimiento; la actualizacion del 2026-12-26 corrige la caida en valores de concurrencia no potencia de dos (C=3, C=5..7, C=9..15).
- Idiomas: 10 idiomas documentados; no se aportan evaluaciones por idioma, por lo que la calidad real en ja/ko/ru/zh no esta cuantificada.
- Alucinacion: riesgo estandar de los MoE cuantizados a baja precision; no hay evaluacion de factualidad en el material disponible.
- Tamano del repo (111,1 GB) y dependencia de la wheel `hrx-loom` especifica para gfx1151: cualquier cambio de version de la libreria o del firmware puede romper compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ciruai/Mistral-5-Flash-422B-A24B-Ciru-MASTERCLASS
- Variante CROWN asociada: https://huggingface.co/ciruai/Mistral-5-Flash-422B-A24B-Ciru-CROWN
- Modelo base: mistralai/NemoChonk-Flash-422B-A24B-Preview (disponible en Hugging Face bajo ese identificador)
- Documentacion del engine incluida en el repo: `engine/README.md`
- Metadatos y bundle: `info.json` (loom-card/3) y `model.json.lock` (schema_version 2)
- Licencia: `LICENSE.md` en la raiz del repositorio
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
