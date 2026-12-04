# millrace-ai/qwenpu-bonsai-27b-stock-prism

## Resumen

Bonsai–QwenPU 27B on stock Prism es un checkpoint de investigación publicado por millrace-ai que combina el modelo de lenguaje Bonsai-27B (cuantizado en Q1_0) con el circuito RISC-V compilado del proyecto QwenPU dentro de un único archivo GGUF. El resultado es un artefacto híbrido en el que el modelo de lenguaje actúa como anfitrión y ejecuta código real sobre un procesador emulado embebido en el propio fichero, empleando el grafo de predicción multi-token (MTP) de Prism como mecanismo de enlace. La propuesta no es un modelo conversacional al uso, sino una demostración de ejecución de código dentro de los pesos.

El checkpoint deriva del GGUF base prism-ml/Bonsai-27B-gguf y declara una arquitectura `qwen35` con anchura oculta de 5.120, 21.248 filas de FFN por bloque y 64 bloques de lenguaje más un bloque MTP de QwenPU. El contexto declarado en la cabecera GGUF es de 262.144 tokens, aunque el uso previsto del artefacto es la experimentación con el circuito invitado, no la generación de texto a gran escala.

Su relevancia actual es fundamentalmente investigadora: demuestra que un guest RISC-V puede ejecutarse sobre un host de 27B en una GPU de 8 GiB (RTX 3070 o GTX 1080), cuando el modelo QwenPU original requería 40 GB para cargar modelo y procesador juntos. La licencia es Apache 2.0 y el repo ocupa 13,0 GB, con checkpoints separados de 6,920 GB (Prism b9596) y 6,047 GB (Prism b12128).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `qwen35` con bloque MTP adicional para el circuito QwenPU; 64 bloques de lenguaje + 1 bloque MTP |
| Parametros totales | 32.428.584.450 elementos de tensor en el checkpoint b12128 (26.895.998.464 en el GGUF base de lenguaje) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens declarados en la cabecera GGUF |
| Tipos de cuantizacion | Q1_0 (packed) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (868-869 tensores segun checkpoint) |
| Anchura oculta | 5.120 |
| Filas FFN por bloque | 21.248 |
| Tamano del repo | 13,0 GB |
| Checkpoints | b9596: 6.920.450.208 bytes; b12128: 6.047.231.872 bytes |

## Arquitectura y entrenamiento

El modelo es un transformer denso de arquitectura `qwen35` con 64 bloques de lenguaje y un bloque MTP adicional que aloja el circuito RISC-V compilado de QwenPU. La innovación no reside en el entrenamiento del modelo base, sino en el empaquetado: el GGUF contiene simultáneamente los pesos cuantizados en Q1_0 del host Bonsai-27B y el circuito vectorial compilado, de modo que el guest se ejecuta a través del grafo MTP existente de Prism. El launcher carga el programa invitado y retransmite las acciones seleccionadas por el modelo mediante las APIs de Prism; un verificador de referencia en CPU comprueba la traza offline.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO para el modelo base. El checkpoint se apoya en el trabajo previo de Divyansh Agrawal (circuito QwenPU) y Andrej Karpathy (stories260K), y en el modelo Bonsai de Prism ML. Los resultados de validación publicados se centran en la fidelidad de la ejecución del guest (37.080 retiros arquitectónicos verificados) más que en métricas de calidad lingüística.

## Capacidades

- Generación de texto base heredada de Bonsai-27B, aunque el artefacto está orientado a la experimentación con el circuito invitado.
- Ejecución de código RISC-V real sobre un procesador emulado dentro del propio archivo GGUF.
- Enlace del guest con el host mediante el grafo de predicción multi-token (MTP) de Prism.
- Verificación offline de trazas mediante un comprobador de referencia en CPU.
- Soporte de launcher en Windows y Linux con Prism oficial (builds b9596 y b12128).
- Compatibilidad con endpoints (`endpoints_compatible`) según los tags del repo.
- Capacidades multilingües: no disponibles.
- Tool calling, function calling y razonamiento multi-paso como agente: no disponibles como capacidades documentadas del artefacto.

## Casos de uso

