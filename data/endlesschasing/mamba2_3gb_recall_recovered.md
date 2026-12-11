# EndlessChasing/Mamba2_3GB_ReCall_Recovered

## Resumen

Mamba2_3GB_ReCall_Recovered es una versión comprimida y readaptada del modelo base NVIDIA Mamba-2 8B (nvidia/mamba2-8b-3t-4k), publicada por el autor independiente EndlessChasing como prerrequisito de investigación. No es un checkpoint estándar de Transformers: requiere un cargador propio y se distribuye como un paquete de ficheros que replica el release v0.2.0-resurface del repositorio GitHub del autor. El modelo conserva la arquitectura Mamba-2 pura (56 bloques, anchura 4096, ocho grupos SSM, vocabulario de 256K, embedding y cabeza no atados) con 8.236.999.680 parámetros base más 1.154.104 parámetros de adaptador.

La propuesta central es doble: reducir el almacenamiento de pesos a unos 3,14 GB mediante cuantización rotada E8P12 (2,5 bits por valor nominal en 112 proyecciones de entrada/salida) y añadir un adaptador de recall asociativo inspirado en Resurface, situado después del producto nativo D*x y antes de la RMSNorm agrupada con compuerta. El adaptador mejora de forma notable la recuperación de enlaces numéricos sintéticos (de 91/384 a 340/384 en la prueba CONFIRM) con un coste mínimo en perplejidad.

Es relevante ahora porque explora una vía poco habitual: compresión agresiva de un modelo de estado (SSM) manteniendo calidad de lenguaje y añadiendo capacidad de recall sin estado recurrente extra. No obstante, es un modelo base en inglés, sin ajuste por instrucciones, con licencia mixta y sin soporte de inferencia estándar, orientado a experimentación más que a producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mamba-2 pura (SSM), 56 bloques, anchura 4096, 8 grupos SSM |
| Parámetros totales | 8.236.999.680 base + 1.154.104 adaptador |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo base entrenado a 4K según el identificador del base) |
| Tipos de cuantización | E8P12 rotado con residual de eje con signo (2,5 bits/valor nominal) en 112 proyecciones; embedding/cabeza W4/W5 con escalas FP16; 393 tensores base en FP16 readaptado; adaptador FP16 |
| Idiomas soportados | inglés (etiqueta `en`) |
| Licencia | mixta de modelo y software (`mixed-model-and-software-licenses`), fichero LICENSES.md |
| Formato de pesos | contenedor E8HUF001 con miembros crudos, sin compresión Huffman adicional; requiere cargador propio, no `from_pretrained` |
| Tamaño de datos almacenados | 3.141.468.439 bytes (3,141 GB) base + adaptador; bundle GitHub original 3.165.987.804 bytes |
| Vocabulario | 256K, embedding y cabeza no atados |
| Estado recurrente (batch 1) | 122.028.032 bytes (116,375 MiB) de caché recurrente/convolucional |

## Arquitectura y entrenamiento

El modelo mantiene íntegra la arquitectura Mamba-2 del base de NVIDIA, un modelo de espacio de estados con 56 bloques y ocho grupos SSM, sin componentes de atención transformer. La compresión se aplica sobre 112 proyecciones de entrada/salida mediante una representación E8P12 rotada con residual de eje con signo (20 bits de índice por cada 8 valores, 2,5 bits por valor nominal), mientras que el embedding y la cabeza de salida usan cuantización de grupo de 128 con W4/W5 y escalas FP16. Los 393 tensores base restantes se conservan en FP16 readaptado y los 224 tensores del adaptador en FP16.

El adaptador es un readout suave con compuerta entre cabezas, presente en las 56 capas, que actúa después del producto nativo D*x y antes de la RMSNorm agrupada con compuerta. Se entrenó durante 1536 actualizaciones sobre enlaces numéricos sintéticos combinados con entropía cruzada y KL sobre prosa, usando como profesor el base comprimido congelado, más regularización de cierre de compuerta. Los 507 tensores base permanecieron sin cambios durante el entrenamiento del adaptador. El autor lo describe como una variante inspirada en Resurface posterior a D, no como un port exacto del método original. No se aplicó RLHF ni DPO; el dataset declarado es Salesforce/wikitext.

