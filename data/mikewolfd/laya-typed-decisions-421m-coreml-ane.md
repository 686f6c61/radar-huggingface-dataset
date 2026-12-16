# mikewolfd/laya-typed-decisions-421m-coreml-ane

## Resumen

Laya-Typed-421M es un modelo de decisiones tipadas de 421 millones de parámetros, desarrollado por ConvAI Innovations a partir de la familia ModernBERT y publicado como base en `convaiinnovations/laya-typed-decisions`. Esta ficha corresponde a una conversión comunitaria de `mikewolfd` que empaqueta el modelo en un bundle multifunción de Core ML cuantizado en W8A16, con seis formas de secuencia precompiladas (`s64`, `s128`, `s192`, `s256`, `s384` y `s512`), orientado a ejecución íntegra en el Neural Engine (ANE) de los chips Apple Silicon.

El objetivo de esta variante no es ofrecer un modelo conversacional, sino un motor de clasificación y decisión de baja latencia para pipelines de agentes y sistemas de atención al cliente: el modelo produce decisiones tipadas (por ejemplo, detección de fin de turno o selección de acciones estructuradas) sobre entradas de texto cortas. Su relevancia radica en que demuestra que un encoder de 421M puede colocarse al 100 % en el ANE (10.538 de 10.538 operaciones en `CPU_AND_NE`, sin fallback a CPU ni GPU) y superar en rendimiento a alternativas como `mlx-embeddings` o bundles Core ML de cuatro buckets en hardware Apple de gama M4 y M5.

