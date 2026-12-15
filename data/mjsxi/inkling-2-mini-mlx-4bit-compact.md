# mjsxi/Inkling-2-Mini-MLX-4bit-Compact

## Resumen

Inkling-2-Mini-MLX-4bit-Compact es una cuantización mixta de 4 bits del modelo Thinking Machines Inkling 2 Mini, publicada por el usuario mjsxi y optimizada para Apple Silicon mediante MLX-Serve. El modelo original es un Mixture of Experts (MoE) de 26.400 millones de parámetros totales con 3.400 millones activos, y esta versión reduce la huella de pesos principales un 18,8 % (de 18,18 GiB a 14,77 GiB) manteniendo el 93,6 % de acuerdo top-1 con el modelo original y un aumento de perplejidad de solo el 1,5 %.

La relevancia de esta ficha radica en que permite ejecutar un MoE multimodal de 26B con ventana de contexto arquitectónica de 1.048.576 tokens en hardware Apple Silicon de gama alta, algo inviable con los pesos BF16 originales. Incluye decodificación especulativa nativa (DSpark) y soporta entrada image-text-to-text, aunque la torre de visión se mantiene sin cuantizar y sin evaluar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer multimodal image-text-to-text |
| Parametros totales | 26.400 millones (26.4B) |
| Parametros activos | 3.400 millones (3.4B) |
| Longitud de contexto | 1.048.576 tokens (máximo arquitectónico) |
| Tipos de cuantizacion | 4-bit mixto: NVFP4 nativo (expertos capas 0-19), affine 4-bit (expertos capas 20-23 y proyecciones de atención), affine 8-bit (embeddings y cabeza de salida), BF16 sin cambios (torre de visión), DSpark nativo; group size 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 1.567 tensores en tres shards; tamaño total del repo 16,5 GB |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts multimodal con 26.400 millones de parámetros totales y 3.400 millones activos, orientado a tareas image-text-to-text y conversacionales. La cuantización conserva byte a byte los expertos NVFP4 originales (capas 0-19) y el borrador DSpark, mientras que los expertos MXFP8 de las capas 20-23 y las proyecciones de atención BF16 se convierten a affine 4-bit con group size 64. Los embeddings de tokens y la cabeza de salida se cuantizan a affine 8-bit. La torre de visión permanece en BF16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original; la model card de esta cuantización no los detalla. La innovación técnica destacable es la decodificación especulativa nativa DSpark, verificada con caché KV en BF16, 8 bits y 4 bits, que acelera la generación sin alterar la arquitectura subyacente ni el tokenizador ni la plantilla de chat.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Entrada multimodal image-text-to-text (soporte de visión retenido, aunque no evaluado en esta cuantización).
- Razonamiento analítico con asistencia de herramientas: la model card reporta escenarios sintéticos de análisis asistido por herramientas, interpretación estadística y descubrimiento independiente.
- Decodificación especulativa mediante DSpark, con aceleración de decode y prefill.
- Contexto largo de hasta 1.048.576 tokens con caché KV acotada por ventana deslizante.
- Compatibilidad con MLX-Serve para servidor local en Apple Silicon.
- Capacidades multilingües: no disponible (idiomas no especificados en la información proporcionada).
- Tool calling / function calling: no disponible de forma explícita en la información proporcionada; el modelo se evaluó en escenarios de análisis asistido por herramientas.

## Casos de uso

- Análisis de documentos extensos en local: con 1M de tokens de contexto arquitectónico, el modelo puede ingerir informes, bases de código o expedientes completos en un Mac de gama alta sin trocear el contenido, manteniendo coherencia entre secciones distantes.
- Asistente de razonamiento analítico con herramientas: la evaluación sintética de la model card cubre análisis asistido por herramientas e interpretación estadística, por lo que encaja en flujos donde el modelo invoca utilidades de cálculo y sintetiza resultados.
- Procesamiento multimodal en Mac: al conservar la torre de visión en BF16, puede describir imágenes o responder preguntas sobre capturas y diagramas, aunque el rendimiento de visión no está verificado.
- Servidor de inferencia local para desarrolladores: mediante MLX-Serve se expone una API HTTP local (por ejemplo en el puerto 11234) para integrar el modelo en herramientas internas sin depender de la nube.
- Prototipado de agentes multi-paso: la combinación de contexto largo y decodificación especulativa permite iteraciones de razonamiento encadenado con latencia reducida en Apple Silicon.
- Evaluación comparativa de cuantizaciones: el repositorio incluye scripts y métricas (KLD, acuerdo top-1, perplejidad) que sirven para estudiar el impacto de la cuantización mixta en modelos MoE antes de desplegarlos.
- Generación de código y documentación técnica: como modelo conversacional de propósito general, puede asistir en tareas de redacción técnica y código, aunque no hay benchmarks de código publicados para esta variante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta métricas de fidelidad de cuantización y rendimiento de inferencia:

