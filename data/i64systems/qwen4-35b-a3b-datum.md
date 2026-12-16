# i64systems/Qwen4-35B-A3B-Datum

## Resumen

Qwen4-35B-A3B-Datum es una distribución verificable del modelo Qwen4-35B-A3B de Qwen, publicada por i64systems como runtime de inferencia determinista llamado Datum. No es un modelo entrenado desde cero, sino una cuantización GGUF (UD-IQ4_XS en dos partes más una tabla n-gram independiente en Q8_0) del modelo base Qwen/Qwen4-35B-A3B, empaquetada junto con las herramientas necesarias para reproducir bit a bit la inferencia.

El modelo base es un transformer de arquitectura MoE con 35B parámetros nominales (A3B indica aproximadamente 3B parámetros activos por token) y, según los metadatos del Hub, 56.376.690.560 parámetros totales en los pesos. La propuesta de Datum es resolver el problema de la reproducibilidad en producción: en su prueba de referencia, seis GPUs NVIDIA, CPUs x86-64 y un Apple M4 coincidieron bit a bit en los 7.946.240 logits de una ejecución, verificables con un único digest SHA-256.

Es relevante ahora porque la inferencia determinista y auditable es un requisito creciente en entornos regulados (finanzas, salud, auditoría de modelos) y en pipelines de evaluación, donde pequeñas diferencias de aritmética flotante entre backends invalidan comparaciones. La licencia Apache-2.0 y el soporte de GGUF sin modificar lo hacen desplegable con herramientas estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B) |
| Parámetros totales | 56.376.690.560 (metadatos del Hub) |
| Parámetros activos | no disponible (la denominación A3B sugiere ~3B activos por token, sin confirmar en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | UD-IQ4_XS (pesos, dos partes); tabla n-gram Q8_0 (Datum) o IQ4_NL (cargadores GGUF estándar) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no incluido en este repo) |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento del modelo base: no hay información sobre número de tokens, composición del dataset ni si hubo RLHF o DPO. Lo que sí detalla es el formato de cuantización: UD-IQ4_XS en dos ficheros (20,52 GB y 11,52 GB) más una tabla n-gram en Q8_0 de 21,76 GB usada por Datum, o IQ4_NL embebida en la parte 2 para cargadores GGUF estándar. Los checksums SHA-256 coinciden con los originales de Unsloth.

La innovación técnica destacable es el runtime Datum, que ejecuta aritmética entera determinista sobre GGUF sin modificar, con kernels PTX compilados en tiempo de ejecución en GPUs NVIDIA. La verificación compara hashes de ficheros, tokenizer y logits de salida. En la prueba de referencia, seis GPUs NVIDIA, CPUs x86-64 y un Apple M4 produjeron los mismos 7.946.240 logits. Datum usa caché KV en FP32; el benchmark con llama.cpp usó caché q4_0 con flash attention.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y código heredados del modelo base Qwen4-35B-A3B (no detallado en la información disponible).
- Inferencia determinista y verificable bit a bit mediante digest SHA-256.
- Ejecución en CPU y GPU con el mismo resultado numérico.
- Compatibilidad con cargadores GGUF estándar (llama.cpp) usando la parte 2 con tabla IQ4_NL.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Auditoría de modelos en entornos regulados: el digest SHA-256 de los logits permite demostrar que una ejecución concreta produjo exactamente la salida registrada, útil en banca, seguros o salud donde se exige trazabilidad.
- Evaluación reproducible de benchmarks: al eliminar la variabilidad de aritmética flotante entre backends, dos equipos con hardware distinto obtienen las mismas puntuaciones, lo que facilita comparar resultados de evaluación sin recalibrar.
- Pipelines de CI/CD para modelos: `check.sh` y `verify.sh` permiten validar en integración continua que una actualización del runtime o del modelo no altera las salidas esperadas.
- Despliegue en CPU sin GPU: con `CARD=0 sh verify.sh` el modelo corre en CPU, adecuado para entornos sin acelerador donde la corrección numérica prima sobre la latencia.
- Reproducción de experimentos académicos: investigadores que publican resultados con Qwen4-35B-A3B pueden distribuir el digest de referencia para que terceros confirmen sus números.
- Servicio en producción con GGUF estándar: la parte 1 y la parte 2 cargan en llama.cpp u otros runtimes GGUF, permitiendo servir el modelo sin adoptar Datum si no se necesita determinismo.
- Benchmarking de rendimiento comparativo: los receipts publicados (prefill 3.470 tokens/s, decode 136,1 tokens/s en RTX 3090 Ti) sirven como referencia para validar despliegues propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Sí hay datos de rendimiento de inferencia medidos por el autor en una RTX 3090 Ti con UD-IQ4_XS parte 1 y tabla Q8_0, media de cinco ejecuciones:

