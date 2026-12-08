# nbKPS/Inkling-2-Mini-Lean-MLX

## Resumen

Inkling-2-Mini-Lean-MLX es una derivación independiente del modelo base thinkingmachines/Inkling-2-Mini, publicada por nbKPS bajo el paraguas de Kith Precision Services. Se trata de un fine-tune ligero (LoRA de rango 8 sobre la proyección de salida de atención de las capas 20-23) combinado con una cuantización mixta en formato affine de MLX a 4,093 bits por peso, que reduce el modelo a 13,34 GB distribuidos en cuatro shards safetensors. El objetivo es permitir la ejecución íntegra del modelo en Macs con Apple Silicon y 24 GB o más de memoria unificada, sin podar ningún experto del original.

La arquitectura subyacente es un mixture of experts con 24 capas físicas, donde las capas 6-17 se reutilizan tres veces (48 visitas efectivas), 128 expertos por capa y 8 activos por token. El contexto de entrenamiento declarado alcanza 1M de tokens y el vocabulario es de 201.024 entradas almacenadas (200.058 sin padding). Es un modelo solo de texto: la torre de visión del original no se incluye.

Su relevancia radica en demostrar que un MoE de este tamaño puede servirse en hardware de consumo Apple con un rendimiento medido de ~40 tokens/s en decodificación y ~13,7 GiB de memoria pico en contexto corto, manteniendo una perplejidad de 5,165 en ventanas de 2048 tokens, prácticamente idéntica a la de los mismos pesos en 8 bits (5,168). La licencia es Apache-2.0, igual que el original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) con 24 capas físicas; capas 6-17 reutilizadas 3 veces (48 visitas); 128 expertos por capa, 8 activos por token |
| Parametros totales | no disponible (pesos cuantizados: 13.336.803.879 bytes, 12,42 GiB) |
| Parametros activos | 8 expertos por token de 128 por capa (recuento absoluto no disponible) |
| Longitud de contexto | entrenado hasta 1M tokens |
| Tipos de cuantizacion | MLX affine, group_size=64: expertos enrutados a 3-bit/4-bit mixto; atención, embeddings y cabeza de salida a 8-bit; proyecciones o_proj de capas 20-23 en float32; routers, gates, norms y convoluciones sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (4 shards, layout nativo inkling2_loop) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con un esquema de reutilización de capas poco habitual: 24 capas físicas, de las cuales las capas 6 a 17 se ejecutan tres veces cada una, dando 48 visitas efectivas. Cada capa contiene 128 expertos enrutados con 8 activos por token, y la proyección down de cada experto tiene anchura exacta de 1152, divisible por group_size=64, lo que evita padding en la cuantización. La atención incorpora proyecciones q, k, v, r, gate, sink y una convolución corta dinámica global, además de mensajes de bucle (loop message gates) que gestionan la reutilización de capas.

El proceso de creación del fine-tune consistió en generar 73 prompts sobre programación, ingeniería de software, uso de herramientas agénticas, razonamiento y formato de respuesta, dejar que el propio modelo base respondiera, y retener únicamente las respuestas correctas y completas (incluyendo su razonamiento y respuesta final sin editar). Sobre esos turnos se entrenó un LoRA de rango 8 en la proyección de salida de atención de las capas 20-23, que se fusionó a precisión completa. No se modificó nada más del modelo original. La cuantización posterior aplica 3-bit a gate_up_proj en capas 0-5 y 3-bit a gate_up_proj y down_proj en capas 6-19, mientras que las capas 20-23 mantienen 4-bit en ambas proyecciones; atención, embeddings y lm_head van a 8-bit, y las o_proj de las capas 20-23 permanecen en float32 sin cuantizar. No se documenta el volumen de tokens de entrenamiento del modelo base ni la composición de su dataset original.

## Capacidades

- Generación de texto conversacional y de formato libre.
- Razonamiento y resolución de problemas, con fine-tune específico sobre turnos de razonamiento propios.
- Programación y ingeniería de software: el fine-tune incluye prompts de coding y el modelo está etiquetado como coding.
- Uso de herramientas y flujos agénticos: etiquetado como agentic y con soporte de tool calling restringido en el runtime Annul.
- Razonamiento multi-paso y multi-turno, favorecido por el contexto de hasta 1M tokens.
- Capacidad multilingüe: no disponible (no se documentan idiomas).
- Sin capacidades de visión: la torre visual del original no está incluida.
- No se documenta modo thinking explícito ni soporte de audio.

## Casos de uso

