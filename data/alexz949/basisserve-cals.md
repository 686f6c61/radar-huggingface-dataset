# alexz949/BasisServe-CALS

## Resumen

BasisServe-CALS es una colección de checkpoints de investigación publicada por el usuario alexz949 en Hugging Face, orientada a la compresión de bajo rango de la caché KV y de las comunicaciones en tensor parallelism para modelos transformer de gran tamaño. No es un modelo entrenado desde cero, sino un conjunto de factores derivados (proyecciones de rango reducido) que se instalan sobre modelos base ya existentes mediante cargadores específicos del proyecto BasisServe-CALS.

La colección cubre cinco familias de modelos base: Llama-3.1-8B, Llama-3.1-70B, Qwen3-8B-Base, Qwen3-32B y DeepSeek-V2-Lite. Incluye una línea base PaLU (compresión de la proyección Value de la atención, manteniendo Key densa) y métodos propios C1 con conciencia de comunicación, además de un experimento KQ-SVD post-RoPE y una variante MLP C1 para la comunicación row-parallel de `down_proj`.

Su relevancia radica en que aborda un cuello de botella real en el despliegue de modelos grandes: el coste de memoria de la caché KV y el tráfico de comunicación en AllGather/Reduce-Scatter dentro de tensor parallelism. Los checkpoints no redistribuyen pesos completos y no son cargables directamente con `AutoModelForCausalLM.from_pretrained()`; requieren descargar el modelo base correspondiente e instalar los factores con los cargadores del proyecto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelos base: Llama 3.1, Qwen3, DeepSeek-V2-Lite con MLA); los artefactos son factores de bajo rango, no arquitecturas completas |
| Parámetros totales | No disponible (depende del modelo base: 8B, 32B, 70B, DeepSeek-V2-Lite) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base; calibración con posiciones de 2048 tokens) |
| Tipos de cuantización | BF16 en los artefactos Safetensors publicados |
| Idiomas soportados | No disponible |
| Licencia | No disponible (sujeta a la licencia de cada modelo base) |
| Formato de pesos | Safetensors BF16 + `manifest.json` / `result.json`; no cargable con `AutoModelForCausalLM.from_pretrained()` |

## Arquitectura y entrenamiento

Los artefactos no son modelos entrenados de forma convencional, sino factores de bajo rango obtenidos mediante procedimientos de ajuste y calibración sobre los modelos base. La línea PaLU comprime la proyección/caché Value manteniendo la Key densa: la variante V25 reduce un 25 % el ancho de Value (típicamente rango 96 sobre una dimensión física de cabeza de 128), lo que supone un 12,5 % de reducción total de la caché KV; la variante V64 usa un rango medio de 64, aproximadamente un 50 % de reducción de Value y un 25 % de la caché KV total.

Los checkpoints Attention C1 de Qwen3 mantienen la Key densa, ajustan conjuntamente todas las fuentes físicas de Value y el decodificador de salida completo, y cierran el decodificador tras cada barrido ALS. La calibración emplea 256 documentos C4 de ajuste y 64 documentos C4 reservados, con las 2048 posiciones de token contribuyendo mediante estadísticas suficientes en streaming. El checkpoint C1 de DeepSeek-V2-Lite no comprime la KV latente MLA ni altera la caché KV: comprime únicamente el AllGather post-atención en tensor parallelism, con rango medio de fuente 128 (50 % de reducción de comunicación de salida de atención). El checkpoint MLP C1 mean-DP tiene rango medio 2560 y una reducción teórica del 37,5 % de comunicación para la salida MLP row-parallel.

## Capacidades

- Generación de texto mediante el modelo base correspondiente (Llama-3.1, Qwen3 o DeepSeek-V2-Lite), con los factores aplicados en inferencia.
- Compresión de caché KV en la dimensión Value (PaLU y Attention C1) y en la dimensión Key (KQ-SVD post-RoPE).
- Reducción de comunicación en tensor parallelism: AllGather post-atención (Attention C1 en DeepSeek-V2-Lite) y comunicación row-parallel de `down_proj` (MLP C1).
- Perfilado Global-KL por capas para asignación dinámica de presupuesto de rango.
- Ajuste ALS con decodificador cerrado y estadísticas suficientes en streaming sobre C4.
- Carga de factores mediante los cargadores específicos del repositorio BasisServe-CALS.
- No es un modelo autónomo: no se carga con la API estándar de Transformers ni tiene capacidades propias más allá de las del modelo base sobre el que se instala.

## Casos de uso

