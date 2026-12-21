# hletrd/Qwen3-8B-Tensix-BFP4

## Resumen

Qwen3-8B-Tensix-BFP4 es una exportación cuantizada en block-floating-point (BFP) de Qwen/Qwen3-8B, empaquetada en tiles específicos para las NPU Tensix de Tenstorrent. El modelo lo publica el usuario hletrd (proyecto comunitario Xylolabs, no afiliado a Tenstorrent Inc.) y está pensado para ejecutarse con el runtime `tensix-runner` sobre hardware Blackhole y Wormhole, no sobre GPU convencionales.

El modelo base Qwen3-8B es un transformer causal denso de 8.200 millones de parámetros (6.950 millones sin embeddings), 36 capas, atención con GQA (32 cabezas Q y 8 KV) y una ventana de contexto nativa de 32.768 tokens ampliable a 131.072 mediante YaRN. La exportación mantiene la licencia Apache 2.0 del modelo original y ofrece dos variantes empaquetadas: `bfp4-packed/` (MLP en `bfloat4_b`, atención en `bfloat8_b` y resto en `bf16`, 7,164 GB) y `bfp8-packed/` (atención y MLP en `bfloat8_b`, 9,881 GB).

La relevancia de esta ficha radica en que demuestra una ruta de cuantización de precisión mixta orientada a aceleradores de IA no-GPU, con métricas de divergencia KL frente al modelo original y benchmarks medidos en Blackhole p300c (hasta 7.859 tok/s en prefill y 109,79 tok/s en decodificación con TP2). Es un caso de interés para quienes trabajan con despliegue en hardware Tenstorrent y para estudiar el compromiso precisión-energía en formatos BFP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA 32 Q / 8 KV |
| Parametros totales | 8,2B (6,95B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | Block-floating-point: `bfloat4_b` y `bfloat8_b` (tiles Tensix); resto en `bf16` |
| Idiomas soportados | No disponible en la ficha (el modelo base Qwen3 declara soporte de más de 100 idiomas y dialectos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a `bf16` para Transformers |

## Arquitectura y entrenamiento

La exportación hereda íntegramente la arquitectura del Qwen3-8B original: transformer causal denso con 36 capas, normalización RMSNorm, atención con GQA (32 cabezas de consulta y 8 de clave/valor) y embeddings de 8,2B de parámetros totales. La innovación propia de esta ficha es el proceso de cuantización: se aplica block-floating-point con tiles específicos para el formato Tensix, donde la variante `bfp4-packed/` reduce el MLP a `bfloat4_b` y la atención a `bfloat8_b`, dejando el resto en `bf16`; la variante `bfp8-packed/` mantiene atención y MLP en `bfloat8_b`. La divergencia medida es de 0,0342 de KL medio para `bfp4-packed/` y 0,0010 para `bfp8-packed/`, evaluada sobre 16.240 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano).

El modelo base Qwen3-8B fue entrenado en dos etapas (pretraining y post-training) con las mejoras de Qwen3 en razonamiento, seguimiento de instrucciones y capacidades de agente. La exportación no modifica el entrenamiento: solo reempaqueta pesos y aplica la cuantización BFP. La ejecución requiere `tensix-runner` en la revisión `e4361257` o posterior, y el desempaquetado a `bf16` para Transformers se realiza con `python -m tensix_bfp.packed unpack` desde el repositorio `tensix-bfp-gptq`.

## Capacidades

- Generación de texto, razonamiento, matemáticas y generación de código (heredadas de Qwen3-8B).
- Conmutación entre modo "thinking" y modo "no-thinking" dentro del mismo modelo, mediante etiquetas think en la plantilla de chat.
- Soporte de tool calling y function calling en ambos modos.
- Capacidades de agente y razonamiento multi-paso para integración con herramientas externas.
- Multilingüe: el modelo base declara más de 100 idiomas y dialectos, con buen seguimiento de instrucciones y traducción.
- Alineación con preferencias humanas orientada a escritura creativa, role-playing y diálogo multi-turno.
- Ejecución en NPU Tensix (Blackhole y Wormhole) mediante `tensix-runner`, con soporte de tensor parallelism (TP2 y TP4).
- No incluye visión, audio ni otras modalidades: es un modelo exclusivamente de texto.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo está empaquetado para ejecutarse en NPU Tensix con `tensix-runner`, lo que permite servir inferencia de Qwen3-8B en Blackhole p300c con un consumo de 80,8 W en un solo chip y 68,86 tok/s de decodificación.
- Atención al cliente automatizada: con 32.768 tokens de contexto nativo (131.072 con YaRN) y soporte multi-turno, el modelo puede gestionar conversaciones largas con historial extenso y cambio de modo thinking/no-thinking según la complejidad de la consulta.
- Generación de código en producción: el soporte de tool calling y el modo thinking permiten integrarlo en pipelines de CI/CD para tareas de revisión, generación de tests o asistencia a desarrolladores con razonamiento explícito cuando se requiere.
- Agentes autónomos con herramientas: las capacidades de agente y multi-step reasoning del Qwen3-8B base permiten orquestar llamadas a APIs externas, búsqueda y ejecución de código en flujos de varios pasos.
- Evaluación de precisión mixta BFP: los dos paquetes (`bfp4-packed/` y `bfp8-packed/`) sirven como caso de estudio para medir el impacto de la cuantización block-floating-point en KL y en throughput sobre hardware Tensix.
- Traducción y procesamiento multilingüe: el modelo base soporta más de 100 idiomas, adecuado para traducción y seguimiento de instrucciones en entornos con usuarios de distintos idiomas.
- Inferencia de bajo consumo energético: con 1,109 J/token en `bfp4-packed/` a un chip, es apto para despliegues donde la eficiencia energética es prioritaria frente al máximo throughput.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, `--kernels` trazado, `ttnn 0.83.0`; paridad greedy 32/32 en 1c, TP2 y `bfp8-packed` TP4):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.864 | 68,86 | 60,61 | 80,8 | 1,109 |
| `bfp4-packed/` | 2 (TP2) | 5.554 | 109,79 | 94,84 | 147,9 | 1,266 |
| `bfp4-packed/` | 4 (TP4) | 7.859 | 86,46 | 93,51 | 207,8 | 2,106 |
| `bfp8-packed/` | 1 | 3.594 | 53,64 | 48,27 | 81,9 | 1,503 |
| `bfp8-packed/` | 2 (TP2) | 4.992 | 84,28 | 75,05 | 147,8 | 1,646 |
| `bfp8-packed/` | 4 (TP4) | 6.974 | 95,41 | 85,83 | 239,1 | 2,343 |