- Asistente de programación local en Mac: el modelo puede generar y revisar código Python, con un fine-tune orientado a coding y un rendimiento de ~40 tokens/s en decodificación, adecuado para iteración interactiva en un portátil con 24 GB de memoria unificada.
- Agente de herramientas en local: gracias a su soporte de tool calling y a la reutilización de prefijo multi-turno del runtime Annul (97,7% de reutilización en caliente, 6,36x de aceleración en prefill), encaja en flujos agénticos que repiten system prompt y contexto largo.
- Procesamiento de documentos extensos: con contexto de hasta 1M tokens, puede resumir o extraer información de repositorios de código, expedientes o manuales completos en una sola pasada, siempre que la memoria disponible lo permita.
- Servicio de chat autohospedado en Apple Silicon: desplegado con Annul en un M5 Pro, arranca en 2,03 s y sirve a 37,24 tokens/s con 15,0 GB de memoria pico, lo que permite ofrecer una API interna sin GPU dedicada.
- Prototipado e investigación de MoE cuantizados: sirve como banco de pruebas para estudiar el impacto de la cuantización mixta 3/4/8 bits en un MoE con reutilización de capas, dada la perplejidad casi idéntica frente a 8 bits (5,165 vs 5,168).
- Generación de respuestas con formato controlado: el fine-tune incluyó prompts de formato de respuesta, útil para tareas de extracción estructurada o generación de JSON en pipelines locales.
- Educación y experimentación sin conexión: al ejecutarse íntegramente en local, permite trabajar con datos sensibles sin enviarlos a servicios externos.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Perplejidad | 5,165 | Cuatro ventanas de 2048 tokens de texto general |
| Perplejidad (referencia 8-bit) | 5,168 | Mismos pesos en 8 bits, mismas ventanas |
| Velocidad de decodificación | ~40 tokens/s | Apple Silicon con mlx-lm, contexto corto |
| Memoria pico | ~13,7 GiB | Generación en contexto corto con mlx-lm |
| Arranque (Annul) | 2,03 s | M5 Pro |
| Streaming (Annul) | 37,24 tokens/s | M5 Pro |
| Memoria pico (Annul) | 15,0 GB | M5 Pro |
| Reutilización de prefijo multi-turno | 97,7% (6,36x prefill) | Annul en caliente |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: ~12,42 GiB de pesos activos y ~13,7 GiB de memoria pico en generación de contexto corto con mlx-lm; ~15,0 GB pico con el servidor Annul.
- Memoria mínima recomendada: 24 GB de memoria unificada en Apple Silicon, según el autor.
- GPU compatibles: Apple Silicon (M-series) vía MLX; el runtime Annul también soporta AMD Strix Halo mediante HIP.
- GPU de consumo: no está pensado para GPUs NVIDIA de consumo; el formato es MLX y requiere Apple Silicon o el backend HIP de Annul.
- Opciones de despliegue: mlx-lm (con soporte inkling2_loop, PR ml-explore/mlx-lm#2086) y el servidor Annul (catalyst/mlx) con tool calling restringido.
- Latencia y throughput: ~40 tokens/s de decodificación en mlx-lm; 37,24 tokens/s en streaming con Annul en M5 Pro; arranque de 2,03 s.
- Muestreo recomendado: temperature 0,85, top_p 1,0, top_k 0, min_p 0,05.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Lean-MLX | MoE 128 expertos/capa, 8 activos; 13,34 GB en pesos | 1M tokens | MLX affine mixta 3/4/8-bit (4,093 bits/peso) | Apache-2.0 | Hugging Face, MLX |
| thinkingmachines/Inkling-2-Mini (base) | Misma arquitectura MoE | 1M tokens | Precisión original (no disponible el detalle) | Apache-2.0 | Hugging Face |
| Mismos pesos en 8-bit (referencia del autor) | Misma arquitectura | 1M tokens | 8-bit | Apache-2.0 | No distribuido como checkpoint independiente |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Al estar cuantizado, puede fallar en tareas donde el original acierta, especialmente lejos de coding y razonamiento; el autor recomienda verificar los resultados críticos.
- Es un modelo solo de texto: no incluye la torre de visión del original.
- No se documentan los idiomas soportados, por lo que el rendimiento multilingüe es incierto.
- Riesgo de alucinación inherente a los modelos generativos, agravado por la cuantización agresiva (3-bit en la mayoría de expertos).
- La licencia Apache-2.0 permite uso comercial, pero la Model Acceptable Use Policy de Thinking Machines Lab se aplica también a las versiones modificadas; debe revisarse antes de desplegar.
- Es una derivación independiente no avalada por Thinking Machines Lab; el soporte y las garantías dependen del autor del fine-tune.
- El fine-tune se entrenó sobre solo 73 prompts, un volumen muy reducido que puede introducir sesgos hacia los estilos y formatos de esas respuestas.
- Requiere hardware Apple Silicon o el backend HIP de Annul; no es directamente desplegable en ecosistemas CUDA estándar.
- Si se despliega a usuarios finales, debe indicarse que interactúan con una IA.

## Enlaces

- Hugging Face: https://huggingface.co/nbKPS/Inkling-2-Mini-Lean-MLX
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Thinking Machines Lab: https://thinkingmachines.ai
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy
- Runtime Annul: https://github.com/Kith-Precision-Services/annul
- Capa de serving MLX de Annul: https://github.com/Kith-Precision-Services/annul/tree/main/catalyst/mlx
- PR de soporte inkling2_loop en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2086
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
