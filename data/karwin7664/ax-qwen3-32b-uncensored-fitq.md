# karwin7664/AX-Qwen3-32B-Uncensored-FITQ

## Resumen
AX-Qwen3-32B-Uncensored-FITQ es una distribucción cuantizada en formato GGUF del modelo denso Qwen3-32B en su variante "abliterated" (sin los mecanismos de rechazo habituales), elaborada por el usuario karwin7664. El artefacto va dirigido al ecosistema CUDAXceed, un conjunto de motores de inferencia CUDA propios que dan soporte específico a las arquitecturas Ampere, Volta, Turing, Ada, Hopper y Blackwell con kernels nativos y decodificación especulativa. La cuantización empleada es FITQ (FITQ 1.0 / FITQ-128 trellis), disponible en varios niveles de precisión por bloque (T3, T3.5 y T4) aplicados a la FFN, la atención y la cabeza de salida.

El modelo deriva de roslein/Qwen3-32B-abliterated, a su vez construido sobre Qwen3-32B Dense de Alibaba. El paquete incluye además un drafter de decodificación especulativa AICP-Labs/qwen3-32b-dflash-en-zh (5 capas, block-16, DFlash) y un modelo compañero Qwen/Qwen3-0.6B. El repo ocupa 30,3 GB y la model card indica verificación de integridad sobre GPU física mediante `SHA256SUMS.txt`. Su relevancia práctica está en ofrecer una ruta de inferencia rápida sobre hardware Ampere y posteriores, con soporte de speculative decoding y pesos de 12-14 GiB que caben en GPUs de 16-24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-32B), modificado abliterated; cuantización FITQ (trellis) |
| Parametros totales | no disponible (el nombre indica 32B; recuento sin verificar) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (no especificada en la información proporcionada) |
| Tipos de cuantizacion | FITQ_T3, FITQ_T3P5 y FITQ_T4 (FFN, atención y cabeza con niveles distintos) |
| Idiomas soportados | no disponibles (el drafter DFlash indica EN + ZH) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (ficheros `qwen3_32b_uncensored_fitq_t3.gguf`, `qwen3_32b_uncensored_fitq_t3p5_t4.gguf` y `qwen3_32b_dflash_fitq_t4.gguf`) |

## Arquitectura y entrenamiento
El modelo base es Qwen3-32B en configuración densa, según la nomenclatura del repositorio original (Qwen3-32B Dense). Sobre ese checkpoint se aplicó el proceso de "abliteration" que produce roslein/Qwen3-32B-abliterated, una técnica que modifica las direcciones de las activaciones para eliminar el conducto de rechazo del modelo alineado. Posteriormente, karwin7664 convirtió los pesos directamente a GGUF mediante el cuantizador FITQ 1.0 (trellis), con asignación de precisión diferenciada: capas FFN, atención y cabeza de salida pueden recibir niveles T3, T3P5 o T4 según el fichero.

El paquete incluye dos componentes auxiliares para decodificación especulativa. El primero es AICP-Labs/qwen3-32b-dflash-en-zh, un drafter DFlash de 5 capas y block-16, cuantizado en FITQ_T4 (1,23 GiB). El segundo es Qwen/Qwen3-0.6B, utilizado como modelo compañero. La model card menciona verificación "lossless speculative verification" y coherencia en generación EN + KO sobre GPU física, pero no detalla volumen de tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO ni otras fases de alineamiento en el modelo base original.

## Capacidades
- Generación de texto en modo denso: el modelo hereda las capacidades de Qwen3-32B (razonamiento, generación de código y matemáticas) sin las restricciones de rechazo aplicadas por la alineación original.
- Decodificación especulativa integrada: el repo incluye un drafter DFlash de 5 capas y un compañero Qwen3-0.6B, lo que permite acelerar la generación mediante speculative decoding en los motores compatibles.
- Integración con kernels CUDA nativos de la familia CUDAXceed: soporte para Ampere (sm_80/86), Volta (sm_70), Turing (sm_75), Ada (sm_89), Hopper (sm_90a) y Blackwell (sm_100a/103a/120a/121a).
- Cuantización multinivel FITQ: elección entre T3 (menor tamaño, 12,46 GiB), T3P5_T4 (14,28 GiB) y variantes para ajustar a memoria disponible.
- Compatibilidad con despliegue vía endpoint HTTP ("endpoints_compatible" en los tags del repo).
- Capacidades de tool calling, function calling, agentes, visión y audio: no disponibles en la información proporcionada.

