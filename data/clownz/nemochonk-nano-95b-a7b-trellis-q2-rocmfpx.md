# clownz/NemoChonk-Nano-95B-A7B-Trellis-Q2-ROCmFPX

## Resumen

NemoChonk-Nano-95B-A7B-Trellis-Q2-ROCmFPX es una cuantizacion nativa de 14 bits en formato ROCmTrellis (Q2_T_ROCMFPX) del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario clownz. El modelo original es un MoE hibrido de 95,2B de parametros totales con 6,7B activos, disenado para ejecutarse integramente en una unica GPU AMD RDNA4 (gfx1201) de 32 GiB, como la Radeon AI PRO R9700.

La relevancia de esta publicacion radica en que comprime un modelo de 95B a un unico fichero safetensors de 28,29 GiB (30,38 GB), con residencia 100% en VRAM para los 58 tensores MoE enrutados hasta 64K de contexto, y mantiene velocidades de generacion de hasta 115,87 tok/s mediante decodificacion especulativa con el modulo MTP integrado (3 pasos) o con DFlash2 externo.

El paquete esta pensado para el motor ROCmFPX-Engine (licencia MIT) sobre GPUs AMD RDNA4 con ROCm, y no es compatible con ecosistemas CUDA ni con motores de inferencia convencionales como vLLM o llama.cpp en su forma actual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido: 40 bloques (32x Gated Delta Product H=3, 8x DSA Sparse MQA top-2048, 4x Dense ClampedReLU2, 28x Latent Shortcut 512E/10A MoE), con MTP integrado de 3 pasos |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M nativo (verificado en 64K con VRAM completa; 21.107 tokens en prueba needle) |
| Tipos de cuantizacion | ROCmTrellis Q2_T_ROCMFPX (2,125 bpw, 14 bits efectivos) para expertos enrutados; tronco preservado de Q8_0; normas, gates, routers en F32 |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar |
| Licencia | mistral-5-ecosystem-open-weight-license (base); motor de inferencia MIT |
| Formato de pesos | safetensors de un solo fichero, pre-swizzled AMD_TILE16_SWIZ (formato rocmfpx_v1) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido con mezcla de expertos (MoE) de 95,2B parametros totales y 6,7B activos, estructurado en 40 bloques que combinan 32 capas Gated Delta Product con H=3, 8 capas de atencion dispersa DSA Sparse MQA con top-2048, 4 capas densas con activacion ClampedReLU2 y 28 capas MoE con Latent Shortcut de 512 expertos y 10 activos. Ademas incorpora un modulo MTP (multi-token prediction) de 3 pasos integrado para decodificacion especulativa y soporta 1M de contexto nativo.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si se emplearon tecnicas de RLHF o DPO. La cuantizacion Q2_T_ROCMFPX aplica un esquema Trellis de 14 bits con unpack sin tablas LUT (registro puro mediante `__umul24` y `sad_u8`), 68 bytes por cada 256 pesos, tiles de 1.088 bytes pre-swizzled. Los 341 tensores del tronco (proyecciones compartidas, token_embd, lm_head, FFN denso) se preservan sin perdida desde Q8_0, y 740 tensores (normas, gates de residual ancho, routers, Conv1D, decay/beta de GDP) se mantienen en F32 exacto. El tokenizador Tekken v15 (262.144 tokens de vocabulario, 1.000 especiales) esta embebido en la cabecera del safetensors.

## Capacidades

- Generacion de texto en 11 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh, ar).
- Razonamiento con modo thinking (etiquetas think `[THINK]`/`[/THINK]` en el tokenizador, con control de presupuesto de razonamiento).
- Generacion de codigo de alta precision (97,0% Pass@1 en HumanEval, 92,7% en HumanEval+).
- Tool calling y function calling mediante las etiquetas especiales `[AVAILABLE_TOOLS]`, `[TOOL_CALLS]` y `[ARGS]`.
- Agentica multi-paso y razonamiento encadenado apoyado en el modulo MTP integrado.
- Recuperacion en contexto largo (verificado needle exacto a 21.107 tokens con ventana de 32K).
- Decodificacion especulativa nativa via MTP de 3 pasos, o externa via DFlash2.
- Compatibilidad con API compatible OpenAI expuesta por ROCmFPX-Engine.

