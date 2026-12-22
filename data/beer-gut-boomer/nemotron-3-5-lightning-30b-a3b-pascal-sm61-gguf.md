# Beer-Gut-Boomer/Nemotron-3.5-Lightning-30B-A3B-Pascal-sm61-GGUF

## Resumen

Nemotron-3.5-Lightning-30B-A3B-Pascal-sm61-GGUF es una recuantización comunitaria, orientada a GPUs NVIDIA Pascal (sm_61), del modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16. El trabajo lo publica el usuario Beer-Gut-Boomer dentro de su colección "Pascal Factory", y su objetivo es ofrecer pesos GGUF de precisión controlada que funcionen con el hardware INT8 nativo (instrucción `__dp4a`) de tarjetas como GTX 1080 Ti, Tesla P40 o Quadro P6000, donde no hay Tensor Cores.

El modelo base es un MoE de 30B parámetros totales con 3B activos (según el identificador), lo que permite un coste de inferencia por token propio de un modelo de ~3B pese a almacenar 30B. La recuantización aplica un pipeline de cuatro etapas con upcast a BF16 en FP64, adaptación QAT-LoRA con estimador straight-through sobre Q4_K, calibración imatrix en BF16 y cuantización lineal final (Q4_1 y Q8_0) con tensores sensibles en F32/Q8_0. El repo ocupa 88,1 GB y contiene dos ficheros GGUF de ~31 GiB cada uno.

