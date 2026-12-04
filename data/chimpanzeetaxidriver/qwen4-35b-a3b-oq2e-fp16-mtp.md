# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ2e-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ2e-fp16-mtp es una cuantización mixta del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.038B parámetros lógicos en el componente de lenguaje y 20.480B adicionales en una tabla de embeddings N-gram. El checkpoint completo suma 56.823B parámetros y ha sido producido por el usuario chimpanzeetaxidriver mediante la herramienta oQ (oMLX v0.8.5), una técnica de cuantización de precisión mixta orientada al ecosistema MLX de Apple Silicon.

El modelo resuelve el problema de ejecutar un MoE de gran tamaño en hardware con memoria unificada limitada: reduce el checkpoint a 28.2 GB con un promedio efectivo de 3.964 bits por peso (3.381 bits/peso excluyendo la tabla N-gram), combinando capas afines de 2 bits con capas sensibles en 4, 8 y 16 bits. Incluye además una cabeza MTP (multi-token prediction) y un componente de visión de 0.447B parámetros, lo que apunta a un modelo multimodal con decodificación especulativa.

Es relevante ahora porque demuestra la viabilidad de comprimir arquitecturas MoE multimodales por debajo de 4 bits/peso manteniendo los módulos críticos (visión, MTP, embeddings) en mayor precisión, un patrón que interesa a quien despliega modelos grandes en Macs con 32-64 GB de memoria unificada. No obstante, la información pública del autor es muy escasa: no se detallan datos de entrenamiento, benchmarks ni términos de licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`) con cabeza MTP y torre de visión |
| Parámetros totales | 56.823.261.843 (35.038B lenguaje + 20.480B N-gram + 0.447B visión + 0.859B MTP) |
| Parámetros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | oQ mixta: affine 2-bit g64, 4-bit g64, 8-bit g64/g128, FP16, FP32, N-gram affine 4-bit g32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), repo de 28.2 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con 35.038B parámetros en el bloque de lenguaje, más una tabla de embeddings N-gram de 20.480B parámetros que actúa como memoria léxica/fraseológica de gran capacidad. El checkpoint incluye una cabeza MTP (multi-token prediction), típicamente usada para decodificación especulativa y para acelerar la generación prediciendo varios tokens por paso, y una torre de visión de 0.447B parámetros que convierte el modelo en multimodal.

El proceso de cuantización es la innovación central de este checkpoint: oQ asigna precisiones distintas por tensor según su sensibilidad. El 56,7% de los pesos lógicos quedan en affine 2-bit (grupo 64, 2,50 bits/peso efectivos), mientras que los módulos pequeños y críticos se preservan en 4-bit, 8-bit, FP16 o FP32 (por ejemplo, la visión en FP32 y el 4,7% de pesos en 8-bit g64). La tabla N-gram se cuantiza a affine 4-bit con grupo 32. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens, ni si hubo RLHF, DPO o ajuste por instrucciones.

## Capacidades

- Generación de texto y razonamiento: el bloque de lenguaje de 35B parámetros (MoE) está diseñado para tareas de comprensión y generación.
- Visión: incluye torre de visión de 0.447B parámetros, por lo que se espera soporte de entrada de imágenes, aunque el autor no documenta el pipeline.
- Decodificación especulativa: la cabeza MTP permite multi-token prediction para acelerar la inferencia.
- Memoria N-gram: la tabla de 20.480B parámetros añade capacidad de recuperación de secuencias frecuentes.
- Tool calling y agentes: no disponible en la información proporcionada.
- Multilingüismo: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint de 28.2 GB cabe en Macs con 32 GB de memoria unificada o superiores usando MLX, lo que permite ejecutar un MoE de 35B en un portátil de gama alta.
- Prototipado multimodal en local: la torre de visión permite experimentar con tareas de imagen-texto sin depender de APIs en la nube, útil para investigación y demos.
- Evaluación de cuantización extrema: sirve como banco de pruebas para medir la degradación de un MoE a ~4 bits/peso frente al modelo original, comparando perplejidad y calidad de generación.
- Generación asistida con MTP: la cabeza de multi-token prediction puede aprovecharse para reducir la latencia en aplicaciones interactivas de escritura o chat.
- Recuperación y autocompletado con memoria N-gram: la tabla de 20B parámetros puede emplearse en tareas de sugerencia de texto y recuperación de frases en dominios específicos.
- Desarrollo de pipelines MLX: útil para ingenieros que construyen herramientas sobre `mlx-lm` y necesitan un modelo grande de referencia para probar sharding, offloading y gestión de memoria.
- Investigación sobre compresión: punto de partida para estudiar qué capas toleran 2 bits y cuáles deben mantenerse en 8 bits en arquitecturas MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~28 GB para cargar los pesos en MLX; se recomienda al menos 32 GB de memoria unificada para dejar margen al contexto y a los estados de activación.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 Pro, Max y Ultra) por el uso de MLX; no está pensado para CUDA.
- Cabe en GPU de consumo: sí, en Macs con 32 GB o más de memoria unificada. En GPUs NVIDIA de consumo (RTX 4090, 24 GB) no cabe en memoria sin offloading, y además el formato MLX no es directamente compatible.
- Opciones de despliegue: `mlx-lm` y el propio ecosistema oMLX; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2e-fp16-mtp | 56.823B totales (35B lenguaje) | no disponible | MLX safetensors | no disponible | Hugging Face (0 descargas) |
| Qwen4-35B-A3B original | ~35B (MoE) | no disponible | safetensors | no disponible | no disponible en esta búsqueda |
| Alternativas MoE cuantizadas para MLX | variable | variable | MLX | variable | ecosistema mlx-community |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La cuantización a 2 bits en el 56,7% de los pesos lógicos implica una pérdida de calidad esperable frente al modelo original; no hay métricas publicadas que la cuantifiquen.
- El autor no documenta la licencia, lo que impide confirmar si el uso comercial está permitido. Verificar la licencia del modelo base Qwen4-35B-A3B antes de cualquier despliegue.
- No se especifican idiomas soportados ni longitud de contexto, datos esenciales para producción.
- Riesgo de alucinación no evaluado: no hay benchmarks ni evaluaciones de sesgo publicadas.
- El checkpoint está atado a MLX y Apple Silicon; no es portable a CUDA sin reconversión.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por la comunidad.
- La tabla N-gram de 20.480B parámetros domina el tamaño del repo (11,9 GiB) y puede no ser necesaria para todas las tareas, pero no se documenta cómo desactivarla.
- La fecha del checkpoint (2026-12-04) y la nomenclatura "Qwen4" no se corresponden con versiones públicas verificables en la información disponible; tratar la procedencia con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ2e-fp16-mtp
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
