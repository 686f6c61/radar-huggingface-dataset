# Atlas3D/Qwen3.8-27B-atlas-17g-ingine

## Resumen

Qwen3.8-27B-atlas-17g-ingine es un checkpoint cuantizado en precisión mixta del modelo Qwen/Qwen3.8-27B, publicado por Atlas3D. No es un modelo entrenado desde cero, sino una recompresión "elástica" del checkpoint NVFP4 de NVIDIA (nvidia/Qwen3.8-27B-NVFP4), orientada a maximizar la precisión de atención en GPUs de 24 GB. El resultado son 16,45 GB de pesos (15,33 GiB) distribuidos en cuatro shards, con un pico de VRAM medido de 15,97 GiB a contexto de 4K, lo que supone un ahorro de 3,45 GiB frente a la referencia NVFP4.

La propuesta técnica central es una asignación de precisión por capas: los MLP de frontera usan NVFP4, los MLP del núcleo usan el formato propietario ATLAS3 (3,5 bits por peso), toda la atención se mantiene en FP8 y los tensores de embedding y lm_head van en NVFP4 con grupo de 16. El modelo es solo texto (excluye los tensores visuales y MTP del original) y está empaquetado para el motor de inferencia Atlas3DSS/atlas-ingine, no para llama.cpp, vLLM ni transformers estándar.

Su relevancia es acotada pero clara: demuestra que se puede servir un modelo de 22.500 millones de parámetros en una GPU de 24 GB con atención en FP8, a costa de una divergencia medible frente al checkpoint de referencia (KLD media de 0,1640 y acuerdo top-1 del 75 % en la verificación teacher-forced publicada). Es un artefacto de nicho para quien ya use el motor atlas-ingine o quiera experimentar con cuantización elástica por capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.8), cuantizacion mixta por capas |
| Parametros totales | 22.516.882.944 (22,52 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de servicio usa `--max-ctx 8192` |
| Tipos de cuantizacion | NVFP4 (grupo 16) en MLP de frontera, ATLAS3 (3,5 b/w) en MLP del nucleo, FP8 en toda la atencion, NVFP4 en embed_tokens y lm_head |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, 16.451.453.828 bytes), manifiesto JSON y SHA256SUMS |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de Qwen con 22,52 mil millones de parámetros. No hay información en la model card sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; esos detalles pertenecen a la model card de Qwen/Qwen3.8-27B, que no se ha proporcionado. Lo que sí está documentado es el proceso de cuantización: se parte del checkpoint NVFP4 de NVIDIA y se reasigna precisión capa por capa mediante `tools/quantize_elastic_qwen38.py` del repositorio Atlas3DSS/atlas-ingine.

La innovación técnica es la "cuantización elástica": en lugar de aplicar un único esquema global, se clasifican las capas en frontera (4) y núcleo, y se asignan formatos distintos según su sensibilidad. La atención se mantiene íntegramente en FP8 para preservar la calidad, mientras que el coste de compresión se concentra en los MLP. El resultado se valida con paridad teacher-forced frente al checkpoint NVFP4 de referencia sobre 139 tokens de prompt y 32 posiciones capturadas, reportando KLD media de 0,1640, p99 de 1,1045, máximo de 1,1378, coseno medio de 0,9731 y acuerdo top-1 de 0,750 (24/32). Los pesos están fijados por SHA-256 en el manifiesto del motor (`qwen38_manifest.cpp`, estado `PinnedVerified`).

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3.8-27B.
- Razonamiento y matemáticas: capacidad presumible del modelo base, aunque no se aportan evaluaciones propias en la model card.
- Generación de código: no se documenta de forma específica para este checkpoint.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el campo de idiomas de la ficha de Hugging Face figura como no disponible.
- Capacidades especiales: es un checkpoint solo texto; los tensores visuales y MTP del modelo original han sido excluidos explícitamente.
- Integración con el ecosistema "Omni by Atlas": puede actuar como "cerebro" de texto para conducir claves de vídeo (MiniMax-H3) y música (YuE2-3B) o estilo de voz (Qwen3-TTS), según el autor.

