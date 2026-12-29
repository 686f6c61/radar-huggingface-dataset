# karwin7664/AX-Llama-3.3-70B-Instruct-FITQ

## Resumen

AX-Llama-3.3-70B-Instruct-FITQ es una cuantización nativa en formato GGUF del modelo Llama-3.3-70B-Instruct (en su variante publicada por unsloth), distribuida por el usuario karwin7664 para su uso con el motor de inferencia AmpereXceed-Dense (`axd`), parte del ecosistema CUDAXceed. El paquete no es un simple reempaquetado: incluye dos variantes cuantizadas del modelo de 70.000 millones de parámetros (FITQ_T3 y FITQ_T3P5/T4) y un modelo borrador companion, Llama-3.2-1B-Instruct cuantizado en FITQ_T4, pensado para decodificación especulativa.

El problema que aborda es el despliegue de un modelo denso de 70B en GPUs de 24 a 80 GB con un formato cuantizado propietario (FITQ, desarrollado junto al cuantizador fitq-Volta) y kernels CUDA nativos por arquitectura (Volta, Turing, Ampere, Ada, Hopper, Blackwell). Su relevancia actual radica en que combina cuantización de precisión mixta por bloques de la red (FFN, atención y cabeza de salida con niveles distintos) con decodificación especulativa verificada sin pérdida, lo que permite ejecutar el 70B con throughput medido en hardware real.

