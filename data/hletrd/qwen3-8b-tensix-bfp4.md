# hletrd/Qwen3-8B-Tensix-BFP4

## Resumen
`hletrd/Qwen3-8B-Tensix-BFP4` es una exportación cuantizada de `Qwen/Qwen3-8B` empaquetada en bloques de coma flotante con diseño de teselas para las NPU Tensix de Tenstorrent. La publicación la mantiene el usuario `hletrd`, con herramientas y flujo de ejecución procedentes del proyecto comunitario Xylolabs (`tensix-runner`, `tensix-bfp-gptq`). El modelo no es una arquitectura nueva: reutiliza los pesos de Qwen3-8B y los recomprime a formatos `bfloat4_b`/`bfloat8_b` compatibles con el motor `tt-metal`/`ttnn`.

El interés inmediato es que permite ejecutar un modelo denso de 8.2B parámetros sobre hardware de inferencia no habitual (Blackhole/Wormhole de Tenstorrent) con un consumo medido en torno a 80-240 W según el número de chips y el formato de precisión, manteniendo una paridad greedy declarada de 32/32 tokens frente al modelo sin cuantizar. El repositorio incluye dos carpetas: `bfp4-packed/` (MLP en bfloat4_b, atención en bfloat8_b, resto bf16; 7.164 GB) y `bfp8-packed/` (atención y MLP en bfloat8_b, resto bf16; 9.881 GB).