## Capacidades

- Generación de texto en inglés como modelo base, sin ajuste por instrucciones.
- Modelado de lenguaje y cálculo de perplejidad sobre corpus de prosa.
- Recall asociativo de enlaces numéricos sintéticos, reforzado por el adaptador Resurface (88,54% en CONFIRM frente a 23,70% del base comprimido).
- Procesamiento secuencial eficiente propio de SSM, con estado recurrente constante (unos 116 MiB por secuencia en batch 1).
- No dispone de tool calling ni function calling documentados.
- No dispone de soporte de agentes ni razonamiento multi-paso documentado.
- Capacidades multilingües limitadas al inglés.
- Sin modo thinking, visión ni audio.

## Casos de uso

- Investigación sobre compresión de modelos SSM: sirve para estudiar cómo afecta la cuantización E8P12 a la perplejidad y a tareas de recuperación, comparando el base comprimido con y sin adaptador sobre WikiText-2.
- Estudio de recall asociativo en arquitecturas de estado: el adaptador permite medir la mejora en vinculación numérica (64,84 puntos porcentuales en CONFIRM) sin añadir estado recurrente, útil para experimentos de memoria en SSM.
- Evaluación de perplejidad en dominios de prosa: con 7,50 de PPL en el test de WikiText-2, es adecuado como referencia de calidad de lenguaje tras compresión agresiva.
- Reproducción de resultados académicos: el bundle incluye tokenizer, software, licencias e informes, lo que facilita replicar las evaluaciones publicadas en Python 3.10+ con PyTorch y compilador C++17.
- Prototipado de cargadores y formatos de pesos: el contenedor E8HUF001 y el cargador de referencia sirven para desarrollar herramientas de restauración y verificación de checkpoints no estándar.
- Benchmarking de eficiencia de memoria: el estado recurrente constante permite experimentar con secuencias largas en entornos con GPU de gran capacidad (el smoke test usó 22,06 GB en una RTX PRO 6000 de 96 GB), comparando con transformers de atención.

## Benchmarks y rendimiento

| Evaluación | Configuración | Resultado |
|---|---|---|
| WikiText-2 test PPL (147 ventanas, 300.963 tokens) | Base comprimido, Resurface off | 7,53418476 |
| WikiText-2 test PPL | Base congelado, Resurface on | 7,50295894 |
| WikiText-2 validation PPL (130 ventanas, 264.764 objetivos) | Pesos NVIDIA originales en FP16 | 7,334175947 |
| WikiText-2 validation PPL | Base comprimido | 7,622396588 |
| WikiText-2 validation PPL | Base con adaptador | 7,593163114 |
| CONFIRM recall (384 prompts normales) | Base comprimido | 91/384 (23,6979%) |
| CONFIRM recall | Base con adaptador | 340/384 (88,5417%) |
| CONFIRM falsos positivos con objetivo eliminado | Base comprimido y con adaptador | 0/384 en ambos |
| DEV recall histórico | Original FP16 | 167/384 |
| DEV recall histórico | Candidato entrenado | 346/384 |