- Investigación en ejecución de código dentro de modelos: el checkpoint permite reproducir el experimento de hacer correr un guest RISC-V sobre un host de 27B en una GPU de 8 GiB, con trazas verificables y artefactos fijados (pinned) para replicación.
- Validación de portabilidad de hardware: sirve para comprobar el comportamiento del mismo guest en Linux con RTX 3070 y en Windows con GTX 1080, comparando retiros arquitectónicos y estados del host.
- Auditoría de fidelidad de empaquetado GGUF: el verificador de referencia en CPU permite contrastar offline que la traza del guest coincide con la esperada, útil para pipelines de control de calidad de artefactos cuantizados.
- Estudio de decodificación multi-token aplicada a cargas no lingüísticas: el uso del grafo MTP de Prism como canal de ejecución del guest es un caso concreto para investigar MTP más allá de la generación de texto.
- Reproducción de resultados académicos: los artefactos fijados (b9596 y b12128) y los informes de validación permiten replicar las cifras de VRAM (7,06 GiB y 7,26 GiB de pico) y de tiempo (18 h 29 m y 14 h 41 m) en hardware de gama consumer.
- Docencia y divulgación técnica: el paquete incluye launcher, verificador, programas invitados y checksums, lo que facilita montar demostraciones reproducibles de ejecución de código sobre pesos de modelo.
- Base para portar otros guests: el mismo esquema se validó también sobre Bonsai 2 9B, 4B y Qwen3.5-4B UD-IQ2_M, por lo que sirve como plantilla para experimentos con otros hosts empaquetados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). Los datos publicados son de validación de ejecución, no de calidad lingüística:

| Entorno | Checkpoint | Resultado verificado | Tiempo | VRAM pico |
|---|---|---|---|---|
| Linux, RTX 3070 8 GiB | b9596 | Guest stories260K imprime `Once upon a` y salto de línea; 37.080 retiros arquitectónicos coincidentes y handoff a Bonsai correcto | 18 h 29 m | 7,06 GiB |
| Windows, GTX 1080 8 GiB | b9596 | Smoke test: 40 retiros vectoriales y handoff correctos; prefijo de historia con 1.830 retiros hasta la primera multiplicación de matrices | no disponible | no disponible |
| Windows, GTX 1080 8 GiB | b12128 | Guest completo: 37.080 retiros arquitectónicos coincidentes; estado aparcado de Bonsai, entrega de resultado y siguiente decodificación correctos | 14 h 41 m | 7,26 GiB (6,64 GiB de RAM de proceso) |

## Requisitos de hardware

- VRAM estimada: aproximadamente 7 GiB en inferencia del circuito invitado (7,06 GiB medidos en RTX 3070 con b9596; 7,26 GiB en GTX 1080 con b12128).
- RAM de proceso: 6,64 GiB medidos en la validación de Windows con b12128.
- GPU verificadas: RTX 3070 (8 GiB) en Linux y GTX 1080 (8 GiB) en Windows. El modelo QwenPU original requería 40 GB para cargar modelo y procesador juntos; el demo solo-procesador cabía en 24 GB.
- Cabe en GPU consumer de 8 GiB; no se documentan requisitos para GPU de datacenter (A100, H100) porque el objetivo del artefacto es precisamente el extremo opuesto.
- Despliegue: Prism oficial (builds b9596 y b12128 de llama.cpp), con launcher de Windows incluido en el paquete y configuración de launcher de investigación para Linux.
- Latencia y throughput: no disponibles como métricas de generación de texto. Los tiempos publicados corresponden a la ejecución completa del guest (18 h 29 m y 14 h 41 m), no a throughput de tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwenpu-bonsai-27b-stock-prism (este) | 32.428.584.450 elementos de tensor | 262.144 tokens | Host Bonsai-27B Q1_0 + circuito RISC-V QwenPU en GGUF | apache-2.0 | Hugging Face, checkpoints b9596 y b12128 |
| prism-ml/Bonsai-27B-gguf | 26.895.998.464 elementos de tensor (host) | no disponible | Modelo de lenguaje base cuantizado, sin circuito invitado | no disponible | Hugging Face |
| QwenPU original (divagr18) | no disponible | no disponible | Procesador RISC-V emulado sobre modelo; requería 40 GB para modelo + procesador | no disponible | GitHub |
| Bonsai 2 9B / 4B y Qwen3.5-4B UD-IQ2_M | no disponible | no disponible | Hosts alternativos validados con el mismo guest (37.080 retiros) | no disponible | Hugging Face / colección millrace-ai |

## Limitaciones y advertencias

