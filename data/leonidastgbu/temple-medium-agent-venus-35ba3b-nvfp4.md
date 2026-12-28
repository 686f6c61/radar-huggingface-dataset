# LeonidasTGBU/Temple-Medium-Agent-Venus-35BA3B-NVFP4

## Resumen
Temple-Medium-Agent-Venus-35BA3B-NVFP4 es un checkpoint cuantizado en NVFP4 del modelo Agent-Venus-35BA3B de inclusionAI, publicado por LeonidasTGBU bajo el paraguas de Temple Models y Runa OS. Parte de un modelo MoE de 55,97 mil millones de parámetros totales con 40 capas y 256 expertos, y le añade un conjunto de mejoras propias: un LoRA SFT orientado a razonamiento formal y STEM, un módulo Engram v2 inyectado en el flujo residual con Hyper-Connections, un drafter de decodificación especulativa y sidecars de cuantización de cabezas KV.

La variante NVFP4 (E2M1, bloque 16) comprime 745 tensores de atención, MLP, expertos MoE y MTP desde 113,66 GB en BF16 hasta 37,57 GB, un 3,03x menos, con una similitud coseno media de 0,9958. El repo también distribuye una variante SuperTern-v3.5 de 17,68 GB que cabe en una única RTX 3090. El modelo está pensado para despliegue de agentes con tool calling y razonamiento multi-paso, y se publica con licencia Apache-2.0.

