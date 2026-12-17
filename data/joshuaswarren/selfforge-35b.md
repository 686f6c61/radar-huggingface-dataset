# joshuaswarren/SelfForge-35B

## Resumen

SelfForge-35B es un modelo de lenguaje de código abierto especializado en programación de sistemas y kernels CUDA, desarrollado por joshuaswarren sobre la arquitectura MoE de Qwen/Qwen4-35B-A3B. Se distribuye principalmente en formato GGUF cuantizado (con un adaptador LoRA en safetensors) y está diseñado para ejecutarse de forma local en estaciones de trabajo con una sola GPU de 24-128 GB, Apple Silicon o DGX Spark, sin dependencia de la nube.

Su rasgo diferencial es el método de entrenamiento: un bucle de auto-mejora automatizado en el que el modelo escribe parches reales de kernels GPU y sistemas, los compila y verifica en hardware real, extrae sus propios aciertos y trazas de fallo como nuevos conjuntos de entrenamiento y solo promociona una nueva generación si supera a la anterior en benchmarks retenidos sin regresiones. La generación actual (gen-3.2) combina SFT con DPO anclado a paridad numérica.

Aunque la nomenclatura comercial indica "35B-A3B", el checkpoint base contiene 56.376.690.560 parámetros totales de texto (expertos enrutados y compartidos, capas mix/inject y embeddings sin atar de 248K de vocabulario), con 3B parámetros activos por token. La licencia Apache 2.0 y la disponibilidad de cuantizaciones desde 1,5 bits lo hacen relevante para despliegues locales en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en Qwen4-35B-A3B; transformer con expertos enrutados y compartidos, capas mix/inject y embeddings sin atar |
| Parametros totales | 56.376.690.560 (etiquetado comercialmente como 35B) |
| Parametros activos | 3B (según la nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 131.072 tokens (según el ejemplo de `llama-server` con `--ctx-size 131072`) |
| Tipos de cuantizacion | IQ1_S (1,5 bits dinámico en expertos), IQ1_M, IQ2_XS, IQ2_S, Q4_K_M; cuantizaciones con importance matrix (imatrix) calibrada en carga de trabajo de código |
| Idiomas soportados | Inglés (etiqueta `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors (adaptador LoRA rank-64 de 888,6 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura MoE con 3B parámetros activos por token y 56,4B parámetros totales. Los tensores de expertos enrutados (`ffn_{gate,up,down}_exps`) pueden aislarse en CPU mediante offload por patrón de tensor, mientras atención, routers y expertos compartidos permanecen en GPU. Las cuantizaciones IQ1 mantienen atención, routers, expertos compartidos y tensores PLE en Q8_0, con la convolución PLE en BF16, y los expertos a 1,5 bits.

El entrenamiento sigue un ciclo de auto-mejora automatizado: el modelo genera parches de kernels GPU y sistemas, se compilan y verifican en hardware real con paridad numérica exacta, y los aciertos verificados y trazas de fallo se minan como nuevos conjuntos de entrenamiento. La promoción de cada generación está condicionada a superar un benchmark retenido de 60 tareas de optimización de kernels CUDA (`OptBench-v4`, 4 muestras por tarea = 240 ejecuciones puntuadas, requiriendo paridad numérica exacta y una aceleración medida de al menos 1,5x) más una comprobación de regresión de 240 ejecuciones de código general. La generación gen-3.2 se entrenó con SFT más DPO anclado a paridad. El adaptador LoRA tiene rango 64 y se entrenó sobre Qwen4-35B-A3B.

## Capacidades

- Generación de código especializada en kernels CUDA, parches de sistemas y optimización de rendimiento en GPU.
- Razonamiento de ingeniería de sistemas con verificación en hardware real (compilación y comprobación de paridad numérica).
- Generación de texto y conversación en inglés (pipeline `text-generation`, `conversational`).
- Soporte de cuantizaciones extremas con offload selectivo de expertos a CPU para hardware de 6 GB de VRAM.
- Compatibilidad con endpoints OpenAI a través de `llama-server` (`endpoints_compatible`).
- Capacidad de auto-mejora documentada como parte del proceso de entrenamiento (no como capacidad de inferencia en tiempo de ejecución).
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Optimización de kernels CUDA en producción: el modelo escribe parches de kernels GPU que se compilan y verifican contra paridad numérica; su entrenamiento se basa precisamente en tareas de `OptBench-v4`, por lo que es adecuado para acelerar rutinas de cómputo con requisito de exactitud numérica.
- Asistencia a desarrolladores de sistemas en local: con `llama-server` y el chat template oficial de Qwen4, se puede desplegar como asistente de código sin conexión en una estación con RTX 3090/4090 (IQ2_XS) o Mac de 32 GB (IQ2_S).
- Integración en pipelines de CI/CD para revisión de parches de rendimiento: el modelo puede proponer cambios en código de sistemas y evaluarse con los mismos criterios de paridad y aceleración que usa su benchmark de entrenamiento.
- Prototipado en hardware de gama baja: con la receta de 6 GB de VRAM (IQ1_M/IQ1_S con expertos en CPU y atención en GPU), permite experimentar con un MoE de 56B en portátiles con RTX 3050/4050 o GTX 1660 y 64 GB de RAM.
- Investigación sobre auto-mejora de modelos: el repositorio incluye changelog generacional, etiquetas inmutables por generación y métricas de regresión, lo que facilita reproducir o auditar el bucle de entrenamiento.
- Generación de código general en inglés: el canario de regresión de 240 ejecuciones de código general indica que el modelo mantiene competencia fuera de CUDA, útil como asistente de programación local en inglés.
- Re-cuantización o fusión personalizada: el adaptador LoRA en safetensors permite fusionar en BF16 o re-cuantizar a otro formato para despliegues con requisitos específicos.

## Benchmarks y rendimiento

| Generacion | Tag | Held-Out OptBench-v4 (n=240) | Delta vs Base (174/240) | Regresiones en canario de codigo |
|---|---|---|---|---|
| Gen-3.2 (actual) | gen-3.2 | 189 / 240 (78,75%) | +15 | 0 / 240 |

Rendimiento de inferencia medido en RTX 3090 (24 GB), según la model card:

| Cuantizacion | Configuracion | Decodificacion |
|---|---|---|
| IQ2_XS | Totalmente residente en VRAM | 15,1 tok/s |
| Q4_K_M | Con offload de expertos | 6,8 tok/s |
| IQ1_M / IQ1_S | Todos los expertos en CPU | Bajo un dígito de tok/s (limitado por CPU) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde 6 GB de VRAM con 64 GB de RAM (IQ1_M/IQ1_S, expertos en CPU) hasta 48-128 GB para Q4_K_M (36,1 GB de pesos).
- GPU recomendadas: RTX 3090/4090 (24 GB) con IQ2_XS; estaciones de 48-128 GB con Q4_K_M; DGX Spark; Apple Silicon de 32 GB con IQ2_S; RTX 3050/4050 o GTX 1660 con 64 GB de RAM para IQ1.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con IQ2_XS (23,1 GB) usando contexto moderado para dejar espacio a la caché KV; en GPUs de 6 GB solo con offload de expertos a RAM del sistema.
- Opciones de despliegue: `llama.cpp` / `llama-server` (con `--jinja` y endpoints compatibles con OpenAI), MLX nativo en Apple Silicon (repositorios hermanos), y fusión del adaptador LoRA en BF16 para otros runners.
- Latencia y throughput: 15,1 tok/s en IQ2_XS residente en RTX 3090; 6,8 tok/s en Q4_K_M con offload de expertos; con todos los expertos en CPU, throughput limitado por CPU (bajo un dígito de tok/s en un escritorio típico de 64 GB de RAM).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SelfForge-35B (gen-3.2) | 56,4B totales / 3B activos | Hasta 131.072 tokens | OptBench-v4: 189/240 (78,75%); 0 regresiones en canario | Apache 2.0 | GGUF (IQ1-IQ4) y adaptador LoRA en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales / 3B activos | No disponible en la información | OptBench-v4 base: 174/240 | No disponible en la información | Hugging Face (modelo base) |
| unsloth/Qwen4-35B-A3B-GGUF | 56,4B totales / 3B activos | No disponible en la información | No disponible | No disponible en la información | GGUF en Hugging Face |

La comparativa se limita al modelo base y su cuantización de referencia, ya que la información proporcionada no incluye otros modelos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se documenta una evaluación específica; como modelo de código, la verificación mediante compilación y paridad numérica es parte de su flujo de entrenamiento, pero no de la inferencia.
- Limitaciones de idioma: el modelo está etiquetado únicamente en inglés (`en`); no se garantiza calidad en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B, cuya licencia no se detalla en la información proporcionada.
- Las cuantizaciones IQ1 (1,5 bits) sacrifican calidad por capacidad de ejecución; la propia model card indica "ligeramente menor calidad" en IQ1_S.
- Con todos los expertos en CPU, el rendimiento cae a un dígito bajo de tok/s; no es adecuado para uso interactivo en ese modo.
- El recuento de parámetros mostrado por Hugging Face (56B) difiere del nombre comercial (35B); hay que tenerlo en cuenta al planificar memoria y comparaciones.
- El contexto de 131.072 tokens en GPU de 24 GB requiere reducir `--ctx-size` para que la caché KV quepa junto a los pesos.
- El modelo está optimizado para tareas de código y kernels CUDA; su rendimiento en tareas generales de lenguaje no está documentado con benchmarks estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joshuaswarren/SelfForge-35B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Colección SelfForge: https://huggingface.co/collections/joshuaswarren/selfforge-6b207335f9ec349a4bfb8a29
- Cuantización de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Etiqueta de generación gen-3.2: https://huggingface.co/joshuaswarren/SelfForge-35B/tree/gen-3.2
- Blog, visión general y motivación: https://joshuawarren.com/blog/selfforge-35b-a-coding-model-that-trains-on-its-own-work/
- Blog, receta de ingeniería en profundidad: https://joshuawarren.com/blog/selfforge-35b-the-deep-engineering-recipe/
