# allenc87/NemoChonk-Flash-422B-A24B-Pruned-CSF-FLARE-GB10-TP2

## Resumen
NemoChonk-Flash-422B-A24B-Pruned-CSF-FLARE-GB10-TP2 es un paquete de inferencia producido por el usuario allenc87 a partir del modelo multimodal NemoChonk-Flash-422B-A24B, derivado a su vez de Mistral (licencia mistral-5-ecosystem-open-weight). Se trata de una variante podada y cuantizada de un modelo Mixture-of-Experts de 422B parámetros totales y 24B activos, orientada a razonamiento multimodal (image-text-to-text), tool calling y decodificación especulativa mediante MTP (multi-token prediction).

La aportación principal del paquete es el formato nativo de NVIDIA Hyperflare/Flare: kernels SM121, grafo CUDA precompilado y cuantización MXFP4/MXFP8/NVFP4/BF12, todo empaquetado para ejecutarse en dos NVIDIA DGX Spark (GB10, 128 GB de memoria unificada cada uno) con paralelismo TP=2 sobre RoCEv2. No es un checkpoint estándar: requiere el runtime Flare >= 0.7.11 y no puede cargarse en Transformers, vLLM, SGLang ni llama.cpp.

El paquete ocupa 203,5 GB en el repositorio y deja un footprint fijo de 98,67 GiB (rango 0) y 98,85 GiB (rango 1) en GPU/unified memory, con capacidad de 1.425.408 tokens de KV cache y 1.048.576 tokens de contexto máximo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con visión; incluye cabecera MTP para decodificación especulativa |
| Parametros totales | 422B (según nombre del modelo; recuento no verificado por la model card) |
| Parametros activos | 24B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | 1.048.576 tokens (1M); KV cache de 1.425.408 tokens |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (409 lineales densos), NVFP4 (cabecera MTP draft), BF12 (lm_head), FP8 (KV cache MTP), compresión de escalas csf_32x2_v1 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight (other) |
| Formato de pesos | safetensors + paquete de runtime Flare con cubins/CUDA graphs precompilados |

## Arquitectura y entrenamiento
El modelo base es Mistral NemoChonk-Flash-422B-A24B-Preview, un transformer Mixture-of-Experts multimodal con visión Pixtral. El paquete concreto aplica poda de anchura por neuronas muertas en 16 capas MoE tempranas (L05–L40), manteniendo los 512 expertos y sin tocar las 20 capas MoE tardías (L42–L86) ni los expertos enrutados de MTP. Sobre esa base se aplica compresión sin pérdida de escalas de expertos (csf_32x2_v1) y cuantización selectiva por módulo: MXFP8 en los 409 lineales densos, BF12 en lm_head, NVFP4 en la cabecera draft MTP y FP8 en la KV cache de MTP.

No se dispone de información detallada sobre el dataset de entrenamiento, número de tokens o fases de alineación (RLHF/DPO). La model card sí documenta los detalles de exportación: compilación nativa para SM121 (GB10), técnicas como PDL de Blackwell, caché L2 streaming, column-sharded embeddings, packed y mixed prefill, y decodificación especulativa MTP con profundidad 5 y anchuras 1, 2, 4 y 6. La fidelidad frente al modelo upstream (quantizado por TTGAI a partir de un profesor 8×H200) se mide con un delta agregado de PPL de +0,46% (1,1180 → 1,1232), KL de 0,0095 y 99,26% de acuerdo Top-1 en vocabulario completo.

## Capacidades
- Generación de texto e imagen-a-texto (pipeline image-text-to-text) con visión Pixtral.
- Razonamiento complejo con modo de pensamiento nativo mediante etiquetas think.
- Tool calling y function calling; validado con tool-eval-bench v3.3.1 Hard Mode.
- Razonamiento agéntico multi-paso en contextos largos (hasta 1M tokens).
- Razonamiento matemático y científico (GPQA Diamond verificado).
- Generación y razonamiento sobre código (por tratarse de un modelo Mistral de propósito general; sin benchmark específico en la ficha).
- Decodificación especulativa con MTP depth-5 y anchuras 1, 2, 4, 6.
- Capacidad de visión multimodal con concurrencia de imagen configurable (--image-concurrency 2).
- Idiomas específicos: no disponibles en la model card.

## Casos de uso
- Razonamiento científico y QA experto: con 91,9% en GPQA Diamond (182/198) y 97,7% en física, el modelo sirve para asistentes de investigación en dominios técnicos donde se requiere razonamiento encadenado con modo think.
- Agentes de tool calling en producción: tool-eval-bench Hard Mode con 79/80 (99%) demuestra idoneidad para orquestación agéntica con llamadas a herramientas y resolución multi-paso.
- Análisis de documentos extensos con imágenes: la combinación de 1M de contexto, 1,425M de tokens de KV cache y visión Pixtral permite procesar informes técnicos, PDF escaneados o expedientes completos en una sola pasada.
- Procesamiento de código con contexto de repositorio: la ventana de 1M tokens permite incluir múltiples módulos, dependencias y documentación en la misma petición para tareas de refactorización o auditoría.
- Despliegue on-premise en clústeres DGX Spark: para entornos con requisitos de confidencialidad, el paquete Flare sobre 2× GB10 ofrece inferencia de un modelo 422B-A24B sin depender de nube, con 98,7–98,9 GiB por rango y sin swap.
- Servicio concurrente multi-usuario: la configuración documentada (--max-concurrency 8, --prefill-chunk-size 4096) con 0 preempciones de KV y 0 B de crecimiento de swap en una prueba de 4 horas con C=8 sugiere viabilidad para API interna.
- Evaluación y prototipado con decodificación especulativa: los flujos MTP depth-5 con anchuras 1/2/4/6 permiten experimentar con throughput en inferencia autoregreesiva de modelos muy grandes.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| GPQA Diamond (198 items, muestreo Mistral) | 91,92% (182/198; IC Hahn 95%: 87,28–94,96) | Física 97,7%, Química 89,2%, Biología 78,9%; 0 errores, 0 truncados |
| tool-eval-bench v3.3.1 Hard Mode (109 escenarios) | 96/100 (210/218 puntos, 5 estrellas) | 103 passed, 4 partial, 2 failed; Hard Mode 79/80 (99%) |
| Fidelidad de logits vs. TTGAI 8×H200 | Delta PPL +0,46% (1,1180→1,1232) · KL 0,0095 · Top-1 99,26% | Fidelidad de cuantización frente al upstream |
| Throughput específico | no disponible | Solo se documenta estabilidad con 0 preempciones de KV y 0 B de swap growth en 4 h a C=8 |

