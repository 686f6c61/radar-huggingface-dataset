# hstolte/ERNIE-5.5-Flash-Preview-HTR

## Resumen

ERNIE-5.5-Flash-Preview-HTR es una cuantización comunitaria del modelo ERNIE-5.5-Flash-Preview de Baidu, publicada por el usuario hstolte. Se trata de una variante MoE (mixture of experts) de aproximadamente 27.900 millones de parámetros totales según los pesos en safetensors, aunque la model card menciona una arquitectura de 280B MoE con contexto de 1M de tokens. El objetivo del proyecto es hacer viable la inferencia de un modelo de gran tamaño y contexto muy largo en una única máquina con GPU integrada AMD Strix Halo de 128 GB, mediante cuantización agresiva a ~3.13 bits por peso (NVFP4/HTR) y un runtime de servicio específico (vLLM HTR).

La propuesta técnica se apoya en tres piezas: un cuantizador propio denominado Halo Trellis (HTR) v0.3.0, los pesos cuantizados (versión v3 por defecto en la rama principal) y un runtime de servicio vLLM HTR v0.3.1 optimizado para RDNA 3.5 (gfx1151, Radeon 8060S). Incluye además un modelo borrador de decodificación especulativa (DSpark-5) para acelerar la generación.

Es relevante para desarrolladores que quieran ejecutar modelos de contexto largo en hardware de consumo o en estaciones con memoria unificada, sin depender de clústeres con GPUs de centro de datos. La licencia Apache 2.0 del modelo base facilita su uso comercial, aunque la ficha debe leerse con cautela: los benchmarks publicados son métricas de fidelidad de cuantización frente al modelo BF16 original, no benchmarks estándar de capacidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer con expertos enrutados; etiqueta `ernie5_5_moe` |
| Parámetros totales | 27.877.613.279 según safetensors; la model card declara 280B MoE (discrepancia no aclarada) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1M tokens (1.069.855 tokens KV retenidos en v0.3.1) |
| Tipos de cuantización | HTR (Halo Trellis) a ~3.13 bpw, NVFP4 para KV cache; pesos cuantizados, no BF16 |
| Idiomas soportados | en, zh (según tags de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizados), con subdirectorio `draft/` para el modelo borrador |
| Modelo base | baidu/ERNIE-5.5-Flash-Preview-BF16 |
| Tamaño del repo | 352.0 GB |
| Huella en memoria | ~111,87 GiB GTT (113,9 GiB total) en Strix Halo de 128 GB |
| Compresión | 5,48× frente a 558,4 GiB en BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de Baidu, etiquetado como ERNIE-5.5. La model card indica "280B MoE", pero el recuento real de parámetros en safetensors es de ~27,9B, lo que sugiere que la cifra de 280B podría referirse al modelo BF16 original completo o a una convención de marketing; no hay información suficiente para resolver la discrepancia. El modelo incorpora decodificación especulativa mediante un borrador de 3 capas (DSpark-5, 5,14 GiB en formato K2) que acelera la generación.

El trabajo de hstolte no es un reentrenamiento, sino una cuantización: el cuantizador HTR v0.3.0 aplica calibración multi-escala (2K, 4K, 8K) con BF16 Self-Gen, técnicas denominadas MaCa, `softp_sq_blend` para Hessians de MoE y CurveTQ para reajuste de escalas por fila ponderado por curvatura. La versión v3 reduce el error relativo medio de los expertos enrutados de 0,00829 (v1) a 0,00654 (v3), un -18,2% frente a v2 y -21,1% frente a v1, al mismo tamaño de 101,87 GiB. No se detallan los datos de entrenamiento originales del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto en inglés y chino, con contexto de hasta 1M de tokens.
- Razonamiento de múltiples pasos y tareas de tipo agente (la model card reporta evaluaciones `agentic_4k` y `agentic_hermes`).
- Generación de código y matemáticas (evaluaciones `code_4k`, `code_tools`, `baidu_math`).
- Capacidades STEM y factuales (evaluaciones `reasoning_stem`, `factual`).
- Decodificación especulativa integrada mediante el borrador DSpark-5 para reducir latencia.
- Servicio concurrente (B=4) con el runtime vLLM HTR v0.3.1.
- Muestreo nativo de Baidu (`temperature=1.0`, `top_p=0.95`, `do_sample=true`).
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Análisis de documentos largos: con 1M de tokens de contexto, el modelo puede procesar contratos, informes anuales o expedientes completos en una sola pasada, sin fragmentación, en una estación con Strix Halo.
- Asistentes de código en local: la evaluación `code_4k` con 94,25% de Top-1 y la presencia de un borrador especulativo lo hacen adecuado para autocompletado y revisión de código en entornos sin conexión a la nube.
- Razonamiento STEM y tutoría técnica: los resultados en `reasoning_stem` (95,73% Top-1) respaldan su uso en explicación de problemas matemáticos y científicos de varios pasos.
- Atención al cliente multilingüe inglés-chino: el soporte de ambos idiomas y el contexto largo permiten gestionar conversaciones multi-turno con historial extenso.
- Investigación y prototipado en hardware de consumo: permite a investigadores sin acceso a clústeres experimentar con un MoE de contexto largo en una única máquina de 128 GB.
- Pipelines de agentes con herramientas: las evaluaciones `agentic_4k` y `agentic_hermes` sugieren viabilidad para flujos de razonamiento multi-paso, aunque el soporte formal de tool calling no está confirmado.
- Evaluación de técnicas de cuantización: el repositorio incluye ablaciones controladas y métricas de fidelidad (KL, Top-1) que sirven como referencia para quienes investigan cuantización de MoE.

