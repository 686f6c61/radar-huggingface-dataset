# karwin7664/AX-Qwen3-32B-Uncensored-FITQ

## Resumen

AX-Qwen3-32B-Uncensored-FITQ es una cuantización GGUF nativa del modelo Qwen3-32B en su variante abliterada (sin censura) publicada por roslein, distribuida por el usuario karwin7664 bajo el formato AmpereXceed-Dense (`axd`). El modelo base es un transformer denso de 32.000 millones de parámetros derivado de Qwen3-32B, y esta versión aplica cuantización FITQ (FITQ_T3, FITQ_T3P5 y FITQ_T4 según el fichero) para reducir el peso de los pesos a entre 12,46 GiB y 14,28 GiB.

El paquete incluye además dos modelos auxiliares para decodificación especulativa: un drafter DFlash de 5 capas con bloque 16 (`qwen3_32b_dflash_fitq_t4.gguf`, 1,23 GiB) y un modelo compañero Qwen3-0.6B cuantizado (299 MiB), lo que permite acelerar la generación en GPUs de gama media y alta sin pérdida de calidad verificada.

Su relevancia actual radica en que ofrece una vía de despliegue de un modelo de 32B en GPUs de 16 GB o 24 GB (V100, RTX 3090, A100) con decodificación especulativa integrada y verificación sin pérdida, algo poco habitual en cuantizaciones GGUF convencionales. El modelo está orientado a entornos donde se requiere generación sin rechazo de contenido (uncensored) para investigación y aplicaciones que no pueden depender de filtros de seguridad del proveedor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-32B Dense, variante abliterated) |
| Parámetros totales | no disponible (el recuento de parámetros del repo no está verificado; el nombre indica 32B) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FITQ_T3, FITQ_T3P5, FITQ_T4 (quantizer FITQ 1.0 / FITQ-128 trellis) |
| Idiomas soportados | no disponible (la model card menciona generación coherente en inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3 en su versión de 32B, tomado como base de `roslein/Qwen3-32B-abliterated`. La variante abliterated implica que se han eliminado direcciones de activación asociadas al rechazo de contenido mediante técnicas de abliteration, lo que produce un modelo que no aplica filtros de seguridad estándar. No hay información detallada sobre el proceso de entrenamiento ni sobre los datos utilizados en la model card proporcionada.

La contribución específica de esta ficha es la cuantización: los pesos se han convertido directamente con el cuantizador FITQ, que usa una representación trellis (FITQ_T3, T3P5 y T4) con distintas precisiones para FFN, atención y cabeza de salida. Se incluye un drafter DFlash de 5 capas (bloque 16) y un modelo compañero Qwen3-0.6B para decodificación especulativa, ambos integrados en el paquete y verificados en hardware físico con checksums en `SHA256SUMS.txt`. La verificación se realizó con generación coherente en inglés y coreano y decodificación especulativa sin pérdida (lossless).

## Capacidades

- Generación de texto en inglés y coreano (verificado en hardware; otros idiomas no están confirmados).
- Generación de código, según la suite de benchmarks `sparkDash EN Code`.
- Razonamiento y generación de prosa, evaluado con `sparkDash-KO Prose`.
- Decodificación especulativa integrada mediante drafter DFlash y modelo compañero Qwen3-0.6B.
- Ejecución en GPUs NVIDIA desde Volta (sm_70) hasta Blackwell (sm_121a), según los repositorios compatibles de Xceed.
- Orientación uncensored: el modelo no aplica filtros de rechazo en las respuestas.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Investigación en seguridad de modelos: el modelo permite estudiar el comportamiento de LLMs sin filtros de rechazo, útil para analizar sesgos, riesgos y mecanismos de alineación en entornos controlados.
- Generación de código en entornos de desarrollo: con 12,46 GiB en cuantización T3 cabe en GPUs de 16 GB y permite asistencia de programación local sin depender de APIs externas.
- Procesamiento de texto largo en inglés y coreano: aunque no se especifica el contexto, el modelo base Qwen3-32B soporta contextos extensos y la cuantización permite desplegarlo en una sola GPU.
- Despliegue en estaciones de trabajo con RTX 3090 o A100: la versión T3P5_T4 (14,28 GiB) más el drafter DFlash cabe en 24 GB y ofrece decodificación especulativa sin pérdida.
- Aplicaciones de generación creativa sin restricciones: escritura de ficción, guiones o contenido que los modelos alineados rechazarían por políticas de seguridad.
- Evaluación comparativa de cuantizaciones: el paquete incluye varias precisiones (T3, T3P5, T4) para medir el impacto de la cuantización en calidad y velocidad en hardware real.
- Integración en pipelines de inferencia con CUDAXceed: el modelo está soportado por el hub unificado y los forks por arquitectura (Ampere, Volta, Turing, Ada, Blackwell), lo que facilita su uso en clústeres heterogéneos.

## Benchmarks y rendimiento

La model card incluye benchmarks verificados en hardware físico (mejor de 3 ejecuciones):

| Configuración | Suite | Temp | Throughput (tok/s) | E[τ] / Notas |
|---|---|---:|---:|---|
| V100 16GB · FITQ_T3 + DFlash (Full-VRAM E2E) | sparkDash EN Code | 0.0 | 112,14 | E[τ]=7,50, lossless |
| V100 16GB · FITQ_T3 + DFlash (Full-VRAM E2E) | sparkDash-KO Prose | 0.0 | 32,85 | E[τ]=2,22, lossless |
| V100 16GB · FITQ_T3P5_T4 + DFlash (3-Way Hybrid E2E) | sparkDash EN Code | 0.0 | 38,88 | E[τ]=7,50, lossless |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 12,46 GiB para `qwen3_32b_uncensored_fitq_t3.gguf`; 14,28 GiB para `qwen3_32b_uncensored_fitq_t3p5_t4.gguf`; más 1,23 GiB para el drafter DFlash y 299 MiB para el compañero Qwen3-0.6B.
- GPU recomendadas: RTX 3060 12GB (modo híbrido para T3) o 16 GB de VRAM para carga completa; RTX 3090 24GB o A100 para la versión T3P5_T4 con DFlash; V100 16GB verificado en benchmarks.
- Cabe en GPU de consumo: sí, en RTX 3060 12GB (híbrido) y en GPUs de 16 GB o más (carga completa).
- Opciones de despliegue: motor `axd` (AmpereXceed-Dense) con el comando `axd serve --model ...`; hub unificado CUDAXceed y forks por arquitectura (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, BlackwellXceed). No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 112,14 tok/s en V100 16GB con T3 + DFlash para código en inglés; 32,85 tok/s para prosa en coreano; 38,88 tok/s con T3P5_T4 en código.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AX-Qwen3-32B-Uncensored-FITQ | 32B (denso, no verificado) | no disponible | Apache 2.0 | Hugging Face, 1475 descargas |
| Qwen3-32B (original) | 32B | no disponible | Apache 2.0 | Hugging Face |
| roslein/Qwen3-32B-abliterated | 32B | no disponible | no disponible | Hugging Face |
| Qwen3-0.6B (compañero incluido) | 0,6B | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo es uncensored (abliterated): no aplica filtros de rechazo, lo que implica riesgo de generar contenido dañino, ilegal o sesgado sin advertencia.
- Riesgo de alucinación: al ser una cuantización agresiva (FITQ_T3 con FFN a baja precisión), puede degradar la fidelidad factual respecto al modelo original; no hay evaluación de calidad frente al base.
- El recuento de parámetros no está verificado y el tamaño real del modelo no debe inferirse del nombre.
- Idiomas confirmados limitados a inglés y coreano; el comportamiento en castellano no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base abliterated puede tener restricciones adicionales no documentadas.
- El despliegue requiere el ecosistema AmpereXceed/CUDAXceed (`axd`), no estándar frente a llama.cpp o vLLM, lo que limita la portabilidad.
- Los benchmarks publicados son del autor y en hardware específico (V100); no hay validación independiente.
- El modelo tiene 0 likes y solo 1475 descargas, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/AX-Qwen3-32B-Uncensored-FITQ
- Modelo base: https://huggingface.co/roslein/Qwen3-32B-abliterated
- Drafter DFlash: https://huggingface.co/AICP-Labs/qwen3-32b-dflash-en-zh
- Compañero: https://huggingface.co/Qwen/Qwen3-0.6B
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- Simulador GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Cuantizador FITQ: https://github.com/wjsghk7664/fitq-Volta
