# Memegask/Inkling-2-Mini-Uncensored-GGUF

## Resumen

Inkling-2-Mini-Uncensored-GGUF es una compilación no censurada del modelo Inkling-2-Mini de Thinking Machines, publicada por el usuario Memegask en Hugging Face. Se distribuye como archivos GGUF pre-fusionados listos para llama.cpp y como un adaptador LoRA independiente, con el objetivo de eliminar los filtros de rechazo y moderación del modelo base para aplicaciones que requieren respuestas sin restricciones temáticas. El modelo base es un MoE de 26.400 millones de parámetros totales con 3.400 millones activos y una arquitectura de núcleo con bucles (looped core), que acepta entrada de texto e imagen.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una arquitectura MoE con bucles internos (soportada en llama.cpp a partir del PR #32694), capacidades multimodales de entrada (image-text-to-text) y una licencia Apache-2.0 que permite uso comercial. El repositorio ocupa 222,2 GB e incluye cuantizaciones desde Q4_K hasta IQ2_M, además del proyector de visión y un drafter opcional para decodificación especulativa.

No se dispone de información sobre los idiomas soportados ni sobre el proceso de entrenamiento del modelo base en la documentación proporcionada. Los datos de parámetros totales (26.070.385.152) proceden de los safetensors reales del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo con bucles (looped core) |
| Parámetros totales | 26.070.385.152 (26,07B) |
| Parámetros activos | 3.400 millones (3,4B) |
| Longitud de contexto | Hasta 185.000 tokens en configuraciones probadas (32.768 en ejemplo de referencia) |
| Tipos de cuantización | AD-Q4_K, AD-IQ3_S, AD-IQ2_M, AD-IQ4_XS, LoRA GGUF (BF16 a 1-bit), mmproj F16/BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), LoRA GGUF, safetensors (modelo base) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con 26.400 millones de parámetros totales y 3.400 millones activos por token, organizada en torno a un "looped core" que repite bloques internos del transformer para aumentar la profundidad efectiva sin incrementar proporcionalmente el coste computacional. Esta arquitectura requiere soporte específico en llama.cpp, introducido en el PR #32694 (build b12600 o superior). El modelo acepta entrada multimodal de texto e imagen mediante un proyector de visión separado (mmproj) que se mantiene sin cambios respecto al original.

La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La variante Uncensored se obtiene mediante un adaptador LoRA que se fusiona con los pesos del modelo base, eliminando los mecanismos de rechazo. Los archivos GGUF incluyen mediciones de divergencia KL (KLD) y top-1 frente al BF16 original sobre un corpus neutro de 87 fragmentos de 4.096 tokens, lo que permite evaluar la degradación por cuantización. Se incluye además un drafter DSpark Q8_0 (481 MiB) para decodificación especulativa, que requiere un build de llama.cpp del PR #32218.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 185.000 tokens en configuraciones probadas).
- Entrada de imagen (image-text-to-text) mediante proyector de visión F16 o BF16.
- Razonamiento y generación de código, heredados del modelo base.
- Modo sin censura: ausencia de filtros de rechazo temáticos, orientado a contenido sin restricciones.
- Soporte de decodificación especulativa mediante drafter DSpark Q8_0 opcional.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como API.
- Capacidades multilingües: no disponibles en la documentación.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Generación creativa sin restricciones: el adaptador LoRA elimina los rechazos del modelo base, lo que lo hace adecuado para escritura de ficción, guiones o narrativa que aborden temas sensibles sin bloqueos de moderación.
- Procesamiento de documentos con imagen y texto: gracias a su pipeline image-text-to-text y al proyector de visión, puede extraer información de capturas, formularios escaneados o gráficos combinados con instrucciones textuales.
- Análisis de conversaciones largas: con contexto de hasta 185.000 tokens, permite resumir hilos de correo, transcripciones o expedientes completos en una sola pasada sin truncamiento.
- Despliegue local en estaciones de trabajo: las cuantizaciones IQ3_S (13,34 GB) e IQ4_XS permiten ejecución en GPUs de consumo como la RTX 3060 o la RTX 4090, con reparto de expertos a CPU para reducir VRAM.
- Investigación sobre alineación y moderación: al ser una variante descensurada de un modelo conocido, sirve para estudiar el comportamiento de modelos sin RLHF de seguridad y comparar respuestas frente al base.
- Asistente de código en pipelines de CI/CD: el modelo puede integrarse vía llama-server con endpoints compatibles para revisión de parches, generación de tests o explicación de errores de compilación.
- Prototipado de asistentes multimodales offline: la combinación de GGUF, mmproj y llama.cpp permite construir demos locales sin conexión a servicios externos, útil en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye métricas de fidelidad de cuantización frente al BF16 original:

| Archivo | Tamaño (GB) | KLD vs BF16 | Top-1 |
|---|---:|---:|---:|
| AD-Q4_K | 16,53 | 0,0115 | 95,6% |
| AD-IQ3_S | 13,34 | 0,0235 | 93,8% |
| AD-IQ2_M | 8,67 | 0,132 | 85,7% |
| LoRA | 0,04 | — | — |
| mmproj F16/BF16 | 0,64 | — | — |

Datos de rendimiento medidos en NVIDIA A10 con llama.cpp b12600 (archivo AD-IQ4_XS, 2.048 tokens de entrada, 64 generados):

| Ventana y microbatch | Reparto de expertos | VRAM pico (todo GPU → split) | Decode (tok/s) |
|---|---|---:|---:|
| `-c 32000 -ub 336` | bloques 18-23 FFN a CPU | 16,70 → 13,62 GiB | 44,1 → 39,3 |
| `-c 185000 -ub 128` | bloques 0-5 y 18-23 FFN a CPU | 21,58 → 15,40 GiB | 43,6 → 35,3 |

Con 180.000 tokens de entrada reales, la configuración de 185K procesó el prompt a 104,4 tok/s y generó a 19,2 tok/s en la A10.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8,7 GB para IQ2_M, 13,3 GB para IQ3_S, 16,5 GB para Q4_K y alrededor de 15-17 GB para IQ4_XS con reparto parcial de expertos.
- GPU recomendadas: NVIDIA A10, A100, H100 para despliegue completo en GPU; RTX 4090 (24 GB) para Q4_K o IQ4_XS con todos los expertos en GPU.
- GPU de consumo: cabe en RTX 3060 (12 GB) e inferiores solo con IQ2_M o IQ3_S, o con IQ4_XS repartiendo expertos FFN a CPU (configuración probada por el usuario rusinni).
- Opciones de despliegue: llama.cpp (build b12600 o superior, obligatorio por la arquitectura de bucles), llama-server con `--jinja`, endpoints compatibles; no se mencionan vLLM, TGI ni Ollama en la documentación.
- Latencia y throughput: 44,1 tok/s de decode con todo en GPU en A10 para IQ4_XS a contexto 32K; 39,3 tok/s con reparto de expertos; 19,2 tok/s de generación con 180.000 tokens de contexto. El drafter DSpark Q8_0 permite decodificación especulativa para mejorar el throughput.
- Flags recomendados: `--no-mmproj-offload -ngl 99 --no-op-offload -b 2048 -fa on -ctk q8_0 -ctv q8_0 -np 1 --fit off --cache-ram 0`.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored (este) | 26,07B | 3,4B | hasta 185K probado | Apache-2.0 | GGUF, LoRA | Variante sin censura, multimodal |
| Inkling-2-Mini (base) | 26,4B | 3,4B | no disponible | Apache-2.0 | safetensors, GGUF | Modelo original con filtros de seguridad |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

No se dispone de información sobre otros modelos de la misma categoría (MoE de ~26B con capacidades multimodales) para establecer una comparativa con datos verificables.

## Limitaciones y advertencias

- Ausencia de filtros de seguridad: la variante Uncensored elimina los rechazos del modelo base, lo que implica riesgo de generar contenido dañino, ilegal o sesgado sin advertencia; no es apta para aplicaciones orientadas al público general sin moderación externa.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; como todo modelo generativo, puede producir afirmaciones incorrectas con alta confianza.
- Idiomas: no se dispone de información sobre cobertura lingüística; el rendimiento fuera del inglés es desconocido.
- Contexto: aunque se han probado ventanas de 185.000 tokens, la calidad de recuperación en contextos muy largos no está documentada.
- Dependencia de versión: requiere llama.cpp b12600 o superior (PR #32694); builds anteriores no cargarán los GGUF actualizados. El drafter DSpark exige además el PR #32218.
- Licencia: Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el cumplimiento normativo del contenido generado sin moderación.
- Cuantizaciones agresivas: IQ2_M presenta KLD de 0,132 y top-1 del 85,7%, lo que supone una degradación notable frente al BF16; no recomendable para tareas de precisión.
- Repositorio de gran tamaño: 222,2 GB en total, lo que exige planificación de almacenamiento y ancho de banda para la descarga selectiva de archivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Memegask/Inkling-2-Mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF del modelo base: https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF
- Repositorio original de la variante Uncensored: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- PR de llama.cpp para arquitectura de bucles: https://github.com/ggml-org/llama.cpp/pull/32694
- PR antiguo (ya no requerido): https://github.com/ggml-org/llama.cpp/pull/32695
- PR del drafter DSpark: https://github.com/ggml-org/llama.cpp/pull/32218
- Commit de referencia del drafter: https://github.com/ggml-org/llama.cpp/commit/e4b1cb5318f1ac55d148be228c6347c6a94cc4c6
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-inkling-2-mini-uncensored-locally
- Aplicación Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter): https://x.com/atomic_chat_hq
- Discusión con configuraciones de VRAM: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF/discussions/6#6b0b252a9e5243b50dd90142