## Benchmarks y rendimiento

Los datos publicados son métricas de fidelidad de la cuantización frente al modelo BF16 de referencia, no benchmarks estándar de capacidad (MMLU, HumanEval, GSM8K no aparecen).

| Métrica | v1 | v2 | v3 |
|---|---|---|---|
| Error relativo medio expertos enrutados | 0,00829 | 0,00799 | 0,00654 |
| KL asistente 2K (held-out) | no disponible | no disponible | 0,01430 |
| Top-1 global 2K | no disponible | no disponible | 94,97% |
| Top-1 factual 2K | no disponible | no disponible | 96,24% |
| Top-1 STEM 2K | no disponible | no disponible | 95,73% |
| Top-1 código 4K | no disponible | no disponible | 94,25% |
| KL código 4K | no disponible | 0,0555 | 0,05257 |
| PPL agéntico 4K | no disponible | 2096,5 | 1658,7 |
| Top-1 agéntico 2K (Hermes) | 83,43% | 83,76% | 83,98% |
| PPL agéntico 2K (Hermes) | 94,01 | 90,42 | 89,69 |
| KL gauntlet 131K, 8 dominios | no disponible | no disponible | 0,16935 |
| Top-1 gauntlet 131K | no disponible | no disponible | 90,64% |
| PPL WikiText2 | no disponible | 2,400 | 2,401 |

Rendimiento de generación medido: 39,58 tok/s en `baidu_math`, 27,85 tok/s en `baidu_prose`, 52,33 tok/s agregado con B=4, y 34,44 tok/s agregados (3,08 tok/step) en la cualificación de seis prompts con runtime v0.3.0.

## Requisitos de hardware

- VRAM/GTT estimada: ~111,87 GiB GTT (113,9 GiB total) para el modelo cuantizado con contexto de 1M en NVFP4; ~5,0 GiB de RAM de host libres en una máquina de 128 GB.
- GPU objetivo: AMD Strix Halo (Radeon 8060S, RDNA 3.5, gfx1151) con 128 GB de memoria unificada. Es el único hardware validado explícitamente.
- GPU de centro de datos (A100, H100) o consumer (RTX 4090): no se documenta soporte; el runtime es específico para ROCm y RDNA 3.5.
- Cabe en GPU de consumo: no en el sentido habitual; requiere una estación con memoria unificada de 128 GB. Una RTX 4090 de 24 GB no puede alojar los pesos completos.
- Despliegue: runtime propio vLLM HTR v0.3.1 (`ghcr.io/hawgauto/vllm-htr:v0.3.1`). No se menciona soporte para llama.cpp, Ollama o TGI.
- Latencia y throughput: 27,85–39,58 tok/s en un solo prompt; 52,33 tok/s agregados con B=4 en runtime v0.3.1.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar ni de alternativas comparables documentadas en la información proporcionada. La comparación más directa es con el propio modelo base en BF16, que ocupa 558,4 GiB (5,48× más) y no cabe en el hardware objetivo. Cualquier comparación con otros MoE de contexto largo (por ejemplo, variantes de Qwen o DeepSeek) requeriría datos que no están en esta ficha: no disponible.

| Modelo | Parámetros | Contexto | Licencia | Hardware |
|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-HTR v3 | ~27,9B (safetensors) / 280B declarados | 1M | Apache 2.0 | Strix Halo 128 GB |
| ERNIE-5.5-Flash-Preview-BF16 (base) | no disponible | no disponible | Apache 2.0 | 558,4 GiB en BF16 |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Discrepancia de tamaño: la model card declara 280B MoE, pero los safetensors suman ~27,9B parámetros. Verificar antes de planificar recursos.
- Los benchmarks publicados miden fidelidad de cuantización (KL, Top-1 frente a BF16), no capacidades absolutas; no permiten comparar con otros modelos.
- La cuantización a ~3,13 bpw introduce degradación: KL de 0,0143 en 2K y 0,16935 en el gauntlet de 131K, con Top-1 del 90,64% en este último.
- Hardware muy restringido: solo validado en AMD Strix Halo con ROCm y gfx1151; no hay soporte documentado para NVIDIA, llama.cpp u Ollama.
- El runtime es un fork propio (vLLM HTR) con imagen de contenedor específica; la dependencia de un proyecto comunitario pequeño añade riesgo de mantenimiento.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está evaluado.
- Soporte de tool calling no confirmado explícitamente, pese a las evaluaciones agénticas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos de sesgos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base de Baidu de forma independiente.
- El repositorio ocupa 352 GB, lo que exige almacenamiento considerable para la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/hstolte/ERNIE-5.5-Flash-Preview-HTR
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-BF16
- Cuantizador HTR v0.3.0: https://github.com/HawgAuto/HTR/releases/tag/v0.3.0
- Evidencias del cuantizador: https://github.com/HawgAuto/HTR/blob/v0.3.0/docs/EVIDENCE.md
- Runtime vLLM HTR v0.3.1: https://github.com/HawgAuto/vllm-htr/releases/tag/htr-v0.3.1
- Pesos v3: https://huggingface.co/hstolte/ERNIE-5.5-Flash-Preview-HTR/tree/v3
- Pesos v2: https://huggingface.co/hstolte/ERNIE-5.5-Flash-Preview-HTR/tree/v2
- Pesos v1: https://huggingface.co/hstolte/ERNIE-5.5-Flash-Preview-HTR/tree/v1
- Métricas verificadas: https://huggingface.co/hstolte/ERNIE-5.5-Flash-Preview-HTR/blob/main/VERIFIED.json
- Paper referenciado (arXiv:2406.11235): https://arxiv.org/abs/2406.11235