## Casos de uso

- Asistente de generacion de codigo en produccion sobre un unico R9700: el modelo alcanza 97,0% Pass@1 en HumanEval y 115,87 tok/s con MTP=2, lo que permite servir completado de codigo en tiempo real dentro de un IDE interno sin salida a la nube.
- Evaluacion agentica multi-paso: la combinacion de tool calling nativo (`[AVAILABLE_TOOLS]`/`[TOOL_CALLS]`) y 1M de contexto nativo lo hace apto para agentes que mantienen historial extenso y encadenan llamadas a APIs.
- Recuperacion documental de contexto largo: los resultados de needle-in-a-haystack exactos a 21K tokens con ventana de 32K permiten usarlo en QA sobre repositorios, contratos o informes extensos sin chunking agresivo.
- Chat multilingue para soporte: los 11 idiomas del tokenizador Tekken v15 (incluyendo ja, ko, ru, zh y ar) cubren casos de atencion al cliente internacional en una sola GPU.
- Inferencia privada on-premise con presupuesto de 32 GiB: los 95B se sirven completamente en VRAM con 0 GiB de offload a host/SSD hasta 64K de contexto, lo que evita fugas de datos fuera del centro de datos.
- Despliegue sobre flota AMD RDNA4: al usar ROCmFPX-Engine (MIT) sobre gfx1201, encaja en infraestructuras con R9700 u otras GPUs ROCm sin depender de CUDA.
- Investigacion de cuantizacion Trellis: el paquete documenta PPL de 3,59 en corpus mixto y 2,40 en codigo, util como referencia reproducible frente a esquemas E8 2-bit.
- Evaluacion comparativa de decodificacion especulativa: soporta tanto MTP interno como DFlash2 externo, lo que facilita estudios de throughput/aceptacion sobre hardware consumer de gama alta.

## Benchmarks y rendimiento

Mediciones publicadas por el autor sobre 1x AMD Radeon AI PRO R9700 (32 GiB, gfx1201), ROCmFPX-Engine @ 7b19fd1, `--batch 256`, KV=F16:

| Metrica | Resultado | Detalles |
|---|---:|---|
| HumanEval Pass@1 | 97,0% | 159/164 tareas, greedy, temperature=0,0 |
| HumanEval+ Pass@1 | 92,7% | 152/164 tareas, 80x tests expandidos |
| Velocidad media de decodificacion sostenida | 103,47 tok/s | 100.382 tokens generados |
| Velocidad mediana de decodificacion | 105,30 tok/s | — |
| Velocidad agregada de prefill | 488,71 tok/s | 27.809 tokens de prompt |
| Respuestas vacias / truncadas / bucles | 0 / 0 / 0% | — |
| Perplejidad corpus mixto | 3,5920 ± 0,0926 | 32 chunks de 8.192 tokens |
| Perplejidad corpus de codigo | 2,3967 ± 0,0765 | 32 chunks de 4.096 tokens |
| Needle-in-a-haystack 21.107 tokens | EXACT PASS | Con `--ctx 32768`, 39,08 s |
| Carga en frio | 3,7-4,9 s | Fichero unico con mmap |
| Prefill frio pp512 / pp2048 @ 32K | 687,0 / 530,4 tok/s | 58/58 tensores MoE en VRAM |
| Decode base (`spec=none`) | 78,36 tok/s | 2,17x frente a MXFP4 con spill a CPU |
| MTP=2 (`--spec mtp --draft-len 2`) | 115,87 tok/s | 68,5% aceptacion, mean_len=2,37 |
| MTP=3 (`--spec mtp --draft-len 3`) | 111,19 tok/s | 55,2% aceptacion, mean_len=2,65 |
| DFlash2 externo (B=8) | 83,96 tok/s | 54/56 tensores MoE en VRAM |

## Requisitos de hardware

