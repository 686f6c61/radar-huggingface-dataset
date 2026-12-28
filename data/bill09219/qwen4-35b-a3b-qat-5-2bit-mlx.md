# Bill09219/Qwen4-35B-A3B-QAT-5.2bit-MLX

## Resumen

Qwen4-35B-A3B-QAT-5.2bit-MLX es un checkpoint cuantizado en formato MLX del modelo multimodal Qwen/Qwen4-35B-A3B, publicado por el usuario Bill09219. Se trata de una cuantización mixta de precisión obtenida mediante quantización consciente de cuantización (QAT) con destilación KL, entrenada directamente contra el modelo profesor en BF16 con Straight-Through Estimator. El objetivo es ofrecer un rendimiento alto en Apple Silicon para tareas de programación agéntica de contexto largo y flujos multimodales, sin recurrir a la compresión agresiva a 3 bits de capas de expertos ni a la deriva de escalas F16 a BF16.

El modelo base Qwen4-35B-A3B es un transformer MoE de 35.000 millones de parámetros totales con 3.000 millones activos, al que se añade una tabla de embeddings por capa basada en N-gramas de 20.500 millones de parámetros, un codificador de visión en BF16 y una cabeza MTP (multi-token prediction). El checkpoint está pensado para ejecutarse con el runtime Splash y MLX, que transmite la tabla PLE de 12,8 GB directamente desde la SSD NVMe mediante un caché de filas en RAM de aproximadamente 215 MiB.

Su relevancia actual radica en que ocupa 34,47 GiB en disco y unos 22,73 GiB de RAM residente con Splash, lo que permite ejecutarlo en Macs con 48 GB o más de memoria unificada, manteniendo 10.880 millones de parámetros en 6 y 8 bits (9.460 millones en 6 bits y 1.420 millones en 8 bits) y cero módulos en 3 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con N-gram Per-Layer Embedding (PLE), codificador de vision BF16 y cabeza MTP |
| Parametros totales | 35B en el modelo base (35B totales en el MoE); 20,5B adicionales en la tabla PLE de N-gramas |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 1M tokens (soportado en BF16 KV, segun la model card) |
| Tipos de cuantizacion | Mixta: 6 bits para 310 modulos densos/GDN/QSA/expertos compartidos y los 10 expertos MoE mas sensibles; 8 bits para `lm_head`; escalas nativas BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (sin tensores F16; escalas BF16) |

## Arquitectura y entrenamiento

El modelo base combina un backbone MoE de 35B con 3B activos, una tabla de embeddings por capa N-gram PLE de 20,5B, un codificador de visión en BF16 y una cabeza MTP. El checkpoint emplea cuantización de precisión mixta con quantización consciente (QAT): los 310 módulos densos, GDN, QSA y de expertos compartidos, junto con los diez expertos MoE más sensibles, se cuantizan a 6 bits; el `lm_head` se cuantiza a 8 bits; y las escalas se mantienen en BF16 nativo para eliminar la deriva de conversión F16→BF16 en tiempo de carga (que en otros checkpoints ronda un 0,59 % de RMSE medio y un 0,72 % en el pico). No hay ningún módulo cuantizado a 3 bits.

El entrenamiento se realiza mediante destilación KL pura contra el profesor Qwen4-35B-A3B completo en BF16, usando Straight-Through Estimator y redondeo exacto de escalas BF16. Según la model card, el resultado no contiene tensores F16 y la deriva de conversión al cargar es del 0,000 %. La receta QAT, la configuración de sensibilidad por capa y los scripts de lanzamiento y benchmark están publicados en el repositorio complementario `heerte869-droid/qwen4-mlx-qat`. No se detallan en la información disponible la composición exacta del dataset de destilación ni si hubo fases adicionales de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso.
- Programación y tareas de programación agéntica, con soporte de tool calling según el pipeline `image-text-to-text` y la orientación agéntica del modelo.
- Capacidades multimodales de imagen a texto (vision encoder en BF16).
- Contexto largo de hasta 1M tokens con KV en BF16.
- Predicción multi-token mediante la cabeza MTP.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se indican capacidades de audio ni modo de pensamiento explícito en la información disponible.

## Casos de uso

- Programación agéntica sobre repositorios: el checkpoint está orientado a tareas de tipo DeepSWE y LiveCodeBench, con contexto de hasta 1M tokens, adecuado para resolver incidencias sobre varios ficheros y ejecutar bucles de razonamiento de varios pasos con el runtime Splash.
- Asistente de código en Mac de 48 GB o más: con 22,73 GiB de RAM residente y la tabla PLE transmitida desde NVMe, cabe en memoria unificada junto al sistema operativo y permite sesiones de programación sostenidas sin offload a CPU.
- Análisis multimodal de documentación técnica: el pipeline `image-text-to-text` y el codificador de visión BF16 permiten procesar capturas de pantalla de errores, diagramas o documentación escaneada junto a texto de contexto extenso.
- Extracción de JSON multi-salto: la model card señala que el cuantizado a 3 bits degrada esta tarea; la configuración sin módulos en 3 bits y con expertos sensibles a 6 bits busca preservar la precisión en extracción estructurada.
- Evaluación e auditoría de checkpoints cuantizados: el repositorio complementario incluye `qwen4-mlx-audit`, un auditor de cabeceras safetensors por HTTP Range que permite verificar precisión y deriva de escalas sin descargar los pesos.
- Prototipado de agentes de contexto largo en entornos de desarrollo Apple Silicon: la ventana de 1M tokens y la cabeza MTP facilitan tareas de resumen y recuperación sobre bases de código o corpus extensos.