| Carga de trabajo | Datum (tokens/s) | llama.cpp (tokens/s) |
|---|---:|---:|
| Prefill · 4.566 tokens | 3.470 (3.409–3.571) | 3.355 (3.237–3.495) |
| Decode · 255 pasos | 136,1 (135,2–136,7) | 127,2 (126,6–128,3) |

Datum usó caché KV FP32; llama.cpp build 13104 usó caché q4_0 con flash attention y carga diferida. Tres ejecuciones adicionales de llama.cpp con caché f16 y carga diferida desactivada promediaron 1.546 tokens/s en prefill y 100,1 tokens/s en decode. Ambos runtimes mantuvieron todas las capas en GPU y la tabla n-gram en memoria del sistema.

## Requisitos de hardware

- Disco y RAM: 42,28 GB para los dos ficheros de Datum (20,52 GB + 21,76 GB); Datum mapea ambos en memoria, por lo que se recomienda al menos 64 GiB de RAM (el autor asignó 64 GiB por ejecución en Modal y no ha medido el mínimo).
- VRAM: las tarjetas más pequeñas probadas tienen 24 GB. Para una GPU de 16 GB, `CARD=0 sh verify.sh` ejecuta en CPU.
- GPU recomendadas: RTX 3090 Ti (benchmark publicado); GPUs NVIDIA con driver que compile los kernels PTX en tiempo de ejecución.
- Cabe en consumer GPU: sí, en tarjetas de 24 GB como la RTX 3090 Ti; no confirmado en 16 GB con GPU.
- Opciones de despliegue: runtime Datum (Linux, macOS o WSL con Git, curl y GCC o Clang, sin Python ni CUDA toolkit), llama.cpp y otros cargadores GGUF estándar usando la parte 2.
- Latencia y throughput: prefill 3.470 tokens/s y decode 136,1 tokens/s en RTX 3090 Ti con Datum; 3.355 y 127,2 tokens/s con llama.cpp en las mismas condiciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Datum (este) | 56,4B totales (MoE) | no disponible | Determinista bit a bit; 136,1 tok/s decode en 3090 Ti | Apache-2.0 | GGUF en HF |
| Qwen/Qwen4-35B-A3B (base) | ~35B nominales (MoE) | no disponible | No determinista entre backends | no disponible en esta ficha | HF |
| unsloth/Qwen4-35B-A3B-GGUF | ~35B nominales (MoE) | no disponible | GGUF estándar sin garantía de reproducibilidad | no disponible en esta ficha | HF |

La diferencia principal frente al modelo base y a la cuantización de Unsloth no es la calidad del modelo (los pesos son los mismos), sino la garantía de reproducibilidad y el runtime asociado. No hay datos de benchmarks de calidad para comparar.

## Limitaciones y advertencias

- No es un modelo nuevo: la calidad de salida depende íntegramente de Qwen4-35B-A3B; Datum solo cambia la aritmética y el empaquetado.
- La cuantización UD-IQ4_XS introduce pérdida respecto a los pesos originales en precisión completa; no se han publicado métricas de degradación.
- El determinismo bit a bit está verificado en el hardware del autor (GPUs NVIDIA, CPUs x86-64, Apple M4); no hay garantía documentada para otras arquitecturas.
- En contenedores con límite de CPU (Docker `--cpus`, límites de Kubernetes, runners de CI), `check.sh`, `verify.sh` y `ask.sh` pueden bloquearse; es necesario fijar `OMP_WAIT_POLICY=passive` y `THREADS` al límite del contenedor.
- El requisito de RAM (64 GiB recomendados) es alto para estaciones de trabajo; el mínimo no está medido.
- Sesgos conocidos, riesgo de alucinación y limitaciones de idioma del modelo base: no disponible en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B, no incluida en esta ficha.
- El benchmark de velocidad tuvo una ejecución fallida (run 1, dos ejecuciones lentas de decode) y otra no publicada por contener rutas locales; el receipt publicado es el run 3.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/i64systems/Qwen4-35B-A3B-Datum
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- GitHub del runtime Datum: https://github.com/pennyleans/datum-qwen4-35b-a3b/tree/v0.1.1
- Space de Datum: https://huggingface.co/spaces/i64systems/Datum
- Receipts de verificación: https://huggingface.co/i64systems/Qwen4-35B-A3B-Datum/tree/main/receipts
- Receipt de velocidad: https://huggingface.co/i64systems/Qwen4-35B-A3B-Datum/blob/main/receipts/speed-3090ti.json
- Checksums SHA-256: https://huggingface.co/i64systems/Qwen4-35B-A3B-Datum/blob/main/SHA256SUMS
- Documento GRAPH.md del runtime: https://github.com/pennyleans/datum-qwen4-35b-a3b/blob/v0.1.1/GRAPH.md