## Casos de uso
- Generación de texto sin rechazo en pipelines propios: útil para investigación en seguridad, red-teaming y evaluación de sesgos, donde se necesita un modelo que no rehúse peticiones para poder analizar la respuesta.
- Desarrollo con las herramientas CUDAXceed: si el equipo ya utiliza esta familia de motores (AmpereXceed-Dense, HopperXceed-Dense, AdaXceed-Dense, etc.), el modelo es directamente compatible y permite comparar cuantizaciones FITQ T3 vs. T3P5_T4 en el mismo pipeline.
- Servicio de inferencia en una única RTX 3090 (24 GB): el fichero de 14,28 GiB cabe completo en VRAM junto con el drafter DFlash (1,23 GiB) y el compañero Qwen3-0.6B, permitiendo decodificación especulativa con un único acelerador consumer.
- Despliegue en RTX 3060 12 GB en modo híbrido: el fichero T3 (12,46 GiB) está etiquetado para RTX 3060 12 GB en modo hybrid (parte en VRAM, parte en RAM del sistema), lo que reduce el coste de hardware para entornos de desarrollo.
- Aceleración mediante speculative decoding en entornos de generación larga: la combinación del modelo principal con el drafter DFlash de 5 capas permite reducir la latencia de tokens en tareas como resúmenes o generación de código iterativo.
- Evaluación comparativa de niveles de cuantización FITQ: el repo proporciona tres niveles (T3, T3P5 y T4), lo que permite medir la pérdida de calidad frente a la reducción de tamaño en despliegues reales.
- Investigación de alineación y comportamiento "uncensored": el modelo sirve como referencia para estudiar cómo varía la tasa de rechazo tras abliteration y cuantización adicional.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona verificación de coherencia EN + KO y speculative verification sin pérdida, pero no se detallan métricas numéricas (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware
- VRAM estimada por fichero (según tamaños declarados en la model card):
  - `qwen3_32b_uncensored_fitq_t3.gguf`: 12,46 GiB.
  - `qwen3_32b_uncensored_fitq_t3p5_t4.gguf`: 14,28 GiB.
  - `qwen3_32b_dflash_fitq_t4.gguf` (drafter DFlash 5L B=16): 1,23 GiB.
- GPU recomendadas: RTX 3060 12 GB en modo híbrido para el T3; RTX 3090 24 GB y A100 en modo full-VRAM para el T3P5_T4, junto con el drafter DFlash.
- Compatibilidad de arquitectura: kernels nativos para sm_70 (Volta), sm_75 (Turing), sm_80/86 (Ampere), sm_89 (Ada), sm_90a (Hopper) y sm_100a/103a/120a/121a (Blackwell).
- Opciones de despliegue: motores de la familia CUDAXceed (CUDAXceed como hub principal, más forks por arquitectura como AmpereXceed-Dense, HopperXceed-Dense, etc.). El repo está marcado como "endpoints_compatible", pero no se especifican compatibilidades con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. La única referencia es la habilitación de decodificación especulativa mediante el drafter DFlash incluido.
- Cabe en GPU consumer: sí, el fichero T3 en RTX 3060 12 GB (modo híbrido) y el T3P5_T4 en RTX 3090 24 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Qwen3-32B-Uncensored-FITQ (este) | 32B denso según nombre (sin verificar) | no disponible | no disponible | apache-2.0 | GGUF FITQ, motores CUDAXceed |
| roslein/Qwen3-32B-abliterated (base) | 32B denso | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face |
| AICP-Labs/qwen3-32b-dflash-en-zh (drafter) | 5 capas, block-16 | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face (incluido como drafter) |
| Qwen/Qwen3-0.6B (compañero) | 0,6B | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face (incluido como compañero) |

No se han proporcionado datos comparativos de rendimiento con modelos de la misma categoría (32B densos cuantizados).

## Limitaciones y advertencias
- La variante "abliterated" elimina los mecanismos de rechazo del modelo base, lo que implica un riesgo alto de generar contenido sensible, ofensivo o inapropiado sin filtrado previo; no debe desplegarse en entornos de cara al usuario sin guardarraíles adicionales.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de fidelidad ni de calidad frente al modelo base.
- Limitaciones idiomáticas: la información disponible no especifica los idiomas soportados por el modelo principal; el drafter DFlash está etiquetado para EN y ZH.
- El recuento de parámetros figura sin verificar en los metadatos de Hugging Face; no se ha confirmado el tamaño real de pesos ni el consumo exacto de VRAM en producción.
- La licencia apache-2.0 del repo podría no reflejar las restricciones que el modelo base original (Qwen3-32B) imponga a su vez; conviene revisar la licencia de la cadena completa de derivación.
- El ecosistema de inferencia recomendado es específico de la familia CUDAXceed; la compatibilidad con motores estándar como llama.cpp, vLLM u Ollama no está confirmada en la información disponible.
- La fecha del modelo (creado el 21 de diciembre de 2026, actualizado el 30 de diciembre de 2026) y su popularidad (2.834 descargas, 0 likes) indican un proyecto reciente con validación externa todavía reducida.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/karwin7664/AX-Qwen3-32B-Uncensored-FITQ
- Modelo base: https://huggingface.co/roslein/Qwen3-32B-abliterated
- Drafter DFlash: https://huggingface.co/AICP-Labs/qwen3-32b-dflash-en-zh
- Modelo compañero: https://huggingface.co/Qwen/Qwen3-0.6B
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- Simulador y configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Template Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FAX-Qwen3-32B-Uncensored-FITQ
- RunPod: https://runpod.io?ref=f5b5tjov
- Template y hardware gate: https://github.com/wjsghk7664/cudaxceed-cloud
- Forks: VoltaXceed-Dense (https://github.com/wjsghk7664/VoltaXceed-Dense), TuringXceed-Dense (https://github.com/wjsghk7664/TuringXceed-Dense), AdaXceed-Dense (https://github.com/wjsghk7664/AdaXceed-Dense), HopperXceed-Dense (https://github.com/wjsghk7664/HopperXceed-Dense), BlackwellXceed-Dense (https://github.com/wjsghk7664/BlackwellXceed-Dense)
- Cuantizador FITQ: https://github.com/wjsghk7664/fitq-Volta
