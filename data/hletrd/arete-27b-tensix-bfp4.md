# hletrd/Arete-27B-Tensix-BFP4

## Resumen

Arete-27B-Tensix-BFP4 es una cuantización del modelo NousResearch/Arete-27B (a su vez un ajuste supervisado de Qwen/Qwen3.8-27B) empaquetada específicamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El repositorio, publicado por el usuario hletrd, distribuye los pesos en formato de tiles Tensix con precisión de bloque (block floating point) en dos variantes: BFP4 y BFP8, cada una en su propia carpeta.

El objetivo es ejecutar un modelo de 27B parámetros en hardware de inferencia de bajo consumo (placas Blackhole p300c con límite de 180 W) con un formato que aprovecha las unidades de matriz de Tensix. La variante BFP4 ocupa 18,572 GB empaquetados y la BFP8 31,927 GB, frente a los 47 GB del repositorio completo. La cuantización se realizó mediante GPTQ con precisión de bloque, y el proyecto se presenta como comunitario e independiente de Tenstorrent Inc.

La relevancia radica en que permite desplegar un modelo de razonamiento y generación de texto de tamaño medio en aceleradores no-GPU con consumo energético medido en julios por token, algo poco habitual en el ecosistema open source.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (según la model card: "Attention, DeltaNet & MLP") |
| Parámetros totales | 27B (según el nombre del modelo base; recuento no verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BFP4 (bfloat4_b en atención, DeltaNet y MLP; LM head en bfloat8_b; resto bf16) y BFP8 (bfloat8_b en atención, DeltaNet y MLP; resto bf16); GPTQ con block floating point |
| Idiomas soportados | no disponible (la evaluación de KL incluye WikiText-2 en inglés y Wikipedia en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (packed), con opción de desempaquetado a BF16 mediante tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo base es NousResearch/Arete-27B, un ajuste supervisado de Qwen/Qwen3.8-27B. La model card menciona explícitamente capas de atención, DeltaNet y MLP, lo que indica una arquitectura híbrida con mecanismos de atención lineal/DeltaNet junto a atención estándar. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación técnica de esta ficha es la cuantización para Tensix: los pesos se empaquetan como tiles nativos de la NPU con precisión de bloque (bfloat4_b y bfloat8_b), aplicando GPTQ. La model card reporta la divergencia KL respecto a BF16 medida sobre 16.240 posiciones de WikiText-2 test y Wikipedia en coreano, en modo plano y con plantilla de chat: 0,02909 para BFP4 y 0,00071 para BFP8. También se indica que la decodificación greedy de 32 tokens coincide con transformers (32/32) y que la PCC por capa es >= 0,999975 en todas las filas.

## Capacidades

- Generación de texto en modo plano y con plantilla de chat.
- Razonamiento y matemáticas heredados del modelo base Qwen3.8-27B (no se detallan capacidades específicas en la información disponible).
- Generación de código: no confirmado explícitamente en la model card, pero plausible por el modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: la evaluación de KL incluye coreano, lo que sugiere cobertura multilingüe, pero no se lista el conjunto de idiomas.
- Modo de pensamiento (etiquetas think): no disponible.
- Visión y audio: no disponible.

## Casos de uso

- Inferencia en NPU Tenstorrent Blackhole: ejecutar el modelo en placas p300c (límite de 180 W) usando tensix-runner, con throughput medido de 21,09 tok/s en decodificación con 1 chip y hasta 49,41 tok/s con 4 chips en BFP4.
- Despliegue energéticamente eficiente en edge: la variante BFP4 consume 3,877 J/token con 1 chip, adecuada para entornos con restricciones de potencia donde una GPU no es viable.
- Servicio de chat multi-turno con plantilla: la model card valida el rendimiento en modo chat-templated, por lo que puede usarse como backend conversacional en aplicaciones internas.
- Evaluación de cuantización en investigación: comparar BFP4 (KL 0,02909) frente a BFP8 (KL 0,00071) permite estudiar el compromiso precisión/memoria en formatos de bloque para aceleradores especializados.
- Prototipado en clústeres TT-QuietBox 2: escalar de 1 a 4 chips para aumentar el throughput de decodificación (de 21,09 a 49,41 tok/s en BFP4) en cargas de generación por lotes pequeños.
- Integración en pipelines de generación de texto con transformers: los pesos pueden desempaquetarse a BF16 con tensix-bfp-gptq y usarse con la librería estándar para validación o fine-tuning posterior.
- Benchmarking de kernels: el repositorio sirve como referencia para probar tensix-kernels y TT-NN sobre un modelo de 27B con capas DeltaNet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye métricas de fidelidad de cuantización y de rendimiento en hardware:

| Métrica | BFP4 | BFP8 |
|---|---:|---:|
| Tamaño empaquetado (GB) | 18,572 | 31,927 |
| KL media a BF16 | 0,02909 | 0,00071 |

Rendimiento en Tenstorrent Blackhole (p300c, batch 1, decodificación trazada sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 1.019,00 | 21,09 | 20,58 | 21,91 | 84,9 | 3,877 |
| bfp4-packed | 2 | 1.601,08 | 31,90 | 31,38 | 33,60 | 143,4 | 4,267 |
| bfp4-packed | 4 | 2.176,26 | 49,41 | 48,67 | 52,75 | 262,2 | 4,971 |
| bfp8-packed | 2 | 1.345,92 | 22,67 | 22,31 | 23,96 | 147,1 | 6,139 |
| bfp8-packed | 4 | 1.530,87 | 36,57 | 36,53 | 40,00 | 281,6 | 7,040 |

## Requisitos de hardware

- VRAM estimada: no aplica directamente, ya que el formato está pensado para NPU Tensix; el tamaño empaquetado es de 18,572 GB (BFP4) y 31,927 GB (BFP8).
- GPU recomendadas: no disponible; el repositorio está orientado a Tenstorrent Wormhole y Blackhole.
- Compatibilidad con GPU de consumo: no confirmada. Los pesos en tiles Tensix requieren desempaquetado a BF16 (tensix-bfp-gptq) para usar con transformers, lo que implicaría un tamaño cercano al del modelo de 27B en BF16.
- Opciones de despliegue: tensix-runner con tensix-kernels sobre TT-NN 0.83.0; tensix-bfp-gptq para desempaquetar a BF16 y usar con transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (prefill pp512 de 1.019 a 2.176 tok/s y decodificación de 21,09 a 49,41 tok/s según chips y precisión en Blackhole p300c).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-Tensix-BFP4 (este) | 27B | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face (38 descargas) |
| NousResearch/Arete-27B | 27B | no disponible | BF16 original | no disponible en esta ficha | Hugging Face |
| Qwen/Qwen3.8-27B | 27B | no disponible | BF16 original | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento de tareas para comparar cualitativamente con alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL de 0,02909 frente a BF16, notablemente mayor que la de BFP8 (0,00071); para tareas sensibles a la precisión conviene usar BFP8 o desempaquetar a BF16.
- Los pesos están empaquetados en tiles Tensix y no son directamente cargables por transformers sin desempaquetado previo.
- No se especifican los idiomas soportados ni la longitud de contexto; la evaluación multilingüe se limita a inglés y coreano.
- No hay información sobre sesgos, tasas de alucinación ni comportamiento en producción del modelo base.
- El proyecto es comunitario e independiente de Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben documentarse (existe un archivo NOTICE).
- El recuento de parámetros de 27B proviene del nombre del modelo base y no está verificado en el repositorio.
- El número de descargas (38) y likes (0) indica una adopción muy limitada, con poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Arete-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/arete-27b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: ./BENCHMARKS.md (referenciado en la model card)