## Casos de uso

- Despliegue en GPU de 24 GB con atención en FP8: el caso de uso principal declarado por el autor. Un equipo con una RTX 4090 o similar puede servir el modelo con 15,97 GiB de pico de VRAM a 4K, dejando margen para el resto del stack, a cambio de usar el motor atlas-ingine.
- Servicio de chat compatible con la API de OpenAI: `ingine-serve` expone un endpoint HTTP compatible, de modo que se puede enchufar a clientes y orquestadores existentes sin adaptar el código de aplicación.
- Evaluación de técnicas de cuantización elástica: el checkpoint sirve como referencia reproducible para investigadores que quieran medir el impacto de asignar precisión por capas, con métricas de KLD y acuerdo top-1 publicadas y verificables por SHA-256.
- Prototipado de asistentes de texto en entornos con VRAM limitada: para equipos que no pueden permitirse el checkpoint NVFP4 de 19,42 GiB, esta variante libera 3,45 GiB que pueden destinarse a caché KV o a otros componentes.
- Pipelines de generación de contenido multimodal con "Omni by Atlas": usar este modelo como motor de texto que dirige claves de vídeo o música descargadas por separado, sin duplicar pesos dentro del directorio del modelo.
- Reproducibilidad y auditoría de artefactos: cada fichero está cubierto por SHA256SUMS y los tamaños por shard están compilados en el manifiesto del motor, lo que facilita la verificación en entornos con requisitos de integridad.
- Comparación de packs de la familia elástica: el autor publica tres variantes (17g, 14g, 11g) con distintas asignaciones de precisión y métricas medidas en V100 y RTX PRO 6000, útiles para elegir el equilibrio entre VRAM y fidelidad.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Lo que sí aporta son métricas de fidelidad frente al checkpoint NVFP4 de referencia y medidas de throughput en hardware concreto:

| Metrica | Valor |
|---|---|
| KLD media (teacher-forced, 139 tokens, 32 posiciones) | 0,1640 |
| KLD p99 | 1,1045 |
| KLD maxima | 1,1378 |
| Coseno medio | 0,9731 |
| Acuerdo top-1 | 0,750 (24/32) |
| Prefill (V100-PCIE-32GB, sm_70) | 10,71 tok/s |
| Decode (V100-PCIE-32GB, sm_70) | 8,42 tok/s |
| Tiempo de carga | 5,48 s |
| Pico de VRAM a 4K | 15,97 GiB |

Comparación dentro de la familia elástica del mismo autor:

| Pack | Pesos | Pico VRAM @ 4K | Ahorro vs NVFP4 | KLD media | Top-1 | Hardware |
|---|---|---:|---:|---:|---:|---|
| atlas-17g (este) | 15,33 GiB | 15,97 GiB | 3,45 GiB | 0,1640 | 0,750 | V100 sm_70 |
| atlas-14g | 12,75 GiB | 12,64 GiB | 6,02 GiB | 0,1323 | 0,8125 | RTX PRO 6000 sm_120a |
| atlas-11g (v3) | 11,35 GiB | 12,00 GiB | 7,42 GiB | 0,1415 | 0,781 | V100 sm_70 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: 15,33 GiB de pesos y 15,97 GiB de pico a contexto de 4K, medidos en V100-PCIE-32GB.
- GPU objetivo: 24 GB, según declara el autor. Encaja en RTX 4090, RTX 3090, A10G de 24 GB y similares.
- Arquitecturas soportadas por el motor: Ampere, Ada, Hopper y Blackwell (sm_86, sm_89, sm_120a) en la ruta principal; Volta V100 (sm_70) mediante el preset `legacy-fp16` con CUDA 12.9.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB, siempre que se use el motor atlas-ingine.
- Opciones de despliegue: exclusivamente atlas-ingine (`ingine-serve` para API HTTP compatible con OpenAI, `ingine-bench` para medición). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 10,71 tok/s de prefill y 8,42 tok/s de decode en V100 (sm_70), con 5,48 s de carga. No hay cifras publicadas para Ampere, Ada, Hopper o Blackwell.
- Latencia: no disponible más allá del throughput anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pesos / VRAM | Licencia | Motor | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-atlas-17g-ingine | 22,52 B | no disponible | 16,45 GB / 15,97 GiB pico @ 4K | Apache-2.0 | atlas-ingine | Hugging Face, 180 descargas |
| nvidia/Qwen3.8-27B-NVFP4 | 22,52 B (base) | no disponible | 18,77 GiB / 19,42 GiB pico @ 4K | Apache-2.0 | atlas-ingine (referencia) | Hugging Face |
| Atlas3D/Qwen3.8-27B-atlas-14g-ingine | 22,52 B (base) | no disponible | 12,75 GiB / 12,64 GiB pico @ 4K | Apache-2.0 | atlas-ingine | Hugging Face |
| Atlas3D/Qwen3.8-27B-atlas-11g-ingine | 22,52 B (base) | no disponible | 11,35 GiB / 12,00 GiB pico @ 4K | Apache-2.0 | atlas-ingine | Hugging Face |

