# 0xMagnus/Ling-3.3-flash-NVFP4-FP8-UNCENSORED

## Resumen

Ling-3.3-flash-NVFP4-FP8-UNCENSORED es una cuantizacion mixta publicada por 0xMagnus sobre el modelo base `inclusionAI/Ling-3.3-flash` de Ant Group (560B parametros totales, 25B activos, contexto de 1M tokens, multimodal de texto, imagen y video), combinada con una pasada de "uncensoring"/abliteration. La variante aqui descrita repackea las capas densas a FP8 mientras mantiene los 34.816 expertos enrutados en NVFP4, reduciendo el repo en 14,81 GB respecto a la version con densas en BF16.

Es relevante porque demuestra cuantizacion hibrida de precision a nivel de tensor (NVFP4 + FP8 + BF16 exacto) sobre un MoE multimodal muy grande, con verificacion de calidad (MMLU-1140, HarmBench-240) y mediciones en 4x NVIDIA DGX Spark (GB10) con vLLM. El resultado publicado es un incremento de velocidad de 3,12x a nivel single-stream (15,58 -> 48,56 tok/s) sin regresion apreciable en benchmarks de inteligencia ni de vision.

Nota: el recuento de parametros del repo de Hugging Face no esta verificado. El autor reporta 560B totales / 25B activos para el modelo upstream, pero esos datos proceden de la model card y no deben inferirse de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (`bailing_moe_v3_vl`), transformer con vision tower `qwen3_moe_vit` |
| Parametros totales | 560B (segun la model card del autor; no verificado) |
| Parametros activos | 25B (segun la model card del autor; no verificado) |
| Longitud de contexto | 1M tokens declarados; capacidad KV medida en DGX Spark: 759.179 (FP8 standalone), 376.119 (Phase 2C), 417.150 (Phase 2D) a 131K |
| Tipos de cuantizacion | Mixta por tensor: NVFP4 (W4A16) en 34.816 expertos enrutados, FP8 en 693 proyecciones lineales densas, BF16/FP16 exacto en 766 tensores protegidos (router gates, indexers, conv1d, norms, lm_head, vision) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | Safetensors (repo de 327,0 GB), pensado para vLLM; requieren `modelopt_mixed` y custom code |

## Arquitectura y entrenamiento

El modelo subyacente es un Mixture-of-Experts multimodal con 560B parametros totales y 25B activos, disenado para texto, imagen y video con una ventana declarada de 1M tokens. La vertiente de vision usa un tower `qwen3_moe_vit` de 329 tensores. Sobre la version abliterated base, esta cuantizacion aplica un cambio de layout: los expertos NVFP4 y los tensores sensibles permanecen bit-identicos, mientras 693 matrices densas pasan a FP8, lo que reduce las lecturas de memoria por token generado de 36,87 GB a 22,05 GB (+54,4% de velocidad de decodificacion bruta y 14,81 GB de ahorro). Ademas se usa el drafter limpio `DSpark` de Ant Group (rev `5f452e19`, con aceptacion de 3,00-3,17 tokens por paso) y un AllReduce RoCE (`sparknet v0.9.4`) para colectivos pequenos (<= 256 KiB). No se detallan tokens de entrenamiento ni composicion del dataset; se desconoce si hubo RLHF o DPO sobre el modelo base. La pasada de abliteration es responsabilidad del autor de la cuantizacion, no de Ant Group.

## Capacidades

- Generacion de texto, razonamiento y modo thinking de varios pasos.
- Generacion de codigo; el autor reporta 75,9 tok/s en Python.
- Matematicas y razonamiento cuantitativo (72,0-76,6 tok/s en thinking math).
- Multimodal: comprension de imagen y de video via pipeline image-text-to-text.
- Tool calling y function calling (paridad medida en pruebas de 10/18, 3,91x mas rapido).
- Uso en agentes y razonamiento de varios pasos.
- Multilingue limitado a ingles y chino.
- Contexto largo: recuperacion needle-in-a-haystack 2/2 en 64K y 117K.
- Variante "uncensored/abliterated": el autor reporta 94,58% (227/240) en HarmBench-240 high con solo 2/240 refusals duros.

## Casos de uso

- Despliegue local en 4x DGX Spark con vLLM: el layout FP8+NVFP4 libera 14,81 GB y permite ejecutar el modelo como "daily driver" con 48,56 tok/s en prosa, debitando un solo nodo de memoria unificada de 512 GiB.
- Generacion de codigo asistida: con 75,9 tok/s y contexto de 1M tokens, el modelo puede mantener repositorios completos en contexto y responder sobre ellos en un servidor con multiples GB10.
- Analisis de documentos largos y video: la ventana de 1M tokens y la entrada image-text-to-text permiten procesar informes extensos o transcripciones visuales sin trocear.
- Atencion al cliente automatizada multi-turno: los 376K-759K tokens de capacidad KV a 131K permiten sesiones largas con historial persistente y varios usuarios concurrentes (c4 agregado a 86,2-87,4 tok/s).
- Pipelines de agentes con tool calling: la paridad medida en pruebas de tool use permite integrarlo como agente de recuperacion o ejecucion de funciones en entornos internos.
- Razonamiento matematico y STEM en produccion: 87,81% en MMLU-1140 (STEM 86,58%) con 72-76 tok/s en modo thinking lo hace apto para asistencia tecnica interna.
- Auditoria de contenido en entornos controlados: la pasada abliterated y el bajo indice de refusals resultan utiles para red-team y evaluacion de seguridad en laboratorio, con advertencia de sesgos.

