# devankit7873/QJev-1.5B

## Resumen

QJev-1.5B es un modelo de decisión ligero de 1.500 millones de parámetros construido por el desarrollador independiente devankit7873 (AnkitNayak-dev) a partir de `Qwen/Qwen2.5-1.5B-Instruct`. No es un modelo generativo al uso: sustituye la generación autoregresiva de texto por una cabeza MLP de dos capas acoplada a la representación oculta final del backbone transformer, que produce en un único forward pass una distribución de probabilidad calibrada sobre entre 2 y 10 opciones candidatas. Resuelve el problema de la selección estructurada de acciones en flujos de agentes, donde la latencia y la varianza del muestreo autoregresivo resultan problemáticas.

La propuesta técnica es concreta: el autor reporta una latencia de inferencia de aproximadamente 31 ms por decisión en GPUs de consumo (unas 32 decisiones por segundo por instancia), frente a los 300-600 ms típicos de un LLM autoregresivo equivalente. El modelo se ha ajustado con QLoRA sobre el corpus `SargeDev/jev-distill-corpus-v3` y se distribuye bajo licencia Apache 2.0, con pesos en safetensors y backbone en `bfloat16` más cabeza MLP en `float32`.

Su relevancia actual radica en el nicho de los agentes que necesitan "System 1": decisiones rápidas y repetitivas de enrutamiento o selección de acción que no requieren razonamiento profundo. El autor reporta 62,53% en JevBench estricto (tolerancia 0,05) y 71,50% en modo relajado (tolerancia 0,10), métricas propias de un harness metamórfico que conviene interpretar con cautela al no ser benchmarks estándar de la comunidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con cabeza MLP de decisión de 2 capas acoplada a la representación oculta final |
| Parámetros totales | 1.543.714.304 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos nativos en `bfloat16` para el backbone y `float32` para la cabeza MLP) |
| Idiomas soportados | Inglés (`en` según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del backbone de `Qwen2.5-1.5B-Instruct`, un transformer decoder-only denso de 1,5B parámetros. Sobre la representación oculta final se añade una cabeza MLP de dos capas en `float32` que proyecta directamente a una distribución de probabilidad normalizada sobre las opciones candidatas. El entrenamiento se realizó con QLoRA sobre el corpus de destilación `SargeDev/jev-distill-corpus-v3`, según indica el autor.

La innovación principal es el paradigma de decisión en un solo paso: en lugar de generar tokens y comparar log-probabilidades de secuencia, el modelo emite probabilidades calibradas directamente. El autor menciona una "consistency regularization" de fase 3 basada en pérdida de consistencia simétrica entre formatos con etiquetas suaves (soft targets), orientada a estabilizar el comportamiento ante permutaciones de opciones, sondas booleanas y subconjuntos engrosados. También se emplea enmascaramiento dinámico de logits para soportar cardinalidades variables de 2 a 10 opciones. La model card incluye una sección sobre "abliteration" y verificación empírica que no se detalla en la información disponible.

## Capacidades

- Selección estructurada de acciones entre 2 y 10 opciones candidatas, con salida de distribución de probabilidad calibrada.
- Enrutamiento de decisiones en pipelines de agentes (action selection, routing).
- Razonamiento probabilístico sobre opciones discretas.
- Clasificación de texto (`pipeline_tag: text-classification`).
- Ejecución en un único forward pass, sin generación autoregresiva.
- Soporte de cardinalidad dinámica de opciones mediante enmascaramiento de logits.
- Inferencia de baja latencia (aproximadamente 31 ms por decisión según el autor).
- Capacidades multilingües: limitadas al inglés según la model card.
- Tool calling / function calling: no disponible como capacidad nativa documentada.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Enrutamiento de consultas en sistemas de atención al cliente: el modelo puede clasificar cada mensaje entrante en una de hasta 10 categorías de intención en un solo forward pass de unos 31 ms, lo que permite integrarlo como primera etapa de un pipeline antes de invocar un LLM mayor.
- Selección de herramienta en agentes autónomos: dado un estado y un conjunto de herramientas disponibles, QJev devuelve la distribución de probabilidad sobre cuál invocar, con latencia compatible con bucles de agente de alta frecuencia.
- Control reactivo en videojuegos y simulaciones: el ejemplo oficial `examples/snake` demuestra un agente que consulta al modelo (aproximadamente 28 ms) solo en giros, intersecciones y límites de pared, con paso directo inferior a 0,1 ms en tramos rectos.
- Moderación y triaje de contenido: clasificación rápida de textos en categorías discretas con probabilidades calibradas, útil para priorizar revisiones humanas.
- Enrutamiento de modelos en arquitecturas de mezcla de expertos (model routing): decidir a qué LLM de mayor tamaño derivar cada petición según la probabilidad asignada a cada ruta.
- Decisión de siguiente paso en pipelines de CI/CD o automatización: seleccionar entre acciones discretas (reintentar, escalar, abortar, notificar) con baja latencia y sin coste de generación de tokens.
- Investigación en selección probabilística de acciones: banco de pruebas controlado para estudiar calibración y consistencia en decisiones discretas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| JevBench Strict | 62,53% | Tolerancia 0,05; harness `jevbench-mini`, 240 casos, 50 relaciones puntuadas, 1.468 ensayos |
| JevBench Relaxed | 71,50% | Tolerancia 0,10 |
| Latencia de inferencia | ~31 ms por forward pass | GPU de consumo, configuración documentada por el autor |

No se han publicado resultados en benchmarks estándar de la comunidad (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras de JevBench proceden del harness propio del autor y no son directamente comparables con leaderboards convencionales.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 3,1 GB solo para pesos (1,54B parámetros a 2 bytes), más overhead de activaciones y del runtime; en la práctica, entre 3,5 y 5 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,6 GB de pesos; en 4 bits, aproximadamente 0,8 GB. El autor no documenta cuantizaciones GGUF oficiales.
- GPU recomendadas: cualquier GPU de consumo con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090); para despliegue en servidor, A100, H100 o L4.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 6 GB o más.
- Opciones de despliegue: `transformers` (librería declarada), text-embeddings-inference y endpoints compatibles según los tags; vLLM, llama.cpp u Ollama no están documentados oficialmente para esta cabeza de decisión personalizada.
- Latencia y throughput: aproximadamente 31 ms por decisión y unas 32 decisiones por segundo por instancia de GPU, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QJev-1.5B | 1,54B | No disponible | Cabeza MLP de decisión sobre Qwen2.5-1.5B | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (modelo base) | Generación autoregresiva | Apache 2.0 | Hugging Face, ampliamente adoptado |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens | Generación autoregresiva | Apache 2.0 | Hugging Face |

La comparación directa con modelos generativos no es del todo equivalente: QJev no genera texto, sino distribuciones sobre opciones discretas, por lo que su ventaja es de latencia y calibración en tareas de selección, no de calidad generativa. Los datos de contexto del modelo base Qwen2.5-1.5B-Instruct figuran como referencia y no se confirman para QJev en la información disponible.

## Limitaciones y advertencias

- Modelo especializado en decisión discreta: no está pensado para generación de texto libre, razonamiento abierto ni conversación general.
- Idiomas: solo inglés documentado; el rendimiento en castellano u otros idiomas no está evaluado.
- Longitud de contexto no documentada: se desconoce la ventana efectiva tras el ajuste.
- Benchmarks propios: las cifras de JevBench provienen del harness del autor y no han sido replicadas de forma independiente; no son comparables con MMLU o HumanEval.
- Riesgo de alucinación y calibración: aunque el autor reporta probabilidades calibradas, no hay verificación externa de la calibración en dominios fuera de JevBench.
- Trazabilidad y mantenimiento: proyecto de un desarrollador individual con 280 descargas y 2 likes; riesgo de falta de soporte a largo plazo.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribución y las condiciones del modelo base Qwen2.5.
- Cabeza MLP personalizada: la integración requiere código específico; las herramientas estándar de serving (vLLM, llama.cpp) pueden no soportarla sin adaptaciones.
- La model card menciona metodología de "abliteration" cuya verificación empírica no se detalla en la información disponible; conviene revisar el repositorio antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/devankit7873/QJev-1.5B
- Hugging Face (autor, según model card): https://huggingface.co/AnkitNayak-dev/QJev-1.5B
- GitHub: https://github.com/AnkitNayak-dev/QJev-1.5B
- JevBench: https://jevbench.github.io/
- Leaderboard JevBench: https://benchmarkheaven.com/jev-models
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
