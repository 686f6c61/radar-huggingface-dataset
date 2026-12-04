# klcharizardqwq/Qwen4-35B-A5.4B-FP8-GGUF

## Resumen

Qwen4-35B-A5.4B-FP8-GGUF es una conversión al formato GGUF de un retrofit experimental sobre Qwen4-35B-A3B-FP8, publicado por el usuario klcharizardqwq. No se trata de un modelo oficial de Qwen, sino de una modificación que convierte el transformer original en un "looped transformer" de tres pasadas: las capas físicas 12 a 27 se ejecutan tres veces, de modo que las 40 capas físicas pasan a comportarse como 72 capas lógicas. El nombre A5.4B hace referencia a que la ruta activa por token es más profunda que un forward plano de 40 capas.

El modelo parte de una arquitectura MoE (mezcla de expertos) con 35B parámetros totales y aproximadamente 5,4B activos por token, e incorpora un mecanismo de razonamiento latente mediante el bucle. Cada pasada del núcleo conserva sus propias celdas KV y su estado recurrente DeltaNet, por lo que la caché aloja 72 ranuras en lugar de 40. Esto implica que el modelo requiere una versión parcheada de llama.cpp para funcionar correctamente.

Su relevancia es fundamentalmente de investigación: explora si el replay de capas con estado de caché independiente y compuertas entrenadas aporta capacidad de razonamiento adicional sobre un modelo base. El ajuste se realizó con solo ~20,7M tokens sobre OpenThoughts-114k, lo que lo sitúa como un experimento académico más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo looped (3 pasadas), DeltaNet y hyper-connections |
| Parametros totales | 35B (incluye tabla n-gram de 20,48B) |
| Parametros activos | ~5,4B por token |
| Longitud de contexto | 32.768 tokens recomendado (hasta 128k con ~5 GB extra de caché) |
| Tipos de cuantizacion | GGUF: F32, F16, BF16, Q2_K, Q4_K_M, Q6_K, Q8_0; archivo publicado con expertos Q8_0, tronco bf16 y tabla n-gram FP8 |
| Idiomas soportados | Inglés (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE derivado de Qwen4-35B-A3B-FP8, reorganizado en tres etapas: un preludio de 12 capas (pasada única), un núcleo looped de 16 capas (capas 12 a 27) que se ejecuta tres veces, y una coda de 12 capas (pasada única). Las 40 capas físicas se convierten así en 72 capas lógicas. Cada pasada del bucle mantiene sus propias celdas KV y su estado recurrente DeltaNet, de modo que la caché contiene 72 ranuras. La entrada de cada pasada adicional se calcula como el preludio más una mensaje con compuerta de la pasada anterior, con normalización RMS y proyección por stream de hyper-connection (Qwen4 mantiene 4 streams residuales de 2048 dimensiones, aplanados a 8192). Las compuertas se inicializan a cero, por lo que en el paso 0 el retrofit es idéntico al modelo base.

El entrenamiento del bucle se realizó durante 5.053 pasos sobre `open-thoughts/OpenThoughts-114k`, lo que supone aproximadamente 20,7M tokens. No se especifica en la información disponible si hubo RLHF, DPO u otras fases de alineamiento. La conversión a GGUF requiere el flag `--fp8-as-q8` porque los expertos usan escalado por bloques de 128x128, y la tabla n-gram de 20,48B parámetros se mantiene en FP8 con escala por tensor (en F32 ocuparía 82 GB). El bloque MTP declarado en la configuración se descarta porque no existen tensores asociados en el checkpoint.

## Capacidades

- Generación de texto en inglés con pipeline de text-generation.
- Razonamiento latente mediante el bucle de tres pasadas sobre el núcleo central.
- Ejecución como servidor compatible con OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`) mediante llama.cpp parcheado.
- Aplicación de la plantilla de chat del tokenizer (opción `--jinja` activada por defecto).
- Soporte de cuantizaciones múltiples (F32, F16, BF16, Q2_K, Q4_K_M, Q6_K, Q8_0) para distintos presupuestos de memoria.
- Capacidades de tool calling, agentes o visión: no disponibles en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Investigación sobre looped transformers: permite reproducir y experimentar con el replay de capas y el estado de caché independiente por pasada, comparando el comportamiento frente al modelo base de 40 capas.
- Evaluación de razonamiento latente: útil para medir si el bucle de tres pasadas mejora tareas de razonamiento multi-paso frente a un forward plano, usando el mismo checkpoint base.
- Despliegue local en estaciones de trabajo con GPU de gran memoria: el GGUF de ~60 GB puede servirse con llama.cpp parcheado en configuraciones con suficiente VRAM unificada o CPU+GPU.
- Servidor de inferencia experimental compatible con OpenAI: integrable en pipelines existentes que consuman la API de chat completions para pruebas A/B frente a modelos base.
- Estudio de cuantización en modelos MoE con tablas n-gram grandes: el archivo sirve para analizar el impacto de mantener la tabla en FP8 frente a expandirla.
- Docencia y formación técnica: ejemplo práctico de retrofit arquitectónico, conversión HF a GGUF y verificación de equivalencia bit a bit con compuertas a cero.
- Pruebas de compatibilidad de llama.cpp: caso de uso para validar el parche `qwen4exp-3pass-loop` y detectar regresiones en el manejo de caché multi-ranura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta verificaciones de equivalencia estructural: con compuertas y embeddings de paso a cero, las tres pasadas son idénticas y el modelo reproduce bit a bit un modelo de una pasada (perplejidad 515,2157 en ambos casos); con compuertas aleatorias la perplejidad cambia a 523,4987, confirmando que el bucle está activo. No se aportan cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo publicado ocupa ~60 GB; con contexto de 32k hay que sumar la caché KV y DeltaNet de 72 ranuras. A 128k de contexto la caché añade aproximadamente 5 GB sobre los pesos.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para el archivo completo; el modelo no cabe en una RTX 4090 de 24 GB sin offloading a CPU.
- Consumer GPU: no cabe en GPUs de consumo de 24 GB o menos con la cuantización publicada; requeriría cuantizaciones más agresivas (Q2_K, Q4_K_M) no publicadas en este repositorio.
- Opciones de despliegue: exclusivamente llama.cpp con el parche `qwen4exp-3pass-loop` (rama `kl-charizard/llama.cpp@qwen4exp-3pass-loop`); llama.cpp estándar carga el archivo pero produce resultados incorrectos sin error. No hay soporte indicado para vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: no disponibles en la información proporcionada; el bucle de tres pasadas incrementa el coste computacional del núcleo respecto a un forward plano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A5.4B-FP8-GGUF (este) | 35B totales / ~5,4B activos | 32k recomendado, 128k con caché extra | no disponible | GGUF en HF, requiere llama.cpp parcheado |
| Qwen4-35B-A3B-FP8 (base) | 35B totales / ~3B activos | no disponible | no disponible | FP8 en HF, llama.cpp estándar |
| Qwen4-35B-A5.4B-FP8 (retrofit sin GGUF) | 35B totales / ~5,4B activos | no disponible | no disponible | safetensors/FP8 en HF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Requiere obligatoriamente llama.cpp parcheado; la versión estándar carga el archivo y genera salida incorrecta sin emitir error, lo que supone un riesgo grave en producción.
- Entrenado con solo ~20,7M tokens (5.053 pasos), un volumen muy reducido que limita la calidad y la generalización del bucle.
- Ambigüedad en el límite del bucle: la model card del modelo fuente declara `looped_core_layers: [12, 28]` y 74 capas lógicas, mientras que este GGUF usa 16 capas y 72 ranuras siguiendo el código de slicing. Si la salida parece degradada, se sugiere reconvertir con `qwen4exp.loop.end = 29`.
- El bloque MTP se descarta porque no existen tensores asociados en el checkpoint.
- Idioma limitado al inglés; no se declaran capacidades multilingües.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada, pero esperables en un ajuste tan breve sobre un dataset de razonamiento.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.
- Sin soporte en vLLM, TGI u otros motores de inferencia de alto rendimiento, lo que limita su uso en producción a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/klcharizardqwq/Qwen4-35B-A5.4B-FP8-GGUF
- Modelo base FP8: https://huggingface.co/klcharizardqwq/Qwen4-35B-A5.4B-FP8
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Rama parcheada de llama.cpp: https://github.com/kl-charizard/llama.cpp/tree/qwen4exp-3pass-loop
- Parche incluido en el repo: `qwen4exp-3pass-loop.patch` (dentro del repositorio de Hugging Face)
- Dataset de ajuste: https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k