- Investigación en compresión de caché KV: evaluar el compromiso entre reducción de rango y perplejidad (por ejemplo, WikiText-2) para decidir configuraciones V25 o V64 en despliegues con memoria limitada.
- Despliegue de Llama-3.1-70B con memoria de caché reducida: aplicar los factores PaLU V25 sobre el modelo base para disminuir el ancho Value en un 25 % manteniendo la Key densa, útil en servidores con VRAM ajustada.
- Servicio de Qwen3-32B con tensor parallelism: usar Attention C1 V64 para reducir en torno al 25 % la caché KV total y aliviar el tráfico de AllGather entre GPUs.
- Optimización de comunicación en DeepSeek-V2-Lite: aplicar el checkpoint C1 que comprime solo el AllGather post-atención (rango medio 128, 50 % de reducción) sin tocar la KV latente MLA.
- Reducción de comunicación MLP en Qwen3-8B: emplear el checkpoint MLP C1 mean-DP (rango 2560, 37,5 % teórico) para disminuir el coste de la salida row-parallel de `down_proj`.
- Experimentos de KQ-SVD post-RoPE: combinar el checkpoint KQ-SVD rank 64 con Qwen3-8B C1 V64 para estudiar la retención del 50 % del ancho KV denso y su impacto en perplejidad.
- Reproducción de resultados: usar los manifiestos con hashes de revisión y configuración del modelo base junto con el código del repositorio (commit `e9252e7`) para replicar los experimentos.

## Benchmarks y rendimiento

| Configuración | Métrica | Valor |
|---|---|---|
| DeepSeek-V2-Lite C1 (rango medio 128) | Perplejidad WikiText-2 | 6,69518 |
| DeepSeek-V2-Lite C1 uniforme rango 128 (control) | Perplejidad WikiText-2 | 6,65635 |
| Qwen3-8B C1 V64 + KQ-SVD rank 64 | Perplejidad WikiText-2 | 12,18063 |
| Qwen3-8B C1 V64 con Key densa | Perplejidad WikiText-2 | 8,42927 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; depende del modelo base (8B, 32B, 70B o DeepSeek-V2-Lite) y de la configuración de compresión aplicada.
- GPU recomendadas: no disponible; los modelos base de 70B requieren despliegues multi-GPU con tensor parallelism, escenario para el que están diseñados los checkpoints C1.
- Cabe en GPU consumer: no disponible; los modelos base de 8B podrían caber en GPUs consumer con cuantización, pero los artefactos publicados son BF16 y no se documenta compatibilidad con cuantización.
- Opciones de despliegue: cargadores específicos del repositorio BasisServe-CALS; no compatible con `AutoModelForCausalLM.from_pretrained()`, por lo que no se documenta soporte directo de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | BasisServe-CALS (factores) | Modelos base originales (Llama-3.1, Qwen3, DeepSeek-V2-Lite) | Otras técnicas de compresión KV (no disponibles en la información) |
|---|---|---|---|
| Parámetros | Factores de bajo rango sobre el modelo base | 8B a 70B según familia | No disponible |
| Contexto | Heredado del modelo base | Según modelo base | No disponible |
| Rendimiento | Perplejidad WikiText-2 medida en configuraciones concretas (ver tabla) | Referencia densa | No disponible |
| Licencia | No disponible; sujeta a la del modelo base | Licencias propias de cada familia | No disponible |
| Disponibilidad | Repositorio de investigación privado con 0 descargas y 1 like | Ampliamente disponible en Hugging Face | No disponible |

## Limitaciones y advertencias

- No son modelos autónomos: requieren descargar el modelo base y la revisión exacta indicada en cada manifiesto, e instalar los factores con los cargadores de BasisServe-CALS.
- No son cargables con `AutoModelForCausalLM.from_pretrained()`.
- El repositorio se describe como privado y de investigación, con 0 descargas; no hay garantía de soporte ni mantenimiento.
- La licencia no está disponible en la información proporcionada; el uso queda sujeto a los términos del modelo base correspondiente, lo que puede restringir el uso comercial.
- Los campos `path` absolutos de los manifiestos apuntan al entorno original de generación; deben usarse los campos de repositorio y revisión de Hugging Face adyacentes.
- El checkpoint KQ-SVD muestra un aumento notable de perplejidad (12,18063 frente a 8,42927 con Key densa), por lo que su uso en producción requiere validación adicional.
- El checkpoint C1 de DeepSeek-V2-Lite no altera la caché KV MLA; solo reduce comunicación, por lo que no debe esperarse ahorro de memoria de caché en ese caso.
- El checkpoint MLP C1 omite intencionadamente la copia de factores UCB no utilizada; solo se exporta la programación `mean_dp`.
- No hay información sobre sesgos, alucinación o cobertura idiomática más allá de la heredada del modelo base.
- El tamaño del repositorio (496,9 GB) implica requisitos de almacenamiento considerables.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alexz949/BasisServe-CALS
- Repositorio de código BasisServe-CALS: https://github.com/alexz949/BasisServe-CALS
- Commit de la release: https://github.com/alexz949/BasisServe-CALS/commit/e9252e74431ffa91bcd1d2966287db6455bf1a57
