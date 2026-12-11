# Ayaka157/SWA-RetNet-v2-0.5B-Base

## Resumen

SWA-RetNet-v2-0.5B-Base es un modelo de lenguaje de 513 millones de parámetros desarrollado por el usuario independiente Ayaka157, entrenado desde cero con una arquitectura híbrida lineal-recurrente que combina retención delta con atención de ventana deslizante (sliding window attention, SWA). No es un transformer convencional: 19 de sus 24 capas usan Multi-Scale Gated Delta-Retention y solo 5 capas emplean atención GQA local con ventana W=512, lo que le permite mantener una memoria de decodificación constante O(1) (unos 14,93 MiB por secuencia en BF16) sin caché KV global.

El modelo es un checkpoint base, sin ajuste por instrucciones, entrenado con 11.324.620.800 tokens únicos bilingües (42% inglés educativo, 24% chino educativo, 20% chino de alta calidad y 14% matemáticas) y una longitud de contexto entrenada de 4.096 tokens. Su relevancia radica en que explora una alternativa eficiente a la atención cuadrática en la escala de 0,5B, con un esquema de entrenamiento WSD (warmup-stable-decay) documentado y métricas de validación publicadas, lo que lo convierte en un banco de pruebas útil para investigar arquitecturas recurrentes lineales.

La ficha se centra en el checkpoint `main`, que es la base de 11,33B tokens con annealing a 4k. El autor mantiene además ramas intermedias de preentrenamiento y dos modelos con SFT (Tide v4 y SFT-v2) para uso conversacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida lineal-recurrente: 24 capas = 19 Multi-Scale Gated Delta-Retention + 5 Local SWA GQA (capas [4, 9, 14, 19, 23], W=512) |
| Parámetros totales | 513.081.852 (embeddings atados) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens entrenados |
| Tipos de cuantización | No disponible (pesos en fp32; inferencia recomendada en bf16) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, almacenado en fp32) |

Datos adicionales de la arquitectura: `d_model=1280`, 10 cabezas (`head_dim=128`, `kv_heads=2`), SwiGLU con dimensión 3200, convolución depthwise con `k=4`, vocabulario BPE bilingüe de 32.768 tokens (`tokenizer_32k.json`). Memoria de decodificación: estado constante O(1) más un ring buffer de W=512 (14,93 MiB por secuencia en BF16, sin caché KV global). SHA-256 de `model.safetensors`: `0cdb82c9ce2b89b0cb313d87703d85422d88fcd8bd6c3b99fdf3c3a94daf5c62`.

## Arquitectura y entrenamiento

El modelo sustituye la mayor parte de la atención por Multi-Scale Gated Delta-Retention, un mecanismo recurrente lineal con compuertas y decaimiento delta que mantiene un estado comprimido en lugar de una caché KV que crece con la secuencia. Cinco capas intercaladas (índices 4, 9, 14, 19 y 23) usan atención GQA local con ventana deslizante de 512 tokens, lo que aporta capacidad de atención local exacta sobre el contexto reciente. El resultado es un modelo híbrido con coste de decodificación constante respecto a la longitud de secuencia, lo que lo hace atractivo para generación larga con memoria acotada.

El entrenamiento se realizó desde cero sobre 11.324.620.800 tokens únicos con una mezcla de 42% inglés educativo, 24% chino educativo, 20% chino de alta calidad y 14% matemáticas. El schedule fue WSD: una meseta de 18.000 pasos a 6e-4 en contexto de 2k, seguida de un preentrenamiento continuado de 22.000 pasos a 5e-4 (10,49B tokens) y finalmente un annealing coseno de 3.200 pasos de 5e-4 a 5e-5 en contexto de 4k. No se menciona RLHF ni DPO en la información disponible; se trata de un checkpoint puramente base. El autor publica una métrica de validación de entropía cruzada retenida a 4k de 2,50684 (en_edu 2,71040, zh_edu 2,75721, zh_hq 2,78296, math 1,77680), una mejora de -0,0967 CE frente a la base anterior de 5,45B (2,6035). También reporta una ganancia de contexto más allá de la ventana SWA comparando 512 frente a 4096 tokens en los últimos 256 tokens: EN Δ_marginal = +0,05547 (IC 95% [+0,02227, +0,10278]) y ZH Δ_marginal = +0,03536 (IC 95% [+0,01058, +0,07600]).

## Capacidades

- Generación de texto autoregresiva bilingüe chino-inglés en modo completion (modelo base, sin instrucciones).
- Razonamiento matemático básico, favorecido por el 14% de tokens de matemáticas en el preentrenamiento.
- Generación de código y texto técnico en inglés y chino, con un vocabulario BPE de 32.768 tokens.
- Decodificación con memoria constante: el estado recurrente O(1) más un ring buffer de 512 tokens permite secuencias largas sin crecimiento de caché KV.
- Capacidad de atención local exacta sobre los últimos 512 tokens gracias a las 5 capas SWA GQA.
- No se documenta soporte de tool calling ni function calling en el checkpoint base.
- No se documenta modo thinking, visión ni audio.
- Para uso conversacional se remite a los modelos con SFT (Tide v4 y SFT-v2).

## Casos de uso

