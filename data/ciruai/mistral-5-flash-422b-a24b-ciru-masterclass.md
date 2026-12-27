# ciruai/Mistral-5-Flash-422B-A24B-Ciru-MASTERCLASS

## Resumen

Mistral 5 Flash 422B A24B · Ciru MASTERCLASS es una release cuantizada y optimizada del modelo multimodal Mistral 5 Flash 422B A24B, publicada por el usuario ciruai (ciru) sobre el checkpoint base mistralai/NemoChonk-Flash-422B-A24B-Preview. Se trata de un modelo MoE (Mixture of Experts) de 422.000 millones de parámetros totales con 24.000 millones activos por token, con capacidad de visión (codificador Pixtral) y pipeline image-text-to-text.

La release no es un entrenamiento nuevo, sino una cuantización especializada: los 512 expertos enrutados por capa MoE se comprimen a 1,85 bpw en formato CVQ-v3 (cuantizador trellis con LDLQ ponderado por Hessian), mientras el tronco denso y el lm_head se cuantizan a 3–4 bits (G3/G4/G6U). El resultado son 103,39 GiB de pesos (100,23 GiB de LLM más 3,16 GiB de visión en BF16 sin pérdida), diseñados para caber íntegramente en la memoria unificada de 128 GB de un AMD Strix Halo (gfx1151) sin offload a SSD.

Es relevante ahora porque demuestra que un modelo de 422B de parámetros totales puede ejecutarse en un solo chip de consumo profesional con decodificación especulativa MTP-3, manteniendo una fidelidad alta frente al modelo de referencia (KL de 0,055 y coincidencia Top-1 del 92,9% en conjuntos held-out de 65K tokens) y ofreciendo velocidades de 27–35 t/s en decodificación de un usuario.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con atención DSA Top-2048 y codificador de visión Pixtral |
| Parametros totales | 422B (422.000 millones) |
| Parametros activos | 24B (24.000 millones) |
| Longitud de contexto | 64K–122K tokens (probado en NIAH sin caché a 23K, 47K y 96K; MTP-3 shortlist de 64K; coding-agent probado hasta 122K) |
| Tipos de cuantizacion | CVQ-v3 P4 1,85 bpw (expertos enrutados); G3/G4/G6U (tronco denso y lm_head); BF16 sin pérdida (visión); F16 (KV cache) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (nombre de licencia "other" en metadatos) |
| Formato de pesos | Safetensors (repositorio hrx-loom; incluye m5flash-shortlist64k.safetensors) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE con 512 expertos enrutados por capa, atención DSA (Top-2048) y soporte de visión mediante un codificador Pixtral. Sobre el checkpoint base se aplica una cuantización personalizada CVQ-v3: un cuantizador trellis con cuantización de vectores y LDLQ ponderado por Hessian aplicado a los 512 expertos enrutados de cada capa MoE, con un presupuesto de 1,85 bpw en formato P4. El tronco denso y el lm_head se comprimen a G3/G4 (3–4 bits) con selección puntual de G6U. La torre de visión Pixtral permanece en BF16 (3,16 GiB), sin pérdida. El KV cache se almacena en F16 exacto.

