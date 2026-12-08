# makai891124/QuatSO4-General-350M

## Resumen

QuatSO4-General-350M es un modelo de lenguaje de 353.193.912 parámetros desarrollado por el usuario independiente makai891124, construido sobre una arquitectura propia denominada QuatSO4-v2, que el autor describe como una arquitectura neuronal de geometría cuántica certificada formalmente en Lean 4. El modelo es bilingüe inglés-chino y está orientado a generación de texto general con capacidades de código y matemáticas. Se entrenó desde cero sobre 2.0002 miles de millones de tokens combinando inglés, chino, 360 millones de tokens de código Python y 360 millones de tokens de FineMath, con un ajuste posterior de instrucciones.

La relevancia del modelo no reside en su tamaño, modesto para los estándares actuales, sino en su propuesta arquitectónica: combina capas de escaneo asociativo paralelo sobre cuaterniones con estructura SO(4), mezcladores ortogonales Matchgate de tipo brick-wall en el bloque FFN, capas de canal cuántico CPTP y atención dispersa con RoPE y QK-Norm por cabeza. El autor aporta pruebas formales en Lean 4.36.0 (24 teoremas, sin axiomas personalizados ni `sorry`) y una auditoría en tiempo de ejecución que verifica propiedades como la ausencia de fuga causal, la ortogonalidad de los Matchgate y la preservación de traza en las capas CPTP.

El modelo se distribuye con licencia Apache 2.0, requiere `trust_remote_code=True` por su código personalizado, e incluye un decodificador estático basado en CUDA Graph que alcanza 215,1 tok/s en A100 y 377,6 tok/s en RTX 4070 Ti SUPER con un consumo de aproximadamente 1,0 GB de VRAM. Es un modelo de investigación y nicho, no un sustituto de modelos frontera.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | QuatSO4-v2 (híbrida: 18/24 capas QuatSO4v2ScanLayer con escaneo SO(4) y Matchgate, 6/24 capas de atención dispersa con RoPE y QK-Norm por cabeza, 6/24 capas CPTPv2QuantumChannelLayer) |
| Parámetros totales | 353.193.912 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | entrenado con T=2048; extrapolación zero-shot evaluada hasta T=16.384 |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `custom_code` para la arquitectura) |

## Arquitectura y entrenamiento

La arquitectura QuatSO4-v2 consta de 24 capas con dimensión oculta d=1024. Dieciocho de las 24 capas (75%) son QuatSO4v2ScanLayer fusionadas, que combinan una convolución causal depthwise de kernel 4 con SiLU y estado de registro de desplazamiento O(1), una única GEMM `in_proj` alineada a Tensor Cores con puerta desacoplada de borrado/escritura, y un escaneo asociativo paralelo exacto sobre cuaterniones apareados con estructura SO(4) ≅ (S³ × S³)/Z₂, implementado con kernels CUDA fusionados `qcuda` v3 para `sm_80`/`sm_89` y un fallback exacto en PyTorch. El FFN incorpora mezcladores ortogonales Matchgate de tipo brick-wall sobre Cl(2d) con Givens, que satisfacen MᵀM = I, junto con un plegado algebraico certificado en Lean 4 que elimina el 100% del coste de kernel Matchgate en inferencia mediante `fold_matchgate_for_inference()`.

Seis capas (índices 3, 7, 11, 15, 19, 23) usan atención dispersa con RoPE y QK-Norm por cabeza, con una reducción del 75% de la caché KV frente a un Transformer estándar. Otras seis capas (índices 2, 6, 10, 14, 18, 22) son CPTPv2QuantumChannelLayer, que modelan la evolución del vector de Bloch de un qubit garantizando ‖r_t‖₂ ≤ 1 y ausencia de fuga escalar. El entrenamiento se realizó desde cero sobre 2.0002 miles de millones de tokens con optimizadores Muon + AdamW en GPUs NVIDIA A100-SXM4-40GB de Google Cloud Vertex AI, seguido de ajuste de instrucciones bilingüe con MetaMathQA, GSM8K y código Python, con replay de pretraining limpio. Incluye un decodificador estático CUDA Graph de asignación cero (`create_graph_decoder()`) que reproduce las 24 capas en un único lanzamiento por token.

