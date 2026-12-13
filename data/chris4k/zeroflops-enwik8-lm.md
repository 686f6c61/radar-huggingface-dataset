# Chris4K/zeroflops-enwik8-lm

## Resumen

ZeroFLops enwik8 es una familia de checkpoints de investigación publicada por el autor independiente Chris4K dentro del proyecto ZeroFLops, orientada al modelado de lenguaje a nivel de carácter sobre el corpus enwik8. No es un modelo generativo de uso general, sino una línea experimental que combina un transformer residual denso (86,3 M de parámetros en la variante `e8b_cache`) con una tabla de conteo entera de 81.785.402 entradas que actúa como memoria documental y se inyecta como dimensiones adicionales de entrada al transformer.

La propuesta técnica central es el uso de cinco "expertos" de conteo (n-gramas de 2 bytes, n-gramas de longitud media, n-gramas largos de 8/12/16 bytes, palabras en minúsculas y caché de bytes del documento actual) cuyas distribuciones de predicción y contadores de evidencia se concatenan al embedding del token: 256 valores de logit por experto más 23 estadísticas, es decir, 1.303 dimensiones extra. El transformer aprende cuánto confiar en cada experto. El autor advierte explícitamente que los checkpoints publicados no son modelos de cero FLOPs en sentido global: solo el lado de la consulta a la tabla es de conteo entero, mientras que la inferencia sigue ejecutando un transformer en coma flotante.

El repositorio, de 7,0 GB, incluye además un benchmark sintético de dos saltos (two-hop) y un "mundo think" con cadenas de razonamiento h1-h4 sobre un libro sintético. Es relevante ahora como material de estudio sobre memorias de conteo híbridas y evaluación dinámica, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer residual denso con tabla de conteo entera como característica de entrada (hard-residual LM) |
| Parametros totales | 86,3 M (variante `e8b_cache`); 27,2 M (gold, silver, r17 base); 37,7 M (platinum); 52,4 M (r17 wide25) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (checkpoints gold/silver); no disponible para el resto |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre enwik8, corpus de Wikipedia en inglés a nivel de byte) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (checkpoints), tablas y librerías en `.pt`, datos auxiliares en `.txt` y `.json` |

## Arquitectura y entrenamiento

El modelo es un transformer residual denso que opera a nivel de byte/carácter. La innovación es la "hard table": una tabla de conteo entera sobre contextos de bytes, palabras y el documento en curso, con 81.785.402 entradas, construida por conteo y no por aritmética en coma flotante. Los cinco expertos (`ngram_o2`, `ngram`, `ngram_long`, `word`, `cache`) aportan cada uno 256 logits más 23 estadísticas agregadas, que se concatenan al embedding del token como 1.303 dimensiones adicionales. El transformer aprende a ponderar la evidencia de cada experto.

Los checkpoints principales de la línea gold/silver usan 8 capas, dimensión 512 y contexto 512, con 800.000 pasos de entrenamiento (gold, val 1,0347) y 400.000 pasos (silver, val 1,0489). La ablación r17 (60.000 pasos, semilla 0) compara base (27,2 M, val 1,0762), wide MLP 2.5 (52,4 M, val 1,0552) y la receta "platinum" (37,7 M, val 1,0534), que combina MLP ancho 1,6, annealing de intención, artículos relacionados y canal de edad. El autor no documenta en la model card el número de tokens de entrenamiento ni si hubo RLHF/DPO; se trata de entrenamiento supervisado de modelado de lenguaje.

## Capacidades

- Modelado de lenguaje a nivel de carácter/byte sobre enwik8: predicción del siguiente byte.
- Predicción asistida por memoria de conteo documental (experto `cache`), útil para coherencia intra-documento.
- Benchmark sintético two-hop: responder consultas que requieren dos saltos (persona → ciudad → país) apoyándose en una memoria externa.
- "Mundo think": cadenas de razonamiento h1-h4 sobre un libro sintético, con variantes de redirección y edición.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso de propósito general.
- Capacidades multilingües: no disponibles; el corpus es enwik8 (inglés).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación sobre memorias de conteo híbridas: cargar los checkpoints y comparar la contribución de cada experto (n-gramas, palabras, caché) al desactivar dimensiones de la tabla, para estudiar cómo el transformer pondera evidencia discreta frente a parámetros.
- Reproducción de experimentos de modelado de carácter en enwik8: la línea gold/silver permite replicar la curva de validación (1,0347 frente a 1,0489) con checkpoints de 109 MB y contexto 512.
- Estudio de compresión y predicción de bytes: el modelo sirve como referencia para medir bits por byte en corpus tipo Wikipedia y comparar con n-gramas puros.
- Evaluación de benchmarks sintéticos controlados: el conjunto two-hop (12.000 personas, 600 ciudades, 60 países, corpus deterministas con `twohop.py make --seed 0`) permite aislar el efecto de la memoria externa en tareas de dos saltos.
- Análisis de razonamiento encadenado sintético: el "mundo think" con cadenas h1-h4 sobre un libro sintético facilita estudiar cómo la profundidad de la cadena afecta a la precisión.
- Docencia y divulgación: checkpoints pequeños (14-209 MB) que caben en cualquier GPU consumer y permiten demostrar en clase la diferencia entre memoria de conteo y parámetros aprendidos.
- Ablaciones de arquitectura: la serie r17 (base, wide25, plat) permite reproducir el efecto de MLP ancho, annealing y artículos relacionados con 60.000 pasos.