La licencia es Apache 2.0 y el repositorio ocupa 0,5 GB. No se publican datos de idiomas soportados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo encoder (ModernBERT), con cabezas de decisión tipadas |
| Parametros totales | 421M (según el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 512 tokens por función (buckets s64, s128, s192, s256, s384, s512) |
| Tipos de cuantizacion | W8A16 (pesos en 8 bits, activaciones en 16 bits); embeddings FP16 en `laya_typed_emb_f16.npz` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML compilado (`.mlmodelc` multifunción de 6 buckets) + embeddings FP16 en `.npz` |

## Arquitectura y entrenamiento

El modelo base es un encoder ModernBERT de 421M de parámetros, adaptado por ConvAI Innovations para emitir decisiones tipadas en lugar de representaciones genéricas. La conversión de `mikewolfd` conserva la topología del encoder y la empaqueta como un único `mlmodelc` multifunción con seis funciones (`s64` a `s512`), de modo que el runtime selecciona la forma de entrada más adecuada sin recompilar el grafo.

Las innovaciones técnicas documentadas se centran en la conversión a Core ML y la precisión numérica: LayerNorm centrado en dos pasadas con escalas protegidas (`base_inv_scale=4.0` en `tok_emb`, `s_eff_floor=1/128` en capas 14-18, `max_ln_gain=4.0` en capas 19-27 y `base_inv_scale=0.0625` en cabeza y scorer), eliminación de `common::fuse_layernorm_or_instancenorm` tras la cuantización de pesos y un `mb.einsum` con cabeza dividida. Estas medidas permiten que las 10.538 operaciones del grafo se asignen íntegramente a `CPU_AND_NE` sin operaciones de respaldo en GPU o CPU.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Clasificación y decisión tipada sobre texto: el modelo emite decisiones estructuradas (acciones, etiquetas o señales de fin de turno) en lugar de texto libre.
- Detección de fin de turno (EOT) en diálogos, con métricas reportadas de hasta 18,59 u/s en heterogéneo ANE+GPU sobre Apple M5.
- Procesamiento por lotes de entradas cortas y mixtas: los benchmarks cubren formas `1x_s64`, `1x_short`, `8x_512`, `64x_short` y `64x_mixed`.
- Ejecución acelerada en Apple Silicon: ruta pura ANE (`laya-ane`) y ruta heterogénea ANE+GPU (`laya-hetero`) mediante el paquete `fast-silicon`.
- Compatibilidad con MLX en GPU mediante el backend `LayaMlxGpuBackend` (W8 g64).
- No se documentan capacidades de generación de texto, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Detección de fin de turno en asistentes conversacionales: el modelo decide si el usuario ha terminado de hablar en diálogos multi-turno, usando los buckets de 64 a 512 tokens para cubrir desde intervenciones cortas hasta contextos largos con latencia de milisegundos en ANE.
- Enrutado de intenciones en agentes: clasifica la entrada del usuario en acciones tipadas (por ejemplo, consultar base de datos, escalar a humano o responder directamente) y alimenta el orquestador del agente sin invocar un LLM generativo.
- Moderación y filtrado en local: al ejecutarse íntegramente en el Neural Engine, permite clasificar contenido sensible en dispositivos Apple sin enviar datos a la nube, con un consumo de memoria de 1,52-1,59 GB en modo ANE.
- Clasificación de tickets de soporte en lotes: con la forma `64x_short` y la ruta heterogénea se alcanzan 318,4 q/s en Base M5, adecuado para preclasificar colas de correos o tickets antes de su asignación.
- Preprocesado en pipelines de RAG: el modelo puede etiquetar consultas y fragmentos cortos (hasta 512 tokens) para decidir si requieren recuperación, reescritura o respuesta directa, actuando como filtro previo a un modelo mayor.
- Inferencia en portátiles y dispositivos sin GPU dedicada: el bundle ANE permite desplegar esta etapa de decisión en Mac con chip M4 o M5 manteniendo 10,5-18,2 q/s en cargas mixtas, sin depender de servidores externos.
- Evaluación de diálogos en investigación: la configuración `rl_agent_config.json` incluida sugiere su uso como componente de decisión en entornos de agentes con refuerzo, donde la latencia de la política condiciona el bucle de entrenamiento o evaluación.

## Benchmarks y rendimiento

Rendimiento en la matriz de seis formas (q/s y tiempo por lote) sobre Base M5 24 GB y M4 Pro 48 GB:

| Forma | Base M5 GPU | Base M5 ANE | Base M5 Hetero | M4 Pro GPU | M4 Pro ANE | M4 Pro Hetero |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `1x_s64` | 97,1 q/s (10,30 ms) | 153,1 q/s (6,53 ms) | 152,9 q/s (6,54 ms) | 112,7 q/s (8,87 ms) | 195,7 q/s (5,11 ms) | 187,7 q/s (5,33 ms) |
| `1x_short` | 83,5 q/s (11,97 ms) | 153,1 q/s (6,53 ms) | 153,2 q/s (6,53 ms) | 78,2 q/s (12,80 ms) | 196,6 q/s (5,09 ms) | 185,5 q/s (5,39 ms) |
| `8x_512` | 30,4 q/s (263,37 ms) | 23,4 q/s (342,53 ms) | 46,3 q/s (172,71 ms) | 11,8 q/s (679,27 ms) | 21,2 q/s (377,09 ms) | 28,2 q/s (284,21 ms) |
| `64x_short` | 303,6 q/s (210,78 ms) | 155,4 q/s (411,94 ms) | 318,4 q/s (200,98 ms) | 131,3 q/s (487,51 ms) | 196,7 q/s (325,34 ms) | 193,2 q/s (331,27 ms) |
| `64x_mixed` | 81,6 q/s (783,95 ms) | 63,5 q/s (1.008,38 ms) | 110,6 q/s (578,90 ms) | 33,0 q/s (1.939,23 ms) | 62,2 q/s (1.028,97 ms) | 51,4 q/s (1.244,54 ms) |

Comparativa frente a motores alternativos en el conjunto Tier-1 de 1.400 ítems:

| Host | Motor | Correctos / 1.400 (`S_obj,e2e`) | Throughput | Tiempo total | EOT (u/s) | Memoria |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| Base M5 | Proyecto `laya-hetero` (ANE + GPU) | 704 (0,5029) | 37,0 q/s | 37,9 s | 18,59 | 3,72 GB |
| Base M5 | Stock `mlx-embeddings` ModernBERT 8-bit GPU | 702 (0,5014) | 18,9 q/s | 73,9 s | 9,50 | 1,88 GB |
| Base M5 | Proyecto `laya-ane` (6 buckets) | 711 (0,5079) | 18,2 q/s | 76,7 s | 9,27 | 1,59 GB |
| Base M5 | `NMTZ` Core ML (4 buckets) | 699 (0,4993) | 15,8 q/s | 88,4 s | 7,91 | 2,73 GB |
| M4 Pro | Proyecto `laya-hetero` (ANE + GPU) | 707 (0,5050) | 23,6 q/s | 59,3 s | 11,93 | 3,30 GB |
| M4 Pro | `NMTZ` Core ML (4 buckets) | 699 (0,4993) | 15,2 q/s | 92,0 s | 7,60 | 2,94 GB |
| M4 Pro | Stock `mlx-embeddings` ModernBERT 8-bit GPU | 703 (0,5021) | 10,7 q/s | 130,7 s | 5,38 | 2,00 GB |
| M4 Pro | Proyecto `laya-ane` (6 buckets) | 711 (0,5079) | 10,5 q/s | 133,1 s | 5,34 | 1,52 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 1,52-1,59 GB en modo ANE puro; 3,30-3,72 GB en modo heterogéneo ANE+GPU; 1,88-2,00 GB para la referencia `mlx-embeddings` en GPU.
- GPU recomendadas: exclusivamente Apple Silicon; los datos publicados cubren Base M5 con 24 GB y M4 Pro con 48 GB.
- Compatibilidad con GPU de consumo: el bundle está pensado para el Neural Engine de Apple, no para GPU NVIDIA o AMD. La ruta MLX GPU (`LayaMlxGpuBackend`) también requiere Apple Silicon.
- Opciones de despliegue: paquete `fast-silicon` (`fast-decision-models`) con los backends `laya-ane` y `laya-hetero`, además de MLX en GPU. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 5,09-6,53 ms por consulta individual en M4 Pro y Base M5 respectivamente con ANE; hasta 318,4 q/s en `64x_short` heterogéneo en Base M5 y 37,0 q/s en la carga Tier-1 mixta de 1.400 ítems.

## Comparativa con modelos similares

| Modelo / motor | Parámetros | Contexto | Rendimiento (Tier-1, 1.400 ítems) | Licencia | Disponibilidad |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Laya-Typed-421M Core ML ANE (este) | 421M | Hasta 512 tokens por bucket | 711 correctos (0,5079); 18,2 q/s ANE en M5; 1,59 GB | Apache 2.0 | Hugging Face (`mikewolfd/laya-typed-decisions-421m-coreml-ane`) |
| `mlx-embeddings` ModernBERT 8-bit GPU | 421M (ModernBERT) | Hasta 512 tokens | 702 correctos (0,5014); 18,9 q/s en M5; 1,88 GB | no disponible | Librería `mlx-embeddings` |
| `NMTZ` Core ML (4 buckets) | no disponible | 4 buckets, hasta 512 tokens | 699 correctos (0,4993); 15,8 q/s en M5; 2,73 GB | no disponible | Bundle Core ML de terceros |
| `convaiinnovations/laya-typed-decisions` (base) | 421M | Hasta 512 tokens | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni responde preguntas; su salida son decisiones tipadas, por lo que no debe emplearse como chatbot.
- Sesgos conocidos: no se documentan en la información disponible; al derivar de un encoder entrenado por terceros, hereda los sesgos del modelo base.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la precisión de clasificación reportada es modesta (alrededor del 50 % en la métrica `S_obj,e2e` del conjunto Tier-1), insuficiente para decisiones críticas sin verificación.
- Limitaciones de contexto: la ventana máxima es de 512 tokens; entradas más largas deben truncarse o dividirse antes de la inferencia.
- Idiomas: no se especifican idiomas soportados; conviene validar el comportamiento en castellano antes de usarlo en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; el modelo base y esta conversión comparten licencia, pero deben revisarse las dependencias de `fast-silicon`.
- Dependencia de plataforma: el bundle Core ML solo funciona en Apple Silicon con Neural Engine; no hay ruta documentada para Linux, Windows o GPU NVIDIA.
- Caveats de producción: los benchmarks se midieron en condiciones específicas (Base M5 en reposo, M4 Pro con `--allow-contended`), por lo que el rendimiento real puede variar con la carga del sistema; el autor no reporta métricas de calibración ni de robustez ante entradas fuera de distribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye una model card propia más allá del README técnico, lo que reduce la trazabilidad del proceso de conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikewolfd/laya-typed-decisions-421m-coreml-ane
- Modelo base: https://huggingface.co/convaiinnovations/laya-typed-decisions
- Repositorio `fast-silicon`: https://github.com/mikewolfd/fast-silicon
