# ahrazzle/SilInkling-2-Mini-FormA

## Resumen

SilInkling-2-Mini Form A es una versión cuantizada del modelo `thinkingmachines/Inkling-2-Mini`, publicada por el usuario ahrazzle (Moissanite Labs / Foundation-0). Aplica una técnica propia denominada Siliquant, basada en cuantización reticular estratificada sobre la retícula `A_16` combinada con un código de Hamming extendido `[16, 11, 4]` y una rotación Walsh-Hadamard de orden 4 por bloques de 16 pesos. El objetivo declarado es comprimir un modelo MoE de gran tamaño para que pueda ejecutarse en una GPU de consumo de 8 GiB (RTX 3080 Laptop de 80 W), manteniendo los tensores del núcleo recurrente en BF16 sin cuantizar.

El modelo base es un MoE con 26,39B parámetros totales (26,07B de texto, 5,35B activos con K=3), 24 capas físicas con un núcleo recurrente de 3 pasadas sobre las capas L6..17 (equivalente a 48 capas lógicas) y 128 expertos enrutados por capa con top-8. La versión publicada aquí contiene 13.319.603.645 parámetros en safetensors (unos 25,48B de pesos empaquetados en la representación cuantizada, según la model card), ocupa 14,2 GB en el repositorio y se serializa en 25 shards.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización poco habitual (reticular con código corrector de errores); por otro, el propio autor publica un veredicto de verificación pre-registrada en estado `KILL_FALSIFIED`, con solo 1 de 4 suites de aceptación superadas. Es decir, el modelo se distribuye con resultados mixtos declarados explícitamente, lo que conviene tener en cuenta antes de usarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo recurrente (3 pasadas sobre L6..17) y cuantización reticular Siliquant `A_16 Block-H4` |
| Parámetros totales | 26,39B en el modelo base; 13.319.603.645 en safetensors publicados (25,48B de pesos empaquetados según la model card) |
| Parámetros activos | 5,35B (K=3, top-8 de 128 expertos por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | `A_16 Block-H4` con Extended Hamming `[16, 11, 4]`, cocientes de 3 y 4 bits, tablas CSR dispersas para desbordamientos, escalas FP16; 168 tensores del bucle en BF16 sin cuantizar |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (25 shards), carga con `transformers` y `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 24 capas físicas, de las cuales las capas L6 a L17 forman un núcleo recurrente que se ejecuta tres veces (48 capas lógicas efectivas). Cada capa dispone de 128 expertos enrutados con activación top-8, lo que da 5,35B parámetros activos sobre 26,39B totales. Sobre esta base, SilInkling-2-Mini Form A aplica cuantización en streaming: 3,0 bits por peso objetivo en los expertos de L0..19, 4,5 bits por peso en los expertos de salida de L20..23, y también sobre las 132 capas lineales de atención y el `lm_head`. Cada bloque de 16 pesos se rota mediante una transformada de Walsh-Hadamard de orden 4 y se proyecta sobre la retícula `A_16 = 2Z^16 + C_[16,11,4]` con granularidad g=128, almacenando 11 bits sistemáticos de Hamming por bloque, cocientes empaquetados de 3 o 4 bits, entradas CSR para desbordamientos y escalas FP16.

El ajuste fino se realiza con una estrategia de optimización sin retropropagación (zero-backprop) denominada `zero-backprop-es`: una búsqueda evolutiva de 15 pasos que combina `LOO-ROLL`, `EGGROLL` de rango 1 ortogonal, QMC plástico y `FT_PIWL`, aplicada exclusivamente a los 168 tensores BF16 del núcleo recurrente. No se modifica ninguno de los 24,46B parámetros de expertos enrutados. La model card declara además `0` bytes de retropropagación y un total de 168 tensores refinados. Como innovaciones técnicas destacan el cacheo global de expertos `HYST_2` con ponderación 3x por multiplicidad de pasada, el prefetch asíncrono H2D de expertos fríos, un GEMV Triton fusionado para `B=1` que evita materializar pesos BF16 en decodificación, y el hoisting exacto del prefijo L0..5 que ahorra un 12,5% de cómputo lógico y un 25,0% físico de expertos durante los rollouts.

## Capacidades

- Generación de texto conversacional en inglés, con pipeline `text-generation`.
- Razonamiento multi-paso: la model card reporta evaluaciones en Countdown y GSM8K con el núcleo recurrente K=3 y K=4.
- Soporte de modo "thinking" mediante las etiquetas think del modelo base (heredado, no verificado de forma independiente en esta ficha).
- Ejecución en GPU de consumo de 8 GiB con 6,1063 GiB de VRAM pico asignada.
- Caché de expertos con tasa de acierto del 86,07% en serving, lo que reduce el intercambio de pesos en decodificación.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Visión y audio: no disponible.

## Casos de uso

- Inferencia local en portátil con GPU de 8 GiB: el modelo está calibrado para una RTX 3080 Laptop de 80 W con 31 GiB de RAM de sistema, con 6,1063 GiB de VRAM asignada y 6,9629 GiB reservada. Es adecuado para prototipado y demos en hardware de consumo, no para serving de alta concurrencia.
- Experimentación con cuantización reticular: útil para investigadores que quieran reproducir o auditar la técnica `A_16 Block-H4` con Extended Hamming y medir la tasa de errores SECDED (la model card reporta 0 errores en 1.592.579.232 bloques).
- Evaluación de optimización sin retropropagación: el modelo sirve como banco de pruebas para estudiar el efecto de `EGGROLL`, QMC plástico y `FT_PIWL` sobre los 168 tensores BF16 del bucle, con métricas de NLL y Pass@1 declaradas.
- Investigación sobre caché de expertos en MoE: la política `HYST_2` con `MIN_ONTIME=4` y ponderación 3x es replicable y comparable con LRU (la model card reporta 94,75% de reducción de chatter pre-serving frente a LRU).
- Generación de texto en inglés de un solo flujo: con 3,608 tok/s en decodificación K=3 y 11,668 J/tok, es viable para asistentes conversacionales de baja concurrencia en local.
- Reproducción de verificaciones pre-registradas: los umbrales y resultados (`KILL_FALSIFIED`, 1/4 suites) están documentados, lo que permite reejecutar las suites y contrastar las cifras declaradas.
- Estudio de despliegue con `transformers` y código remoto: sirve para evaluar el coste de `trust_remote_code=True` y de la carga en 25 shards en pipelines de investigación.

## Benchmarks y rendimiento

Los datos disponibles son métricas internas de la model card, no benchmarks estándar publicados de forma independiente. Se recogen tal cual, con sus tamaños de muestra declarados.

| Métrica | Antes | Después | Muestra |
|---|---|---|---|
| Countdown NLL (K=3) | 1,262549 | 1,237713 | n=6 |
| Countdown Pass@1 (K=3) | 1/4 (25%) | 2/4 (50%) | n=4 |
| GSM8K Pass@1 (K=3) | 0/2 (0%) | 1/2 (50%) | n=2 |
| GSM8K NLL (K=3) | — | +0,008869 nats | n=6 |
| GSM8K NLL (K=4) | 1,281626 | 1,252984 | no disponible |
| WikiText-2 NLL (K=4) | 2,888532 | 2,881669 | no disponible |
| Throughput decodificación K=3 | 2,71 tok/s | 3,608 tok/s | build pre-hardening |
| Energía por token | 24,69 J/tok | 11,668025 J/tok | build pre-hardening |
| VRAM pico asignada | — | 6,1063 GiB | — |
| VRAM reservada | — | 6,9629 GiB | — |
| Tasa de acierto de caché de expertos | — | 86,07% | — |
| Errores SECDED `[16,11,4]` | — | 0 en 1.592.579.232 bloques | — |

Veredicto pre-registrado: `KILL_FALSIFIED`, 1 de 4 suites superadas. Fallan los umbrales de VRAM reservada (6,9629 ≥ 6,5 GiB), reducción de chatter en serving (48,88% < 60%), contracción K=4 tras K=3 (rho4 = 0,676245 ≥ 0,618 y cos34 = 0,267666 < 0,75) y NLL de GSM8K (+0,008869 nats). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 6,1063 GiB asignada y 6,9629 GiB reservada en el host de referencia (RTX 3080 Laptop, 80 W).
- RAM de sistema: 31 GiB en la especificación de referencia, necesaria para el prefetch asíncrono de expertos fríos.
- GPU recomendadas: RTX 3080 Laptop como mínimo declarado; cualquier GPU con al menos 8 GiB de VRAM y soporte de Triton. Para mayor comodidad, A100 o H100 no están validadas en la información disponible.
- Cabe en GPU de consumo: sí, según el autor, en una RTX 3080 Laptop de 8 GiB. No hay validación publicada para otras GPU de consumo.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; el GEMV Triton fusionado para `B=1` es específico de la implementación del autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,608 tok/s en decodificación K=3, 42,103 W de potencia media y 63 °C de pico, medidos en el build pre-hardening. No hay cifras de prefill ni de concurrencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SilInkling-2-Mini Form A | 26,39B (13,32B en safetensors publicados) | 5,35B (K=3) | no disponible | Apache 2.0 | Hugging Face, 850 descargas |
| thinkingmachines/Inkling-2-Mini (base) | 26,39B | 5,35B | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de cuantización reticular comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks estándar ni de modelos comparables de la misma categoría en la información proporcionada. La comparación más directa es con el modelo base sin cuantizar, del que este es una variante cuantizada con el mismo número de parámetros declarados pero distinto payload serializado.

## Limitaciones y advertencias

- Veredicto de verificación `KILL_FALSIFIED`: solo 1 de 4 suites pre-registradas se superan, con fallos en VRAM reservada, chatter de serving, contracción K=4 y NLL de GSM8K. No debe tratarse como un modelo validado para producción.
- Tamaños de muestra muy pequeños en las métricas declaradas (n=4, n=2, n=6), lo que limita la significación estadística de las mejoras reportadas.
- El throughput de 3,608 tok/s y la energía de 11,668 J/tok corresponden al build pre-hardening; no hay reejecución post-hardening archivada.
- Solo inglés: el campo `language` declara únicamente `en`. No hay evaluación multilingüe.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el repositorio antes de usarlo en entornos sensibles.
- La cuantización reticular con código corrector introduce dependencia de la implementación Triton del autor; no hay soporte declarado en vLLM, llama.cpp ni Ollama.
- Riesgo de alucinación: no cuantificado en la información disponible; los NLL de WikiText-2 (2,88) y GSM8K (1,25) son las únicas referencias de calidad.
- Licencia Apache 2.0 heredada del modelo base, lo que permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo cuantizado.
- El repositorio tiene 850 descargas y 1 like, con actualización el 2026-12-05; la madurez y el mantenimiento son limitados.
- La model card mezcla cifras del modelo base (26,39B) con las del payload cuantizado (25,48B empaquetados, 13,32B en safetensors); conviene no confundir parámetros lógicos con parámetros almacenados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/SilInkling-2-Mini-FormA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/LICENSE
- Colección de LLMs cuantizados con Siliquant: https://huggingface.co/collections/ahrazzle/siliquant-stratified-lattice-quantized-llms-6b060e6988afd65942cd7768
- Repositorio GitHub de Siliquant: https://github.com/Moissanite-Labs/siliquant