Es relevante ahora porque combina cuantización FP4 de bloque y mejoras de entrenamiento verificadas con mediciones antes/después ("apples-to-apples") sobre el modelo base, algo poco frecuente en publicaciones de checkpoints cuantizados de terceros. El autor incluye recibos JSON de cada palanca, pero no hay pipeline declarado, ni idiomas, ni resultados de benchmarks estándar publicados.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta qwen4_moe), 40 capas x 256 expertos, 4x Hyper-Connections |
| Parametros totales | 55,97 mil millones (según model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 E2M1 bloque 16 (variante principal); SuperTern-v3.5 (variante alternativa de 17,68 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (internamente 8-bit FP4; 37,57 GB) |

## Arquitectura y entrenamiento
El modelo base es un MoE de 55,97 B parámetros con 40 capas, 256 expertos por capa y Hyper-Connections de factor 4 sobre un flujo residual de 8192 dimensiones. Sobre él, el autor aplica: (1) un LoRA SFT con máscara solo en turnos de asistente y anclaje KL (KL_BETA=0,50) entrenado sobre Riemann-8K-SFT, que reduce el NLL de prueba en -0,05725 (true_test_kl=0,08533, 0/3 generaciones degeneradas); (2) Engram v2 inyectado en la porción primaria de 2048 dimensiones del flujo residual de 8192, con resultados NLL estrictamente positivos (0,16784 frente a 0,40600 sin módulo y 0,40489 con pesos desordenados, sobre 812 aciertos); (3) un drafter de decodificación especulativa (`dflash_drafter.pt`) con MSE convergida; (4) un sidecar de cuantización QAT de cabezas KV para las 40 capas; y (5) un bucle WS-Loop verificado (KL entre K=1 y K=3 de 0,00089).

La cuantización NVFP4 E2M1 con bloque de 16 se aplica a los 745 tensores de atención, MLP, expertos MoE y MTP, con coseno medio de 0,9958. La alternativa SuperTern-v3.5 reduce el tamaño a 17,68 GB con coseno de 0,9470. No se detalla la composición del dataset de entrenamiento del modelo base, ni si hubo RLHF o DPO en el modelo original.

## Capacidades
- Generación de texto y razonamiento formal/STEM, con mejora medida en MMLU-STEM de 56,19% a 57,62%.
- Capacidad de agente y razonamiento multi-paso mediante el bucle WS-Loop y etiquetas think (según la model card, "thinking mode" no se describe de forma explícita, pero el formato MoE agéntico lo sugiere).
- Decodificación especulativa mediante `dflash_drafter.pt`.
- Posible tool calling / function calling: no se confirma en la model card; no disponible.
- Multilingüe: no disponible.
- Visión, audio: no disponible.
- Sidecar KV QAT para las 40 capas, orientado a servir con caché cuantizada.

## Casos de uso
- Generación de código y razonamiento STEM en pipelines de evaluación offline: el LoRA SFT específico y las palancas de anclaje KL lo hacen adecuado para tareas de matemáticas y ciencias, con incremento medido en MMLU-STEM.
- Despliegue de agentes con decodificación especulativa: el drafter incluido permite reducir latencia en generación autoregresiva sobre GPU donde el modelo cabe en NVFP4.
- Servicio con caché KV cuantizada: el sidecar de cabezas KV permite servir conversaciones largas con menor huella de memoria, aunque la ventana de contexto no está declarada.
- Evaluación comparativa de cuantización (NVFP4 frente a SuperTern-v3.5): útil para investigar el compromiso entre fidelidad (coseno 0,9958 vs 0,9470) y tamaño (37,57 vs 17,68 GB).
- Investigación en arquitecturas Hyper-Connections y módulos Engram: el modelo sirve como referencia reproducible con recibos JSON y métricas antes/después.
- Despliegue en una sola RTX 3090: la variante SuperTern-v3.5 de 17,68 GB está diseñada explícitamente para caber en 24 GB de VRAM, útil para entornos de desarrollo sin clúster.

## Benchmarks y rendimiento
Resultados publicados por el autor (antes = base, después = v1 con α=1,0), sobre conjuntos reducidos de evaluación:

| Benchmark / metrica | Base | v1 | Delta |
|---|---:|---:|---|
| MMLU-STEM (210) | 56,19% | 57,62% | +1,43 pp |
| WinoGrande (200) | 63,50% | 63,50% | 0,00 pp |
| ARC-Challenge (200) | 59,00% | 58,00% | -1,00 pp |
| Macro 3 benchmarks | 59,56% | 59,71% | +0,15 pp |
| NLL Riemann-8K-SFT (held-out) | 1,58502 | 1,52777 | -0,05725 |
| Engram visit-0 L2 (on vs off) | 0,40600 | 0,16784 | positivo |
| dflash_drafter hidden MSE | 6,64717 | 0,00005 | convergido |
| WS-Loop KL (K=1 vs K=3) | 0,00000 | 0,00089 | estable |
| Tamaño NVFP4 / coseno medio | 113,66 GB BF16 | 37,57 GB / 0,9958 | 3,03x |
| Tamaño SuperTern-v3.5 / coseno | 113,66 GB BF16 | 17,68 GB / 0,9470 | 6,43x |

No se han publicado resultados de benchmarks estándar adicionales (MMLU completo, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: ~38 GB para NVFP4 (37,57 GB de pesos); ~18 GB para SuperTern-v3.5 (17,68 GB de pesos).
- GPU recomendadas: para NVFP4, A100 80 GB, H100 80 GB o GPUs con soporte nativo de FP4 (Blackwell) para máximo rendimiento; para SuperTern-v3.5, una RTX 3090 (24 GB) es suficiente según el autor.
- Cabe en GPU de consumo: sí, en RTX 3090 (24 GB) con la variante SuperTern-v3.5; NVFP4 requiere GPUs de 40 GB o más.
- Opciones de despliegue: no disponibles en la información proporcionada. La model card menciona WS-Loop y sidecar KV QAT, pero no vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye comparativas con modelos de la misma categoría o tamaño.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles. El modelo base (Agent-Venus-35BA3B) podría heredar sesgos de sus datos de entrenamiento, no documentados en la información.
- Riesgo de alucinación: no evaluado en la información. La mejora de NLL en Riemann-8K-SFT no garantiza calibración general.
- Limitaciones de contexto e idioma: la ventana de contexto y los idiomas soportados no están declarados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no documenta los datos de entrenamiento ni las condiciones de los datasets usados, lo que puede afectar a la trazabilidad legal.
- La cuantización NVFP4 introduce una pérdida de fidelidad (coseno 0,9958, no 1,0); la variante SuperTern-v3.5 tiene una pérdida mayor (coseno 0,9470).
- Los benchmarks MMLU-STEM, WinoGrande y ARC-Challenge usan subconjuntos pequeños (200-210 ejemplos), por lo que los deltas de ±1 pp tienen un margen de error alto.
- Repo con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación externa.
- Algunas capacidades (tool calling, agentes) no se confirman en la model card pese a estar en las etiquetas.

## Enlaces
- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Medium-Agent-Venus-35BA3B-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
