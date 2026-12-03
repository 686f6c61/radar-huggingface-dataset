# AmSach/Inkling-2-Mini-MAPLE-Sub5GB-GGUF

## Resumen

Inkling 2 Mini MAPLE Sub-5GB es una compresión agresiva del modelo base `thinkingmachines/Inkling-2-Mini`, un transformer de tipo Mixture-of-Experts con 26.400 millones de parámetros totales, 3.400 millones activos y 5.400 millones efectivos gracias a un bucle de 3 pasadas sobre las capas 6 a 17. El autor de esta ficha, AmSach, aplica una técnica denominada MAPLE (Mass-Aware Pruning of Looped MoEs) que poda selectivamente expertos enrutados para reducir el checkpoint a menos de 5 GB en cuantización IQ2_XXS, permitiendo que el modelo completo resida en VRAM de GPUs consumer de 6 GB como la RTX 4050 o 3050 Laptop.

El problema que resuelve es concreto: el modelo original en BF16 ocupa unos 53 GB y las cuantizaciones comunitarias de Unsloth en IQ2_XXS e IQ3_XXS (8,49 GB y 11,66 GB respectivamente) no caben en 6 GB de VRAM, lo que obliga a descargar capas a CPU y provoca cuellos de botella por el bus PCIe. Al podar 64 de los 128 expertos por capa y mantener el 100 % de las capas en VRAM, MAPLE multiplica por 10,6 la velocidad de generación frente a la cuantización IQ3 sin podar, alcanzando unos 35,8 tokens por segundo en una RTX 4050 Laptop.

La relevancia actual radica en que demuestra que es posible ejecutar un MoE de 26B con razonamiento y generación de código en hardware de gama baja, a costa de sacrificar capacidades aritméticas: el rendimiento en HumanEval se mantiene en el 78 % pero GSM8K cae al 22 %. Se distribuye bajo licencia Apache 2.0 en formato GGUF, compatible con llama.cpp y Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con bucle de capas (looped MoE), capas 6-17 repetidas 3 veces |
| Parámetros totales | 26.400 millones (modelo base); 18.800 millones en la variante MAPLE 64exp; 17.400 millones en la variante 56exp |
| Parámetros activos | 3.400 millones (base); 5.400 millones efectivos por el bucle 3x |
| Longitud de contexto | 8.192 tokens recomendados en la variante 64exp-Work; 16.384 tokens en la variante 56exp-Blended |
| Tipos de cuantización | IQ2_XXS (única publicada en este repo), con calibración imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer de tipo Mixture-of-Experts con 128 expertos enrutados por capa y 26.400 millones de parámetros totales, de los cuales solo 3.400 millones se activan por token. Incorpora una innovación estructural denominada "looping": las capas 6 a 17 se ejecutan tres veces, lo que eleva los parámetros efectivos a 5.400 millones sin incrementar el recuento total. El modelo está orientado a razonamiento y generación de código, e incorpora un modo de razonamiento (reasoning) según las etiquetas del repositorio.

El proceso MAPLE (Mass-Aware Pruning of Looped MoEs) poda expertos enrutados en función de su masa de activación, calibrada con un manifold orientado a ingeniería de software y código de sistemas. La variante insignia retiene 64 de 128 expertos por capa (50 %) y la variante de contexto largo retiene 56 (43,8 %). El autor documenta explícitamente que los expertos responsables de aritmética numérica y cálculo multi-paso fueron eliminados de forma intencionada para preservar la síntesis de código y el razonamiento lógico dentro del presupuesto de 5 GB. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni las etapas de RLHF o DPO aplicadas.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta `conversational` del repositorio.
- Generación de código en Python y C++ con una tasa de acierto Pass@1 del 78 % en HumanEval (variante 64exp).
- Razonamiento lógico y algorítmico preservado tras la poda.
- Modo de razonamiento (reasoning) heredado del modelo base, según las etiquetas del repositorio.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y con el ecosistema llama.cpp y Ollama.
- Capacidades aritméticas muy degradadas: GSM8K Pass@1 del 22 % en la variante 64exp y del 18 % en la 56exp.
- Razonamiento espacial y visual (ARC-AGI v1 y v2): 0,0 % en todas las variantes cuantizadas por debajo de 5 GB, según la model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Generación de código en estaciones de trabajo con GPU de 6 GB: el modelo cabe íntegramente en VRAM y produce código Python a 35,8 tokens por segundo, lo que permite usarlo como asistente local en portátiles con RTX 4050 o 3050 sin depender de la nube.
- Autocompletado y refactorización en IDE sobre hardware de gama baja: con 8.192 tokens de contexto en la variante 64exp, puede mantener el contexto de un archivo o módulo completo durante sesiones de edición.
- Procesamiento por lotes de documentación técnica y código: la velocidad de preprocesamiento de 546 tokens por segundo (pp512) permite indexar y resumir repositorios pequeños en local.
- Asistente conversacional offline en portátiles: la ventana de 16.384 tokens de la variante 56exp-Blended permite conversaciones multi-turno largas manteniendo el modelo al 100 % en VRAM.
- Generación de tests unitarios y código de sistemas: la retención del 78 % en HumanEval y la calibración orientada a C++ lo hacen adecuado para tareas de scaffolding y pruebas automatizadas.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local con licencia Apache 2.0, es apto para procesar código propietario sin enviar datos a servicios externos.
- Prototipado rápido de agentes de código en CI/CD: la compatibilidad con llama.cpp y Ollama permite integrarlo en pipelines de integración continua que revisen o generen parches automáticamente.

