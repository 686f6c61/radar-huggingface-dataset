# EthicalSecurity-Agency-ceo/Supra2.7-Nano

## Resumen

Supra2.7-Nano es un modelo de lenguaje base de 498.512 parámetros (aproximadamente 0,5 millones) desarrollado por EthicalSecurity-Agency-ceo y entrenado desde cero con una arquitectura híbrida 7:1 que combina 7 capas SSM Mamba-3 con 1 capa de atención Qwen3. Utiliza un tokenizador a nivel de byte con un vocabulario de 264 entradas y fue entrenado sobre 4.000 millones de tokens en formato byte (equivalente aproximado a 1.000 millones de tokens BPE) durante una única época.

El modelo está pensado como plataforma de experimentación a pequeña escala para investigar mezclas de datos y arquitecturas híbridas SSM-atención, no como un asistente utilizable en producción. Su relevancia radica en que demuestra que un modelo de 0,5M de parámetros entrenado en unas 2 horas en una única RTX 5060 Ti puede superar a su predecesor Supra2-Nano (0,8M) en varios benchmarks, incluyendo HellaSwag, ARC-Challenge, BLiMP y WikiText-2, con una perplejidad por palabra casi la mitad.

La ventana de contexto entrenada es de 2.048 tokens y la licencia es Apache 2.0, lo que permite uso comercial y modificación sin restricciones significativas, aunque la utilidad práctica del modelo es muy limitada por su tamaño.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida 7:1 (7 capas Mamba-3 SSM + 1 capa de atención Qwen3 SDPA), 8 capas en total, atención en el índice de capa 6 |
| Parametros totales | 498.512 (~0,5M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (entrenada) |
| Tipos de cuantizacion | No disponible (pesos en bfloat16; al ser un modelo de 0,5M cabe en cualquier formato) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code=True`) |

Detalles adicionales: tamaño oculto de 72, tamaño intermedio de 152 con SwiGLU, 4 cabezas de atención/SSM con dimensión de cabeza 18 y dimensión de estado 16, tokenizador byte-level con vocabulario de 264 y embeddings atados (*tied embeddings*), precisión bfloat16.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida poco habitual que intercala 7 capas de Space State Model Mamba-3 con una única capa de atención Qwen3 basada en SDPA, situada en el índice de capa 6. Esta proporción 7:1 busca aprovechar la eficiencia de los SSM en secuencias largas manteniendo una capa de atención para capturar dependencias globales. Con 8 capas, tamaño oculto de 72 y 4 cabezas de dimensión 18, el modelo es extremadamente compacto; el tokenizador a nivel de byte con vocabulario de 264 permite evitar el sesgo de vocabularios BPE grandes y trabajar directamente sobre bytes.

El entrenamiento se realizó desde cero en una única época sobre 4.000 millones de tokens byte (aproximadamente 1.000 millones de tokens BPE equivalentes), con una mezcla de datos compuesta por un 40% de `maveriq/fineweb-edu-top1pct-score`, un 30% de `AxiomicLabs/DCLM-X` y un 30% de `openbmb/UltraX-Preview` (subconjunto `UltraX-Ultra-FineWeb`). Se ejecutaron 61.035 pasos con tamaño de batch 32 y tasa de aprendizaje 4e-3 en una NVIDIA GeForce RTX 5060 Ti de 16 GB durante aproximadamente 2 horas. La pérdida de evaluación final fue de 1,0498 y la perplejidad de 2,86. No se aplicó RLHF, DPO ni ajuste por instrucciones; es un modelo base puro.

## Capacidades

- Generación de texto autoregresiva a nivel de byte en inglés.
- Capacidad de modelado de lenguaje y continuación de texto; no está ajustado por instrucciones.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés, según la model card.
- Sin modo de razonamiento (*thinking*), visión, audio ni otras modalidades.
- Arquitectura híbrida SSM-atención que permite experimentar con mezclas de capas y comparar con transformers puros.
- Tokenizador byte-level que evita problemas de vocabulario fuera de dominio y facilita experimentos con texto arbitrario.

## Casos de uso

- Investigación en arquitecturas híbridas SSM-atención: el modelo sirve como banco de pruebas para estudiar cómo afecta la proporción de capas Mamba-3 frente a atención en modelos muy pequeños, con coste de entrenamiento de unas 2 horas en una GPU de consumo.
- Experimentos de mezclas de datos a pequeña escala: permite comparar el efecto de distintas proporciones de FineWeb-Edu, DCLM-X y UltraX en un modelo de 0,5M, sirviendo como proxy rápido antes de escalar a modelos mayores.
- Validación de pipelines de entrenamiento desde cero: útil para verificar código de entrenamiento, tokenizador byte-level y evaluación con `lm-eval` en un entorno de bajo coste.
- Benchmarking de eficiencia de SSM frente a atención en contextos de 2.048 tokens: permite medir latencia y consumo de memoria de Mamba-3 en una GPU de consumo.
- Docencia y divulgación: modelo lo suficientemente pequeño para inspeccionar pesos y activaciones en un portátil, útil para explicar conceptos de SSM, atención y tokenización byte-level.
- Evaluación comparativa de perplejidad en WikiText-2 y BLiMP: referencia reproducible para validar implementaciones de evaluación lingüística en modelos minúsculos.

## Benchmarks y rendimiento

Evaluación zero-shot con `lm-eval` (`dtype=bfloat16`, `max_length=2048`); se usa `acc_norm` para ARC-Easy, ARC-Challenge, PIQA y HellaSwag.

| Benchmark | Métrica | Supra2.7-Nano (0,5M) | Supra2-Nano (0,8M) |
|---|---|---:|---:|
| ARC-Easy | `acc_norm` | 0,3064 | 0,3102 |
| ARC-Challenge | `acc_norm` | 0,2261 | 0,2048 |
| PIQA | `acc_norm` | 0,5305 | 0,5348 |
| HellaSwag | `acc_norm` | 0,2931 | 0,2688 |
| Media de los 4 benchmarks | media | 0,3390 | 0,3297 |
| BLiMP | `acc` | 0,6324 | 0,6313 |
| WikiText-2 | `bits_per_byte` (menor es mejor) | 1,6682 | 1,8498 |
| WikiText-2 | `byte_perplexity` (menor es mejor) | 3,1781 | 3,6045 |
| WikiText-2 | `word_perplexity` (menor es mejor) | 484,55 | 949,99 |

A pesar de tener un 38% menos de parámetros, Supra2.7-Nano supera a Supra2-Nano en HellaSwag, ARC-Challenge, BLiMP, WikiText-2 (casi la mitad de perplejidad por palabra) y la media de los cuatro benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en bfloat16 (0,5M de parámetros más estados de SSM y caché de contexto de 2.048 tokens); cabe holgadamente en cualquier GPU, iGPU o incluso CPU.
- GPU recomendadas: cualquier GPU moderna sirve; el entrenamiento se realizó en una NVIDIA GeForce RTX 5060 Ti de 16 GB, pero la inferencia funciona en GPUs de gama baja como GTX 1650 o RTX 3050, y también en CPU.
- Cabe en GPU de consumo: sí, en todas las GPU de consumo actuales y en la mayoría de sistemas embebidos.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el código personalizado de Mamba-3 híbrido); no se menciona soporte en llama.cpp, Ollama, vLLM ni TGI en la información disponible, y la arquitectura personalizada probablemente requiera conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, la latencia por token debería ser de microsegundos a milisegundos en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento / notas |
|---|---:|---:|---|---|
| Supra2.7-Nano | 0,5M | 2.048 | Apache 2.0 | Media 4 benchmarks 0,3390; WikiText-2 word PPL 484,55 |
| Supra2-Nano | 0,8M | No disponible | No disponible (mismo autor) | Media 4 benchmarks 0,3297; WikiText-2 word PPL 949,99 |
| Modelos SLM de referencia (p. ej. TinyStories, Pythia-70M) | 70M o menos | Variable | Variable | No disponibles en la información proporcionada para comparación directa |

La única comparativa publicada es con Supra2-Nano del mismo autor, que Supra2.7-Nano supera en media de benchmarks y perplejidad con menos parámetros. No hay datos disponibles para comparar con modelos SLM de terceros.

## Limitaciones y advertencias

- Con 0,5M de parámetros, el modelo no es utilizable para generación de texto fiable ni para responder preguntas factuales; la propia model card lo advierte explícitamente.
- No está ajustado por instrucciones; no debe usarse como asistente conversacional ni en aplicaciones de cara al usuario.
- Solo soporta inglés; no hay capacidades multilingües.
- Riesgo alto de alucinación y de incoherencia gramatical en textos largos.
- Sesgos conocidos: no documentados específicamente, pero los datasets de origen (FineWeb-Edu, DCLM-X, UltraX) pueden introducir sesgos de dominio web y educativo.
- Ventana de contexto limitada a 2.048 tokens; no admite conversaciones largas ni documentos extensos.
- La carga requiere `trust_remote_code=True` por el código personalizado de Mamba-3; conviene auditar el código antes de ejecutarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo hace inviable su uso en producción real.
- No hay soporte documentado en runtimes de inferencia habituales (llama.cpp, Ollama, vLLM), lo que limita su despliegue fuera de transformers.

## Enlaces

- Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/Supra2.7-Nano
- Datasets citados:
  - https://huggingface.co/datasets/maveriq/fineweb-edu-top1pct-score
  - https://huggingface.co/datasets/AxiomicLabs/DCLM-X
  - https://huggingface.co/datasets/openbmb/UltraX-Preview
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
