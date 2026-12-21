# hletrd/Qwen3-8B-BFP4

## Resumen

Qwen3-8B-BFP4 es una exportación cuantizada de Qwen/Qwen3-8B realizada por el usuario hletrd (proyecto comunitario Xylolabs) para aceleradores Tenstorrent Tensix. El modelo base Qwen3-8B es un transformer causal denso de 8.200 millones de parámetros (6.950 millones sin embeddings), 36 capas y atención con GQA (32 cabezas de consulta, 8 de clave-valor) desarrollado por el equipo Qwen de Alibaba, con 32.768 tokens de contexto nativos ampliables a 131.072 mediante YaRN.

La particularidad de esta ficha es el formato de pesos: block floating point (BFP) empaquetado en tiles de Tensix, con dos variantes: `bfp4-packed/` (MLP en `bfloat4_b`, atención en `bfloat8_b`, resto en `bf16`, 7,164 GB) y `bfp8-packed/` (atención y MLP en `bfloat8_b`, resto en `bf16`, 9,881 GB). Es relevante para desarrolladores que despliegan inferencia de LLM sobre hardware Tenstorrent (Blackhole p300c, Wormhole) y buscan reducir el consumo energético y la huella de memoria frente a `bf16` completo.

No es un modelo para uso general en GPU NVIDIA: está pensado para ejecutarse con `tensix-runner` sobre NPU Tensix, y puede desempaquetarse a `bf16` para usarse con Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), atención GQA (32 Q / 8 KV) |
| Parametros totales | 8.200 millones (6.950 millones sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` y `bfloat8_b` (tiles Tensix), resto en `bf16` |
| Idiomas soportados | No disponible en la ficha; el modelo base Qwen3 soporta 100+ idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (carpetas `bfp4-packed/` y `bfp8-packed/`); desempaquetables a `bf16` |

## Arquitectura y entrenamiento

El modelo base Qwen3-8B es un transformer causal denso de 36 capas con atención por grupos de consulta (32 cabezas Q, 8 cabezas KV), 8.200 millones de parámetros totales y 6.950 millones sin contar embeddings. Fue entrenado por Qwen en dos fases (pretraining y post-training) con un pipeline que incluye alineación de preferencias humanas; la model card del modelo base destaca mejoras en razonamiento, seguimiento de instrucciones, capacidades de agente y multilingüismo respecto a Qwen2.5 y QwQ.

Esta exportación concreta no reentrena el modelo: aplica cuantización block floating point con GPTQ sobre los pesos originales y los empaqueta en el layout de tiles que consumen las NPU Tensix. La cuantización se distribuye por módulos: en `bfp4-packed/` los bloques MLP usan `bfloat4_b` y la atención `bfloat8_b`, mientras que el resto de capas permanece en `bf16`; en `bfp8-packed/` tanto atención como MLP usan `bfloat8_b`. El autor reporta divergencia KL media frente al modelo original de 0,0342 para `bfp4-packed/` y 0,0010 para `bfp8-packed/`, medida sobre 16.240 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano).

## Capacidades

- Generación de texto en modo thinking y non-thinking conmutables dentro del mismo modelo (etiquetas think).
- Razonamiento lógico, matemáticas y generación de código, con mejoras notables en modo thinking frente a QwQ.
- Seguimiento de instrucciones y alineación de preferencias humanas (escritura creativa, role-play, diálogo multi-turno).
- Capacidades de agente: integración con herramientas externas y razonamiento multi-paso en ambos modos.
- Soporte multilingüe amplio (100+ idiomas y dialectos según el modelo base), con buen rendimiento en instrucciones y traducción.
- Contexto largo: 32.768 tokens nativos y hasta 131.072 con configuración YaRN.
- Inferencia sobre NPU Tenstorrent Tensix mediante `tensix-runner`, con soporte de tensor paralelismo (TP2, TP4).
- Desempaquetado a `bf16` para su uso con la librería `transformers`.

## Casos de uso

- Inferencia de bajo consumo en edge y servidores Tenstorrent: el formato `bfp4-packed/` ocupa 7,164 GB y consume 80,8 W en un solo chip Blackhole p300c a 68,86 tok/s en decodificación, lo que lo hace adecuado para despliegues con restricciones energéticas (1,109 J/token).
- Servicio de chat multi-turno con contexto largo: los 32.768 tokens nativos (ampliables a 131.072 con YaRN) permiten mantener conversaciones extensas o procesar documentos largos sin truncar.
- Asistentes de razonamiento y matemáticas: el modo thinking del Qwen3-8B base está orientado a problemas lógicos y matemáticos complejos, útil en herramientas de análisis y tutoría.
- Generación y revisión de código en pipelines internos: el modelo base sobresale en generación de código y puede integrarse en flujos de revisión o autocompletado siempre que el backend sea Tensix o se desempaquete a `bf16`.
- Agentes con uso de herramientas: el soporte de tool calling del Qwen3-8B permite construir agentes que consultan APIs externas y ejecutan tareas multi-paso.
- Evaluación de precisión y calibración de cuantización: los dos niveles (`bfp4` y `bfp8`) con sus KL reportadas sirven para estudiar el compromiso entre memoria, velocidad y fidelidad en hardware Tensix.
- Traducción y procesamiento multilingüe: el modelo base cubre 100+ idiomas, útil para traducción automática y atención al cliente en varios idiomas.

## Benchmarks y rendimiento

Rendimiento medido por el autor en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.864 | 68,86 | 60,61 | 80,8 | 1,109 |
| `bfp4-packed/` | 2 (TP2) | 5.554 | 109,79 | 94,84 | 147,9 | 1,266 |
| `bfp4-packed/` | 4 (TP4) | 7.859 | 86,46 | 93,51 | 207,8 | 2,106 |
| `bfp8-packed/` | 1 | 3.594 | 53,64 | 48,27 | 81,9 | 1,503 |
| `bfp8-packed/` | 2 (TP2) | 4.992 | 84,28 | 75,05 | 147,8 | 1,646 |
| `bfp8-packed/` | 4 (TP4) | 6.974 | 95,41 | 85,83 | 239,1 | 2,343 |

Divergencia KL media frente al modelo original (16.240 posiciones en inglés y coreano):

| Carpeta | Tamano (GB) | KL media |
|---|---:|---:|
| `bfp4-packed/` | 7,164 | 0,0342 |
| `bfp8-packed/` | 9,881 | 0,0010 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) específicos de esta exportación en la información disponible; el autor remite a BENCHMARKS.md y al blog de Qwen3 para el modelo base.

## Requisitos de hardware

- VRAM/memoria: 7,164 GB para `bfp4-packed/` y 9,881 GB para `bfp8-packed/` (pesos empaquetados); no aplica VRAM de GPU porque el destino es memoria de NPU Tensix.
- GPU/NPU recomendadas: Tenstorrent Blackhole p300c (medido por el autor), con soporte de TP2 y TP4; también etiquetado para Wormhole. No está pensado para GPU NVIDIA/AMD.
- Cabe en GPU de consumo: no aplica en su formato empaquetado; si se desempaqueta a `bf16`, el modelo base Qwen3-8B requiere aproximadamente 16-17 GB de memoria, por lo que encajaría en GPUs de 24 GB (RTX 3090/4090) o superiores.
- Despliegue: `tensix-runner` (versión `e4361257` o posterior) para ejecución nativa Tensix; `transformers` tras desempaquetar con `python -m tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`.
- Latencia y throughput: según la tabla anterior, 68,86 tok/s (bfp4, 1 chip) hasta 109,79 tok/s (bfp4, TP2) en decodificación a contexto 0; 60,61-94,84 tok/s a contexto 4.096.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-BFP4 (esta ficha) | 8,2B | 32.768 (131.072 YaRN) | safetensors BFP empaquetado Tensix | Apache 2.0 | Hugging Face (hletrd/Qwen3-8B-BFP4) |
| Qwen/Qwen3-8B (original) | 8,2B | 32.768 (131.072 YaRN) | safetensors `bf16` | Apache 2.0 | Hugging Face oficial |
| Exportación Tensix `bfp8-packed/` | 8,2B | 32.768 (131.072 YaRN) | safetensors BFP empaquetado Tensix | Apache 2.0 | Misma ficha |
| Cuantizaciones GGUF/AWQ de Qwen3-8B (comunidad) | 8,2B | 32.768 | GGUF, AWQ, GPTQ | Apache 2.0 | Hugging Face (terceros) |

La comparativa relevante es con el Qwen3-8B original (precisión completa) y con cuantizaciones estándar para GPU: esta exportación es específica para Tenstorrent Tensix y no es directamente ejecutable en CUDA sin desempaquetar. No se dispone de comparativas de calidad frente a GGUF/AWQ en la información proporcionada.

## Limitaciones y advertencias

- Formato específico de hardware: los pesos empaquetados solo son consumibles por `tensix-runner` sobre NPU Tensix; para GPU o CPU hay que desempaquetar a `bf16`, perdiendo la ventaja de memoria.
- Divergencia de calidad en `bfp4-packed/`: la KL media de 0,0342 es notablemente superior a la de `bfp8-packed/` (0,0010), por lo que `bfp4` puede degradar tareas sensibles a precisión.
- Riesgo de alucinación: como cualquier LLM del rango 8B, el modelo base puede inventar hechos; no se han publicado evaluaciones de alucinación específicas de esta exportación.
- Idiomas: la ficha no declara idiomas soportados; la evaluación de KL solo cubre inglés y coreano. El modelo base declara 100+ idiomas, pero el impacto de la cuantización en otros idiomas no está medido.
- Licencia: Apache 2.0 permite uso comercial, pero el proyecto es comunitario (Xylolabs) y no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son de Tenstorrent Inc.
- Dependencia de versión: requiere `tensix-runner` `e4361257` o posterior; versiones anteriores pueden no cargar los pesos.
- Paridad greedy: el autor reporta 32/32 de paridad greedy en 1 chip, TP2 y `bfp8` TP4, pero no se detalla el conjunto de pruebas.
- No se han publicado benchmarks de calidad estándar (MMLU, HumanEval, GSM8K) para esta exportación concreta.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-tenstorrent-tensix/
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper de referencia (BFP): https://arxiv.org/abs/2309.00071
- Paper de referencia (Qwen3): https://arxiv.org/abs/2505.09388