- Investigación en arquitecturas recurrentes lineales: el modelo sirve como referencia reproducible de un híbrido delta-retention + SWA a escala 0,5B, con scripts de entrenamiento y métricas de validación publicadas, para comparar eficiencia y calidad frente a transformers de tamaño similar.
- Generación de texto con memoria acotada en dispositivos con poca VRAM: al mantener un estado O(1) de unos 14,93 MiB por secuencia en BF16, es adecuado para servir generación larga en GPUs de gama consumer sin caché KV creciente.
- Experimentos de continuación de preentrenamiento: el checkpoint base y sus ramas intermedias (WSD 2k y 4k) permiten estudiar el efecto del annealing y del schedule WSD en modelos pequeños.
- Prototipado de asistentes bilingües zh-en: partiendo del base, un equipo puede aplicar su propio SFT para dominios concretos (atención al cliente, documentación técnica) reutilizando el tokenizador de 32k.
- Generación de texto educativo y matemático en chino e inglés: la mezcla de datos (educativo EN/ZH y matemáticas) lo hace útil como base para tareas de resolución de problemas sencillos y explicaciones.
- Evaluación de eficiencia de decodificación: útil para medir throughput y latencia de arquitecturas recurrentes frente a transformers en pipelines de inferencia propios.
- Fine-tuning ligero con LoRA: con 513M parámetros y licencia MIT, es viable ajustar adaptadores en una sola GPU consumer para tareas de clasificación o generación específica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta métricas de validación de entropía cruzada y de ganancia de contexto:

| Métrica | Valor |
|---|---|
| CE retenida 4k (media) | 2,50684 |
| CE en_edu | 2,71040 |
| CE zh_edu | 2,75721 |
| CE zh_hq | 2,78296 |
| CE math | 1,77680 |
| Mejora CE vs base 5,45B | -0,0967 |
| Ganancia de contexto EN (Δ_marginal, 512 vs 4096) | +0,05547 (IC 95% [+0,02227, +0,10278]) |
| Ganancia de contexto ZH (Δ_marginal, 512 vs 4096) | +0,03536 (IC 95% [+0,01058, +0,07600]) |
| CE validación 2k (rama wsd-2k-step40000) | 2,65494 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1 GB para los pesos (513M parámetros × 2 bytes), más el estado recurrente y el ring buffer (unos 14,93 MiB por secuencia).
- En fp32 los pesos ocuparían unos 2 GB; el autor recomienda cargar en bf16.
- Cabe holgadamente en GPUs consumer: RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, así como en GPUs de 8 GB o menos.
- GPU de datacenter (A100, H100) no necesarias para inferencia; útiles solo para reentrenamiento o fine-tuning a mayor escala.
- Despliegue: el modelo requiere código personalizado (`modeling_retnet_v2.py` y `delta_kernel.py` incluidos en el repo y en GitHub). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. La decodificación es O(1) en memoria, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con modelos de la misma categoría en la información proporcionada. Como referencia cualitativa, se puede contrastar con transformers densos de ~0,5B (por ejemplo, Qwen2.5-0.5B o SmolLM2-360M), pero no se aportan datos de rendimiento comparables en esta ficha.

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SWA-RetNet-v2-0.5B-Base | 513M | 4.096 | Híbrida delta-retention + SWA | MIT | Hugging Face |
| Alternativas transformer ~0,5B | ~0,5B | Variable | Transformer denso | Variable | No comparado en la información disponible |

## Limitaciones y advertencias

- Es un checkpoint base sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni mantiene formato conversacional sin SFT adicional.
- Entrenado con 11,33B tokens a escala 0,5B: el conocimiento del mundo, el razonamiento multi-paso y la recuperación exacta de dígitos en rangos largos son limitados, según reconoce el propio autor.
- Contexto entrenado de solo 4.096 tokens; más allá de esa longitud el comportamiento no está garantizado.
- Solo soporta chino e inglés; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación inherente a un modelo base de este tamaño; no debe usarse en producción sin evaluación y salvaguardas.
- No se documentan sesgos específicos, pero la mezcla de datos (educativo EN/ZH y matemáticas) puede introducir sesgos de dominio y culturales.
- Licencia MIT: permite uso comercial, pero el código personalizado necesario para cargar el modelo debe revisarse y mantenerse por el usuario.
- Requiere código propio (`modeling_retnet_v2.py`, `delta_kernel.py`); no hay soporte documentado en frameworks de inferencia estándar, lo que añade coste de integración.
- El repo ocupa 8,2 GB, en parte por almacenar pesos en fp32 y múltiples ramas; conviene descargar solo los archivos necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ayaka157/SWA-RetNet-v2-0.5B-Base
- Modelo con SFT v4 (Tide): https://huggingface.co/Ayaka157/SWA-RetNet-v2-0.5B-Tide
- Modelo con SFT v2: https://huggingface.co/Ayaka157/SWA-RetNet-v2-0.5B-SFT-v2
- Código y scripts de entrenamiento: https://github.com/Ayaka157/RetNet
- Informe técnico EN-US: https://huggingface.co/Ayaka157/SWA-RetNet-v2-0.5B-Tide/resolve/main/SWA-RetNet-v2-Tide-v4-Technical-Report-EN-US.pdf
- Informe técnico ZH-CN: https://huggingface.co/Ayaka157/SWA-RetNet-v2-0.5B-Tide/resolve/main/SWA-RetNet-v2-Tide-v4-Technical-Report-ZH-CN.pdf
