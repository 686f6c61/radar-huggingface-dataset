# AndrewThompson1233/maba-v1.5-exp-architecture

## Resumen
Maba v1.5-exp es una implementación de referencia en PyTorch de una arquitectura híbrida experimental desarrollada por AndrewThompson1233, publicada en Hugging Face bajo licencia MIT. No se trata de un modelo con pesos entrenados, sino de la especificación arquitectónica y el motor de cómputo de un transformer híbrido sub-cuadrático que combina recurrencia lineal (DGDA) al 75% con atención dispersa global (MABA-SA) al 25%, sobre un presupuesto de 101,28 millones de parámetros en su variante de referencia.

La relevancia del proyecto radica en su propuesta de eficiencia de memoria: mediante compresión MLA de baja dimensión, atención estrictamente NoPE, indexación por centroides guiada por delta y una ventana HCA de 64:1, el modelo declara un footprint de caché KV de 2,50 MB a 4k tokens, un 94% menos que una atención densa equivalente, y 2,50 MB a 1M de contexto frente a 2.560 MB de un baseline. El autor publica derivaciones de escalado de 100M a 30B parámetros y compara la arquitectura con Qwen 3.8, Qwen 3.8 Flash Next, Muse-30B, Gemma4 y MiniCPM5.

Es importante subrayar que el repositorio no contiene safetensors ni resultados de evaluación downstream; el propio autor indica que los pesos entrenados y las evaluaciones (ARC-Easy, HellaSwag, Story Cloze) se publicarán en un repositorio separado tras completar los entrenamientos. Por tanto, la ficha describe una arquitectura, no un modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida intercalada: 15 bloques DGDA (recurrencia lineal con compuertas desacopladas) + 5 bloques MABA-SA (MLA + atención dispersa Top-32 + HCA), con SwiGLU y RMSNorm |
| Parametros totales | 101.282.319 (101,28M) en la variante de referencia; derivaciones de escalado hasta 30B |
| Parametros activos | No aplica (no es MoE); núcleo de cómputo del 95,21% de los parámetros |
| Longitud de contexto | Hasta 1M tokens según las tablas de escalado de memoria; longitud de entrenamiento no disponible |
| Tipos de cuantizacion | No disponible (no se publican pesos) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | No disponible; el repositorio contiene implementación PyTorch de referencia, sin safetensors ni GGUF |

## Arquitectura y entrenamiento
La arquitectura intercala dos motores. El 75% de los bloques usa Decoupled Gated Delta Attention (DGDA): una recurrencia lineal con compuerta de borrado de clave independiente, compuerta de escritura de valor, decaimiento canal a canal mediante negative-softplus y prefill paralelo por chunks (C=16) resuelto con inversión de Neumann de orden 3 y mecanismo de fallback. El 25% restante usa MABA-SA, una atención global con compresión key-value MLA de rango d_c=128, posicionamiento estrictamente NoPE (sin embeddings posicionales), indexación por centroides guiada por delta con selección Top-32 de bloques y superposición de tres flujos de salida (ventana local, bloques dispersos Top-32 y HCA 64:1).

El diseño busca maximizar el cómputo dedicado al modelado de secuencia: los embeddings factorizados (32.768 → 128 → 640) limitan el coste de vocabulario al 4,30%, dejando el 95,21% de los parámetros en las capas de secuencia. Incluye cabeceras nativas de Multi-Token Prediction (k=2) para decodificación especulativa sin modelo borrador auxiliar. No se dispone de información sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron RLHF o DPO: el autor indica que el preentrenamiento está pendiente.

## Capacidades
- Generación de texto autoregresiva, según el pipeline declarado (text-generation).
- Razonamiento de secuencia larga por diseño, con estado recurrente O(1) y caché KV comprimida.
- Decodificación especulativa nativa mediante cabeceras MTP k=2, sin modelo acompañante.
- Prefill paralelo por chunks en los bloques DGDA (inversión de Neumann de orden 3).
- Atención dispersa dinámica con enrutado por centroides (Top-32 bloques) y ventana HCA 64:1.
- Soporte multilingüe: no disponible; la model card declara únicamente inglés.
- Tool calling, function calling, agentes y visión: no disponibles en la información proporcionada.

## Casos de uso
- Investigación en arquitecturas híbridas: el repositorio sirve como implementación de referencia para reproducir y auditar los mecanismos DGDA y MABA-SA antes de invertir en entrenamiento a escala.
- Prototipado de inferencia de contexto largo: las tablas de memoria permiten simular el coste de caché a 1k, 4k, 8k, 16k y 1M tokens para dimensionar infraestructura sin necesidad de pesos reales.
- Estudio de decodificación especulativa: las cabeceras MTP k=2 integradas permiten experimentar con verificación paralela de tokens frente a esquemas con modelo borrador separado.
- Benchmarking de kernels de recurrencia lineal: el prefill por chunks con inversión de Neumann es un objetivo concreto para comparar implementaciones de Triton o CUDA frente a la referencia PyTorch.
- Evaluación de atención dispersa: la indexación por centroides y la superposición de tres flujos se pueden aislar para medir su impacto en calidad y latencia sobre tareas de recuperación de contexto largo.
- Base para ablaciones académicas: la comparativa publicada frente a GQA, GDN estándar y QSA facilita diseñar experimentos controlados sobre variantes de compuerta y posicionamiento NoPE frente a RoPE.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, ARC-Easy, HellaSwag, Story Cloze) en la información disponible. El autor indica que las evaluaciones downstream se publicarán junto con los pesos entrenados.