No se han aportado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware
- VRAM/unified memory: 98,67 GiB (rango 0) y 98,85 GiB (rango 1) en GPU/unified memory; 300,1 MiB de host mapeado.
- Hardware objetivo: específicamente 2× NVIDIA GB10 (DGX Spark o ASUS Ascent GX10) con SM121, 128 GB de memoria unificada cada uno, interconectados con dual-rail ConnectX-7 RoCEv2.
- GPUs consumer: no compatible. El paquete está compilado exclusivamente para SM121 y no funcionará en RTX 4090, A100, H100 u otras arquitecturas.
- Runtime: Flare >= v0.7.11 (Rust nativo, sin Python y sin compilación en tiempo de ejecución). No es compatible con vLLM, SGLang, llama.cpp, Ollama ni Transformers.
- Memoria libre recomendada: 4,5–6,9 GiB libres por Spark con --memory-limit=-6GiB.
- Latencia y throughput: no disponibles de forma numérica; la documentación reporta 140 CUDA graphs, 1535 kernels y 0 preempciones de KV en pruebas a concurrencia 8.
- Tamaño en disco del paquete: 203,5 GB (189,48 GiB en 116 payloads firmados).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Despliegue |
|---|---|---|---|---|---|
| allenc87/NemoChonk-Flash-422B-A24B-Pruned-CSF-FLARE-GB10-TP2 (este) | 422B totales / 24B activos (no verificado) | 1M | GPQA Diamond 91,92%; tool-eval Hard 79/80 | mistral-5-ecosystem-open-weight | Solo Flare >= 0.7.11 en 2× GB10 |
| TTGAI/NemoChonk-Flash-422B-A24B-MXFP4-MXFP8-1xB300 | 422B / 24B (mismo origen) | no disponible | Fidelidad de logits alta frente al upstream | no disponible en este documento | Orientado a 1× B300 (H200 según pruebas) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | Igual que la base | no disponible | Modelo base sin cuantizar | mistral-5-ecosystem-open-weight | No disponible en este formato |
| Otras alternativas del mismo segmento | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Restricción de hardware severa: solo se ejecuta en 2× GB10 con SM121 y Flare >= 0.7.11; no es viable en GPU convencionales ni en runtimes estándar como vLLM, llama.cpp o Transformers.
- Licencia "other" bajo mistral-5-ecosystem-open-weight: hay que revisar LICENSE.md antes de uso comercial; no equivale a una licencia abierta estándar (Apache/MIT).
- El recuento real de parámetros no está verificado; no conviene inferir tamaño de pesos ni VRAM a partir del nombre del modelo.
- Riesgo de alucinación inherente a modelos de razonamiento multimodal: los benchmarks de GPQA o tool-eval no garantizan corrección de facto en dominios no evaluados.
- Idiomas soportados no documentados en la ficha; no se puede asegurar cobertura multilingüe.
- Dependencia de un runtime propietario (NVIDIA Hyperflare) y de un Receta de exportación muy específica; la portabilidad a otros entornos no está soportada.
- La prueba de carga a C=8 se limita a 4 horas; el comportamiento a concurrencia superior o en cargas mixtas de imagen/ texto no está documentado.
- Los valores de GPQA Diamond y tool-eval dependen de los parámetros de muestreo fijados (temperature=1.0, top_p=1.0, min_p=0.005); cambiar estos parámetros puede cambiar los resultados.
- La poda por neuronas muertas en capas tempranas L05–L40, aunque el autor la describe como de bajo impacto, introduce un riesgo residual de degradación en tareas especializadas no evaluadas.

## Enlaces
- Hugging Face: https://huggingface.co/allenc87/NemoChonk-Flash-422B-A24B-Pruned-CSF-FLARE-GB10-TP2
- Modelo base (Mistral): https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Modelo base (TTGAI, cuantizado): https://huggingface.co/TTGAI/NemoChonk-Flash-422B-A24B-MXFP4-MXFP8-1xB300
- Repositorio del runtime Flare: https://github.com/NVIDIA/hyperflare-inference
- Licencia: LICENSE.md (disponible en el repositorio de Hugging Face del modelo)
- Referencias técnicas citadas en la model card: flashinfer#719/#729/#730/#736 y recipes#619–#679 (repositorios de NVIDIA en GitHub)
