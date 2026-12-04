# millrace-ai/qwenpu-bonsai-9b-stock-prism

## Resumen

qwenpu-bonsai-9b-stock-prism es un checkpoint de investigación publicado por millrace-ai que integra el procesador virtual QwenPU (una CPU RISC-V RV32 con extensiones vectoriales) dentro del bloque MTP de un modelo de lenguaje Bonsai 2 de 9B cuantizado en PQ2_0. El resultado es un artefacto GGUF capaz de ejecutar código real sobre un procesador embebido en el propio archivo del modelo, con un consumo de VRAM que ronda los 5 GiB en inferencia, frente a los 40 GiB que requería la demo original de QwenPU cargando modelo y procesador juntos.

El modelo base es prism-ml/Ternary-Bonsai-2-9B-gguf, un transformer ternario con arquitectura declarada `qwen35`, anchura oculta de 4.096 y 20.480 filas por bloque FFN, distribuido en 32 bloques de lenguaje más un bloque MTP que aloja el circuito QwenPU. El GGUF declara una longitud de contexto de 262.144 tokens. El checkpoint conserva los 427 tensores de lenguaje originales con sus signos Hadamard y añade relleno neutro donde la forma compartida lo exige, ocupando el circuito 4.052 de 4.096 carriles residuales y 19.952 de 20.480 filas FFN.

La relevancia es fundamentalmente investigadora: demuestra que es posible ejecutar un guest RISC-V (con las pesos stories260K de Karpathy) dentro de un LLM cuantizado y validar su comportamiento contra una referencia independiente. No es un modelo para producción generalista, sino una pieza de reproducibilidad con validación específica sobre Prism b12128 en Windows y CUDA 12.4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ternario (arquitectura GGUF `qwen35`) con bloque MTP que aloja un circuito QwenPU RV32 + vectorial |
| Parametros totales | 13.538.207.234 elementos de tensor en el GGUF combinado (445 tensores); el host de lenguaje declara 8.953.803.264 elementos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens declarados en la cabecera GGUF |
| Tipos de cuantizacion | PQ2_0 (cuantización ternaria empaquetada propia de Prism); el repo es GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (4.500.267.552 bytes, SHA-256 `01ea2741eae025dd7f5c2731d23091c989fa69f056c2c7f52cea08b2b275a688`) |

## Arquitectura y entrenamiento

El modelo parte de Bonsai 2 9B, un transformer con pesos ternarios empaquetados en formato PQ2_0. Sobre esa base, millrace-ai ha insertado un bloque MTP adicional que ejecuta el circuito de QwenPU: una implementación RV32 con operaciones vectoriales (VMAT) que actúa como procesador invitado dentro del propio grafo del modelo. El circuito ocupa 4.052 de los 4.096 carriles residuales y 19.952 de las 20.480 filas FFN, con relleno neutro en los huecos restantes. Se preservan los 427 tensores de lenguaje originales y los signos Hadamard del checkpoint base.

No se detalla en la información disponible el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO). Lo que sí se documenta con precisión es la validación del port: la ejecución completa de tres tokens del guest stories260K imprimió `Once upon a` y terminó limpiamente, con 37.080 retiros arquitectónicos y 726 operaciones VMAT que coincidieron con la referencia independiente. También se validó una ventana acotada de 2.578 retiros, incluyendo la primera multiplicación matricial en el retiro 1.677 y ocho VMAT, con coincidencia en posición de texto, caché KV, estado recurrente y logits respecto al 9B empaquetado original.

## Capacidades

- Generación de texto conversacional sobre el host de lenguaje Bonsai 2 9B.
- Ejecución de código RISC-V RV32 dentro del bloque MTP del propio GGUF (guest stories260K).
- Operaciones vectoriales VMAT integradas en el circuito QwenPU.
- Handoff de resultados entre el guest y el decode del modelo, con coincidencia verificada de logits y estado.
- Soporte de APIs de feedback MTP y de caché (requisito para portar el checkpoint).
- Tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Reproducción de investigación en ejecución de código dentro de modelos: permite replicar la traza acotada de 2.578 retiros y comparar contra la referencia CPU, usando el launcher `Run.ps1` con el runtime Prism b12128.
- Validación de portabilidad de circuitos embebidos: sirve para comprobar que un guest RV32 con extensiones vectoriales se comporta de forma determinista al integrarse en un transformer cuantizado, con hashes de estado y logits como criterio de aceptación.
- Estudio de cuantización ternaria PQ2_0: el checkpoint conserva los 427 tensores originales y los signos Hadamard, lo que permite analizar el impacto del relleno neutro y del bloque MTP adicional sobre el comportamiento del host.
- Benchmarking de memoria en GPUs de gama consumer: con picos medidos de 4,94 GiB de VRAM dedicada al proceso y 6,27 GiB a nivel de dispositivo, es un banco de pruebas para medir overhead de bloques MTP en tarjetas de 8 GiB.
- Docencia y divulgación sobre arquitecturas híbridas: el artefacto ilustra de forma tangible cómo un LLM puede alojar una CPU virtual y ejecutar instrucciones, con evidencia reproducible publicada.
- Verificación de runtimes alternativos: al requerir soporte PQ2_0 y las APIs de feedback y caché MTP, sirve para validar implementaciones de llama.cpp derivadas (Prism) antes de adoptarlas en otros despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible. Sí se documentan métricas de la validación de ejecución:

| Metrica | Ejecucion completa de tres tokens |
|---|---:|
| Tiempo de captura | 10 h 10 m 31 s |
| Decodes del guest | 6.365.239 |
| Velocidad de decode del guest | 174,0 decodes/s |
| VRAM pico dedicada al proceso | 4,94 GiB |
| Memoria GPU compartida pico | 86 MiB |
| VRAM pico a nivel de dispositivo | 6,27 GiB |
| Working set de RAM del proceso | 4,64 GiB |

| Metrica | Ventana acotada (2.578 retiros) |
|---|---:|
| Tiempo | 625,74 s para 102.398 decodes |
| VRAM pico a nivel de dispositivo | 5,69 GiB (con 65.536 celdas F16 asignadas) |
| VRAM pico dedicada al proceso | 5.059 MiB |
| Memoria GPU compartida | 86 MiB |

## Requisitos de hardware

- VRAM estimada: en torno a 5 GiB dedicados al proceso en la ventana acotada; pico de 6,27 GiB a nivel de dispositivo en la ejecución completa de tres tokens.
- GPU validadas: GTX 1080 de 8 GiB con Windows y Prism b12128 (CUDA 12.4). El modelo original completo requería 40 GiB; la demo solo del procesador cabía en 24 GiB.
- Cabe en GPU consumer: sí, al menos en tarjetas de 8 GiB con el runtime validado.
- Opciones de despliegue: runtime Prism b12128 (llama.cpp derivado) con las APIs de feedback y caché MTP; el launcher `Run.ps1` del repo. Otros runtimes no están validados.
- Latencia y throughput: 174,0 decodes/s del guest en la ejecución completa; 102.398 decodes en 625,74 s en la ventana acotada. La captura completa incluye setup y ejecución del guest, por lo que no equivale a throughput de inferencia de texto.
- RAM: working set pico de 4,64 GiB en el proceso durante la ejecución completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwenpu-bonsai-9b-stock-prism | 13.538.207.234 elementos GGUF (host de 8.953.803.264) | 262.144 | PQ2_0 | apache-2.0 | Hugging Face, runtime Prism b12128 en Windows |
| prism-ml/Ternary-Bonsai-2-9B-gguf | 8.953.803.264 elementos | 262.144 (heredado) | PQ2_0 | no disponible en esta ficha | Hugging Face (base) |
| QwenPU original (demo con modelo y procesador) | no disponible | no disponible | no disponible | no disponible | GitHub, requiere 40 GiB de VRAM |

No se dispone de datos de benchmarks que permitan comparar rendimiento de lenguaje entre estas alternativas.

## Limitaciones y advertencias

- Checkpoint de investigación: no está pensado para uso general en producción; su función es la reproducibilidad de un experimento concreto.
- Validación restringida a Prism b12128 en Windows con CUDA 12.4; portar a otro runtime exige soporte PQ2_0 y las APIs de feedback y caché MTP.
- El recuento de parámetros del Hub incluye relleno cero y el circuito compilado, por lo que no refleja el tamaño efectivo del host de lenguaje.
- El relleno neutro en carriles residuales y filas FFN puede alterar el comportamiento respecto al modelo base en tareas ajenas a la validación documentada.
- Riesgo de alucinación y sesgos del host Bonsai 2 9B: no documentados en la información disponible.
- Idiomas soportados no declarados; no se puede asumir cobertura multilingüe.
- La licencia apache-2.0 del repo convive con los términos de los componentes base y del port, que se recogen en los avisos y licencias incluidos; conviene revisarlos antes de uso comercial.
- El tiempo de captura completo (más de 10 horas) refleja la ejecución del guest, no la latencia de generación de texto; no debe interpretarse como rendimiento de inferencia.
- El guest utiliza los pesos stories260K de Karpathy a través de la exportación vectorial de QwenPU, con las condiciones de licencia correspondientes.

## Enlaces

- [Hugging Face: millrace-ai/qwenpu-bonsai-9b-stock-prism](https://huggingface.co/millrace-ai/qwenpu-bonsai-9b-stock-prism)
- [GGUF del checkpoint](https://huggingface.co/millrace-ai/qwenpu-bonsai-9b-stock-prism/resolve/main/Bonsai-2-9B-PQ2_0-QwenPU-Stock-Prism.gguf)
- [Preprint v1 y artefactos de reproducción](https://research.millrace.ai/bonsai-qwenpu/)
- [Modelo base: prism-ml/Ternary-Bonsai-2-9B-gguf (pin)](https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf/tree/82265ccc78ddaac4700286a35e9badcc32376dd9)
- [GGUF base PQ2_0 (pin)](https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf/blob/82265ccc78ddaac4700286a35e9badcc32376dd9/Ternary-Bonsai-2-9B-PQ2_0.gguf)
- [QwenPU (GitHub)](https://github.com/divagr18/QwenPU)
- [Requisitos de hardware de QwenPU original](https://github.com/divagr18/QwenPU/blob/6e2767aaa59b69ea03300c0a5199d7b36debbe50/README.md)
- [Evidencia de ejecución completa y medidas](https://github.com/tim-osterhus/qwenpu-bonsai/blob/d1bdc3f10e405494ee59f0f05262d2f476ac1204/results/forward/standard-layer/evidence-snapshot.json)
- [Runtime Prism b12128 (Windows CUDA 12.4)](https://github.com/PrismML-Eng/llama.cpp/releases/download/prism-b12128-d7b2896/llama-prism-b12128-d7b2896-bin-win-cuda-12.4-x64.zip)
- [Runtime CUDA de Prism b12128](https://github.com/PrismML-Eng/llama.cpp/releases/download/prism-b12128-d7b2896/cudart-llama-bin-win-cuda-12.4-x64.zip)
