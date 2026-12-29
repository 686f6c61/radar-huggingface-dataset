# karwin7664/AX-Qwen3-32B-FITQ

## Resumen
AX-Qwen3-32B-FITQ es una conversión cuantizada en formato GGUF del modelo denso Qwen3-32B de Alibaba, publicada por el usuario karwin7664 dentro del ecosistema AmpereXceed-Dense / CUDAXceed. El modelo empaqueta pesos cuantizados con el esquema propietario FITQ (FITQ_T3, FITQ_T3P5 y FITQ_T4 según capas) y se acompaña de dos borradores de decodificación especulativa ya incluidos en el repositorio: DFlash (5 capas, bloque 16) y Qwen3-0.6B.

El objetivo es permitir la ejecución de un modelo de 32B parámetros en GPUs Ampere y otras arquitecturas NVIDIA con menor huella de memoria que una cuantización estándar y con aceleración mediante decodificación especulativa lossless. Los pesos están verificados con sumas SHA256 y validados en hardware real (V100 32GB).

Es relevante ahora porque combina dos tendencias: la cuantización agresiva de modelos densos grandes para inferencia local y la decodificación especulativa empaquetada como artefacto reproducible, con resultados medidos en hardware consumidor y profesional antiguo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-32B) + borradores especulativos DFlash y Qwen3-0.6B |
| Parámetros totales | 32B (modelo base); recuento sin verificar por la plataforma |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FITQ_T3, FITQ_T3P5, FITQ_T4 (esquema trellis propietario del toolchain fitq-Volta) |
| Idiomas soportados | no disponibles en la model card; el autor cita verificación en inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (engine `amperexceed-dense` / `axd`) |

Tamaño del repositorio: 30,3 GB, repartidos en cuatro artefactos:

| Archivo | Formato / precisión | Tamaño | GPU recomendada |
|---|---|---:|---|
| `qwen3_32b_fitq_t3.gguf` | FITQ_T3 FFN + FITQ_T3P5 Attn + FITQ_T4 Head | 12,46 GiB | RTX 3060 12GB (híbrido) / 16GB en VRAM completa |
| `qwen3_32b_fitq_t3p5_t4.gguf` | FITQ_T3P5 FFN + FITQ_T4 Attn/Head | 14,28 GiB | RTX 3090 24GB / A100 (VRAM completa) + DFlash |
| `qwen3_32b_dflash_fitq_t4.gguf` | DFlash 5L B=16 · FITQ_T4 | 1,23 GiB | Borrador especulativo incluido |
| `qwen3_0.6b_fitq_t4.gguf` | Qwen3-0.6B Companion AR · FITQ_T4 | 299 MiB | Borrador companion ultracompacto |

## Arquitectura y entrenamiento
El modelo subyacente es Qwen3-32B en configuración densa, tal como declara el campo `base_model` (Qwen/Qwen3-32B). Sobre ese modelo, el autor aplica una cuantización FITQ con precisión diferenciada por bloques funcionales: las capas FFN, las capas de atención y la capa de cabeza de salida usan niveles distintos (T3, T3P5, T4), lo que permite ajustar el equilibrio entre tamaño y calidad según el presupuesto de memoria disponible. El formato GGUF se genera para el motor `amperexceed-dense`, un fork de CUDAXceed orientado a GPUs Ampere (`sm_80/86`), con ejecución compatible documentada en Volta, Turing, Ada, Hopper y Blackwell.

La decodificación especulativa se resuelve mediante dos borradores empaquetados: DFlash 5L B=16 (cinco capas, bloque 16, 1,23 GiB) y Qwen3-0.6B Companion AR (299 MiB). El autor reporta verificación lossless de la decodificación especulativa en GPU física, con generación coherente en inglés y coreano y suma SHA256 de todos los artefactos en `SHA256SUMS.txt`. No se dispone de información sobre datos de entrenamiento adicionales, composición del dataset, RLHF/DPO ni ajuste fino; el modelo es una re-cuantización del modelo base original, sin indicación de entrenamiento adicional.

## Capacidades
- Generación de texto, razonamiento y código heredados del modelo base Qwen3-32B.
- Decodificación especulativa acelerada con los dos borradores incluidos (DFlash 5L B=16 y Qwen3-0.6B Companion), verificado como lossless.
- Opciones de ejecución en modo híbrido (parte en VRAM, parte en memoria del sistema) para GPUs de 12 GB y modo VRAM completa para 24 GB o más.
- Compatibilidad con el ecosistema CUDAXceed y sus forks por arquitectura de GPU (Volta, Turing, Ampere, Ada, Hopper, Blackwell).
- Compatible con endpoints (`endpoints_compatible` en las etiquetas de la plataforma).
- Capacidades de tool calling, agentes y modo de pensamiento (etiquetas think) presumibles por el modelo base, aunque no documentadas en la model card del repositorio.

