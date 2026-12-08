# gxenos/gemma4-26b-byte258-stage2b

## Resumen

`gxenos/gemma4-26b-byte258-stage2b` es un checkpoint de ajuste fino supervisado (SFT) de parámetros completos sobre el modelo base `google/gemma-4-26B-A4B-it`. Lo desarrolla el usuario gxenos en el contexto de la competición White Circle Halo (pista `ft-gemma`), y su propósito es muy específico: enseñar al modelo a escribir binarios ELF64 válidos mediante una representación de tokens de byte (concretamente, 258 tokens de byte añadidos al vocabulario). No es un modelo de propósito general, sino un artefacto de investigación orientado a la generación de código binario ejecutable.

El modelo parte de una arquitectura Gemma 4 de tipo mezcla de expertos (MoE, según el sufijo A4B del nombre base), con 25.806.837.326 parámetros totales según los tensores safetensors del repositorio. El entrenamiento se realizó con la herramienta Halo 1.3.0 (`DistributedSFTTrainer`), con paralelismo de expertos EP=2, a lo largo de 2 épocas sobre un conjunto de 3.530 filas y 6,61 millones de tokens.

Su relevancia es acotada pero interesante para quienes investigan la escritura de binarios por parte de modelos de lenguaje: demuestra que un ajuste fino dirigido puede pasar de un 0,0 de Pass@1 en la generación de ELF64 a un 0,2056, manteniendo además una tasa de ELF64 válidos del 72,78 %. El coste en capacidades generales parece contenido (caída de 0,05 en una sonda de GSM8K de 100 ítems).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de google/gemma-4-26B-A4B-it) |
| Parámetros totales | 25.806.837.326 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `google/gemma-4-26B-A4B-it`, un transformer con mezcla de expertos (el sufijo A4B sugiere aproximadamente 4 mil millones de parámetros activos, aunque el dato exacto no se proporciona). Sobre esa base se realizó un ajuste fino supervisado de parámetros completos, sin indicios de RLHF ni DPO en la información disponible. La innovación principal es la incorporación de 258 tokens de byte al vocabulario, lo que permite al modelo emitir secuencias de bytes crudos y, con ello, construir ficheros binarios ELF64 directamente en la salida de texto.

El entrenamiento se llevó a cabo con Halo 1.3.0 mediante `DistributedSFTTrainer`, con paralelismo de expertos EP=2 y 2 épocas sobre el dataset `gxenos/halo-binary-stage2-task-a` (3.530 filas, 6,61 millones de tokens). La evaluación se hizo sobre 180 especificaciones retenidas de la tarea A. El modelo produce cadenas de razonamiento (etiquetas think) en el 100 % de los casos, con una media de 2.021,8 tokens de finalización.

## Capacidades

- Generación de binarios ELF64 válidos a partir de especificaciones, mediante tokens de byte (`<b:XX>`).
- Razonamiento multi-paso: emite cadenas de pensamiento (etiquetas think) en todas las generaciones evaluadas.
- Generación de código ensamblador/binario orientado a la tarea A de la competición.
- Escritura de bytes crudos gracias a los 258 tokens de byte añadidos al vocabulario.
- Capacidades generales de razonamiento y matemáticas preservadas en gran medida (sonda GSM8K: 0,92 frente a 0,97 inicial).
- Soporte de tool calling / function calling: no disponible.
- Capacidades multimodales, de audio o de visión: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en generación de binarios: reproducir el experimento de escritura de ELF64 con tokens de byte y comparar el rendimiento del checkpoint con el base (Pass@1 de 0,0 a 0,2056).
- Evaluación de la competición White Circle Halo: usar el checkpoint como referencia en la pista `ft-gemma` para medir mejoras en la tarea A.
- Estudio de representaciones de byte en LLM: analizar cómo un vocabulario extendido con 258 tokens de byte afecta a la generación de secuencias binarias válidas.
- Generación de código de bajo nivel asistida: emplear el modelo para producir esqueletos de binarios ejecutables que luego se validan y depuran en un pipeline de CI.
- Pruebas de regresión de capacidades generales: usar la sonda GSM8K para cuantificar la degradación tras el ajuste fino especializado.
- Docencia e investigación sobre SFT de parámetros completos: servir de ejemplo reproducible de entrenamiento con Halo 1.3.0 y paralelismo de expertos EP=2.

## Benchmarks y rendimiento

Evaluación sobre 180 especificaciones retenidas de la tarea A:

| Métrica | Base (hex) | Stage 2b (`<b:XX>`) |
|---|---|---|
| Pass@1 | 0,0 | 0,2056 (37/180) |
| ELF64 válidos | 0,0 | 0,7278 |
| Ejecución limpia (Clean Exec) | no disponible | 0,2611 |
| Tasa media de tests superados | no disponible | 0,2242 |
| Recompensa RL media | no disponible | 0,2764 |
| Pass@1 por origen: procedural | no disponible | 0,473 |
| Pass@1 por origen: codex | no disponible | 0,0189 |
| Tasa de presencia de CoT | no disponible | 1,0 |
| Tokens medios de finalización | no disponible | 2.021,8 |
| GSM8K (sonda de 100 ítems) | 0,97 | 0,92 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 25,8 mil millones de parámetros, en FP16 requeriría del orden de 52 GB de pesos, aunque no se confirma.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: no disponible (el repo solo incluye safetensors; no se mencionan GGUF, vLLM, llama.cpp ni Ollama).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El único punto de referencia es el modelo base `google/gemma-4-26B-A4B-it`, frente al cual este checkpoint mejora el Pass@1 de 0,0 a 0,2056 en la tarea A y reduce ligeramente GSM8K (0,97 a 0,92).

| Modelo | Parámetros | Contexto | Pass@1 tarea A | Licencia |
|---|---|---|---|---|
| gxenos/gemma4-26b-byte258-stage2b | 25,8 B | no disponible | 0,2056 | apache-2.0 |
| google/gemma-4-26B-A4B-it (base) | no disponible | no disponible | 0,0 | no disponible |

## Limitaciones y advertencias

- Modelo altamente especializado: su rendimiento en tareas generales distintas de la escritura de binarios no está caracterizado más allá de la sonda GSM8K.
- Pass@1 de solo 0,2056: la mayoría de las generaciones no superan la validación, aunque el 72,78 % produce ELF64 válidos.
- Fuerte sesgo por origen de datos: Pass@1 de 0,473 en especificaciones procedurales frente a 0,0189 en las de origen codex, lo que indica poca generalización a ese estilo.
- Riesgo de alucinación en la generación de binarios: un ELF64 válido no implica que sea correcto o seguro de ejecutar (Clean Exec de 0,2611).
- Idiomas soportados no documentados; la model card no detalla cobertura lingüística.
- Licencia apache-2.0 declarada, pero conviene verificar las condiciones del modelo base de Google antes de un uso comercial.
- Checkpoint de competición con 0 descargas y 0 likes: sin validación comunitaria ni mantenimiento conocido.
- No se documentan limitaciones de contexto ni tipos de cuantización probados.

## Enlaces

- Hugging Face: https://huggingface.co/gxenos/gemma4-26b-byte258-stage2b
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/gxenos/halo-binary-stage2-task-a
