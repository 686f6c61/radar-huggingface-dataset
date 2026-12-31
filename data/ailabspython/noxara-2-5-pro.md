# AiLabsPython/Noxara-2.5-Pro

## Resumen

Noxara 2.5 Pro es un modelo experimental publicado por AiLabsPython que parte del backbone Qwen/Qwen2.5-3B-Instruct (Apache-2.0, 36 capas únicas) y lo envuelve en una arquitectura de transformer con bucle ("looped transformer") y "mixture-of-depth": 100 bloques iterados, cada uno con 13 slots de experto con pesos compartidos (weight-tied) que se ejecutan en cada token. El resultado lógico es de 100.511.461.376 parámetros activos por token (1300 slots de capa), aunque los parámetros únicos almacenados en disco son 3.086.143.488 (unos 5,8 GB en BF16).

La propuesta es relevante como demostración de contabilidad de parámetros y de ejecución recursiva de capas: todos los slots son copias con pesos compartidos de las 36 capas base, por lo que el modelo no requiere 200 GB de almacenamiento, sino que reutiliza los mismos tensores en cada iteración. El ajuste se realizó con un adaptador LoRA (r=16, α=32, capas 32-35) más 100 puertas residuales aprendidas (100 × 2048), entrenadas sobre un subconjunto de `databricks/databricks-dolly-15k` (384 ejemplos de entrenamiento, 64 de evaluación, ≤128 tokens).

El modelo tiene un interés limitado para producción: el entrenamiento es muy corto (100 pasos), el conjunto de datos es pequeño y el repositorio no publica benchmarks estándar. Su valor es principalmente pedagógico y de investigación sobre transformers con bucle, no como alternativa a modelos de 100B reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con mixture-of-depth sobre Qwen2.5-3B-Instruct; 100 bloques iterados × 13 slots de experto weight-tied |
| Parametros totales | 100.511.461.376 lógicos (slots ejecutados por token); 3.086.143.488 únicos en disco |
| Parametros activos | 100.511.461.376 (todos los slots activos en cada token; no es un MoE disperso) |
| Longitud de contexto | No disponible (el backbone Qwen2.5-3B-Instruct soporta hasta 32.768 tokens, pero la model card no lo especifica para Noxara) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en BF16) |
| Idiomas soportados | No disponible (el backbone Qwen2.5 soporta múltiples idiomas, pero no se declara en la ficha) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (base en BF16) + `loop_gates.pt` (PyTorch) + `adapter.safetensors` (LoRA) |

## Arquitectura y entrenamiento

La arquitectura ejecuta `x = embed(ids)` y, a continuación, un bucle de 100 bloques en el que cada bloque calcula la media de 13 slots de experto (`mean_{e=0..12} Expert(b, e)(x)`) y aplica una puerta residual aprendida por bloque (`x = x + g_b * (out - x)`, con `g_b ∈ R^2048`). Cada slot de experto es una copia con pesos compartidos de la capa base `b % 36` del backbone Qwen2.5-3B-Instruct. La cabeza de salida (`lm_head`) está atada al embedding (`embed.T`), con vocabulario de 151.936 tokens. Dimensiones internas: hidden 2048, 16 cabezas, 2 cabezas KV, MLP 11008; 77.076.992 parámetros por capa.

El entrenamiento se limitó a un adaptador LoRA (3.325.952 parámetros, r=16, α=32, capas 32-35) y a las 100 puertas residuales (204.800 parámetros), con AdamW, lr de LoRA 1e-4→5e-5, lr de puertas 2e-3, warmup y cosine. Se ejecutaron 100 pasos (80 + 20 de reanudación) con batch 2 sobre 384 ejemplos de entrenamiento y 64 de evaluación de `databricks/databricks-dolly-15k` en formato chat y ≤128 tokens. La pérdida de evaluación bajó de 2,8197 a 1,8118 (−1,0079), con 1,7481 en el paso 80. Las 100 puertas quedaron abiertas: las puertas base rondan 1,00 y los bloques extra tienen media 0,013 y máximo 0,072, lo que indica que los bloques adicionales contribuyen poco.

Como innovación técnica, el modelo explota que la media de 13 slots weight-tied equivale a una sola aplicación de capa, de modo que el entrenamiento ejecuta un grafo matemáticamente idéntico de 100 capas (13 veces más barato) mientras la inferencia puede ejecutar los 1300 slots. La verificación reporta `max_abs_logit_diff = 0.0` (logits bit-idénticos) entre la ruta completa de 1300 slots y la ruta abreviada weight-tied, y una diferencia máxima de 0,048 respecto a Qwen2.5-3B-Instruct con puertas inicializadas.

## Capacidades

- Generación de texto en formato chat heredada del backbone Qwen2.5-3B-Instruct.
- Razonamiento básico y respuesta a instrucciones, limitado por el entrenamiento (100 pasos sobre 384 ejemplos).
- Capacidad multilingüe heredada del backbone (no declarada explícitamente en la ficha).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento con etiquetas think.
- No se documentan capacidades de visión ni audio.
- Verificación de paridad de logits frente al backbone y ejecución completa de 1300 slots con logits bit-idénticos.

## Casos de uso

