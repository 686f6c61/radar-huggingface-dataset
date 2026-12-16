# Lanilen/qwen-3.5-0.8B-Bicameral

## Resumen

`qwen-3.5-0.8B-Bicameral` es un conjunto de adaptadores laterales (sidecar adapters) en formato GGUF diseñados para acoplarse a un backbone `Qwen/Qwen3.5-0.8B` completamente congelado, sin modificar ni redistribuir sus pesos. Lo desarrolla el autor Lanilen y se publica bajo licencia MIT. El proyecto combina dos piezas: un adaptador de profundidad recurrente (`Looper`) que aplica pasadas adicionales de computación interna a tokens difíciles, y un supervisor metacognitivo externo (`Pantheon` + `Delphi`) que observa los estados ocultos y los estados Gated DeltaNet (GDN) del modelo para podar ramas muertas de la caché KV.

El problema que aborda es un fallo concreto y medible del modelo base: en modo de razonamiento largo (etiquetas think), el `Qwen3.5-0.8B` original no cierra su traza de pensamiento en dos tercios de los casos sobre una batería de 32K tokens, y hasta en el 90 % de los casos en `MATH-500`, entrando en bucles de repetición que degradan su precisión de razonamiento a 32K (`22,75 %`) por debajo de su modo rápido sin razonamiento a 2K (`32,00 %`). La propuesta es corregir ese modo de fallo de forma externa y en dos escalas temporales, sin fine-tuning ni edición de pesos.

Es relevante porque demuestra una vía de adaptación de modelos pequeños con muy poco coste de almacenamiento (los adaptadores activos pesan `20,69 MiB` en GGUF v3, menos del `0,7 %` del recuento de parámetros del modelo base) y porque reporta mejoras sustanciales en benchmarks oficiales frente al modelo base y frente a un `Qwen3.5-2B` de 2,5 veces más tamaño, ejecutando de forma nativa en `llama.cpp` con Vulkan en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer con Gated DeltaNet (Qwen3.5-0.8B, congelado) + adaptadores laterales: núcleo recurrente de profundidad (`Looper`) y supervisor metacognitivo externo (`Pantheon`/`Delphi`) |
| Parametros totales | No disponible para los adaptadores en número absoluto; peso combinado de los adaptadores activos: `20,69 MiB` en GGUF v3 (menos del `0,7 %` del recuento de parámetros del modelo base). El recuento de parámetros del repo no está verificado |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible como valor nominal; se evalúa sobre una batería de razonamiento de 32K tokens y se reporta uso medio de caché KV de 6.860 tokens tras compresión |
| Tipos de cuantizacion | No disponible (el repo se distribuye en GGUF v3; el autor reporta ejecución en BF16 con Vulkan en `llama.cpp`) |
| Idiomas soportados | Inglés y multilingüe (según metadatos del modelo) |
| Licencia | MIT |
| Formato de pesos | GGUF (librería `gguf`, ejecución con `llama.cpp` rama `polaris`) |

## Arquitectura y entrenamiento

La arquitectura parte de un backbone `Qwen/Qwen3.5-0.8B` íntegramente congelado al que se le acoplan dos adaptadores. El primero, `Looper`, es un núcleo recurrente de profundidad inspirado en el trabajo `loopedqwen` de Jason Titus: permite que determinados tokens reciban pasadas adicionales de computación interna sin añadir parámetros a las capas base. Sobre ese núcleo se añade una salida temprana adaptativa compartida basada en GDN (`SkipGateHead` + `HaltingHead`), que decide cuándo un token ha recibido suficiente cómputo. El segundo componente, `Pantheon` + `Delphi`, actúa como supervisor metacognitivo de escala macro: monitoriza los estados ocultos y los estados Gated DeltaNet del modelo, elimina ramas sin salida de la caché KV y propaga la lección correctiva en el estado recurrente.

El entrenamiento de los adaptadores se apoya en una mezcla de datasets de SFT y post-entrenamiento: `allenai/Dolci-Think-SFT-Clean-v2`, `nvidia/Llama-Nemotron-Post-Training-Dataset`, `HuggingFaceTB/smoltalk2`, `allenai/tulu-3-sft-mixture`, `EleutherAI/hendrycks_math`, `TIGER-Lab/AceCode-87K` y `likaixin/TACO-verified`. Los tags del modelo mencionan RLVR y `dr-grpo` como técnicas de refuerzo con recompensa verificable. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta de la mezcla.

