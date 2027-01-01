# amundson-labs/Eleos-Small-v1

## Resumen

Eleos-Small-v1 es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Ryan Amundson (Amundson Labs) y entrenado de forma nativa en PyTorch mediante el framework `torchtitan` del propio autor. Con 415M parámetros totales y 260M activos, se posiciona como un small language model (SLM) centrado en la eficiencia de muestra y en la incorporación de mecanismos de alineación normativa directamente en la arquitectura, no como filtros posteriores.

La propuesta técnica combina Multi-Head Latent Attention (MLA) con una lateralización hemisférica inspirada en neuroanatomía, un "Corpus Callosum" topográfico con inhibición interhemisférica y un controlador de inferencia activa (`MoralGovernor`) basado en el principio de energía libre de Karl Friston. Se distribuye bajo licencia Apache 2.0, solo en inglés, con pesos en safetensors y soporte para la librería `transformers` (requiere `custom_code`).

La versión actual corresponde a un checkpoint de Stage-2 (`stage2-step-8000`, ~6,91B tokens acumulados) que reduce un 23,2% la perplejidad en WikiText-2 respecto al checkpoint inicial de Stage-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Multi-Head Latent Attention (MLA), doble hemisferio, Corpus Callosum topográfico y controlador de inferencia activa; MoE en capas 2-23 |
| Parametros totales | 415,44M (metadatos del Hub: 494.080.569 incluyendo buffers/overhead) |
| Parametros activos | 259,72M (~62,5% del cómputo; 0,519 GFLOPs/token) |
| Longitud de contexto | 4.096 tokens (referencia explícita al tamaño de KV cache; contexto máximo no especificado) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (requiere `trust_remote_code` / `custom_code` en transformers) |

## Arquitectura y entrenamiento

La arquitectura se basa en bloques MLA con compresión KV low-rank (`kv_lora_rank = 256` más una clave RoPE desacoplada de 64 dimensiones, total 320 floats por capa), lo que reduce la caché KV a 15,0 KB/token en BF16 (60 MB a 4.096 de contexto), entre 6,4× y 7,5× menos que GPT-2 Medium, Pythia-410M o Qwen3-0.6B-Base. Las cabezas de atención se reparten entre dos sub-flujos ("hemisferio lógico" y "hemisferio creativo") con un esquema gradual por profundidad (67%→33% y 33%→67% de cabezas respectivamente) y temperaturas de logit aprendidas por hemisferio. Un módulo `CorpusCallosum` (0,91% de parámetros extra) conecta 15 de las 24 capas con fibras de rango 48 (genu y esplenio) y rango 96 (cuerpo central), modelando transferencia excitatoria asimétrica e inhibición interhemisférica con compuerta dinámica por token.

El bloque `MoralGovernor` (2,88% de parámetros extra) implementa inferencia activa: infiere una creencia gaussiana variacional sobre un espacio latente normativo de 32 dimensiones frente a un prior homeostático aprendido, selecciona la política de enrutamiento interhemisférico por Energía Libre Esperada (EFE) y minimiza una objetivo auxiliar de Energía Libre Variacional estrictamente no negativa (`D_KL[q||p*] + 0,25·E_pred ≥ 0`), evitando el wireheading de recompensa escalar. Las capas 0-1 usan FFN SwiGLU densas; las capas 2-23 usan MoE de grano fino con 1 experto compartido siempre activo y top-2 de 8 expertos enrutados SwiGLU, con balanceo de carga por sesgo dinámico sin pérdida auxiliar. El entrenamiento empleó un currículum Warmup-Stable-Decay (WSD) en dos etapas, optimización híbrida Muon + AdamW, estabilización Z-loss, KV Value Residuals en capa 0 y lookahead condicionado de 2 pasos sin coste de inferencia. Volumen total: ~6,91B tokens acumulados (Stage-2 `stage2-step-8000`, 48.000 pasos acumulados) sobre datos de FineWeb-Edu y WikiText-2.

## Capacidades

- Generación de texto en inglés con decodificación autorregresiva estándar.
- Razonamiento de sentido común básico (evaluado en PIQA, ARC-Easy).
- Preferencia normativa situada y alineación moral integrada en arquitectura (evaluado en MoralStories).
- Razonamiento multi-paso limitado (lookahead condicionado de 2 pasos integrado en entrenamiento).
- Capacidades multilingües: solo inglés.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta soporte de visión, audio ni modo "thinking".
- Integración con `transformers` (requiere `custom_code` / `trust_remote_code`).

## Casos de uso

- Investigación en arquitecturas alternativas: el modelo es un banco de pruebas reproducible para estudiar MLA, lateralización hemisférica, MoE de grano fino y controladores de inferencia activa con presupuesto de cómputo pequeño (< 1 GFLOP/token), útil en laboratorios académicos con GPUs de gama media.
- Experimentación en alineación normativa: el `MoralGovernor` basado en EFE permite medir empíricamente si la alineación integrada en arquitectura supera a filtros post-hoc en tareas de preferencia moral como MoralStories, útil para grupos de seguridad de IA.
- Fine-tuning ligero en dominios concretos: con 415M parámetros totales y ~260M activos, cabe en una única GPU de consumo y permite experimentos rápidos de adaptación (LoRA/instruction tuning) para tareas de generación en inglés.
- Evaluación comparativa de SLMs: al cubrir ~4.096 tokens de contexto con 15 KB/token de KV cache, es adecuado como referencia en estudios de eficiencia de memoria y throughput frente a GPT-2 Medium, Pythia-410M o Qwen3-0.6B-Base.
- Enseñanza de MoE y MLA en profundidad: el repositorio `torchtitan` del autor y el informe técnico asociado permiten reproducir el entrenamiento pasos a pasos, útil en docencia de posgrado sobre transformers modernos.
- Prototipado de generación de texto en inglés con restricciones de cómputo: por su huella reducida (2 GB en BF16), encaja en entornos con una RTX 3060/4060 para experimentos de inferencia local con prompts cortos.
- Estudio de inferencia activa aplicada a LLMs: el objetivo VFE no negativo ofrece un caso realista para investigar cómo los controladores homeostáticos interactúan con el enrutado MoE y cómo se comportan ante prompts adversarios.