- VRAM estimada: 28,29 GiB de pesos (30,38 GB) en fichero unico, con residencia verificada de 58/58 tensores MoE en VRAM dentro de ~31,86 GiB totales ocupados hasta 8K de contexto y 56/56 hasta 64K.
- GPU recomendada: 1x AMD Radeon AI PRO R9700 (32 GiB, gfx1201). Cualquier GPU AMD RDNA4 con >=32 GiB y ROCm compatible deberia poder ejecutarlo, aunque solo la R9700 esta verificada.
- No cabe en GPUs consumer AMD o NVIDIA estandar de 24 GiB; requiere >=32 GiB en una sola tarjeta. Con 2x 32 GiB el autor recomienda la variante MXFP4 de 51,40 GiB.
- Motor de despliegue: exclusivamente ROCmFPX-Engine (MIT) en su variante main >= 7b19fd1. No es compatible con vLLM, TGI, llama.cpp ni Ollama, al estar en formato pre-swizzled rocmfpx_v1.
- Latencia y throughput estimados en R9700: 78,36 tok/s sin especulacion, 115,87 tok/s con MTP=2, 687 tok/s de prefill en pp512 y 488,71 tok/s sostenido en HumanEval. Carga en frio en 3,7-4,9 s.
- Espacio en disco: ~30,4 GB libres para el safetensors unico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Trellis-Q2-ROCmFPX | 95,2B totales / 6,7B activos | 1M nativo (verificado 64K) | 97,0% HumanEval, 115,87 tok/s en R9700 | Mistral 5 Ecosystem Open-Weight | Hugging Face, 0 descargas, 0 likes; motor ROCmFPX-Engine |
| NemoChonk-Nano-95B-A7B-ROCmFPX (MXFP4) | 95,2B totales / 6,7B activos | No disponible | No disponible en la informacion proporcionada | Mistral 5 Ecosystem Open-Weight | Hugging Face, 51,40 GiB, requiere >=64 GiB VRAM |
| NemoChonk-Nano-95B-A7B-Preview (base, sin cuantizar) | 95,2B totales / 6,7B activos | 1M | No disponible | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| NemoChonk-Nano-95B-A7B-DFlash2 (modulo externo) | No disponible | No disponible | 83,96 tok/s como motor especulativo en R9700 | No disponible | Hugging Face (TensorFold) |

## Limitaciones y advertencias

- Estado de software ALPHA: el fichero depende de ROCmFPX-Engine y del formato rocmfpx_v1, y solo esta verificado en un commit concreto (`7b19fd1`). No hay garantia de compatibilidad con versiones futuras del motor.
- Cero adopcion publica: el repositorio registra 0 descargas y 0 likes, y se publico el 2026-12-26, por lo que carece de validacion independiente.
- Cuantizacion agresiva de los expertos a 2,125 bpw: aunque el autor reporta PPL de 3,59 en mixto y 2,40 en codigo, el riesgo de degradacion en tareas fuera del dominio de evaluacion no esta acotado.
- Riesgo de alucinacion no medido: no se han publicado metricas de factualidad ni de evaluacion de alucinacion; la cuantizacion Q2_T puede aumentar la tasa frente al modelo base.
- Recorte de la ventana de contexto: pese al 1M nativo, la verificacion de residencia completa en VRAM se detiene en 64K, y el rendimiento a 1M no esta medido.
- Dependencia hardware-primaria: solo compatible con GPUs AMD RDNA4 (gfx1201) con ROCm. En CUDA o Apple Silicon no hay ruta de ejecucion documentada.
- Restricciones de licencia: la licencia base Mistral 5 Ecosystem Open-Weight exige atribucion "2026 - Mistral" y puede contener restricciones adicionales de uso comercial detalladas en LICENSE.md, que no se reproduce aqui. El motor ROCmFPX-Engine es MIT.
- El modulo MTP integrado es el modo rapido soportado; DFlash2 externo degrada a 83,96 tok/s y deja 2 tensores MoE (54/56) fuera de VRAM.
- La integracion del tokenizador Tekken v15 en la cabecera del safetensors es un detalle no estandar, por lo que herramientas de terceros podrian no cargar el tokenizador correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/clownz/NemoChonk-Nano-95B-A7B-Trellis-Q2-ROCmFPX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor de inferencia ROCmFPX-Engine: https://github.com/charlie12345/ROCmFPX-Engine
- Variante MXFP4 (51,40 GiB, para >=64 GiB VRAM): https://huggingface.co/clownz/NemoChonk-Nano-95B-A7B-ROCmFPX
- Modulo especulativo DFlash2 externo: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
