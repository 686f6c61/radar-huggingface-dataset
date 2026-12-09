# arvedo/Nemotron-3.5-Bolt-E4B-NVFP4-VisionAudio-GGUF

## Resumen

Nemotron-3.5-Bolt-E4B es un modelo multimodal (texto, imagen y audio) desarrollado por NVIDIA dentro de la familia Nemotron 3.5. Esta ficha concreta corresponde a la exportación GGUF publicada por el usuario arvedo, que empaqueta los pesos NVFP4 (formato de 4 bits de NVIDIA, tipo `E2M1`) del modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` en formato compatible con `llama.cpp`. El modelo totaliza 7.518.069.878 parámetros según los safetensors del modelo base, con una ventana de contexto de 128.000 tokens (calibración NVFP4 a 128k) y un vocabulario de 262.000 tokens.

El objetivo de esta publicación es permitir probar localmente los pesos NVFP4 sin necesidad de Linux ni de vLLM, usando `llama.cpp` en escritorio o CPU. Incluye el modelo de lenguaje principal (6,11 GB), proyectores multimodales para visión y audio, y modelos draft DFlash para decodificación especulativa. Es relevante porque demuestra el ecosistema emergente de cuantización FP4 nativa de NVIDIA (Blackwell/Rubin) trasladada al formato GGUF, aunque con la advertencia explícita de que `llama.cpp` emula NVFP4 por software y no ofrece ventaja de velocidad frente a un `Q4_K_M` estándar.

La licencia es OpenMDW 1.1, una licencia de pesos abiertos de NVIDIA con condiciones específicas que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión + audio); detalles de capas y atención no disponibles en la información proporcionada |
| Parametros totales | 7.518.069.878 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128.000 tokens (calibración NVFP4 a 128k); ventana máxima exacta no confirmada |
| Tipos de cuantizacion | NVFP4 (E2M1) para el modelo principal; Q8_0 para tabla PLE y proyector recomendado; BF16 para proyector de referencia y draft; Q8_0 para draft |
| Idiomas soportados | en, de, fr, es, it, ja |
| Licencia | OpenMDW 1.1 (openmdw.ai/license/1-1/) |
| Formato de pesos | GGUF (modelo principal NVFP4, proyectores Q8_0/BF16, drafts Q8_0/BF16) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de que es un transformer multimodal que procesa texto, imagen y audio. El pipeline declarado es `image-text-to-text` y el modelo se describe como conversacional. Los tokens visuales y de audio se codifican únicamente durante el prefill del prompt mediante el proyector multimodal; la decodificación autorregresiva es puramente textual sobre un vocabulario de 262.000 tokens.

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La innovación técnica destacable de esta publicación es la exportación de pesos NVFP4 nativos a GGUF, junto con la inclusión de modelos draft DFlash para decodificación especulativa, que según el autor acelera la generación un 50 % con muestreo de rechazo que garantiza 0,00 % de pérdida de precisión. La tabla PLE (Per-Layer Embedding) se almacena en Q8_0.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes (image-text-to-text) mediante proyector multimodal.
- Comprensión de audio mediante el mismo proyector multimodal.
- Razonamiento y generación de código: no confirmado explícitamente en la información disponible.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües en inglés, alemán, francés, español, italiano y japonés.
- Decodificación especulativa acelerada con modelos draft DFlash (opcional).

## Casos de uso

- Procesamiento local de documentos con imágenes: el modelo puede recibir capturas, diagramas o páginas escaneadas junto con texto y devolver descripciones o extracciones, ejecutándose en `llama.cpp` sin dependencias de vLLM.
- Transcripción y análisis de audio en local: gracias al proyector multimodal de audio, se pueden enviar clips y obtener resúmenes o respuestas contextualizadas en escritorio o CPU.
- Asistente conversacional multilingüe: cubre seis idiomas (incluido el español) con contexto de 128k tokens, adecuado para conversaciones largas o documentos extensos.
- Evaluación y prototipado de cuantización FP4: útil para investigadores que quieran comparar el comportamiento de NVFP4 frente a Q4_K_M en `llama.cpp` antes de desplegar en Blackwell con vLLM.
- Pruebas en hardware de consumo: el modelo principal de 6,11 GB más el proyector Q8_0 de 532 MB cabe en GPUs de gama media y permite experimentar con multimodalidad sin infraestructura de servidor.
- Generación acelerada con decodificación especulativa: integrando el draft DFlash Q8_0 (381 MB) se obtiene mayor throughput en tareas de generación de texto largo, útil en entornos interactivos.
- Despliegue en servidor ligero con `llama-server`: la exportación GGUF permite montar una API compatible con endpoints en máquinas modestas para pruebas internas.

## Benchmarks y rendimiento

La model card incluye una sección de benchmarks centrada en escalado de velocidad y concurrencia en RTX 5090 (Blackwell) con `llama.cpp`, pero los valores numéricos concretos no están disponibles en la información proporcionada. No se han publicado en la información disponible resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K, etc.) para este modelo.

| Benchmark | Resultado |
|---|---|
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |
| Velocidad en RTX 5090 (llama.cpp) | datos no disponibles en la información proporcionada |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,6 GB en total con el modelo NVFP4 (6,11 GB) más el proyector Q8_0 (532 MB); con el proyector BF16 (946 MB) sube a unos 7,0 GB. Añadir el draft Q8_0 (381 MB) si se usa decodificación especulativa.
- GPU recomendadas: RTX 5090 (Blackwell) para aprovechar FP4 nativo mediante vLLM; cualquier GPU con 8 GB o más para la edición GGUF en `llama.cpp`.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (por ejemplo, RTX 4060 Ti 8 GB, RTX 4070, RTX 5070). En 6 GB solo con la edición vLLM LowMemory (4,65 GiB de VRAM).
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`) para GGUF; vLLM para las ediciones safetensors NVFP4 (revisiones `low-memory` y estándar).
- Latencia y throughput: el autor indica que la exportación GGUF no mejora la velocidad frente a un `Q4_K_M` estándar en `llama.cpp` porque NVFP4 se emula por software; para máximo rendimiento en Blackwell/Rubin recomienda vLLM. Cifras concretas no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks que permitan una comparación cuantitativa fiable con alternativas. A modo orientativo de categoría:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-3.5-Bolt-E4B (esta ficha, GGUF NVFP4) | 7,52 B | 128k (calibración) | OpenMDW 1.1 | GGUF + safetensors NVFP4 |
| Nemotron-3.5-Bolt-E4B BF16 (base) | 7,52 B | 128k (calibración) | OpenMDW 1.1 | safetensors BF16 |
| Alternativas multimodales de ~7-8 B | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la información disponible comparaciones de rendimiento con modelos de la misma categoría.