Como innovación destacable, el autor añade `Thanatos` (`--thanatos` en la rama `polaris` de `llama.cpp`), un detector de bucles de cola en tiempo de inferencia con peso cero: detecta colapsos repetitivos dentro de las etiquetas think y en las respuestas posteriores, rebobina por encima del bucle, inyecta un estímulo de re-derivación creciente con una ráfaga de escape y un bloqueo de pensamiento de 48 tokens tras el escape, y fuerza el cierre limpio de la etiqueta think en el cuarto intento. Los modelos ya descargados son compatibles sin reentrenamiento.

## Capacidades

- Generación de texto con razonamiento extendido en modo de etiquetas think, con cierre controlado de la traza de pensamiento.
- Razonamiento matemático y de sentido común de múltiples pasos, evaluado en `GSM8K`, `MATH-500` y `BBH` (27 subtareas).
- Generación de código, evaluada en `MBPP`.
- Salida temprana adaptativa por token mediante `SkipGateHead` y `HaltingHead`, que reduce el cómputo en tokens fáciles.
- Compresión de caché KV: poda de ramas sin salida y reducción del uso medio de KV reportada en un 73 %.
- Supervisión metacognitiva externa que detecta bucles y ramas muertas antes de que contaminen el contexto.
- Detección y terminación de bucles repetitivos en tiempo de inferencia (`Thanatos`).
- Soporte multilingüe según los metadatos del modelo (el inglés es el idioma principal evaluado).
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento matemático en producción educativa: el modelo resuelve problemas de `GSM8K` y `MATH-500` con cierre garantizado de la traza de pensamiento gracias a `Thanatos` y a la salida temprana adaptativa, lo que evita las respuestas truncadas que produce el modelo base en modo razonamiento.
- Asistentes de razonamiento de bajo coste en hardware modesto: con `20,69 MiB` de adaptadores sobre un backbone de 0,8B, se puede desplegar en GPUs de gama media y en GPUs AMD de 8-9 años (el autor reporta `58–85 fwd/s` en `RX Vega` y `RX 480`), adecuado para entornos con presupuesto de VRAM limitado.
- Sistemas de agentes con presupuesto de contexto ajustado: la compresión de caché KV (reducción media del 73 %, de `25.240` a `6.860` tokens) permite mantener conversaciones multi-turno y cadenas de herramientas más largas dentro de la misma ventana.
- Generación de código asistida en pipelines de CI/CD: el modelo obtiene `29,37 %` en `MBPP` en modo completamente zero-shot, suficiente para tareas de autocompletado y generación de pruebas unitarias en entornos donde no se puede desplegar un modelo grande.
- Investigación sobre adaptación paramétrica eficiente: el kit sirve como banco de pruebas reproducible para estudiar salida temprana adaptativa, profundidad recurrente y supervisión metacognitiva sobre un backbone congelado, con todos los componentes publicados en abierto.
- Evaluación de técnicas de RLVR y `dr-grpo`: los adaptadores y los scripts asociados permiten reproducir experimentos de refuerzo con recompensa verificable sobre modelos pequeños sin reentrenar el backbone.
- Filtrado de bucles en inferencia de modelos pequeños: `Thanatos` puede aplicarse como capa de protección en cualquier despliegue de `Qwen3.5-0.8B` que use modo razonamiento, reduciendo el coste de generar tokens basura en bucles.

## Benchmarks y rendimiento

Los resultados que reporta el autor corresponden a su suite reservada de 400 problemas de razonamiento a 32K y a nueve leaderboards externos oficiales (21.333 ítems, 0-shot pass@1):

| Benchmark | Resultado reportado |
|---|---|
| Suite reservada de razonamiento 32K (400 problemas) | `48,50 %` (frente a `22,75 %` del modelo base) |
| `BBH-TSO` (`tracking_shuffled_objects` 5 y 7) | `61 %` con media de `545` tokens y `100 %` de cierres |
| `BBH` completo (27 subtareas, 6.511 ítems) | `47,26 %` micro / `47,73 %` macro, con `1.938` tokens de KV medios |
| `MMLU-Pro` completo (12.032 ítems) | `32,41 %` |
| `GSM8K` | `59,29 %` completamente zero-shot |
| `MATH-500` | `42,40 %` |
| `MBPP` | `29,37 %` |
| Uso medio de caché KV | `6.860` tokens (frente a `25.240` del modelo base, reducción del 73 %) |