En la parte de runtime, la release incorpora kernels Loom para gfx1151 (AMD Strix Halo): scatter paralelo de MoE en prefill (@g_nc_moe_scatter_x), aliasing de scratch con 5 pools disjuntos (-2,62 GB de GTT con prefill_capacity=4096), atención DSA Top-2048 con WMMA F16 sin spills y argmax fusionado G4 MTP-3 sobre 64K. La decodificación especulativa MTP-3 se alinea bit a bit con la decodificación autoregresiva (AR == MTP-3 en greedy). No se han publicado datos sobre el entrenamiento original del checkpoint base (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto, razonamiento, código, matemáticas y prosa (medido con batería de calidad 22/22 PASS).
- Visión multimodal: codificador Pixtral en BF16, soporte de hasta 768 imágenes por conversación.
- Tool calling y function calling: 5/5 ya probados en la batería de calidad con tool calls Mistral v15.
- Agentes de programación multi-turno: probado con coding-agent replay hasta 122K de contexto.
- Razonamiento de múltiples pasos y modo de pensamiento (etiquetas think implícitas en el modelo base; la model card no detalla el mecanismo).
- Capacidades multilingües: 10 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Decodificación especulativa MTP-3 con shortlist de 64K, con paridad bit a bit en greedy.
- Long-context funcional: NIAH sin caché a 23K, 47K y 96K tokens.
- Multiplexación de usuarios concurrentes (C=1 hasta C=16 medido; backfill de slots no potencia de 2 en el runtime actualizado).

## Casos de uso

- Agentes de codificación interactivos: el modelo mantiene sesiones largas (hasta 122K tokens) con decodificación MTP-3 de 20–25 t/s y 163/164 en HumanEval; adecuado para asistentes de IDE o pipelines de CI/CD que requieran razonamiento sobre repositorios completos.
- Atención al cliente automatizada multi-turno: la ventana de contexto de 64K–122K y el cache de prefijo multimodal permiten conversaciones largas con historial extenso sin reenviar todo el contexto.
- Análisis de documentos con imágenes: la torre Pixtral BF16 (768 imágenes por conversación) permite procesar informes con gráficos, capturas de pantalla o tablas escaneadas con calidad de referencia.
- Generación de código en producción: tool calling validado (5/5 en batería Mistral v15) y 10/10 en tareas de matemáticas/código/JSON, apto para integrarse en pipelines automatizados de revisión, tests o migraciones.
- Investigación de razonamiento con contextos largos: NIAH a 96K sin caché valida el uso en tareas de recuperación de información en corpus extensos, useful para agentes de research.
- Despliegue en hardware de consumo profesional: un solo AMD Strix Halo de 128 GB ejecuta el modelo sin offload; útil para desarrollo local de aplicaciones de IA generativa de gran escala.
- Servidores multiusuario low-cost: throughput agregado de 50,5 / 63,3 / 71,1 t/s con 4 / 8 / 16 usuarios, adecuado para equipos pequeños que no quieren invertir en clústeres de GPU.

## Benchmarks y rendimiento

| Benchmark | MASTERCLASS | CROWN | EXL3 1.75bpw | Referencia (MXFP4+BF16 nativo) |
|---|---:|---:|---:|---:|
| KL held-out | 0,055 | 0,051 | 0,094 | — |
| Top-1 match held-out | 92,9% | 93,3% | 91,5% | — |
| Top-10 match held-out | 99,9% | 99,9% | 99,6% | — |
| KL razonamiento | 0,111 | 0,106 | 0,137 | — |
| Top-1 razonamiento | 91,1% | 91,6% | 90,1% | — |
| HumanEval (164 tasks, pass@1) | 163/164 (99,4%) | 164/164 (100%) | no disponible | no disponible |

Rendimiento en AMD Strix Halo 128 GB (medido):

| Métrica | MASTERCLASS | CROWN |
|---|---:|---:|
| Decode 1 usuario (corto, MTP-3 64K) | 27–35 t/s (27,0 Python · 28,1 prosa · 35,5 math) | 24–27 t/s (23,5 · 24,8 · 26,9) |
| Coding-agent decode 1 usuario (2K / 50K / 122K) | 25,3 / 21,8 / 20,3 t/s | 20,0 / 17,7 / 16,2 t/s |
| Decode agregado multiusuario (4 / 8 / 16) | 50,5 / 63,3 / 71,1 t/s | 42,4 / 56,4 / 62,4 t/s |
| Prefill sin caché (3,7K / 7,4K / 16K / 65K) | 491 / 524 / 580 / 567 t/s | 517 / 531 / 589 / 574 t/s |

Batería de calidad rápida: 22/22 PASS (5/5 tool calls Mistral v15, 10/10 matemáticas/código/JSON, 3/3 NIAH sin caché a 23K/47K/96K, 4/4 checks de visión Pixtral BF16).

## Requisitos de hardware

- VRAM/memoria estimada: 103,39 GiB (100,23 GiB LLM + 3,16 GiB visión). Requiere memoria unificada de 128 GB; el runtime usa --memory_bytes=121000000000 y GTT de 2,62 GB liberado con los 5 pools.
- GPU recomendadas: AMD Strix Halo (gfx1151, 128 GB de memoria unificada) como objetivo de diseño. No hay datos de soporte en A100, H100 ni RTX 4090 para esta release.
- ¿Cabe en GPU de consumo? No en RTX 4090 (24 GB), ni en A100 40/80 GB, ni en H100 80 GB. Solo en Strix Halo 128 GB (o hardware con 121+ GB de memoria).
- Opciones de despliegue: runtime hrx-loom 0.3.0+ciru.6 (wheel incluida en el repo), servidor loom-serve con --preset=chat, --device='amdgpu://?completion_spin_ns=4294967295', --pool_backing=elastic. No hay soporte anunciado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput: ver tabla de benchmarks. Decode de 27–35 t/s en un usuario; agregado de hasta 71,1 t/s con 16 usuarios; prefill de 491–580 t/s. Para 4 o más usuarios concurrentes se recomienda decodificación batched simple (sin MTP-3).

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Mistral 5 Flash 422B A24B · Ciru MASTERCLASS | 422B | 24B | 64K–122K | mistral-5-ecosystem-open-weight-license | Hugging Face (hrx-loom, 197 descargas, 7 likes) | 103,39 GiB; 27–35 t/s; 99,4% HumanEval |
| Mistral 5 Flash 422B A24B · Ciru CROWN | 422B | 24B | 64K–122K | mistral-5-ecosystem-open-weight-license | Hugging Face (mismo autor) | 107,74 GiB; 24–27 t/s; 100% HumanEval; mayor fidelidad (KL 0,051) |
| EXL3 1.75bpw | no disponible | 24B | no disponible | no disponible | no disponible | 91,5% Top-1 held-out; KL 0,094 |
| Modelo base (NemoChonk-Flash-422B-A24B-Preview) | 422B | 24B | no disponible | no disponible | Hugging Face | Referencia MXFP4+BF16 nativo |

## Limitaciones y advertencias

- Licencia "mistral-5-ecosystem-open-weight-license" con restricciones no detalladas en la información disponible; revisar LICENSE.md antes de uso comercial.
- Solo cubre atributos de hardware AMD Strix Halo (gfx1151) y Linux x86-64; no hay soporte documentado para CUDA, vLLM, llama.cpp, Ollama ni TGI.
- Requiere 121+ GB de memoria unificada; no es desplegable en GPUs convencionales de 80 GB o menos.
- La cuantización introduce degradación frente al modelo nativo: KL de 0,055 en held-out y 0,111 en razonamiento; Top-1 de 92,9% / 91,1%. Para tareas sensibles, CROWN ofrece mayor fidelidad (KL 0,051) a cambio de menor velocidad.
- Riesgo de alucinación inherente a un modelo de este tamaño; la model card no publica tasas de alucinación en tareas abiertas.
- MTP-3 es útil para 1 usuario o hasta 3 concurrentes; con 4+ usuarios se recomienda decodificación batched simple (la ganancia de MTP-3 puede invertirse).
- Contexto máximo probado: 122K en coding-agent y 96K en NIAH sin caché; no hay datos más allá de 122K.
- El modelo de visión soporta hasta 768 imágenes por conversación; no se especifican limitaciones de resolución.
- Repositorio joven (creado el 2026-12-24, 197 descargas); no hay documentación de entrenamiento original ni de sesgos del checkpoint base.
- El tag "other" en metadatos junto al nombre de licencia específico requiere verificación manual para cumplimiento.

## Enlaces

- [Hugging Face: ciruai/Mistral-5-Flash-422B-A24B-Ciru-MASTERCLASS](https://huggingface.co/ciruai/Mistral-5-Flash-422B-A24B-Ciru-MASTERCLASS)
- [Hugging Face: ciruai/Mistral-5-Flash-422B-A24B-Ciru-CROWN](https://huggingface.co/ciruai/Mistral-5-Flash-422B-A24B-Ciru-CROWN)
- [Modelo base: mistralai/NemoChonk-Flash-422B-A24B-Preview](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)
- Repositorio: engine/README.md (incluido en el repo de Hugging Face)
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
