# IntrinsicBitsResearch/QuantFirefly-Q122-Qwen3.5-122B-A10B-EXL3-2.104

## Resumen

QuantFirefly Q122 es una cuantización en formato EXL3 (ExLlamaV3) del modelo base Qwen3.5-122B-A10B, publicado por IntrinsicBitsResearch. El modelo original es un transformer de mezcla de expertos (MoE) con 122.000 millones de parámetros totales y 10.000 millones activos, orientado a generación de texto con ventanas de contexto extremadamente largas.

La relevancia de esta versión reside en que comprime los pesos a 2,104 bits por peso (bpw) en los expertos enrutados, reduciendo el checkpoint a 33,72 GiB y permitiendo ejecutar un modelo de 122B en una única GPU L40S con ventana de 1.572.864 tokens, siempre que se combine con caché KV de 3 bits y 6× YaRN. Según la model card, recuperó un objetivo plantado en una ventana de 1.572.352 tokens de entrada en una L40S y obtuvo un 79,74 % en el conjunto RULER de 13 tareas a 512K, frente al 81,15 % de la versión BF16 fragmentada.

La ficha se centra en el checkpoint EXL3 de 2.104 bpw; los datos específicos del modelo base (dataset de entrenamiento, ajuste por RLHF, etc.) no están recogidos en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE); generación de texto; cuantización EXL3 para ExLlamaV3 |
| Parámetros totales | 122B (modelo base Qwen3.5-122B-A10B) |
| Parámetros activos | 10B |
| Longitud de contexto | Hasta 1.572.864 tokens (ventana total, entrada y salida incluidos); requiere caché KV de 3 bits y 6× YaRN |
| Tipos de cuantización | EXL3 a 2,104 bpw (bits por peso en expertos enrutados); caché KV de 3 bits; checkpoint alternativo disponible a EXL3 2,500 |
| Idiomas soportados | No disponibles (no detallados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors EXL3 (carpeta `long-context/Q122/`), pensado para ExLlamaV3 1.7.0 |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-122B-A10B utiliza una arquitectura de mezcla de expertos: un total de 122.000 millones de parámetros de los cuales solo 10.000 millones se activan por token, con los expertos enrutados als que se aplica la cuantización. Sobre este base, QuantFirefly Q122 aplica una cuantización EXL3 de 2,104 bpw que reduce el checkpoint completo a 33,72 GiB en disco en la carpeta `long-context/Q122/`.

Para alcanzar la ventana descrita de 1.572.864 tokens se emplea una estrategia combinada de caché KV de 3 bits y una factorización de contexto de 6× YaRN. La model card indica que en el conjunto RULER de 13 tareas a 512K el modelo cuantizado obtiene un 79,74 % frente al 81,15 % del BF16 fragmentado, lo que supone una pérdida cercana a 1,4 puntos porcentuales por efecto de la cuantización. Los detalles del proceso de entrenamiento del base (tokens vistos, composición del dataset, técnicas de ajuste) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto en el pipeline de text-generation.
- Capacidad demostrada de recuperación de información en contextos de más de 1,5 millones de tokens: se recuperó un único objetivo plantado en una ventana de 1.572.352 tokens en una GPU L40S.
- Rendimiento en el conjunto RULER de 13 tareas a 512K de contexto (79,74 %).
- Razonamiento en ventanas muy largas compatible con el modelo base Qwen3.5-122B-A10B, si bien las capacidades específicas (código, matemáticas, tool calling, agentes) del base no se detallan en la información proporcionada.
- No se documentan en la model card capacidades de visión, audio, tool calling ni modo thinking; la información no está disponible.

## Casos de uso

- **Análisis de repositorios y código a gran escala**: el modelo permite cargar más de 1,5 millones de tokens, por lo que puede ingerir un monorepo completo o varios ficheros de documentación técnica en una sola pasada; la cuantización a 2,104 bpw mantiene el checkpoint en 33,72 GiB, asequible en una L40S.
- **Búsqueda y resumen en corpus documentales largos**: con la ventana completa activada mediante 6× YaRN y caché KV de 3 bits, se pueden procesar manuales, informes o expedientes de cientos de miles de tokens sin fragmentar; el modelo demostró recuperar un objetivo en 1.572.352 tokens.
- **Investigación sobre cuantización extrema en MoE**: el checkpoint sirve como referencia para evaluar la degradación de calidad a 2,104 bpw frente a BF16 (79,74 % vs. 81,15 % en RULER 512K) y para reproducir configuraciones de caché KV de 3 bits.
- **Despliegue local de un 122B en una sola GPU**: el checkpoint está pensado para una L40S con ExLlamaV3 1.7.0; facilita entornos con presupuesto de VRAM limitado que necesitan un MoE grande con contexto largo.
- **Evaluación de técnicas de extensión de contexto (YaRN)**: el modelo permite experimentar con distintos factores de extensión y comparar la pérdida en tareas de recuperación de la aguja, útil para desarrolladores que investiguen extrapolación de contexto.
- **Endpoints internos de generación de texto con requisitos de privacidad**: desplegando ExLlamaV3 en local con el chat template incluido en el checkpoint, se puede servir un modelo grande sin depender de APIs externas, siempre que se acepten las advertencias sobre cuantización a 2 bits.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| RULER (13 tareas, 512K) | 79,74 % | 81,15 % (BF16 fragmentado) |
| Recuperación de objetivo en ventana de 1.572.352 tokens | Recuperado en una L40S | No disponible |

El resto de benchmarks estándar (MMLU, HumanEval, GSM8K) no se han publicado en la información disponible.

## Requisitos de hardware

- **VRAM**: el checkpoint EXL3 a 2,104 bpw ocupa 33,72 GiB en disco; la inferencia con caché KV de 3 bits y ventana de 1.572.864 tokens está validada en una GPU L40S (48 GB). Para ventanas más cortas, el requisito de VRAM de KV decrece proporcionalmente.
- **GPU recomendadas**: L40S (configuración probada). No se han publicado pruebas con A100, H100, RTX 4090 u otras, aunque cabe esperar que cualquier GPU con ≥48 GB pueda cargar el checkpoint completo con la ventana máxima; con ventanas reducidas podría caber en GPUs de 40–24 GB, no verificado en la información disponible.
- **Consumer GPU**: no se documenta compatibilidad verificada; la ventana completa validada requiere una L40S.
- **Opciones de despliegue**: ExLlamaV3 1.7.0 (recomendado en la model card); QuantAll Runtime como runtime local alternativo mencionado por el autor. El checkpoint usa su propio chat template incluido en la carpeta `long-context/Q122/`. No se detallan soportes para vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: no disponibles.
- **Descarga y verificación**: `hf download IntrinsicBitsResearch/QuantFirefly-Q122-Qwen3.5-122B-A10B-EXL3-2.104 --include "long-context/Q122/*" "long-context/SHA256SUMS"` y posterior `sha256sum -c -`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuantFirefly Q122 (EXL3 2.104) | 122B totales / 10B activos | Hasta 1.572.864 tokens | 2,104 bpw | Apache 2.0 | Pública en Hugging Face |
| Qwen3.5-122B-A10B (base) | 122B totales / 10B activos | No disponible en la información | BF16 y otras no detalladas | Apache 2.0 | Pública en Hugging Face |
| QuantFirefly Q122T (EXL3 2.500) | 122B totales / 10B activos | No disponible en la información | EXL3 a 2,500 bpw | Apache 2.0 | Pública en Hugging Face |
| QuantFirefly Muse Glimmer 1.5-30B (EXL3 4.00) | 30B (no detallado el ratio MoE) | No disponible | EXL3 a 4,00 bpw | No disponible en la información | Pública en Hugging Face |

La comparativa de rendimiento con modelos externos de tamaño similar no está disponible.

## Limitaciones y advertencias

- La cuantización a 2,104 bpw introduce pérdida de calidad medible: 1,41 puntos menos en RULER 512K respecto al BF16 fragmentado.
- La ventana máxima de 1.572.864 tokens requiere simultáneamente caché KV de 3 bits y 6× YaRN; fuera de esa configuración no se garantiza el comportamiento validado.
- No se documentan en la información disponible sesgos, tasas de alucinación ni comportamiento multilingüe concretos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-122B-A10B en el enlace de licencia incluido.
- El checkpoint está pensado para ExLlamaV3 1.7.0; otros motores no están documentados y pueden no cargar el formato EXL3.
- Es un modelo de solo texto: no hay evidencia de capacidades multimodales en la información disponible.
- No se publican datos de latencia ni throughput, imprescindibles para dimensionar un entorno productivo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que el soporte de la comunidad y la validación independiente son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Q122-Qwen3.5-122B-A10B-EXL3-2.104
- Pesos: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Q122-Qwen3.5-122B-A10B-EXL3-2.104/tree/main/long-context/Q122
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B/blob/main/LICENSE
- Web del proyecto QuantFirefly: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/
- Informe técnico: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/report.pdf?v=1219
- Runtime QuantAll: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantAll-Runtime/
- Quickstart del runtime: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantAll-Runtime/?lang=en#quickstart
- Serie QuantFirefly: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly
- Checkpoint alternativo Q122T (EXL3 2.500): https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Q122T-Qwen3.5-122B-A10B-EXL3-2.500
- Checkpoint Muse Glimmer 1.5-30B (EXL3 4.00): https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.00-eb6