El autor afirma que supera tanto al `Qwen3.5-0.8B` original como al `Qwen3.5-2B` de 2,5 veces más tamaño en `GSM8K`, `MATH-500` y `MBPP`. No se han publicado en la información disponible tablas completas por subtarea ni resultados de otros modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra concreta; los adaptadores activos ocupan `20,69 MiB` en GGUF v3, por lo que el grueso del consumo corresponde al backbone `Qwen3.5-0.8B` en BF16 o en la cuantización elegida.
- GPUs recomendadas: el autor reporta ejecución nativa en `llama.cpp` con Vulkan en BF16 sobre `14600KF + RTX 4070 Ti` a `145–155 fwd/s` y sobre GPUs AMD antiguas (`1920X + RX Vega`, `1920X + RX 480`) a `58–85 fwd/s`.
- Cabe en GPU de consumo: sí, según los datos del autor, incluidas GPUs AMD de 8-9 años de antigüedad.
- Opciones de despliegue: `llama.cpp` en la rama `polaris` del repositorio `Lanilen/llama.cpp`, con los flags `--thanatos` y el soporte de sidecar. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: `145–155 fwd/s` en `RTX 4070 Ti` y `58–85 fwd/s` en `RX Vega` / `RX 480`, en BF16 con Vulkan.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen-3.5-0.8B-Bicameral` | Backbone 0,8B + adaptadores de `20,69 MiB` | Evaluado a 32K | `GSM8K` 59,29 %, `MATH-500` 42,40 %, `MBPP` 29,37 %, `MMLU-Pro` 32,41 %, `BBH` 47,26 % micro | MIT | Hugging Face (GGUF) + repositorios de código |
| `Qwen/Qwen3.5-0.8B` (base) | 0,8B | No disponible | Suite 32K: `22,75 %`; modo rápido 2K: `32,00 %` | No disponible en la información | Hugging Face |
| `Qwen/Qwen3.5-2B` (stock) | 2B (2,5 veces el base) | No disponible | Inferior al Bicameral en `GSM8K`, `MATH-500` y `MBPP` según el autor | No disponible en la información | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros del repositorio no está verificado; no deben inferirse tamaño de pesos ni VRAM a partir de él.
- Los benchmarks reportados proceden del propio autor y no se han verificado de forma independiente en la información disponible.
- El modelo está pensado para un backbone concreto (`Qwen/Qwen3.5-0.8B`); no se garantiza su funcionamiento con otras variantes o cuantizaciones del backbone.
- Los adaptadores requieren la rama `polaris` de `llama.cpp` y el soporte de sidecar; no se mencionan integraciones con otros runtimes.
- Riesgo de alucinación: no se reportan tasas de alucinación; el modo de razonamiento del modelo base ya presenta fallos de repetición que el kit mitiga parcialmente.
- Sesgos conocidos: no disponible.
- Limitaciones de idioma: los benchmarks reportados son en inglés; el soporte multilingüe se declara en metadatos pero no se evalúa.
- Restricciones de licencia: MIT, sin restricciones conocidas para uso comercial; debe verificarse la licencia del backbone `Qwen/Qwen3.5-0.8B`, no disponible en la información.
- `Thanatos` es un mecanismo heurístico de detección de bucles en tiempo de inferencia; su eficacia depende de los umbrales configurados y no sustituye una evaluación de calidad de salida.
- El proyecto se publica con 290 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lanilen/qwen-3.5-0.8B-Bicameral
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Hermana de 9B: https://huggingface.co/Lanilen/qwen-3.5-9B-Bicameral
- Código `looper`: https://github.com/Lanilen/looper
- Código `pantheon`: https://github.com/Lanilen/pantheon
- Rama `polaris` de `llama.cpp`: https://github.com/Lanilen/llama.cpp/tree/polaris
- Trabajo fundacional `loopedqwen`: https://github.com/jasontitus/loopedqwen
- Paper referenciado en los tags: `arxiv:2609.20751` (no disponible el enlace directo en la información proporcionada)