- Es un checkpoint de investigación, no un modelo listo para producción conversacional; su valor está en la reproducibilidad del experimento de ejecución del guest.
- Los tiempos de ejecución del guest son del orden de horas (14-18 h) para un programa de tres tokens, lo que lo descarta para cargas interactivas.
- El rendimiento lingüístico del host Bonsai-27B en Q1_0 no está documentado con benchmarks en la información disponible; la cuantización a 1 bit implica degradación esperable frente al modelo original.
- No se documentan idiomas soportados ni evaluación multilingüe.
- No hay datos publicados sobre sesgos, tasa de alucinación o robustez en dominios concretos.
- La licencia Apache 2.0 aplica al artefacto, pero el circuito QwenPU y el modelo base Bonsai tienen sus propias atribuciones; conviene revisar los avisos de licencia incluidos en el paquete antes de un uso comercial.
- La validación se limita a dos GPUs de 8 GiB (RTX 3070 y GTX 1080) y a los builds b9596 y b12128 de Prism; otros entornos no están cubiertos por los informes publicados.
- El contaje de elementos del Hub incluye padding y el circuito compilado, por lo que no debe interpretarse como número de parámetros del modelo de lenguaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/millrace-ai/qwenpu-bonsai-27b-stock-prism
- Paquete b9596: https://huggingface.co/millrace-ai/qwenpu-bonsai-27b-stock-prism/tree/stock-prism-b9596/stock-prism
- GGUF b9596: https://huggingface.co/millrace-ai/qwenpu-bonsai-27b-stock-prism/resolve/stock-prism-b9596/stock-prism/Bonsai-27B-Q1_0-QwenPU-Stock-Prism-b9596.gguf
- GGUF b12128: https://huggingface.co/millrace-ai/qwenpu-bonsai-27b-stock-prism/resolve/main/stock-prism-b12128/Bonsai-27B-Q1_0-QwenPU-Stock-Prism-b12128.gguf
- Ficheros y checksums b12128: https://huggingface.co/millrace-ai/qwenpu-bonsai-27b-stock-prism/tree/main/stock-prism-b12128
- Instrucciones de instalación y prueba: https://huggingface.co/millrace-ai/qwenpu-bonsai-27b-stock-prism/blob/stock-prism-b9596/stock-prism/README.md
- Preprint v1 y artefactos de reproducción: https://research.millrace.ai/bonsai-qwenpu/
- Write-up técnico: https://github.com/tim-osterhus/qwenpu-bonsai/blob/main/docs/STOCK-PRISM-RELEASE.md
- Proyecto QwenPU: https://github.com/divagr18/QwenPU
- Requisitos de hardware del QwenPU original: https://github.com/divagr18/QwenPU/blob/6e2767aaa59b69ea03300c0a5199d7b36debbe50/README.md
- Informe de ejecución completa en Linux: https://huggingface.co/millrace-ai/qwenpu-bonsai-27b-stock-prism/blob/stock-prism-b9596/stock-prism/stock-mtp-vx-stories-three.json
- Smoke test en Windows: https://github.com/tim-osterhus/qwenpu-bonsai/blob/aefc7d348a794926d8804feda2c363fdfb668db9/results/forward/standard-layer/stock-mtp-vx-package-smoke.json
- Informe de prefijo en Windows: https://github.com/tim-osterhus/qwenpu-bonsai/blob/aefc7d348a794926d8804feda2c363fdfb668db9/results/forward/standard-layer/stock-mtp-vx-research.json
- Validación completa en Windows (b12128): https://github.com/tim-osterhus/qwenpu-bonsai/blob/main/results/forward/standard-layer/windows-stories260k/README.md
- Mediciones en cuatro hosts: https://github.com/tim-osterhus/qwenpu-bonsai/blob/d1bdc3f10e405494ee59f0f05262d2f476ac1204/results/forward/standard-layer/evidence-snapshot.json
- Colección de modelos: https://huggingface.co/collections/millrace-ai/qwenputer-bonsai-6aeee4defe3d3d356acb4b6c
- Bonsai-27B base: https://huggingface.co/prism-ml/Bonsai-27B-gguf/tree/f10afb355f104535e3e3e98cf7ab7795c72bd292
- GGUF base fijado: https://huggingface.co/prism-ml/Bonsai-27B-gguf/blob/f10afb355f104535e3e3e98cf7ab7795c72bd292/Bonsai-27B-Q1_0.gguf
- Binarios oficiales de Prism b9596: https://github.com/PrismML-Eng/llama.cpp/releases/tag/prism-b9596-9fcaed7