Divergencia KL media frente al modelo original (16.240 posiciones en inglés y coreano, WikiText-2 y Wikipedia en coreano):

| Carpeta | Precision | Tamano (GB) | KL medio |
|---|---|---:|---:|
| `bfp4-packed/` | MLP `bfloat4_b`; atencion `bfloat8_b`; resto `bf16` | 7,164 | 0,0342 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`; resto `bf16` | 9,881 | 0,0010 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible para esta exportación.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole p300c y Wormhole) con `tensix-runner` revisión `e4361257` o posterior. No está pensado para GPU convencionales.
- VRAM equivalente: no aplica; los paquetes ocupan 7,164 GB (`bfp4-packed/`) y 9,881 GB (`bfp8-packed/`) en disco.
- Configuraciones medidas: 1 chip, 2 chips (TP2) y 4 chips (TP4) sobre Blackhole p300c.
- Consumo: entre 80,8 W (1 chip, `bfp4-packed/`) y 239,1 W (4 chips, `bfp8-packed/`).
- Despliegue: `tensix-runner run <carpeta> "<prompt>"`; descarga con `hf download Xylolabs/Qwen3-8B-Tenstorrent-Tensix --include "bfp4-packed/*"`.
- Uso en Transformers: requiere desempaquetar a `bf16` con `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- Throughput: hasta 7.859 tok/s en prefill (pp512, TP4) y 109,79 tok/s en decodificación (tg128 d0, TP2) con `bfp4-packed/`.
- No se dispone de datos de latencia en GPU ni de despliegue con vLLM, llama.cpp, Ollama o TGI para esta exportación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / precision | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3-8B-Tensix-BFP4 (`bfp4-packed/`) | 8,2B | 32.768 (131.072 YaRN) | BFP4/BFP8 en tiles Tensix | Apache 2.0 | NPU Tenstorrent |
| Qwen3-8B-Tensix-BFP8 (`bfp8-packed/`) | 8,2B | 32.768 (131.072 YaRN) | BFP8 en tiles Tensix | Apache 2.0 | NPU Tenstorrent |
| Qwen/Qwen3-8B (original) | 8,2B | 32.768 (131.072 YaRN) | `bf16` safetensors | Apache 2.0 | GPU / CPU |
| Cuantizaciones GGUF/AWQ de Qwen3-8B | 8,2B | 32.768 (131.072 YaRN) | GGUF (Q4/Q8), AWQ | Apache 2.0 | GPU / CPU |

La comparativa directa con otras exportaciones para Tensix no está disponible en la información proporcionada. Frente al Qwen3-8B original, esta exportación reduce el tamaño de pesos de aproximadamente 16 GB en `bf16` a 7,164 GB (`bfp4-packed/`) con una KL media de 0,0342, a cambio de requerir hardware Tenstorrent y el runtime `tensix-runner`.

## Limitaciones y advertencias

- El modelo solo se ejecuta en NPU Tensix con `tensix-runner`; no es directamente cargable en GPU ni en runtimes estándar sin desempaquetar a `bf16`.
- La cuantización `bfp4-packed/` introduce una divergencia KL media de 0,0342 frente al original, mayor que la de `bfp8-packed/` (0,0010); puede degradar tareas sensibles a precisión.
- La evaluación de KL se limita a 16.240 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano); no hay cobertura publicada de otros idiomas ni de tareas de razonamiento o código.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) para esta exportación; el rendimiento en tareas concretas debe validarse por el usuario.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero se deben conservar los avisos de licencia y el archivo `NOTICE` con los cambios respecto al modelo base.
- El modelo base Qwen3-8B puede presentar sesgos y alucinaciones propios de los modelos de lenguaje; la cuantización BFP puede amplificar estos efectos en la variante `bfp4-packed/`.
- El repositorio tiene un tamaño de 14,5 GB porque incluye ambas carpetas empaquetadas; descargar solo la carpeta necesaria.
- El recuento de parámetros no está verificado en la ficha de Hugging Face; los datos de arquitectura proceden del modelo base Qwen3-8B.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-tenstorrent-tensix/
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper referenciado (arXiv:2309.00071): https://arxiv.org/abs/2309.00071
- Paper referenciado (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