| Metrica | Original | Compact |
|---|---:|---:|
| Pesos principales | 18,18 GiB | 14,77 GiB |
| Reducción de pesos | — | 18,8 % |
| KLD medio | — | 0,0199 |
| Acuerdo top-1 | — | 93,6 % |
| Perplejidad | 5,509 | 5,589 (+1,5 %) |
| Decode (tok/s, M5 Max) | 89,9 | 124,1 (+38,0 %) |
| Prefill (tok/s, M5 Max) | 640,0 | 714,5 (+11,6 %) |

Rendimiento de caché KV en M5 Max a ~4K de contexto con DSpark activado:

| Precision KV | Decode (tok/s) | Prefill (tok/s) |
|---|---:|---:|
| BF16 | 137,8 | 3.658,8 |
| 8-bit (recomendado) | 118,6 | 3.647,1 |
| 4-bit | 118,6 | 3.658,8 |

Evaluación analítica sintética (300 ensayos, cuatro variantes, 23 escenarios):

| Metrica | Original | Compact |
|---|---:|---:|
| Ensayos completados | 65/75 | 62/75 |
| Tasa de finalización | 86,7 % | 82,7 % |
| Precisión en ensayos completados | 100 % | 100 % |

Ambos modelos tuvieron dificultades para descubrir relaciones retardadas y no lineales; la variante Compact rindió peor en el escenario de confusión (16,7 % frente a 63,3 %). Estas métricas reflejan fidelidad de cuantización, no precisión en tareas downstream.

## Requisitos de hardware

- Verificado en un Apple M5 Max con 128 GB de memoria unificada y MLX-Serve v26.12.2.
- Huella estimada con caché KV de 8 bits y DSpark activado: ~16,2 GiB a 32K de contexto, ~16,9 GiB a 64K, ~18,2 GiB a 128K, ~20,8 GiB a 256K, ~26,1 GiB a 512K y ~36,6 GiB a 1M. Son estimaciones teóricas con ventanas deslizantes acotadas, sin búferes temporales ni sobrecarga del sistema operativo; el uso a contexto completo no está validado.
- No recomendado para Mac de 24 GB: se observaron fallos de admisión de memoria. Se sugiere 64 GB o más para intentar inferencia a contexto completo con KV de 8 bits.
- Despliegue mediante MLX-Serve (CLI o aplicación macOS); la compatibilidad fuera de MLX-Serve no está validada.
- Throughput medido en M5 Max: 124,1 tok/s de decode y 714,5 tok/s de prefill en la variante Compact; 137,8 tok/s de decode con KV BF16 a ~4K de contexto.
- No se dispone de requisitos para GPU NVIDIA (A100, H100, RTX 4090) ni de soporte documentado en vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-MLX-4bit-Compact | 26,4B totales / 3,4B activos | 1.048.576 | MLX safetensors 4-bit | Apache 2.0 | Hugging Face, MLX-Serve |
| thinkingmachines/Inkling-2-Mini (original) | 26,4B totales / 3,4B activos | 1.048.576 | BF16 | no disponible | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada, por lo que la comparativa se limita a la variante original y a cuantizaciones hermanas del mismo modelo base.

## Limitaciones y advertencias

- La cuantización introduce un aumento de perplejidad del 1,5 % y reduce el acuerdo top-1 al 93,6 %; la precisión en tareas downstream no está medida.
- En la evaluación analítica sintética, la variante Compact rindió peor en escenarios de confusión (16,7 % frente a 63,3 %); la equivalencia estadística con el original no está establecida.
- El uso de memoria a contexto completo (1M) no está validado; las cifras son estimaciones teóricas.
- El soporte de visión se conserva pero no está evaluado; no hay benchmarks de calidad multimodal.
- El contexto máximo estable y los requisitos mínimos de hardware no están verificados.
- No se recomienda en Mac de 24 GB por fallos de memoria observados.
- La compatibilidad fuera de MLX-Serve no está validada; no hay soporte documentado para ecosistemas CUDA.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base original.
- Riesgo de alucinación inherente a modelos generativos; no se han publicado evaluaciones de sesgo ni de seguridad en la información disponible.
- Las métricas de rendimiento proceden de un único hardware (M5 Max) y pueden variar con el equipo, la longitud de contexto y los ajustes de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mjsxi/Inkling-2-Mini-MLX-4bit-Compact
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- MLX-Serve (repositorio): https://github.com/ddalcu/mlx-serve
- Script de conversión Inkling: https://github.com/ddalcu/mlx-serve/blob/v26.12.2/tests/convert_inkling2.py