Los únicos datos empíricos disponibles son de memoria de estado, no de calidad:

| Contexto | Caché Maba v1.5-exp | Caché Maba v1.1 / Qwen 3.8 | Atención densa | Reducción vs densa |
|---|---|---|---|---|
| 1k | 1,25 MB | 2,50 MB | 10,50 MB | -88,1% |
| 2k | 1,88 MB | 5,00 MB | 21,00 MB | -91,0% |
| 4k | 2,50 MB | 10,00 MB | 42,00 MB | -94,0% |
| 8k | 5,00 MB | 20,00 MB | 84,00 MB | -94,0% |
| 16k | 10,00 MB | 40,00 MB | 168,00 MB | no disponible en el extracto |
| 1M | 2,50 MB (memoria activa) | 2.560,00 MB | 10.752,00 MB (MiniCPM5) | -99,97% |

## Requisitos de hardware
- VRAM para inferencia: no disponible, al no existir pesos publicados. Para la variante de 101,28M parámetros, una estimación en FP16 rondaría los 0,2 GB de pesos más el estado recurrente (2,45 MB) y la caché KV (2,50 MB a 4k), pero es una estimación derivada, no un dato del autor.
- GPU recomendadas: no disponible. Por tamaño, la variante de 101M cabría en cualquier GPU consumer; las variantes de 7B y 30B requerirían GPUs de centro de datos (A100, H100) o consumer de gama alta con cuantización, sin cifras publicadas.
- Despliegue: la información solo menciona PyTorch y la librería transformers; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El repositorio remite a BENCHMARK_REPORT.md para benchmarks de escalado en tiempo de ejecución, pero no se incluyen cifras en el extracto.

## Comparativa con modelos similares

| Métrica | Maba v1.5-exp | Maba v1.1 | Qwen 3.8 | Qwen 3.8 Flash Next | MiniCPM5 |
|---|---|---|---|---|---|
| Presupuesto de parámetros | 101,28M | 101,18M | 101,15M | 101,13M | 100,40M |
| Motor de recurrencia (75%) | DGDA desacoplada | GDN-2 (compuerta atada) | GDN estándar | GDN estándar | 0% (atención pura) |
| Motor de atención (25%) | MABA-SA (MLA+Top32+HCA) | GQA 4:1 | GQA 4:1 | QSA dispersa | GQA 100% |
| Posicionamiento | NoPE estricto | RoPE | RoPE | RoPE | RoPE |
| Caché KV a 4k | 2,50 MB | 10,00 MB | 10,00 MB | 2,50 MB | 42,00 MB |
| Cabeceras especulativas | MTP k=2 | MTP k=2 | MTP k=2 | MTP k=2 | Ninguna |
| Licencia | MIT | no disponible | no disponible | no disponible | no disponible |
| Pesos publicados | No | No | No | No | No |

La comparativa procede de la tabla del propio autor y compara arquitecturas a igualdad de presupuesto de parámetros, no modelos entrenados con calidad verificada.

## Limitaciones y advertencias
- No hay pesos entrenados ni safetensors: el repositorio es una especificación arquitectónica y un motor PyTorch, no un modelo listo para producción.
- No existen evaluaciones de calidad publicadas; cualquier afirmación sobre rendimiento en tareas downstream carece de respaldo empírico en la información disponible.
- Las cifras de memoria y reducción de caché provienen del autor y no han sido verificadas de forma independiente.
- El soporte de idiomas declarado es únicamente inglés, lo que limita su uso en castellano sin un entrenamiento adicional.
- Los sesgos conocidos no están documentados; al no haber corpus de entrenamiento publicado, no se puede evaluar la composición de datos ni el riesgo de alucinación.
- La licencia MIT permite uso comercial del código, pero al no existir pesos, la aplicabilidad comercial es nula en el estado actual.
- La atención NoPE estricta y la indexación por centroides son decisiones de diseño con riesgo de degradación en tareas que dependen de posiciones relativas exactas; no hay ablaciones publicadas en el extracto.
- Las variantes de 7B y 30B son derivaciones de escalado, no artefactos disponibles.

## Enlaces
- Hugging Face: https://huggingface.co/AndrewThompson1233/maba-v1.5-exp-architecture
- Repositorio de la arquitectura de producción (Maba v2): https://github.com/AndrewThompson1233/maba-v2-architecture
- SCALING.md (derivaciones de 100M a 30B y auditorías): referenciado en la model card
- BENCHMARK_REPORT.md (verificación empírica y escalado en tiempo de ejecución): referenciado en la model card
- MABA_SPARSE_SPEC_AND_ROADMAP.md (derivaciones matemáticas y pseudocódigo): referenciado en la model card
