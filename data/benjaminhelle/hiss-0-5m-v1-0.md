# BenjaminHelle/HISS-0.5M-V1.0

## Resumen

HISS-0.5M-V1.0 es un modelo de lenguaje causal de tipo base (pretrained, no ajustado a instrucciones) de apenas 502.475 parámetros, desarrollado por Benjamin Helle dentro de la familia HISS ("High Intelligence Small Size"). Emplea una arquitectura Transformer decoder-only personalizada con bloques en bucle (*looped*), pensada para experimentación a escala sub-1M en hardware muy limitado, incluida CPU convencional o dispositivos como un ESP32.

El modelo se entrenó desde cero con 399.769.600 tokens sobre un corpus educativo y web (DCLM-Baseline, Cosmopedia-v2, FineWeb-Edu-Dedup y Wikipedia más texto sintético de razonamiento/QA). Su utilidad principal es servir como banco de pruebas y punto de partida para *fine-tuning* de modelos extremadamente pequeños, no como asistente conversacional: continúa texto, no sigue instrucciones.

Es relevante ahora por su propuesta radical de eficiencia: demuestra que es posible entrenar e inferir un LM con arquitectura propia (atención multi-query, RoPE, QK-Norm, SwiGLU, RMSNorm, embeddings atados) en una única GPU de consumo (AMD RX 7600) y publicarlo con 0,0 GB de repositorio y licencia Apache-2.0. Su contexto es de 512 tokens y su vocabulario de 1.984 tokens (BPE a nivel de byte).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only personalizado con bloques en bucle (looped); 12 capas efectivas (2 prelude + 4x2 core en bucle + 2 coda; 8 bloques únicos) |
| Parametros totales | 502.475 (~0,5M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; compatible con cuantización posterior vía herramientas estándar) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, float32 |
| Vocabulario | BPE a nivel de byte de 1.984 tokens con dígitos aislados |
| Tamaño oculto | 64 |
| Atención | 2 cabezas de query / 1 de key-value (MQA), dimensión de cabeza 32, con QK-Norm y RoPE |
| Tamaño feed-forward | 176 |
| Tokens de entrenamiento | 399.769.600 |
| Checkpoint | Paso 12.200; pérdida de validación 3.1506 |
| Librería | transformers (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

HISS-0.5M-V1.0 es un Transformer causal decoder-only de arquitectura propia con bloques en bucle, lo que le permite tener 12 capas efectivas con solo 8 bloques únicos: 2 de preludio, un núcleo de 4 bloques repetido dos veces y 2 de coda. El tamaño oculto es de 64 y el tamaño de la capa feed-forward de 176. Usa atención multi-query (2 cabezas de query y 1 de key-value, dimensión de cabeza 32) con QK-Norm y RoPE, activaciones SwiGLU, normalización RMSNorm, un kernel de mezcla causal *depthwise* y embeddings de entrada y salida atados.

Se entrenó desde cero en una única AMD RX 7600 con un pipeline propio de PyTorch: 12.200 pasos, optimizador AdamW, tasa de aprendizaje coseno de 4e-3 a 2e-4, precisión bfloat16 y una etapa final de *annealing* sobre el 15% de los pasos con un split de 70M tokens (50% web educativa limpia y 50% texto curado de razonamiento, QA y lecciones). El corpus de 399.769.600 tokens se reparte en DCLM-Baseline (140M, 35%), Cosmopedia-v2 (100M, 25%), FineWeb-Edu-Dedup (80M, 20%) y Wikipedia más texto sintético de razonamiento/QA/lecciones (80M, 20%). No se indica uso de RLHF ni DPO. La implementación exportada se verificó frente al modelo de entrenamiento para paridad exacta en el *forward pass*.

## Capacidades

- Generación y continuación de texto corto en inglés.
- Continuación de texto educativo o científico breve (estilo lecciones, QA con formato `Q: ...\nA:`).
- Razonamiento básico guiado por formato de prompt (`Q: ...\nReasoning:`).
- Capacidad multilingüe: únicamente inglés.
- No dispone de ajuste a instrucciones (no es modelo de chat).
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.
- Inferencia sobre CPU y dispositivos embebidos (el autor menciona ESP32 como objetivo).

## Casos de uso

- Experimentación local con modelos sub-1M: cargar el modelo en un portátil o incluso en una CPU sin GPU para estudiar el comportamiento de arquitecturas en bucle y técnicas MQA/QK-Norm a escala mínima.
- Investigación didáctica sobre entrenamiento desde cero: replicar el pipeline (AdamW, coseno, annealing) para docencia o pruebas comparativas de optimización con muy pocos parámetros.
- Punto de partida para *fine-tuning* en dominio: ajustar el modelo con un corpus pequeño y específico (por ejemplo, textos médicos breves o normas internas) para prototipos de continuación de frases en tareas restringidas.
- Validación de despliegue embebido: uso como prueba de concepto para ejecutar inferencia en dispositivos tipo ESP32 o microcontroladores con vista a optimizar tamaño y cuantización.
- Benchmark académico de referencia: evaluación zero-shot con `lm-eval` sobre ARC, HellaSwag, PIQA y SciQ para medir la línea base de modelos ultrapequeños y comparar futuras arquitecturas.
- Completado de plantillas y prompts con formato específico: generar continuaciones de titulares o preguntas cerradas cuando se controla estrictamente el formato `Q: ...\nA:` y no se requiere fiabilidad factual.
- Pruebas de cajas de arena para pipelines de tokenización: por su vocabulario BPE de 1.984 tokens con dígitos aislados, sirve para testear pipelines de tokenización, decodificación y *packing* de datos.

## Benchmarks y rendimiento

Evaluación zero-shot con `acc_norm` sobre los splits completos, ejecutada con `lm-eval` 0.4.13. La model card no incluye comparación con modelos similares; los valores comparativos siguientes se limitan a los de este modelo.

| Benchmark | Score |
|---|---:|
| ARC-Easy | 28,70% |
| ARC-Challenge | 21,93% |
| HellaSwag | 27,61% |
| PIQA | 53,05% |
| SciQ | 59,40% |
| Media | 38,14% |

Pérdida de validación final: 3,1506 (paso 12.200). No hay datos de otros modelos publicados en la información disponible para comparar.

## Requisitos de hardware

- VRAM estimada: inferior a 10 MB en float32 dado el tamaño (0,5M parámetros), y aún menor en cuantizaciones de 8 o 4 bits; cabe cómodamente en cualquier GPU, iGPU o CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU convencional, AMD RX 7600 (usada por el autor), y cabe incluso en ESP32 según la model card.
- Cabe en GPU de consumo: sí, en todas (RTX 4090, GTX 1660, etc.) e incluso en placas integradas o microcontroladores.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía oficial; no se mencionan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible (no se publican datos medidos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| HISS-0.5M-V1.0 | 502.475 | 512 | en | Apache-2.0 | Hugging Face, transformers con `trust_remote_code` |
| HISS-1M-V1.0 (misma familia del autor) | ~1M (no detallado) | no disponible | en | no disponible en la información | Mencionado en la model card; datos insuficientes para comparar rendimiento |
| Otros modelos sub-1M (p. ej. arquitecturas educativas) | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos comparativos fiables de benchmarks ni de disponibilidad de modelos alternativos en la información consultada.

## Limitaciones y advertencias

- Capacidad muy limitada: con ~0,5M parámetros se esperan respuestas incorrectas, repeticiones y continuaciones incoherentes.
- Es un modelo base: no sigue instrucciones de chat ni de asistente.
- Ventana de contexto corta: 512 tokens, lo que excluye tareas de contexto largo.
- Solo inglés: no ofrece cobertura multilingüe.
- Riesgo de alucinación alto en consultas factuales; no debe usarse donde la corrección importe.
- Los datos de entrenamiento pueden contener errores, sesgos, material inseguro o contenido sujeto a derechos de autor heredados de sus fuentes.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código remoto del repositorio; conviene revisar y fijar una revisión (commit) concreta antes del despliegue.
- Licencia Apache-2.0: permite uso comercial y modificación, pero no incluye garantías.
- Aunque las métricas zero-shot (media 38,14%) están por encima del azar en algunas tareas (PIQA, SciQ), no son suficientes para aplicaciones de producción exigentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BenjaminHelle/HISS-0.5M-V1.0
- Perfil del autor: https://huggingface.co/BenjaminHelle
- No se han encontrado en la búsqueda web otros enlaces (papers, repositorios, blogs o demos) asociados a este modelo.