La ficha se centra en la variante cuantizada para Tensix; los datos de arquitectura, contexto y capacidades provienen de la model card del modelo base Qwen3-8B, que se ha replicado parcialmente en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso, decodificación autoregresiva, GQA (32 cabezas Q / 8 KV), 36 capas |
| Parametros totales | 8.2B (6.95B sin embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 tokens con YaRN |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` y `bfloat8_b` (formato propietario de Tensix, empaquetado en teselas); el resto en `bf16` |
| Idiomas soportados | No disponible en el repo cuantizado; el modelo base declara 100+ idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles (`bfp4-packed/`, `bfp8-packed/`); desembalables a bf16 para Transformers |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Qwen3-8B: transformer causal denso de 36 capas, con atención por grupos de consulta (32 cabezas Q, 8 KV) que reduce la memoria del KV cache, 8.2B parámetros totales (6.95B sin contar embeddings) y una ventana de contexto de 32.768 tokens nativa extensible a 131.072 con codificación rotatoria ajustada por YaRN. El modelo base se entrenó en dos fases (preentrenamiento y post-entrenamiento) y soporta alternancia de modo pensamiento y no pensamiento; no se detalla en la información disponible la composición del dataset, el volumen de tokens ni si se empleó RLHF o DPO.

La innovación de esta exportación no está en el entrenamiento, sino en la cuantización: se aplica block floating point empaquetado en teselas (BFP) sobre los bloques de atención y MLP, dejando capas sensibles en bf16. Según la model card, la variante `bfp4-packed/` obtiene una divergencia KL media de 0.0342 y la `bfp8-packed/` de 0.0010, medidas sobre 16.240 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano). Se declara paridad greedy 32/32 en 1 chip, en tensor paralelo de 2 (TP2) y en bfp8 con TP4.

## Capacidades
- Generación de texto autoregresiva con cambio entre modo pensamiento (razonamiento complejo, matemáticas, código) y modo no pensamiento dentro del mismo modelo.
- Razonamiento matemático y lógico y generación de código, según las evaluaciones declaradas por Qwen3 en su blog.
- Soporte declarado de integración con herramientas externas y de flujos de agentes de múltiples pasos en ambos modos.
- Seguimiento de instrucciones y conversación multi-turno con alineación de preferencias humanas.
- Multilingüismo declarado de más de 100 idiomas y dialectos en el modelo base, con traducción y seguimiento de instrucciones multilingües.
- Capacidad específica del export: inferencia sobre NPU Tensix con cuantización BFP en tiles, ejecutable mediante `tensix-runner` v0.2.0 o posterior.

## Casos de uso
- Inferencia sobre NPU Tenstorrent en entornos de eficiencia energética: despliegue en un único chip Blackhole p300c con consumo medido de 80,8 W para la variante bfp4, adecuado para servidores con presupuesto térmico restringido.
- Escalado vertical con tensor paralelo: uso de TP2 o TP4 en TT-QuietBox 2 para alcanzar entre 109 y 95 tokens/s de generación a contexto largo (d4096) según configuración.
- Generación de código asistida con modelo denso de 8.2B y contexto de 32K: integración en herramientas de autocompletado y revisión que requieran archivos completos o varios ficheros a la vez.
- Atención al cliente multi-turno: la ventana de 32.768 tokens permite arrastrar historiales largos sin resumir; el modo no pensamiento reduce latencia en respuestas simples.
- Agentes con uso de herramientas: el modelo base declara soporte de llamada a herramientas y de razonamiento multi-paso, aprovechable en automatización de tareas con APIs externas.
- Procesamiento de documentos extensos traducidos o resumidos: con YaRN hasta 131.072 tokens se pueden atacar informes, contratos o artículos largos en un único contexto.
- Evaluación e investigación de cuantización BFP: los dos paquetes permiten comparar 0.0342 de KL medio (bfp4) frente a 0.0010 (bfp8) bajo el mismo motor de ejecución.

## Benchmarks y rendimiento
La model card no publica resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K) para esta exportación. Sí incluye mediciones de rendimiento en hardware Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Consumo (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 3.864 | 68,86 | 60,61 | 80,8 | 1,109 |
| bfp4-packed | 2 (TP2) | 5.554 | 109,79 | 94,84 | 147,9 | 1,266 |
| bfp4-packed | 4 (TP4) | 7.859 | 86,46 | 93,51 | 207,8 | 2,106 |
| bfp8-packed | 1 | 3.594 | 53,64 | 48,27 | 81,9 | 1,503 |
| bfp8-packed | 2 (TP2) | 4.992 | 84,28 | 75,05 | 147,8 | 1,646 |
| bfp8-packed | 4 (TP4) | 6.974 | 95,41 | 85,83 | 239,1 | 2,343 |

Métricas de fidelidad declaradas: divergencia KL media de 0.0342 para bfp4-packed y de 0.0010 para bfp8-packed sobre 16.240 posiciones de WikiText-2 y Wikipedia en coreano.

## Requisitos de hardware
- Tamaño en disco: 7.164 GB (`bfp4-packed/`) y 9.881 GB (`bfp8-packed/`); el repositorio completo ocupa 14.5 GB.
- Hardware objetivo: NPU Tensix de Tenstorrent (Blackhole p300c, TT-QuietBox 2), con `ttnn 0.83.0` y `tensix-runner` v0.2.0 o superior. No se indica compatibilidad directa con GPU NVIDIA o AMD.
- Consumo medido: 80,8 W (bfp4, 1 chip) hasta 239,1 W (bfp8, 4 chips).
- Despliegue: `tensix-runner run` sobre las carpetas empaquetadas; alternativamente, desembalaje a bf16 con `python -m tensix_bfp.packed unpack` (paquete `tensix-bfp-gptq`) para ejecutar en Transformers con GPU o CPU convencionales, aunque no se publican requisitos de VRAM para esa ruta.
- No se especifican requisitos de VRAM estimados para GPU en la información disponible; el repo no indica qué GPU consumer podrían admitir la versión desempaquetada.
- Latencia y throughput: véase la tabla de benchmarks anterior, medida en Blackhole p300c con batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia |
|---|---|---|---|---|
| `hletrd/Qwen3-8B-Tensix-BFP4` | 8.2B | 32.768 (131.072 con YaRN) | BFP4/BFP8 en tiles, NPU Tensix | Apache 2.0 |
| `Qwen/Qwen3-8B` (base) | 8.2B | 32.768 (131.072 con YaRN) | bf16, GPU/CPU estándar | Apache 2.0 |
| `Qwen3-8B-Tenstorrent-Tensix` (Xylolabs) | 8.2B | 32.768 (131.072 con YaRN) | BFP4/BFP8 en tiles, NPU Tensix | Apache 2.0 |

No se dispone de otros modelos comparables cuantizados específicamente para Tensix en la información consultada. La diferencia entre las dos variantes listadas de Tensix es la procedencia del usuario (Xylolabs frente a `hletrd`); no se especifican diferencias técnicas entre ambas en el material disponible.

## Limitaciones y advertencias
- Licencia Apache 2.0 heredada del modelo base; las modificaciones se listan en `NOTICE`. Uso comercial permitido, pero conserve el aviso de licencia y los avisos de marcas.
- El proyecto se declara comunitario e independiente, sin afiliación a Tenstorrent Inc. Los nombres Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- La cuantización introduce pérdida: KL media 0.0342 en el paquete bfp4 frente a 0.0010 en bfp8; para aplicaciones sensibles a la precisión se recomienda evaluar bfp8 o desembalar a bf16.
- No hay datos publicados de benchmarks de tarea (MMLU, HumanEval, GSM8K) para esta cuantización, solo KL y métricas de throughput.
- Solo se ha validado en hardware Tensix con `tensix-runner`; la ruta a GPU/CPU mediante desembalaje a bf16 no está cuantificada en consumo ni en rendimiento.
- Riesgo de alucinación y sesgos propios del modelo base Qwen3-8B; no hay evaluación específica de sesgo del modelo cuantizado.
- Compatibilidad de librería: el modelo base requiere `transformers>=4.51.0` (con versiones anteriores aparece `KeyError: 'qwen3'`).
- El idioma de la información de idiomas no está especificado en el repo cuantizado; las métricas KL se limitan a inglés y coreano.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- README del modelo base citado: https://huggingface.co/Qwen/Qwen3-8B/blob/b968826d9c46dd6066d109eabc6255188de91218/README.md
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-tenstorrent-tensix/
- Motor de ejecución `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Código de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper 1: https://arxiv.org/abs/2309.00071
- Paper 2: https://arxiv.org/abs/2505.09388