La comparación con alternativas de otros ecosistemas (por ejemplo, variantes GGUF del mismo Qwen3.8-27B para llama.cpp u Ollama) no está disponible en la información proporcionada, y no se han publicado benchmarks que permitan situar este checkpoint frente a cuantizaciones estándar de 4 u 8 bits.

## Limitaciones y advertencias

- Dependencia total del motor: los pesos solo son utilizables con atlas-ingine. No hay formato GGUF ni compatibilidad con transformers, vLLM, llama.cpp u Ollama.
- Divergencia medible frente al modelo de referencia: KLD media de 0,1640 y acuerdo top-1 del 75 % implican que una de cada cuatro predicciones top-1 difiere del checkpoint NVFP4 en la verificación publicada. Para tareas sensibles a la fidelidad exacta, conviene validar antes de producción.
- Verificación limitada: la paridad se midió sobre 139 tokens de prompt y 32 posiciones, una muestra pequeña que no cubre el espacio de tareas del modelo.
- Solo texto: los tensores visuales y MTP han sido excluidos, por lo que no hereda capacidades multimodales ni de decodificación especulativa del original.
- Idiomas no documentados: la ficha no declara idiomas soportados, así que el comportamiento multilingüe es incierto y debe evaluarse empíricamente.
- Contexto no documentado: la model card no declara la longitud de contexto del modelo base; el ejemplo de servicio fija `--max-ctx 8192`, que no debe confundirse con el máximo soportado.
- Riesgo de alucinación: inherente al modelo base y no cuantificado en esta ficha; la cuantización agresiva de los MLP del núcleo (3,5 b/w) puede ampliarlo en dominios de conocimiento factual.
- Sesgos: no se documenta ninguna evaluación de sesgos en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero al derivar de Qwen y de un checkpoint de NVIDIA conviene revisar las condiciones de ambos linajes antes de redistribuir.
- Madurez del artefacto: 180 descargas y 0 likes en el momento de la consulta; es un proyecto de nicho sin validación externa conocida.
- Las afirmaciones sobre integración con claves de vídeo y música provienen del propio autor y no están verificadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Atlas3D/Qwen3.8-27B-atlas-17g-ingine
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint NVFP4 de origen: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Motor de inferencia: https://github.com/Atlas3DSS/atlas-ingine
- Pack atlas-14g: https://huggingface.co/Atlas3D/Qwen3.8-27B-atlas-14g-ingine
- Pack atlas-11g: https://huggingface.co/Atlas3D/Qwen3.8-27B-atlas-11g-ingine
- Repositorio de claves Omni: https://huggingface.co/Atlas3D/Qwen3.8-27B-Omni-Platos-Keys
- Colección Omni by Atlas: https://huggingface.co/collections/Atlas3D/omni-by-atlas-6b09daccd0f65e23233163b3
- Colección de packs Qwen3.8-27B: https://huggingface.co/collections/Atlas3D/alibaba-qwen-qwen38-27b-brains-omni-keys-6b08ed57e702a2206df7dac7
- Preguntas abiertas del autor: https://nulspec.com/questions
