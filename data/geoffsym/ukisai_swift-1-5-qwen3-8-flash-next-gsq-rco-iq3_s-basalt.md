# geoffsym/ukisai_Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-basalt

## Resumen

Swift 1.5 Qwen3.8 Flash Next GSQ-RCO IQ3_S es un empaquetado en formato Basalt del modelo cuantizado ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF, que a su vez deriva del modelo base Qwen/Qwen3.8-Flash-Next. El autor del empaquetado es geoffsym, y el trabajo se apoya en el motor de inferencia Basalt desarrollado por jesdga95. El modelo es de tipo MoE (mezcla de expertos) y tiene capacidad multimodal de imagen-texto a texto, según declara la pipeline image-text-to-text y la presencia de un proyector de visión copiado del modelo jesdga/Qwen3.8-Flash-Next-Basalt.

La relevancia de este paquete es fundamentalmente de ingeniería: convierte un GGUF cuantizado en IQ3_S en un artefacto optimizado para Basalt 0.6.0 o superior sobre GPU NVIDIA Blackwell (sm_120), incorporando secciones de proyector de visión, tokenizador y borrador MTP (multi-token prediction) procedentes de otro paquete Basalt. El resultado es un único fichero de 81,74 GiB (87.771.840.453 bytes) con SHA-256 verificado, pensado para servir con contexto de hasta 262.144 tokens y KV cache en int8.

No se dispone de información sobre el número de parámetros totales o activos, la composición del dataset de entrenamiento ni los idiomas soportados más allá de lo que se deduce del modelo Qwen subyacente. La licencia es la Swift Open License v1.0, mientras que el modelo Qwen original permanece bajo la Qwen Community License 1.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con proyector de visión y borrador MTP; empaquetado para el motor Basalt |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (el modelo es MoE según los tags) |
| Longitud de contexto | 262.144 tokens (configuración de servicio de ejemplo y benchmark) |
| Tipos de cuantización | IQ3_S (GGUF de origen); KV cache en int8 en la configuración de referencia |
| Idiomas soportados | no disponible |
| Licencia | Swift Open License v1.0 (modelo base Qwen bajo Qwen Community License 1.0) |
| Formato de pesos | Basalt (pack único de 81,74 GiB); GGUF de origen en dos shards |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-Flash-Next, una arquitectura MoE con capacidad multimodal (imagen-texto a texto) y un borrador MTP para decodificación especulativa. El paquete Basalt incorpora el proyector de visión, el tokenizador y las secciones del borrador MTP copiadas desde jesdga/Qwen3.8-Flash-Next-Basalt mediante la opción `--sections-from` de la herramienta de conversión. El proceso de construcción se realizó con Basalt 0.6.2.271.g695c8ab7f a partir del GGUF IQ3_S de dos shards.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. La innovación técnica destacable en este artefacto es el uso del borrador MTP para decodificación especulativa (con una precisión de borrador del 74,8% medida en el benchmark) y la posibilidad de repartir parte del prefill a CPU (`--prefill-cpu-share 0.55`) para ajustar el modelo en 16 GB de VRAM.

## Capacidades