- Investigación sobre transformers con bucle y mixture-of-depth: el repositorio incluye `noxara_2_5_pro.py` con las rutas `--accounting`, `--verify-parity` y `--verify-full` para reproducir la contabilidad de parámetros y la equivalencia de logits, útil como banco de pruebas académico.
- Estudio de contabilidad de parámetros en modelos weight-tied: permite ilustrar la diferencia entre parámetros lógicos (100,51B ejecutados por token) y parámetros únicos almacenados (3,09B), un concepto relevante para diseñar arquitecturas eficientes en memoria.
- Experimentos de destilación o ajuste con LoRA sobre backbones pequeños: el pipeline de entrenamiento (`train_noxara_2_5_pro.py`, con gradient checkpointing y reanudación) sirve como plantilla para añadir puertas residuales y adaptadores a modelos de 3B.
- Docencia y divulgación: los showcases interactivos (Solar System y Milky Way en Three.js) y los registros de verificación permiten explicar de forma tangible cómo un modelo con pesos compartidos puede simular una red profunda.
- Pruebas de latencia y throughput de rutas recursivas: la ficha reporta 9,0 s por prompt con 5 núcleos de CPU en BF16 (12,2 s con E/S) frente a 0,63 s con la ruta abreviada, datos útiles para evaluar el coste de ejecutar 1300 slots.
- Evaluación de la contribución de bloques adicionales: las puertas aprendidas (media 0,013 en bloques extra) permiten analizar si la profundidad añadida aporta señal, un caso de estudio para técnicas de pruning de profundidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento reportados son internos: pérdida de evaluación de 2,8197 a 1,8118 tras 100 pasos, `max_abs_logit_diff = 0.0` entre la ruta de 1300 slots y la ruta weight-tied, y `max_abs_logit_diff = 0.048` frente a Qwen2.5-3B-Instruct con puertas inicializadas.

## Requisitos de hardware

- VRAM estimada: los pesos únicos en BF16 ocupan unos 5,8 GB; con overhead de activaciones y el bucle de 100 bloques, se recomienda al menos 8-12 GB de VRAM para inferencia en BF16.
- GPU recomendadas: cualquier GPU con ≥12 GB (RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4). Para la ruta completa de 1300 slots, el coste computacional es alto aunque la memoria sea moderada.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores en BF16; en GPUs de 8 GB sería necesario cuantizar, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: el repositorio proporciona un runtime propio en PyTorch (`noxara_2_5_pro.py`) con `torch`, `transformers`, `safetensors` y `accelerate`. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 9,0 s por prompt con 5 núcleos de CPU en BF16 y 8 GB de RAM para la ruta completa de 1300 slots (12,2 s con E/S); 0,63 s con la ruta abreviada weight-tied. No se reportan cifras en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Noxara 2.5 Pro | 100,51B lógicos / 3,09B únicos | No disponible | Apache-2.0 | Hugging Face (AiLabsPython) | Looped transformer, 100 bloques × 13 slots weight-tied |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens | Apache-2.0 | Hugging Face (Qwen) | Backbone del que deriva Noxara; benchmarks públicos |
| Qwen2.5-7B-Instruct | 7,6B | 128.000 tokens | Apache-2.0 | Hugging Face (Qwen) | Alternativa de tamaño similar en almacenamiento con benchmarks públicos |
| Llama 3.2 3B Instruct | 3,2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face (Meta) | Alternativa de 3B con licencia restrictiva para uso comercial |

La comparación directa con modelos de 100B reales no es equitativa: Noxara 2.5 Pro no almacena 100B parámetros únicos y su entrenamiento es de 100 pasos sobre 384 ejemplos, por lo que no compite en calidad con modelos de esa escala.

## Limitaciones y advertencias

- Entrenamiento muy limitado: 100 pasos, batch 2, 384 ejemplos de entrenamiento y ≤128 tokens por ejemplo; la calidad esperada es muy inferior a la del backbone Qwen2.5-3B-Instruct sin ajustar.
- Riesgo alto de alucinación y de respuestas incoherentes fuera del dominio de Dolly-15k.
- Los bloques adicionales (más allá de los 36 base) tienen puertas con media 0,013 y máximo 0,072, lo que sugiere contribución marginal; el modelo puede comportarse de forma casi idéntica a un Qwen2.5-3B con LoRA.
- La longitud de contexto efectiva no está documentada; el entrenamiento se hizo con ≤128 tokens, por lo que el rendimiento más allá de esa longitud es incierto.
- Los idiomas soportados no se declaran; el prompt de ejemplo está en indonesio ("Sebutkan 3 warna primer."), lo que sugiere uso en ese idioma, pero no hay confirmación.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct también es Apache-2.0, por lo que no hay restricciones adicionales conocidas.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; no hay evidencia de uso en producción ni de validación externa.
- La ejecución completa de 1300 slots es computacionalmente costosa (9,0 s por prompt en CPU) y no se documenta soporte para aceleradores de inferencia estándar (vLLM, TGI, llama.cpp).
- No se publican benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que no es posible evaluar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/AiLabsPython/Noxara-2.5-Pro
- Showcase Solar System: https://huggingface.co/spaces/AiLabsPython/Noxara-2.5-Pro-Solar-System
- Showcase Milky Way: https://huggingface.co/spaces/AiLabsPython/Noxara-2.5-Pro-Milky-Way
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/databricks/databricks-dolly-15k