## Limitaciones y advertencias

- La exportación GGUF NVFP4 no aporta mejora de velocidad en `llama.cpp`: el formato se emula por software y el autor recomienda vLLM para aprovechar FP4 nativo en Blackwell/Rubin.
- El modelo base es de 7,52 B parámetros; no es un modelo de frontera y su capacidad de razonamiento complejo será limitada frente a modelos mucho mayores.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada; deben asumirse los sesgos habituales de los datos de entrenamiento.
- Idiomas: solo se declaran seis idiomas (en, de, fr, es, it, ja); el rendimiento fuera de ellos no está garantizado.
- La licencia OpenMDW 1.1 impone condiciones específicas; es imprescindible revisar el texto completo antes de uso comercial.
- La información sobre tool calling, capacidades de agente y benchmarks de calidad no está confirmada; conviene validar el comportamiento en el caso de uso concreto antes de producción.
- Este repositorio es una cuantización de terceros (arvedo), no la publicación oficial de NVIDIA; para producción conviene partir del modelo base oficial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arvedo/Nemotron-3.5-Bolt-E4B-NVFP4-VisionAudio-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Edición vLLM estándar: https://huggingface.co/arvedo/Nemotron-3.5-Bolt-E4B-NVFP4-VisionAudio
- Edición vLLM LowMemory: https://huggingface.co/arvedo/Nemotron-3.5-Bolt-E4B-NVFP4-VisionAudio/tree/low-memory
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Patrocinador (hardware): https://cdemy.de/