## Casos de uso
- Inferencia local de un 32B en RTX 3090 o A100: con el archivo `qwen3_32b_fitq_t3p5_t4.gguf` (14,28 GiB) y DFlash se puede servir el modelo en VRAM completa con decodificación especulativa, útil para asistente de código o chat local sin depender de la nube.
- Despliegue en GPUs de gama media con 12 GB (RTX 3060): el archivo FITQ_T3 (12,46 GiB) permite modo híbrido o VRAM completa justa, adecuado para prototipos de evaluación y desarrollo en equipos económicos.
- Servidores con aceleradores legacy (V100 32GB): el modelo está validado en hardware Volta y ofrece throughput medido de 139,85 tok/s en código y 42,22 tok/s en prosa coreana, útil para extender la vida de parques de GPUs profesionales antiguas.
- Pesquisa y evaluación de métodos de cuantización: los tres niveles FITQ y los dos borradores permiten comparar calidad-tamaño-latencia en un mismo modelo base, recomendado para estudios de cuantización y decodificación especulativa.
- Reproducibilidad de pipelines de inferencia: las sumas SHA256 y la verificación E2E en GPU física ofrecen un punto de referencia auditable para pruebas de aceptación de motores CUDA o integración continua.
- Generación de código en flujos offline: aprovechando el rendimiento verificado en suites de código (`sparkDash EN Code`) con decodificación especulativa lossless, puede integrarse en entornos aislados donde no se permite salida de datos a servicios externos.

## Benchmarks y rendimiento
El autor publica benchmarks propios en hardware V100 32GB, en suites `sparkDash EN` y `sparkDash-KO`, con best-of-3, temperatura 0,0 y decodificación especulativa verificada:

| Configuración | Suite | Temp | Throughput (tok/s) | E[τ] / Notas |
|---|---:|---:|---:|---|
| V100 32GB · FITQ_T3P5_T4 + DFlash (E2E) | sparkDash EN Code | 0.0 | 139,85 | E[τ]=7,97, lossless |
| V100 32GB · FITQ_T3P5_T4 + DFlash (E2E) | sparkDash-KO Prose | 0.0 | 42,22 | E[τ]=2,43, lossless |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información proporcionada.

## Requisitos de hardware
- VRAM de inferencia según artefacto: 12,46 GiB (FITQ_T3, modo híbrido en 12 GB o completo en 16 GB), 14,28 GiB (FITQ_T3P5_T4, completo en 24 GB), más borrador DFlash de 1,23 GiB o Qwen3-0.6B de 299 MiB; existe además un modo híbrido para GPUs de 12 GB según la tabla del autor.
- GPUs objetivo declaradas: RTX 3060 12GB (híbrido/completo), RTX 3090 24GB, A100; validación empírica en V100 32GB.
- Compatibilidad de arquitecturas: Ampere es el objetivo nativo (`sm_80/86`); Volta, Turing y Ada soportan ejecución nativa o portable vía forks del ecosistema CUDAXceed; Hopper y Blackwell también están listados como compatibles.
- Opciones de despliegue: motor CUDAXceed / AmpereXceed-Dense (`axd`), con forks por arquitectura (VoltaXceed-Dense, TuringXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 139,85 tok/s en código (EN) y 42,22 tok/s en prosa coreana sobre V100 32GB, con E[τ] de 7,97 y 2,43 respectivamente.
- El toolchain `fitq-Volta` actúa como cuantizador y verificador (FITQ 1.0 / FITQ-128 trellis).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AX-Qwen3-32B-FITQ | 32B (denso) | no disponible | FITQ_T3 / T3P5 / T4 (GGUF) | 139,85 tok/s código, 42,22 tok/s coreano en V100 | Apache 2.0 | HF + CUDAXceed |
| Qwen/Qwen3-32B (oficial) | 32B | no disponible en esta ficha | BF16 y formatos estándar | no disponible | Apache 2.0 | HF |
| AICP-Labs/qwen3-32b-dflash-en-zh | no disponible | no disponible | DFlash (borrador especulativo) | no disponible | no disponible | HF |
| Qwen/Qwen3-0.6B | 0,6B | no disponible | estándar y FITQ_T4 en este repo | no disponible | Apache 2.0 | HF |

La comparativa con otros repositorios cuantizados de Qwen3-32B no está disponible en la información proporcionada.

## Limitaciones y advertencias
- La model card está truncada en la información disponible; no se han verificado detalles de contexto, idiomas o capacidades extrínsecas al modelo base.
- No hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados en el repositorio; los únicos datos de rendimiento son los throughputs del autor en suites propias con prompts concretos (EN Code y KO Prose), no comparables directamente con evaluaciones generales.
- La cuantización FITQ es un esquema propietario con niveles agregados por bloques; puede introducir pérdida de calidad frente a BF16, no cuantificada en la información disponible.
- El motor de ejecución (`amperexceed-dense`) no es estándar; la portabilidad fuera del ecosistema CUDAXceed no está documentada y la integración con stacks populares (vLLM, llama.cpp, Ollama) no está garantizada.
- Repositorio con 0 likes y autor no verificado institucionalmente; la fiabilidad de los datos de verificación (SHA256, E2E) depende de la auditoría del usuario.
- Licencia Apache 2.0 del modelo base, pero las herramientas del ecosistema CUDAXceed y fitq-Volta pueden tener condiciones propias no detalladas en la información proporcionada.
- Riesgo de alucinación inherente a modelos de 32B en contexto largo si la ventana real no está verificada; no se dispone del valor de contexto.
- El uso comercial está permitido por la licencia Apache 2.0, pero conviene revisar la licencia del toolchain y de los borradores incluidos antes de producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/karwin7664/AX-Qwen3-32B-FITQ
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Borrador especulativo DFlash: https://huggingface.co/AICP-Labs/qwen3-32b-dflash-en-zh
- Borrador companion Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- Fork VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Fork TuringXceed-Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- Fork AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- Fork HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- Fork BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Herramienta de cuantización fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Simulador y configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