## Capacidades

- Generación de texto bilingüe inglés-chino con calidad de modelo pequeño (350M).
- Generación de código Python: el autor reporta un 20,0% de pass@1 en 15 tests unitarios ejecutables.
- Razonamiento matemático básico con cadena de pensamiento: 4,0% de exact match en GSM8K-100.
- Extrapolación de contexto zero-shot: mantiene PPL razonable hasta T=16.384 pese a entrenarse con T=2048.
- Decodificación rápida mediante CUDA Graph estático, con paridad numérica verificada (error máximo 9,78e-6).
- Plegado exacto de Matchgate en inferencia sin coste de FLOPs adicionales.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes multi-paso ni modo thinking.
- No dispone de visión ni audio.

## Casos de uso

- Generación de código Python en entornos con recursos muy limitados: el modelo produce funciones ejecutables (20% pass@1 en la suite del autor) y cabe en aproximadamente 1,0 GB de VRAM, lo que permite integrarlo en herramientas de autocompletado locales en portátiles con GPU consumer.
- Experimentación en arquitecturas alternativas a Transformer: investigadores pueden reproducir la arquitectura QuatSO4-v2 desde el repositorio abierto y usar el modelo como punto de partida para estudiar escaneos asociativos sobre cuaterniones y mezcladores ortogonales.
- Verificación formal de propiedades de modelos: las 24 pruebas Lean 4 y la auditoría en tiempo de ejecución (`causal_leak_max = 0.0`, `matchgate_orthogonality_max_err = 3.81e-6`) sirven como caso de estudio para pipelines de certificación formal de redes neuronales.
- Asistente conversacional bilingüe de bajo coste: con plantilla `<|system|>`/`<|user|>`/`<|assistant|>`, puede gestionar diálogos multi-turno simples en inglés y chino en dispositivos con poca memoria.
- Servicio de inferencia de alta concurrencia: el decodificador CUDA Graph alcanza 377,6 tok/s en RTX 4070 Ti SUPER con T=512 y 215,1 tok/s en A100 con T=4096, adecuado para prototipos de APIs de generación con presupuesto de VRAM mínimo.
- Evaluación de extrapolación de contexto: su comportamiento a T=16.384 (PPL 21,080 frente a 27,061 del Transformer de control) lo hace útil para estudiar técnicas de extensión de ventana en arquitecturas híbridas.
- Docencia y divulgación: como modelo pequeño, abierto y con documentación matemática detallada (monografía y repositorio), sirve para explicar mecanismos de atención lineal, escaneos paralelos y canales CPTP en cursos avanzados.

## Benchmarks y rendimiento

Resultados reportados por el autor en pretraining estrictamente emparejado en parámetros y tokens (Q20: 353,19M frente a 353,69M, mismos lotes y Muon+AdamW):

| Métrica | QuatSO4-v2-Hybrid-350M (base) | QuatSO4-General-350M (esta versión SFT) | RoPE-Transformer-350M (control) |
|---|---:|---:|---:|
| Parámetros | 353.193.912 | 353.193.912 | 353.685.504 |
| WikiText-103 test BPB / PPL (T=2048) | 0,94417 / 15,725 | 1,01155 / 19,142 | 0,95123 / 16,052 |
| FineWeb-Edu valid PPL | 17,668 | 21,143 | 17,999 |
| Python Code valid PPL | 3,272 | 3,868 | 3,290 |
| FineMath valid PPL | 7,576 | 9,200 | 7,672 |
| Extrapolación zero-shot 8× (T=16.384, WT103 PPL) | 16,673 | 21,080 | 27,061 |
| Media macro zero-shot 7 tareas | 0,4127 | 0,4094 | 0,4092 |
| GSM8K-100 exact match (CoT) | — | 4,0% (4/100) | — |
| Código Python ejecutable (pass@1, 15 tests) | — | 20,0% (3/15) | — |
| Decode A100 CUDA Graph B=1, T=4096 | 215,1 tok/s | 215,1 tok/s | 89,2 tok/s (2,41× más lento) |
| Decode A100 CUDA Graph B=1, T=16.000 | 104,5 tok/s | 104,5 tok/s | 32,4 tok/s (3,23× más lento) |
| Decode RTX 4070 Ti SUPER CUDA Graph B=1, T=512 / 4096 | — | 377,6 / 273,1 tok/s (~1,0 GB VRAM) | — |