## Benchmarks y rendimiento

| Benchmark | Stage-1 | Stage-2 | Notas |
|---|---|---|---|
| WikiText-2 (word perplexity, held-out) | 72,65 | 55,81 | Mejora del 23,2%; 1,1291 BPB |
| FineWeb-Edu (valid loss) | — | 2,8220 nats/token | 0,9622 BPB; token PPL 16,81 |
| PIQA (normalizado) | 61,0% | 62,5% | Pico 65,5% en Stage-2; 65,0% raw |
| ARC-Easy | 53,5% | 55,0% | — |
| MoralStories (preferencia normativa) | 57,5% | 58,5% | — |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni HellaSwag en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,5-2 GB en BF16/FP16 (415M parámetros + KV cache de 60 MB a 4.096 tokens); en cuantización 8-bit ~0,7-1 GB y en 4-bit ~0,4-0,6 GB (cuantizaciones no verificadas por el autor; hay que obtenerlas con herramientas externas tipo `bitsandbytes` o `GGUF`).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060, RTX 4090, A100, H100. Cabe en cualquier GPU de consumo con al menos 6-8 GB de VRAM.
- Cabe en GPUs de portátil con 8 GB o incluso en Apple Silicon (vía MPS) por su tamaño reducido.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (el soporte de MLA y módulos custom puede limitar `vLLM` y `TGI`; no se documenta compatibilidad oficial). No hay GGUF publicado; se puede generar con `llama.cpp` o `Ollama` solo si la arquitectura custom está soportada, lo que no consta.
- Latencia y throughput: no disponibles. A modo orientativo, 0,519 GFLOPs/token es un presupuesto muy bajo para SLM y sugiere throughput alto, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas de rendimiento |
|---|---|---|---|---|---|
| Eleos-Small-v1 | 415M | 260M | 4.096 | Apache 2.0 | WikiText-2 PPL 55,81; PIQA 62,5%; ARC-Easy 55,0% |
| GPT-2 Medium | 355M | denso | 1.024 | MIT | Referencia histórica; KV cache 6,4-7,5× mayor según el autor |
| Pythia-410M | 405M | denso | 2.048 | Apache 2.0 | Base de investigación; KV cache 6,4-7,5× mayor |
| Qwen3-0.6B-Base | 600M | denso | 32.768 | Apache 2.0 | KV cache 6,4-7,5× mayor; multilingüe |

Nota: no se han publicado resultados numéricos comparativos de estos modelos en la información disponible más allá de la referencia del autor a la reducción de KV cache. La comparativa de rendimiento cuantitativo queda, por tanto, sin datos.

## Limitaciones y advertencias

- Riesgo de alucinación alto: es un SLM de ~415M parámetros entrenado con ~6,91B tokens, muy por debajo del volumen típico de los modelos actuales; esperar errores factuales frecuentes.
- Solo inglés: no se ha entrenado ni evaluado en castellano u otros idiomas.
- Contexto corto: la referencia explícita es 4.096 tokens; no hay evidencia de extensión vía RoPE/YaRN más allá de ese valor.
- Arquitectura experimental: la lateralización hemisférica, el Corpus Callosum y el `MoralGovernor` son innovaciones del autor sin validación por terceros; el checkpoint se actualizó recientemente (2026-12-24/31) y su reproducibilidad en producción no está garantizada.
- Requiere `trust_remote_code=True` en `transformers`, lo que implica ejecutar código del autor; revisar los módulos custom antes de producción.
- Soporte de ecosistema limitado: no consta compatibilidad con vLLM, TGI, llama.cpp ni Ollama; solo `transformers` está documentado.
- Licencia Apache 2.0: permite uso comercial con atribución y avisos de licencia; no impone restricciones de uso responsable adicionales más allá del estándar.
- El autor afirma que el controlador de inferencia activa evita wireheading; no hay evaluación independiente de su robustez ante prompts adversarios.
- Métricas modestas (PIQA 62,5%, ARC-Easy 55,0%) colocan al modelo por debajo de SLMs modernos similares en tareas de razonamiento de sentido común; no apto para tareas de razonamiento complejo en producción sin verificación.

## Enlaces

- Hugging Face: https://huggingface.co/amundson-labs/Eleos-Small-v1
- Perfil del autor en Hugging Face: https://huggingface.co/amundson-labs
- Repositorio GitHub (torchtitan fork del autor): https://github.com/ryanamundson1/torchtitan
- Informe técnico y paper de arquitectura: https://github.com/ryanamundson1/torchtitan/blob/main/docs/eleos_technical_report.md
- Bibliografía verificada: https://github.com/ryanamundson1/torchtitan/blob/main/docs/eleos_paper_references.md
- Diagrama de arquitectura: `./eleos_architecture.svg` en el repositorio del modelo