El adaptador mejora la PPL del base comprimido un 0,383521%, pero el candidato sigue un 3,531237% por encima del FP16 original. La ganancia en CONFIRM es de 64,84375 puntos porcentuales, con 251 mejoras y 2 pérdidas. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- El cargador de referencia expande los pesos a FP16, por lo que los 3 GB almacenados no equivalen a VRAM: el smoke test de generación alcanzó un pico de 22,064 GB de memoria GPU asignada en una RTX PRO 6000 de 96 GB.
- No es un mínimo de VRAM probado; se desconoce el umbral real de funcionamiento en GPUs más pequeñas.
- No existe kernel GPU que mantenga los pesos comprimidos residentes, ni despliegue demostrado en ASIC o hardware neuromórfico.
- GPU recomendadas: no disponibles de forma oficial; por el pico medido, se necesita al menos una GPU de clase profesional con más de 22 GB, como A100 40/80 GB, H100 o RTX PRO 6000.
- No cabe en GPUs de consumo de 24 GB con el cargador de referencia, dado el pico de 22 GB más margen de trabajo.
- Opciones de despliegue: no compatibles vLLM, llama.cpp, Ollama ni TGI; requiere el cargador propio del release y el runtime público de Mamba en Linux con CUDA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mamba2_3GB_ReCall_Recovered | 8,24B base + 1,15M adaptador | no disponible (base 4K) | WikiText-2 test PPL 7,50; CONFIRM 88,54% | mixta modelo/software | Hugging Face + GitHub, cargador propio |
| nvidia/mamba2-8b-3t-4k | 8B | 4K | WikiText-2 validation PPL 7,334 (FP16) | no disponible en la información | Hugging Face, Transformers |
| Base comprimido sin adaptador (mismo repo, Resurface off) | 8,24B | no disponible | WikiText-2 test PPL 7,534; CONFIRM 23,70% | mixta modelo/software | mismo bundle |

No se dispone de datos de otros modelos comparables de la misma categoría (SSM de 8B) en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no un asistente ajustado por instrucciones; no debe usarse directamente en tareas conversacionales sin adaptación.
- Solo soporta inglés según la etiqueta de idioma; no hay datos de otros idiomas.
- La evaluación de perplejidad usó el conjunto de validación de WikiText-2, que informó el desarrollo y no es un test limpio; los resultados de CONFIRM y PPL provienen de datos distintos y no forman un par nuevo.
- El recall se mide con plantillas sintéticas compartidas; no se reclama paridad en tareas generales, plantillas no vistas ni contextos más largos.
- La determinismo bit a bit entre procesos sigue sin resolverse; un primer run DEV falló la igualdad de salida entre procesos y el fallo se conserva documentado.
- El modelo no es un checkpoint estándar de Transformers y no soporta inferencia con las herramientas habituales, lo que limita su adopción en producción.
- Licencia mixta de modelo y software: es necesario revisar LICENSES.md antes de cualquier uso comercial.
- Riesgo de alucinación inherente a un modelo base sin alineación; no se han publicado evaluaciones de sesgo.
- El tamaño de 3 GB se refiere a datos almacenados, no a memoria GPU; el cargador expande a FP16 y el pico medido supera los 22 GB.
- No hay kernel de inferencia con pesos comprimidos residentes, ni despliegue en hardware especializado.

## Enlaces

- Hugging Face: https://huggingface.co/EndlessChasing/Mamba2_3GB_ReCall_Recovered
- Modelo base: https://huggingface.co/nvidia/mamba2-8b-3t-4k
- Release GitHub v0.2.0-resurface: https://github.com/EndlessChasing/mamba2-8b-e8w5/releases/tag/v0.2.0-resurface
- Repositorio GitHub: https://github.com/EndlessChasing/mamba2-8b-e8w5
- Comparación del release fijo: https://github.com/EndlessChasing/mamba2-8b-e8w5/blob/main/evaluation/wt2_test_v1/comparison.json
- Auditoría independiente: https://github.com/EndlessChasing/mamba2-8b-e8w5/blob/main/evaluation/wt2_test_v1/cpu_audit_v1.json
- Protocolo de entrenamiento: https://github.com/EndlessChasing/mamba2-8b-e8w5/blob/v0.2.0-resurface/docs/RESURFACE_READAPTED_TRAINING_PROTOCOL.md
- Resultados completos: https://github.com/EndlessChasing/mamba2-8b-e8w5/blob/v0.2.0-resurface/docs/RESURFACE_READAPTED_RESULTS.md
- Licencias: https://huggingface.co/EndlessChasing/Mamba2_3GB_ReCall_Recovered/blob/main/LICENSES.md
- Dataset: https://huggingface.co/datasets/Salesforce/wikitext
