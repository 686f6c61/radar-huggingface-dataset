# FINAL-Bench/POCKET-EN-GGUF

## Resumen

POCKET-EN-GGUF es una compilación cuantizada en formato GGUF del modelo Darwin-36B-Opus, publicada por FINAL-Bench y orientada a la ejecución de un modelo de mezcla de expertos (MoE) en dispositivos de gama alta sin GPU dedicada, incluyendo iPhone mediante la aplicación PocketPal y ordenadores con CPU convencional. El modelo base se etiqueta como derivado de la familia Qwen3.5-MoE (concretamente Qwen3.5-35B-A3B según los badges de la model card), y esta variante "EN" está afinada específicamente para inglés, con dos ficheros principales: una mezcla para iPhone de 5,3 GB y una mezcla para PC/Android de 6,8 GB.

La propuesta central es la cuantización propietaria del autor, que según la model card "protege las capas críticas para la calidad" de modo que el rendimiento se mantiene con un peso de tan solo 5 GB. Se ejecuta sobre llama.cpp estándar (sin fork), lo que facilita su integración en herramientas habituales del ecosistema. El repositorio tiene 12,2 GB y acumula 971 descargas y 52 likes en el momento de la consulta, con licencia Apache 2.0.

El dato de parámetros totales reportado en safetensors es de 22.573.150.848 (aproximadamente 22,6 mil millones), si bien las etiquetas y la model card hacen referencia a una base de 35B con 3B activos (arquitectura MoE). Esta discrepancia entre el recuento de safetensors y la nomenclatura comercial del autor debe tenerse en cuenta al planificar el despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Qwen3.5-MoE (Qwen3.5-35B-A3B según la model card) |
| Parámetros totales | 22.573.150.848 según safetensors; la model card referencia 35B |
| Parámetros activos | 3B (según la denominación A3B de la base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Mezclas propietarias: `iPhone-mix` (5,3 GB) y `PC-mix` (6,8 GB); el resto de la familia usa Q4_K_M, Q2_K, IQ1_M, IQ2_M |
| Idiomas soportados | Inglés (build específicamente afinada para inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ejecutable con llama.cpp estándar y PocketPal) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura transformer con mezcla de expertos, identificada en la model card como Qwen3.5-35B-A3B, lo que implica aproximadamente 35 mil millones de parámetros totales con unos 3 mil millones activos por token. Esta configuración reduce el coste computacional por token, lo que resulta clave para la inferencia en CPU y dispositivos móviles. El recuento de parámetros en safetensors (22,6B) no coincide con la cifra de 35B de la nomenclatura, por lo que conviene tratar ambas cifras con cautela.

La innovación principal de esta ficha no está en el entrenamiento sino en la cuantización: FINAL-Bench aplica un esquema propietario que preserva las capas sensibles a la calidad, permitiendo que el modelo funcione con pesos de 5,3 GB en iPhone sin degradar excesivamente la perplejidad. La model card menciona el uso de imatrix (matriz de importancia) en las etiquetas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés, con soporte multi-turno.
- Razonamiento y respuesta a preguntas, orientado a uso en dispositivo.
- Ejecución local en CPU sin GPU, sobre llama.cpp estándar.
- Compatible con la aplicación PocketPal en iPhone y con clientes de llama.cpp en Android y PC.
- Etiquetas think heredadas del modelo base Qwen3.5, según la nomenclatura del autor.
- Capacidades de tool calling y agentes: no disponibles de forma explícita en la información proporcionada.
- Capacidades multilingües: limitadas al inglés en esta build.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente personal en iPhone: la build `iPhone-mix` de 5,3 GB se ejecuta con PocketPal sobre el teléfono, permitiendo conversaciones privadas sin conexión a servicios en la nube y sin enviar datos a terceros.
- Chat local en portátiles sin GPU: la build `PC-mix` de 6,8 GB funciona en CPU convencional, adecuada para entornos de desarrollo donde no hay acelerador disponible.
- Procesamiento de texto en Android de gama alta: con 8 GB o más de RAM, el modelo puede integrarse en aplicaciones móviles para resumen, reescritura o clasificación de texto en inglés.
- Prototipado rápido de aplicaciones conversacionales: al usar llama.cpp estándar, se integra en pipelines existentes sin necesidad de forks ni dependencias propietarias.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local, es apto para escenarios donde el texto no puede salir del dispositivo, como notas personales o documentación interna.
- Evaluación de técnicas de cuantización: sirve como referencia práctica para comparar la calidad de las mezclas propietarias frente a cuantizaciones estándar como Q2_K o IQ2_M en la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente datos de perplejidad en coreano para otras builds de la familia (por ejemplo, 5,79 para Q4_K_M y 6,49 para Q2_K), pero no para esta build inglesa ni para tareas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: 0 GB, el modelo está diseñado para inferencia en CPU.
- RAM necesaria: aproximadamente 6 GB para la build `iPhone-mix` y 7-8 GB para la build `PC-mix`, más el overhead del runtime.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU de escritorio, portátil o móvil.
- Compatibilidad con GPU de consumo: no aplica como requisito, aunque llama.cpp permite descargar capas a GPU si está disponible.
- Opciones de despliegue: llama.cpp estándar, PocketPal (iPhone), clientes de llama.cpp en Android y PC.
- Latencia y throughput: no disponibles para esta build concreta; la model card cita 4,17 tok/s para otro modelo de la familia (POCKET-Qwen3.8-Flash-Next) en un portátil con 8 GB de VRAM y 32 GB de RAM, dato no extrapolable a este modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| POCKET-EN-GGUF | ~22,6B (MoE, 3B activos) | no disponible | Apache 2.0 | GGUF en HF |
| POCKET-KR-GGUF | misma base | no disponible | Apache 2.0 | GGUF en HF |
| POCKET-35B-GGUF | misma base | no disponible | Apache 2.0 | GGUF en HF, con Q4_K_M, Q2_K, IQ1_M |

Las tres builds comparten la misma base MoE y difieren en el idioma objetivo y en el esquema de cuantización. No se dispone de datos de rendimiento comparativo entre ellas en la información proporcionada, más allá de las perplejidades en coreano de la familia.

## Limitaciones y advertencias

- El modelo está afinado para inglés; su rendimiento en castellano u otros idiomas no está documentado y probablemente sea inferior.
- La cuantización agresiva (5-7 GB para un modelo MoE de decenas de miles de millones de parámetros) implica una pérdida de calidad respecto al modelo base, aunque el autor afirma que se preservan las capas críticas.
- Existe una discrepancia entre el recuento de parámetros de safetensors (22,6B) y la nomenclatura de la model card (35B); conviene verificar la arquitectura real antes de dimensionar el despliegue.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- No se han publicado evaluaciones de sesgos ni de seguridad para esta build.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus condiciones deben verificarse por separado.
- El rendimiento en producción depende en gran medida del hardware móvil y de la versión de llama.cpp; no hay datos de latencia publicados para esta build.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FINAL-Bench/POCKET-EN-GGUF
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-36B-Opus
- Build para iPhone/MLX en coreano: https://huggingface.co/FINAL-Bench/POCKET-KR-MLX
- Build POCKET-35B: https://huggingface.co/FINAL-Bench/POCKET-35B-GGUF
- Build POCKET-26B: https://huggingface.co/FINAL-Bench/POCKET-26B-GGUF
- Build POCKET-KR-GGUF: https://huggingface.co/FINAL-Bench/POCKET-KR-GGUF
- Build POCKET-Qwen3.8-Flash-Next: https://huggingface.co/FINAL-Bench/POCKET-Qwen3.8-Flash-Next-GGUF
- Demo en CPU (POCKET-35B): https://huggingface.co/spaces/FINAL-Bench/POCKET-35B-CPU
- Demo en CPU (POCKET-26B): https://huggingface.co/spaces/FINAL-Bench/POCKET-26B-CPU
- Colección POCKET Models: https://huggingface.co/collections/FINAL-Bench/pocket-models-6a618ee5d23eafb7e185a5c6
- Colección Darwin Family: https://huggingface.co/collections/FINAL-Bench/darwin-family-699987b1f652864af0122193
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