## Benchmarks y rendimiento

Los únicos datos publicados son las pérdidas de validación (entropía cruzada en bits por byte) de los checkpoints en enwik8 y en el benchmark two-hop:

| Modelo | Parametros | Val loss |
|---|---|---|
| `enwik8_gold_best.pt` | 27,2 M | 1,0347 |
| `enwik8_silver_best.pt` | 27,2 M | 1,0489 |
| `r17_base_s0_best.pt` | 27,2 M | 1,0762 |
| `r17_wide25_s0_best.pt` | 52,4 M | 1,0552 |
| `r17_plat_s0_best.pt` | 37,7 M | 1,0534 |
| `twohop/th2_alone_s0_best.pt` | no disponible | 0,4062 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar de LLM en la información disponible.

## Requisitos de hardware

- VRAM estimada: los checkpoints de 109-209 MB caben holgadamente en cualquier GPU consumer (menos de 2 GB con overhead). El checkpoint `e8b_cache` de 86,3 M de parámetros requiere aproximadamente 0,4 GB en fp32 solo para pesos.
- La tabla hard (`enwik8_gold_table_ab_w6lm1_hard.pt`) ocupa 3,96 GB en disco y debe cargarse en memoria; con la librería de artículos relacionados (90 MB) el consumo conjunto ronda los 4-5 GB de RAM/VRAM.
- GPU recomendadas: cualquier GPU con 8 GB o más (RTX 3060, RTX 4090, A100, H100). Para la tabla completa conviene disponer de al menos 8 GB de VRAM o cargar la tabla en CPU.
- Cabe en GPU consumer: sí, en todas las RTX de 8 GB o más.
- Opciones de despliegue: el autor remite al repositorio GitHub `Ckal/ZeroFLops-paper`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que los pesos son checkpoints PyTorch `.pt` con código propio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZeroFLops enwik8 (este) | 27,2-86,3 M | 512 | Modelado de carácter en enwik8 | MIT | Hugging Face, 0 descargas |
| Transformer carácter enwik8 estándar | ~40-100 M | 512-1024 | Modelado de carácter en enwik8 | variable | Papers y repos académicos |
| mamba/SSM carácter enwik8 | variable | variable | Modelado de carácter | variable | Repos académicos |
| Modelos n-grama puros (KenLM, etc.) | 0 (conteo) | variable | Predicción de siguiente token | variable | Ampliamente disponible |

No se dispone de comparaciones publicadas con alternativas concretas en la información proporcionada; la comparativa anterior es orientativa por categoría y no debe interpretarse como resultados medidos.

## Limitaciones y advertencias

- El autor advierte que los checkpoints publicados no son modelos de cero FLOPs: ejecutan un transformer completo en coma flotante; solo la consulta a la tabla es de conteo entero.
- Entrenado exclusivamente sobre enwik8 (Wikipedia en inglés a nivel de byte); no hay evidencia de capacidades multilingües ni de generalización fuera de ese dominio.
- Contexto limitado a 512 tokens en los checkpoints gold/silver; insuficiente para tareas de contexto largo.
- Riesgo de alucinación: al ser un modelo de carácter sobre un corpus cerrado, las predicciones fuera de distribución pueden ser incoherentes.
- Sesgos: no documentados por el autor; el corpus enwik8 hereda los sesgos de la Wikipedia en inglés de su fecha de recopilación.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo no está diseñado ni validado para producción.
- Dependencia de rutas: `enwik8_gold_best.pt` espera la tabla en `ab_w6lm1_hard.pt` en el mismo directorio; hay que renombrar o repuntar `ck["hard_path"]`.
- Repositorio con 0 descargas y 1 like: sin validación comunitaria ni mantenimiento demostrado.
- Los benchmarks two-hop y think son sintéticos y deterministas; sus resultados no extrapolan a tareas reales.
- No hay información sobre cuantización, por lo que el despliegue en entornos de bajos recursos requiere trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Chris4K/zeroflops-enwik8-lm
- Repositorio GitHub del proyecto: https://github.com/Ckal/ZeroFLops-paper
- No se han encontrado papers, blogs, demos ni otros enlaces en la información disponible.