## Benchmarks y rendimiento

Los datos disponibles proceden de la model card del autor y se refieren al checkpoint y a sus variantes de la suite v2.5.0. No hay benchmarks publicados del modelo base en la información disponible.

| Tarea / metrica | Resultado indicado |
|---|---|
| DeepSWE v1.1 (`httpx`) | 108/108 (100 % PASS) en 14 min 40 s sobre Apple M5 Pro 48 GB (segun la model card) |
| LiveCodeBench v6 | No disponible para este checkpoint; la variante 4.5bit de la suite reporta 108/175 (61,71 %) |
| Hard30 | No disponible para este checkpoint; la variante 3.5bit reporta 30/30 |
| DeepSWE 4-Repo | No disponible para este checkpoint; la variante 4.5bit reporta 92,04 % (Micro F2P 97,70 %) |
| Throughput | No disponible para este checkpoint; las variantes de la suite reportan 147,2 a 170,8 tok/s en funcion del tier de memoria |

## Requisitos de hardware

- RAM unificada residente con Splash: aproximadamente 22,73 GiB (backbone, visión BF16 de 0,88 GiB, cabeza MTP de 0,48 GiB y caché de filas de 0,21 GiB).
- Tamaño en disco: 34,47 GiB (el repositorio ocupa 37,0 GB); la tabla PLE de 12,8 GB (11,94 GiB) se transmite desde NVMe.
- GPU recomendadas: Apple Silicon con 48 GB o más de memoria unificada (la model card cita Apple M5 Pro 48 GB como referencia de ejecución).
- No está pensado para GPUs consumer NVIDIA; el formato es MLX safetensors, no GGUF ni safetensors estándar de PyTorch.
- Opciones de despliegue: runtime Splash con MLX, y scripts de lanzamiento `Splash` + `DFlash2` del repositorio `heerte869-droid/qwen4-mlx-qat`. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para este checkpoint concreto; la variante 4.5bit de la suite reporta 167,4 tok/s en configuración de 4 vías.

## Comparativa con modelos similares

Datos tomados de la tabla de auditoría de la model card (cabeceras safetensors).

| Modelo | Tamano en disco | RAM residente con Splash | Parametros 6/8 bits | Modulos en 3 bits | Cabeza MTP | Entrenamiento |
|---|---:|---:|---:|---:|:---:|---|
| Bill09219/Qwen4-35B-A3B-QAT-5.2bit-MLX | 34,47 GiB | ~22,73 GiB | 10,88B | 0 | Si (0,48 GiB) | QAT con destilacion KL |
| unsloth/Qwen4-35B-A3B-MLX-4bit | 33,01 GiB | ~22,47 GiB | 0,00B | 0 | Si (0,51 GiB) | Solo PTQ |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 32,80 GiB | ~21,06 GiB | 2,71B | 0 | Si (0,48 GiB) | Solo PTQ |
| mlx-community/Qwen4-35B-A3B-oQ3e-mtp | 28,74 GiB | ~17,01 GiB | 2,15B | 120 | Si (0,45 GiB) | Solo PTQ |
| mlx-community/Qwen4-35B-A3B-oQ6e-mtp | 45,37 GiB | ~28,87 GiB | 35,73B | 0 | Si (0,66 GiB) | Solo PTQ |

En todos los casos la licencia del modelo base es Apache-2.0; los detalles de licencia de los repositorios comparados no se detallan en la información disponible. La ventaja declarada de este checkpoint es mantener 10,88B de parámetros en 6/8 bits con QAT y cero módulos en 3 bits, con un consumo en disco y RAM similar al de las alternativas de 4 bits y PTQ.

## Limitaciones y advertencias

- El checkpoint está restringido a Apple Silicon y al runtime MLX/Splash; no hay formatos alternativos (GGUF, safetensors de PyTorch) ni soporte declarado en vLLM, llama.cpp u Ollama.
- Las cifras de rendimiento y auditoría proceden de la model card del autor y no de una evaluacion independiente.
- Requiere 48 GB o más de memoria unificada; en configuraciones menores no hay tier publicado para este checkpoint concreto (la suite v2.5.0 sí ofrece tiers de 24, 16 y 8 GB en otros repositorios).
- Riesgo de alucinacion inherente a los modelos de lenguaje: no se han publicado evaluations específicas de fidelidad, sesgos o seguridad en la información disponible.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- La model card advierte que la cuantización agresiva a 3 bits de capas de expertos degrada la extracción de JSON multi-salto y el razonamiento de largo horizonte, motivo del diseño sin módulos en 3 bits.
- Etiquetas `think`: no se mencionan en la información disponible.
- Los datos de benchmarks de LiveCodeBench v6, Hard30 y DeepSWE 4-Repo corresponden a variantes distintas de la suite v2.5.0 y no deben atribuirse a este checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Bill09219/Qwen4-35B-A3B-QAT-5.2bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Toolkit complementario (GitHub): https://github.com/heerte869-droid/qwen4-mlx-qat
- Runtime Splash: https://github.com/incoai/splash
- Coleccion de la suite v2.5.0: https://huggingface.co/collections/Bill09219/qwen4-35b-a3b-apple-silicon-precision-suite-6b310aed16faac3c93c276db
- Variante 4.5 bits: https://huggingface.co/Bill09219/Qwen4-35B-A3B-DPO-4.5bit-MLX
- Variante 3.5 bits: https://huggingface.co/Bill09219/Qwen4-35B-A3B-QAT-3.5bit-MLX
- Variante 2.6 bits: https://huggingface.co/Bill09219/Qwen4-35B-A3B-QAT-2.6bit-MLX