Es relevante para desarrolladores con hardware Pascal o estaciones de trabajo antiguas que quieren ejecutar un MoE moderno sin recurrir a GPUs con Tensor Cores, aunque el autor advierte de que los ficheros requieren su motor `pf-engine` y no funcionan correctamente en `llama.cpp` u Ollama estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según identificador del modelo base); detalles internos no disponibles |
| Parametros totales | 30B (según identificador); recuento sin verificar |
| Parametros activos | 3B (según identificador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_1, Q8_0 (lineal, par); tensores sensibles en F32/Q8_0; sin IQ*, Q3_K ni Q5_K |
| Idiomas soportados | no disponibles |
| Licencia | openmdw-1.1 (pesos base); tooling AGPL-3.0-or-later |
| Formato de pesos | GGUF v3 |
| Tamano del repo | 88,1 GB |
| Ficheros | `nemotron-3.5-lightning-30b-a3b-PF-Q4_1.gguf` (31,15 GiB), `nemotron-3.5-lightning-30b-a3b-PF-Q8_0.gguf` (31,28 GiB) |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 30B parámetros totales y 3B activos, según el identificador. La model card menciona routers, normas, estados SSM/Mamba-2 y controladores de bucle, lo que sugiere una arquitectura híbrida con componentes SSM, aunque no se detalla la proporción ni el diseño exacto. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

La recuantización de Beer-Gut-Boomer sigue un pipeline de cuatro etapas: (1) upcast sin pérdida a BF16 usando escalas FP64, con `NVIDIA_TF32_OVERRIDE=0` y sin intermedios F16; (2) adaptación QAT-LoRA con ruido Q4_K de grupo 32 mediante straight-through estimator y fusión en FP64, con fallback a imatrix BF16 si no hay VRAM suficiente; (3) calibración con `llama-imatrix` en BF16 sobre un corpus de código, Python y propósito general; (4) cuantización lineal final en una sola pasada con Q4_K/Q6_K/Q8_0 o fallback Q4_1/Q8_0 cuando la dimensión no es múltiplo de 256. El autor afirma que esta receta recupera precisión perdida frente a cuantizaciones FP4 de origen y que evita los costes de IQ4_NL en Pascal (9 operaciones ALU por lookup int32).

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Razonamiento y generación de código: el corpus de calibración incluye código y Python, y el ajuste QAT-LoRA se hizo sobre datos de coding/reasoning.
- Soporte de cuantización para inferencia en GPUs Pascal sm_61 con `__dp4a`.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponibles.
- Tool calling, agentes, visión, audio o modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia en GPUs Pascal heredadas: ejecutar un MoE de 30B/3B en GTX 1080 Ti (simple o dual), Tesla P40 o Quadro P6000 aprovechando `__dp4a`; el autor reporta 60–130+ tok/s en tarjetas de 120–300 USD.
- Servidores de bajo presupuesto: desplegar un modelo conversacional en estaciones de trabajo x86 con Pascal y 48 GB (dual P40 o dual P6000) sin adquirir hardware con Tensor Cores.
- Asistencia de código en local: usar el fichero Q4_1 con `llama-cli` o `pf-engine` para autocompletado y generación de código en entornos sin GPU moderna, apoyándose en la calibración sobre corpus de código.
- Prototipado de agentes conversacionales: el tag `conversational` y la compatibilidad con endpoints permiten integrarlo en pruebas de pipelines multi-turno, siempre que se valide el soporte de tool calling (no confirmado).
- Evaluación de recuantizaciones: como referencia para comparar fidelidad de Q4_1/Q8_0 con QAT-LoRA frente a cuantizaciones estándar en hardware sin Tensor Cores.
- Reproducción de investigación: verificar el pipeline de upcast FP64, QAT-LoRA e imatrix descrito por el autor con los checksums publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor cita cifras de throughput (60–130+ tok/s en GTX 1080 Ti, P40 y P6000) y una comparación de divergencia KL de IQ4_NL frente a Q8_0 (0,0095 vs 0,0030) atribuida a un benchmark externo de ggml-org, pero no se aportan resultados de MMLU, HumanEval, GSM8K ni similares para este modelo.

## Requisitos de hardware

- VRAM estimada: los ficheros pesan ~31 GiB cada uno; el autor sugiere 48 GB (dual Tesla P40 o dual Quadro P6000) incluyendo margen para KV cache.
- GPU recomendadas: dual Tesla P40, dual Quadro P6000 (48 GB); también se mencionan GTX 1080 Ti simple o dual (22 GB con tensor-split), GT 1030, GTX 1050 Ti, 1060, 1070, 1080.
- Consumer GPU: cabe en configuraciones dual-GPU Pascal; en una sola GTX 1080 Ti (11 GB) no cabe el fichero completo de 31 GiB.
- Despliegue: `pf-engine` (motor propio del autor), `llama-cli` con `-ngl 99` y tensor-split `-sm row -ts 1,1` para dual 1080 Ti; el autor advierte de que los ficheros fallan en Ollama o llama.cpp estándar.
- Latencia y throughput: 60–130+ tok/s según el autor en GPUs Pascal de 120–300 USD; no verificado de forma independiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-3.5-Lightning-30B-A3B-Pascal-sm61-GGUF | 30B totales / 3B activos | no disponible | openmdw-1.1 | GGUF en HF (repo comunitario) |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales / 3B activos | no disponible | openmdw-1.1 | BF16 en HF (oficial) |
| Cuantizaciones GGUF estándar del mismo base (Q4_K_M, IQ4_NL) | 30B totales / 3B activos | no disponible | openmdw-1.1 | GGUF en HF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo falla en Ollama y llama.cpp estándar; requiere `pf-engine` o invocaciones específicas de `llama-cli`.
- Q4_1 no es equivalente a Q4_K_M; la calidad puede diferir de cuantizaciones estándar.
- El recuento de parámetros (30B/3B) procede del identificador y está sin verificar.
- No hay información sobre sesgos, idiomas soportados, contexto máximo ni riesgo de alucinación.
- La licencia openmdw-1.1 aplica a los pesos base; el tooling del autor es AGPL-3.0-or-later, lo que puede afectar a integraciones.
- El repositorio tiene 0 descargas y 1 like, sin validación independiente de las afirmaciones de fidelidad y velocidad.
- El pipeline QAT-LoRA y la calibración imatrix son afirmaciones del autor no auditadas externamente.
- Uso comercial: permitido por openmdw-1.1 según el autor (tier GREEN_PERMISSIVE), pero conviene revisar los términos completos de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Nemotron-3.5-Lightning-30B-A3B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Guía de arquitectura sm_61: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Colección completa: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Colección GP102 Flagship: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-gp102-flagship-tier-1148-gb-6b28a1b89c724b64abd44f31
- Estudio económico: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/economics.html
- Philosophy Paper: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/philosophy.html
- Monitor en vivo: https://hypo30285.github.io/pascal-factory-monitor/