- Generación de texto y razonamiento, heredadas del modelo Qwen3.8-Flash-Next.
- Capacidad multimodal imagen-texto a texto mediante el proyector de visión incluido en el paquete.
- Decodificación especulativa con borrador MTP integrado (precisión de borrador del 74,8% en la prueba publicada).
- Soporte de contexto largo: hasta 262.144 tokens en la configuración de servicio de referencia.
- Servicio con KV cache en int8 para reducir huella de memoria.
- Modo de visión dinámica (`--vision dynamic`) para gestión adaptativa del proyector visual.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en GPU de consumo: el paquete está medido en una RTX 5060 Ti de 16 GB con 64 GB de DDR4, lo que permite desplegar un modelo multimodal de contexto largo en hardware asequible repartiendo el prefill a CPU (`--prefill-cpu-share 0.55`).
- Procesamiento de documentos largos con imágenes: con 262.144 tokens de contexto y visión dinámica, se pueden introducir manuales, informes o contratos escaneados junto con texto extenso en una sola pasada.
- Asistentes de análisis de imágenes en local: al ejecutarse con Basalt sobre Blackwell, encaja en flujos donde la privacidad impide enviar imágenes a APIs externas.
- Servicio de chat con contexto muy largo: la KV cache en int8 y el borrador MTP permiten mantener conversaciones multi-turno extensas con un throughput de decodificación de 49 t/s en la configuración medida.
- Evaluación e investigación de motores de inferencia: sirve como artefacto de referencia para probar Basalt 0.6.x, la decodificación especulativa MTP y el reparto prefill CPU/GPU.
- Despliegue en estaciones de trabajo con GPU Blackwell: requiere sm_120, por lo que encaja en entornos con RTX 50xx o GPUs profesionales Blackwell donde se quiera evitar la pila CUDA genérica.
- Prototipado de pipelines image-text-to-text: la pipeline declarada permite integrarlo en aplicaciones de captioning, VQA o extracción de información de imágenes con texto.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt 0.6.2.271.g695c8ab7f:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Precisión de borrador | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | int8 | 2.048 | 449,1 | 49,0 | 74,8% | 14,04 | 52,54 | `--vision dynamic --prefill-cpu-share 0.55` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 14,04 GiB en la configuración de referencia (contexto 262.144, KV int8, visión dinámica, reserva de 1.024 MiB).
- RAM del sistema: 52,54 GiB en la configuración de referencia, debido al reparto de prefill a CPU.
- GPU recomendadas: NVIDIA Blackwell (sm_120) es requisito del motor Basalt 0.6.0+. La medición se hizo en RTX 5060 Ti de 16 GB; GPUs Blackwell de mayor VRAM permitirían reducir el reparto a CPU.
- Cabe en GPU de consumo: sí, en RTX 5060 Ti de 16 GB con 64 GB de RAM de sistema, según la medición publicada.
- Opciones de despliegue: Basalt 0.6.0+ (`basalt-inference serve`). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI para este formato Basalt.
- Latencia y throughput: prefill de 449,1 t/s y decodificación de 49,0 t/s a profundidad de prompt 2.048 y contexto 262.144 en el hardware indicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| geoffsym/ukisai_Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-basalt | no disponible (MoE) | 262.144 | Basalt | Swift Open License 1.0 | Hugging Face |
| ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF | no disponible (MoE) | no disponible | GGUF (2 shards) | no disponible | Hugging Face |
| jesdga/Qwen3.8-Flash-Next-Basalt | no disponible (MoE) | no disponible | Basalt | no disponible | Hugging Face |
| Qwen/Qwen3.8-Flash-Next | no disponible (MoE) | no disponible | no disponible | Qwen Community License 1.0 | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Requiere Basalt 0.6.0 o superior y GPU NVIDIA Blackwell (sm_120); no es utilizable con otras pilas de inferencia estándar como llama.cpp, vLLM u Ollama.
- El paquete depende de secciones (proyector de visión, tokenizador, borrador MTP) copiadas de otro repositorio, lo que introduce una dependencia de consistencia entre artefactos.
- El tamaño del repositorio (87,8 GB) y el fichero único (81,74 GiB) exigen almacenamiento considerable y una descarga larga.
- La configuración de referencia consume 52,54 GiB de RAM del sistema además de la VRAM, lo que limita su uso a máquinas con al menos 64 GB de DDR4.
- Licencia Swift Open License 1.0: es una licencia "other", por lo que conviene revisar el texto completo antes de uso comercial; el modelo Qwen subyacente mantiene la Qwen Community License 1.0 con sus propias restricciones.
- No se dispone de información sobre sesgos, tasas de alucinación ni cobertura idiomática; deben evaluarse empíricamente antes de producción.
- El único benchmark publicado mide rendimiento de inferencia, no calidad de las respuestas.
- La cuantización IQ3_S implica pérdida de precisión respecto al modelo original; no se han publicado comparativas de calidad frente al modelo sin cuantizar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/geoffsym/ukisai_Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-basalt
- Modelo base GGUF: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Paquete Basalt de referencia: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor Basalt: https://github.com/jesdga95/basalt
- Documentación de Basalt para Qwen3.8 Flash Next: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen38-flash-next.md