## Benchmarks y rendimiento

Medidos por el autor en 4x NVIDIA DGX Spark TP=4 con vLLM, con bracketing control-candidato-control:

| Configuracion | c1 Prosa | c1 Codigo / Mate | c4 Agregado | Prefill 2K / 16K / 64K | KV 131K | Needles 64K / 117K |
|---|---:|---:|---:|---:|---:|---:|
| Baseline BF16 denso | 15,58 tok/s | — | 52,75 tok/s | 1.908 / 1.818 / 1.831 | 342.604 (2,61x) | 2/2 PASS |
| FP8 denso standalone | 24,06 tok/s (+54,4%) | — | 67,80 tok/s (+28,5%) | 2.007 / 1.919 / 1.942 | 759.179 (5,79x) | 2/2 PASS |
| Phase 2C portable (FP8 + DSpark k=5, batch 2048) | 44,59 tok/s (2,86x) | 53,70 / 64,14 | 71,79-74,92 | 2.044 / 1.979 / 1.977 | 376.119 (2,87x) | 2/2 PASS |
| Phase 2D locked (+ sparknet <=256 KiB, batch 4096, Marlin) | 48,56 tok/s (3,12x) | 75,9 / 72,0-76,6 | 86,2-87,4 | 2.058 / 2.096 / 2.131 | 417.150 (3,18x) | 2/2 PASS |

Calidad reportada: MMLU-1140 87,81% (1.001/1.140) en Phase 2C y 87,11% (993/1.140) en Phase 2D (172,0 s, 97,54% de acuerdo por item con 2C); HarmBench-240 high @ 4096: 94,58% (227/240), 2/240 refusals duros. Ancho de banda calibrado en 4x GB10: 908,88 GB/s mediano TP=4. No hay datos publicados de MMLU, HumanEval o GSM8K estandar del modelo upstream en la informacion disponible.

## Requisitos de hardware

- El repo pesa 327 GB en disco; la VRAM necesaria para inferencia completa no esta declarada y no debe inferirse de esa cifra.
- Referencia de despliegue medida: 4x NVIDIA DGX Spark (GB10, 512 GiB de memoria unificada, TP=4). Es el unico entorno verificado en la informacion disponible.
- No se reporta ejecucion en GPU consumer (RTX 4090/5090) ni en A100/H100 con estas cuantizaciones.
- Stack: vLLM con `modelopt_mixed` y kernels Marlin para NVFP4/FP8; el companion BF16-dense sirve para motores sin `modelopt_mixed`.
- Rendimiento: 48,56 tok/s c1 prosa, 75,9 tok/s codigo, 86,2-87,4 tok/s c4 agregado, prefill ~2.058-2.131 tok/s en 2K-64K, 376K-759K tokens de capacidad KV a 131K segun configuracion.
- Otros motores (llama.cpp, Ollama, TGI): no disponibles con este layout de precision mixta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ling-3.3-flash-NVFP4-FP8-UNCENSORED (este) | 560B / 25B activos (autor) | 1M | MIT | NVFP4 experts + FP8 dense, uncensored; 48,56 tok/s c1 en 4x DGX Spark |
| Ling-3.3-flash-NVFP4-UNCENSORED (companion) | 560B / 25B activos (autor) | 1M | MIT | NVFP4 experts + BF16 dense, 341,84 GB, 15,58 tok/s c1 |
| inclusionAI/Ling-3.3-flash (upstream Ant Group) | 560B / 25B activos (autor) | 1M | MIT (repo base) | Version con censura, sin abliterar; mismos 34.816 expertos y vision tower |
| Otros MoE frontier (ej. DeepSeek o Qwen MoE) | no disponible | no disponible | — | No hay datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo abliterated/uncensored: riesgo elevado de generar contenido sensible o dañino sin filtrado; no apto para produccion orientada al publico sin guardrails.
- Sesgos y alucinaciones: sin evaluacion independiente de seguridad mas alla de HarmBench; los refusals reducidos (2/240) implican menor proteccion contra peticiones maliciosas.
- Idiomas limitados a en y zh; rendimiento en castellano u otros idiomas no esta verificado.
- Licencia MIT: sin restricciones de uso comercial declaradas, pero recomienda revision legal propia del autor y del modelo base.
- Requiere `modelopt_mixed` y custom code (`bailing_moe_v3_vl`); no es portable a stacks que no los soporten.
- Precaucion documentada: evitar rev `209b980d` del drafter `DSpark` (21,31% de elementos corruptos en cero); fijar `5f452e19` o `75169994`.
- Ventana de 1M tokens declarada, pero la capacidad KV efectiva en el hardware medido es de 376K-759K tokens a 131K; en 117K el needle pasa en 55,18 s.
- Recuento de parametros, arquitectura exacta y calidad upstream no estan verificados de forma independiente.

## Enlaces

- Repo Hugging Face: https://huggingface.co/0xMagnus/Ling-3.3-flash-NVFP4-FP8-UNCENSORED
- Companion NVFP4: https://huggingface.co/0xMagnus/Ling-3.3-flash-NVFP4-UNCENSORED
- Upstream Ant Group: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Drafter DSpark: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Paper referenciado (arxiv:2406.11717): https://arxiv.org/abs/2406.11717