El repositorio ocupa 62,1 GB, tiene licencia Llama 3.3 y, en la información disponible, no se especifican los idiomas soportados ni los resultados de benchmarks estándar (MMLU, HumanEval, etc.).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.3), inferencia mediante `amperexceed-dense` / CUDAXceed |
| Parametros totales | 70B (según el modelo base Llama-3.3-70B-Instruct; recuento no verificado por la plataforma) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | FITQ_T3 (FFN) + FITQ_T3P5 (atención) + FITQ_T4 (cabeza); variante FITQ_T3P5 (FFN) + FITQ_T4 (atención/cabeza); borrador en FITQ_T4 |
| Idiomas soportados | No disponibles (la model card cita generación coherente verificada en inglés y coreano) |
| Licencia | Llama 3.3 |
| Formato de pesos | GGUF cuantizado (ficheros `llama3_3_70b_instruct_fitq_t3.gguf`, `llama3_3_70b_instruct_fitq_t3p5_t4.gguf` y `llama3_2_1b_instruct_fitq_t4.gguf`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Llama-3.3-70B-Instruct, sin cambios en la estructura de la red: este repositorio no es un reentrenamiento, sino una conversión cuantizada realizada con el cuantizador FITQ 1.0 / FITQ-128 (trellis) del ecosistema fitq-Volta. La cuantización es granular por componentes: los bloques FFN, los bloques de atención y la cabeza de salida reciben niveles de precisión FITQ distintos (T3, T3P5 y T4), en lugar de aplicar un único esquema uniforme a toda la red. La model card no detalla el dataset de entrenamiento ni si hubo etapas de RLHF o DPO, ya que el entrenamiento corresponde íntegramente al modelo base.

La innovación destacable es el soporte de decodificación especulativa con un borrador autoregresivo Llama-3.2-1B-Instruct cuantizado en FITQ_T4 (615 MiB), verificado sin pérdida mediante checksums en `SHA256SUMS.txt`. Los kernels están compilados de forma nativa por arquitectura GPU (sm_70 a sm_121a), y la integridad de los artefactos se comprobó en hardware físico con generación coherente en inglés y coreano.

## Capacidades

- Generación de texto general en inglés y coreano (verificado en la model card); otros idiomas no documentados.
- Razonamiento, código y matemáticas heredados del modelo base Llama-3.3-70B-Instruct (sin benchmarks propios publicados).
- Decodificación especulativa sin pérdida con el borrador Llama-3.2-1B-Instruct: el resultado de verificación se describe como lossless, con tasas de aceptación medias (E[τ]) de 5,50 en código y 3,36 en prosa coreana.
- Inferencia acelerada con Tensor Cores nativos en GPUs Volta, Turing, Ampere, Ada, Hopper y Blackwell mediante los distintos repositorios del ecosistema (CUDAXceed hub y forks por arquitectura).
- Precisión mixta por bloques: elección entre dos configuraciones cuantizadas según la memoria disponible (T3, 26,63 GiB, o T3P5/T4, 30,61 GiB).
- Soporte de ejecución híbrida GPU+VRAM para GPUs de 24 GB (modo "3-Way Hybrid" documentado para RTX 3090).
- El pipeline de texto de Hugging Face aparece como no disponible; la ejecución prevista es mediante el motor `axd`/CUDAXceed, no mediante librerías estándar.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Generación de código asistida en entornos de desarrollo: el modelo base Llama-3.3-70B-Instruct es fuerte en código, y la configuración T3 con borrador de 1B alcanza 37,16 tok/s medidos en V100 32GB, suficiente para autocompletado interactivo o generación de funciones en un IDE.
- Servicio de chat multi-turno de largo alcance: un 70B cuantizado a 26,63 GiB cabe completo en una GPU de 32 GB (V100 32GB) o en un A100 80GB, permitiendo atender conversaciones con peticiones concurrentes con vLLM-like batching del motor axd (la latencia exacta no está documentada).
- Inferencia en hardware Volta/Turing sin Tensor Cores de BF16: el repositorio ofrece kernels nativos sm_70 y sm_75, lo que permite aprovechar V100, T4 o RTX 2080 Ti en lugar de descartarlos para modelos de 70B.
- Procesamiento de texto en coreano: la model card reporta generación coherente verificada en coreano con 21,46 tok/s en V100 32GB con decodificación especulativa, lo adecuado para traducción o redacción asistida en ese idioma.
- Prototipado de investigación sobre cuantización no uniforme: comparar la variante T3 (26,63 GiB) frente a T3P5/T4 (30,61 GiB) permite medir el compromiso entre calidad y memoria en tareas propias sin reentrenar.
- Despliegue en estación de trabajo con RTX 3090 de 24 GB: el modo 3-Way Hybrid documentado permite ejecutar el 70B repartiendo capas entre VRAM y memoria del sistema, útil para evaluación offline y desarrollo local.
- Evaluación reproducible de decodificación especulativa: el par 70B + borrador 1B con checksums verificables sirve para experimentos de aceptación especulativa (E[τ]) en distintos dominios (código frente a prosa).

## Benchmarks y rendimiento

La información disponible incluye únicamente mediciones de throughput del autor en V100 32GB con decodificación especulativa (mejor de 3 ejecuciones):

| Configuracion | Suite | Temp | Throughput (tok/s) | E[tau] / Notas |
|---|---|---:|---:|---|
| V100 32GB, FITQ_T3 + borrador Llama-3.2-1B | sparkDash EN Code | 0,0 | 37,16 | E[τ]=5,50, lossless |
| V100 32GB, FITQ_T3 + borrador Llama-3.2-1B | sparkDash-KO Prose | 0,0 | 21,46 | E[τ]=3,36, lossless |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño de pesos: 26,63 GiB para la variante FITQ_T3 y 30,61 GiB para FITQ_T3P5/T4; el borrador de 1B ocupa 615 MiB. Sumando overhead de KV cache y runtime, la variante T3 encaja en 32 GB de VRAM y la T3P5/T4 en 48 GB (A6000) u 80 GB (A100).
- GPU recomendadas según la model card: V100 32GB (verificado), RTX 3090 24GB en modo 3-Way Hybrid, A6000 48GB y A100 80GB en VRAM completa.
- GPUs consumer: cabe completo en ninguna GPU consumer actual (24 GB máximos en RTX 3090/4090); en RTX 3090 solo mediante el modo híbrido documentado. La presencia de forks para Ada, Hopper y Blackwell indica soporte nativo en RTX 40/50, L40S, H100, H200 y B200, aunque la variante cuantizada no cabe íntegra en 24 GB.
- Opciones de despliegue: motor AmpereXceed-Dense (`axd`), hub CUDAXceed y forks por arquitectura (VoltaXceed-Dense, TuringXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense); no se indica compatibilidad con llama.cpp, vLLM, TGI ni Ollama, y el formato GGUF es propio (no necesariamente estándar).
- Latencia y throughput: 37,16 tok/s en código y 21,46 tok/s en prosa coreana en V100 32GB con decodificación especulativa; para otras GPU no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Llama-3.3-70B-Instruct-FITQ | 70B denso | No disponible | FITQ_T3 / FITQ_T3P5+T4 (GGUF propietario) | Llama 3.3 | Hugging Face, motor axd/CUDAXceed |
| unsloth/Llama-3.3-70B-Instruct (base) | 70B denso | No disponible en la información | Safetensors FP16/BF16 (original) | Llama 3.3 | Hugging Face |
| Llama-3.2-1B-Instruct (borrador incluido) | 1B denso | No disponible en la información | FITQ_T4 | Llama 3.2 | Incluido en el repositorio |
| Otras cuantizaciones GGUF estándar de Llama-3.3-70B | 70B denso | No disponible en la información | Q4/Q5/Q8 estándar | Llama 3.3 | Ecosistema llama.cpp (no verificado para este repo) |

No hay comparativas de calidad (benchmarks) frente a los modelos anteriores en la información disponible; la única ventaja documentada es el throughput con decodificación especulativa verificada en V100.

## Limitaciones y advertencias

- La licencia Llama 3.3 impone restricciones de uso comercial (política de uso aceptable y umbrales de usuarios activos mensuales); es necesario revisar la licencia del modelo base antes de desplegarlo en producción.
- La cuantización FITQ_T3/T3P5 puede degradar la calidad frente al modelo base en FP16/BF16; no hay evaluación publicada de la pérdida de calidad en benchmarks.
- El formato GGUF es específico del ecosistema CUDAXceed/AmpereXceed-Dense y puede no ser compatible con llama.cpp, Ollama o vLLM estándar; la portabilidad queda limitada a los repositorios del ecosistema.
- La ejecución está restringida a GPUs NVIDIA con arquitectura soportada (sm_60 hasta sm_121a según el hub; sm_80/86 nativo en AmpereXceed-Dense); no se documenta soporte para AMD, Apple Silicon ni CPU.
- En RTX 3090 (24 GB) la ejecución depende del modo híbrido 3-Way, con la penalización de latencia que implica el tráfico entre VRAM y memoria del sistema.
- El autor del repositorio es un usuario individual (karwin7664) con 0 likes y metadatos incompletos (pipeline no disponible, idiomas no disponibles); la madurez del proyecto no está garantizada.
- Los datos de throughput son del autor, con temperatura 0 y suites propias (sparkDash), no reproducidos de forma independiente.
- Riesgo de alucinación inherente a Llama-3.3-70B-Instruct; no se han caracterizado sesgos específicos en la información disponible.
- La naming de la cabecera ("lanzar a velocidad nativa de Tensor Cores") corresponde a marketing del propio proyecto; la verificación de integridad por checksums no equivale a una auditoría de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/AX-Llama-3.3-70B-Instruct-FITQ
- Modelo base: https://huggingface.co/unsloth/Llama-3.3-70B-Instruct
- Borrador especulativo: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- Cuantizador fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Forks por arquitectura: https://github.com/wjsghk7664/VoltaXceed-Dense, https://github.com/wjsghk7664/TuringXceed-Dense, https://github.com/wjsghk7664/AdaXceed-Dense, https://github.com/wjsghk7664/HopperXceed-Dense, https://github.com/wjsghk7664/BlackwellXceed-Dense
- Red social del proyecto: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