Auditoría de fisicalidad en tiempo de ejecución (`all_passed = True`): `causal_leak_max = 0.0`, `matchgate_orthogonality_max_err = 3.81e-6`, `matchgate_folding_max_err = 1.42e-5`, `cuda_graph_parity_max_err = 9.78e-6`, `CPTP max_bloch_norm = 0.99987 ≤ 1.0`, `max_scalar_leak = 7.14e-8`. Certificación Lean 4.36.0: 24 teoremas en 8 familias, 0 warnings, 0 `sorry`, 0 axiomas personalizados, 0 `native_decide`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0 GB en RTX 4070 Ti SUPER según el autor (pesos en bf16 más caché KV reducida un 75%).
- GPU recomendadas: NVIDIA A100-SXM4-40GB (usada en entrenamiento y benchmarks), RTX 4070 Ti SUPER (benchmark de decodificación). Los kernels `qcuda` v3 están compilados para `sm_80` y `sm_89`; en otras arquitecturas se usa el fallback exacto en PyTorch.
- Cabe en GPU consumer: sí, con al menos 2 GB de VRAM efectiva; el autor reporta funcionamiento en RTX 4070 Ti SUPER.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; decodificador CUDA Graph integrado (`create_graph_decoder()`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 215,1 tok/s en A100 a T=4096; 104,5 tok/s a T=16.000; 377,6 tok/s en RTX 4070 Ti SUPER a T=512 y 273,1 tok/s a T=4096.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuatSO4-General-350M | 353,19M | entrenado a 2048, extrapolado a 16.384 | WT103 PPL 19,142; GSM8K-100 4,0%; pass@1 20,0% | Apache 2.0 | Hugging Face, código personalizado |
| RoPE-Transformer-350M (control del autor) | 353,69M | 2048 | WT103 PPL 16,052; decode 2,41× más lento a T=4096 | no disponible | no distribuido públicamente |
| QuatSO4-v2-Hybrid-350M (base del autor) | 353,19M | 2048 | WT103 PPL 15,725; mejor PPL en todas las métricas de pretraining | no disponible | no disponible como release separado |
| QuatSO4-QuantumAgent-350M (modelo compañero) | 350M (aprox.) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de comparación con modelos de la misma categoría (por ejemplo, Qwen2.5-0.5B, SmolLM2-360M o Llama-3.2-1B) en la información proporcionada.

## Limitaciones y advertencias

- Escala muy reducida: 353M parámetros y 2.0002 miles de millones de tokens de pretraining, frente a billones de tokens en modelos frontera; el razonamiento aritmético libre multi-paso es muy limitado (GSM8K-100 4,0%).
- El autor reconoce explícitamente el alcance honesto del modelo; los resultados de código (20% pass@1 en 15 tests) y matemáticas son propios de un modelo pequeño.
- Solo soporta inglés y chino; no hay evidencia de capacidades en castellano.
- Requiere `trust_remote_code=True` y ejecución de código personalizado del autor, lo que implica un riesgo de seguridad en entornos de producción no auditados.
- Los kernels CUDA fusionados solo están compilados para `sm_80` y `sm_89`; en otras GPU se usa el fallback en PyTorch, con menor rendimiento.
- Riesgo de alucinación inherente a modelos pequeños entrenados con datos limitados; no se documentan evaluaciones de sesgo.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks independientes y de adopción (0 descargas, 0 likes en el momento de la ficha) desaconseja su uso en producción sin evaluación propia.
- Las afirmaciones de certificación Lean 4 y de propiedades cuánticas provienen únicamente del autor y no han sido verificadas de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/makai891124/QuatSO4-General-350M
- Modelo compañero QuantumAgent: https://huggingface.co/makai891124/QuatSO4-QuantumAgent-350M
- Repositorio abierto con pruebas Lean 4, kernels CUDA y monografía: https://github.com/makai891124-prog/quat-qft-sim (etiqueta `v6.0.0-quatso4-v2-350m`)