## Benchmarks y rendimiento

Resultados medidos por el autor en una NVIDIA GeForce RTX 4050 Laptop de 6 GB (6.141 MiB de VRAM, bus de 96 bits, 192 GB/s, 50 W TGP) con llama.cpp b12774 o superior, Flash Attention y CUDA 12.4.

| Modelo / cuantización | Tamaño | Offload GPU | pp512 (t/s) | tg128 (t/s) | HumanEval | GSM8K | WikiText-2 PPL |
|---|---|---|---|---|---|---|---|
| Inkling 2 Mini (BF16 base) | ~53 GB | 0 % | solo clúster | solo clúster | 89,0-92,7 % | 94,8-95,4 % | ~12,4 |
| Unsloth UD-IQ3_XXS (sin podar) | 11,66 GB | 18/49 capas | 12,36 | 3,38 | ~82,0 % | ~87,5 % | ~24,8 |
| Unsloth UD-IQ2_XXS (sin podar) | 8,49 GB | 14/49 capas | 83,04 | 12,13 | ~76,0-80,0 % | ~81,2 % | ~28,5 |
| MAPLE 44exp-IQ3_XXS (control) | 4,89 GB | 49/49 capas | 512,0 | 33,1 | 0,0 % (colapso de enrutamiento) | 0,0 % | colapsado |
| MAPLE 64exp-Work IQ2_XXS (insignia) | 4,85 GB | 49/49 capas | 546,41 | 35,83 | 78,0 % | 22,0 % | 30,006 |
| MAPLE 56exp-Blended IQ2_XXS (16k) | 4,39 GB | 49/49 capas | 550,04 | 36,08 | 72,0 % | 18,0 % | 31,420 |

## Requisitos de hardware

- VRAM estimada: 4.400 MiB de pico con caché KV en Q8_0 para la variante 64exp-Work; 4.020 MiB para la variante 56exp-Blended.
- GPU validadas por el autor: NVIDIA GeForce RTX 4050 Laptop y RTX 3050 Laptop con 6 GB de VRAM.
- Cabe en GPUs consumer de 6 GB; no se han publicado pruebas en GPUs de 8 GB o superiores, aunque por tamaño debería caber con holgura.
- Opciones de despliegue: llama.cpp (versión b12774 o superior, con Flash Attention y CUDA 12.4) y Ollama.
- Rendimiento medido: 546,41 t/s en preprocesamiento (pp512) y 35,83 t/s en generación (tg128) para la variante insignia en RTX 4050 Laptop.
- Aceleración frente a cuantizaciones sin podar: 44,2x en pp y 10,6x en tg respecto a UD-IQ3_XXS; 6,58x en pp y 2,95x en tg respecto a UD-IQ2_XXS.
- El modelo requiere el 100 % de las capas en VRAM para evitar el cuello de botella del bus PCIe Gen4 x4; cualquier descarga a CPU degrada el rendimiento hasta 3,38 t/s.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | HumanEval | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling 2 Mini MAPLE 64exp (esta ficha) | 18,8B (26,4B base) | 8.192 | 78,0 % | 22,0 % | Apache 2.0 | GGUF en HF |
| Inkling 2 Mini MAPLE 56exp | 17,4B (26,4B base) | 16.384 | 72,0 % | 18,0 % | Apache 2.0 | GGUF en HF |
| Inkling 2 Mini UD-IQ2_XXS (Unsloth) | 26,4B | no disponible | ~76,0-80,0 % | ~81,2 % | Apache 2.0 | GGUF en HF |
| Inkling 2 Mini UD-IQ3_XXS (Unsloth) | 26,4B | no disponible | ~82,0 % | ~87,5 % | Apache 2.0 | GGUF en HF |
| Inkling 2 Mini BF16 (base) | 26,4B | no disponible | 89,0-92,7 % | 94,8-95,4 % | Apache 2.0 | safetensors en HF |

## Limitaciones y advertencias

- Degradación aritmética severa: GSM8K cae del 94,8-95,4 % del modelo base al 22,0 % en la variante 64exp y al 18,0 % en la 56exp, por la poda intencionada de expertos de cálculo numérico.
- Razonamiento espacial y visual nulo: ARC-AGI v1 y v2 puntúan 0,0 % en todas las variantes sub-5GB.
- Perplejidad elevada: WikiText-2 PPL de 30,006 en la variante 64exp frente a ~12,4 del modelo base, lo que indica pérdida de calidad en modelado de lenguaje general.
- Riesgo de colapso de enrutamiento: la variante de control MAPLE 44exp con poda ingenua colapsó a 0,0 % en HumanEval y GSM8K; la poda agresiva sin calibración cuidadosa inutiliza el modelo.
- La calibración está sesgada hacia ingeniería de software y código de sistemas; el rendimiento en otros dominios no está documentado.
- Idiomas soportados no documentados; no se recomienda su uso en producción multilingüe sin evaluación previa.
- Dependencia de hardware específico: los benchmarks se han medido exclusivamente en una RTX 4050 Laptop de 6 GB; el rendimiento en otras GPUs no está validado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad tras la poda.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos: no disponible en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AmSach/Inkling-2-Mini-MAPLE-Sub5GB-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones GGUF del modelo base: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
