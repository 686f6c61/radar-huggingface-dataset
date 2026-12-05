# kurcontko/Bielik-11B-v3.1-NVFP4-mix

## Resumen

Bielik-11B-v3.1-NVFP4-mix es una cuantización mixta NVFP4 del modelo instructivo polaco speakleash/Bielik-11B-v3.1-Instruct, publicada por el usuario comunitario kurcontko. No es un modelo entrenado desde cero, sino un checkpoint comprimido con GPTQ y el formato compressed-tensors, pensado para servir con vLLM sobre GPUs Blackwell (sm_120/sm_121). Su objetivo es reducir el peso del modelo de 20,8 GiB en BF16 a 6,82 GiB manteniendo una fidelidad notablemente superior a la cuantización NVFP4 oficial del mismo modelo base.

La receta es híbrida: la mayoría de capas lineales usan NVFP4 con activaciones W4A4, grupo de tamaño 16 y escalas FP8 E4M3, mientras que las proyecciones de atención (q/k/v/o) de las 36 capas más sensibles se mantienen en FP8 W8A8 con activaciones dinámicas por token. La cabeza lm_head permanece en BF16. El resultado es un modelo de 6.471.176.192 parámetros reales en safetensors, con licencia Apache 2.0 heredada del modelo base.

Es relevante ahora porque demuestra que una cuantización mixta bien calibrada puede acercarse al BF16 más que la cuantización oficial, y porque está diseñada para combinarse con decodificación especulativa DFlash (modelo borrador speakleash/Bielik-11B-v3.1-DFlash2), multiplicando el throughput en despliegues con múltiples peticiones concurrentes. Está orientado a texto en polaco e inglés, con soporte multilingüe adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, según tag `llama`); cuantización compressed-tensors mixta NVFP4/FP8 |
| Parámetros totales | 6.471.176.192 (según safetensors) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens en la configuración medida; el modelo base soporta hasta 32768 |
| Tipos de cuantización | NVFP4 W4A4 (grupo 16, escalas FP8 E4M3) en la mayoría de lineales; FP8 W8A8 (activaciones dinámicas por token) en q/k/v/o de 36 capas; lm_head en BF16; GPTQ como método de calibración |
| Idiomas soportados | pl, en, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (servido por vLLM) |
| Tamaño en disco | 6,82 GiB (frente a 20,8 GiB en BF16 y 6,20 GiB de la NVFP4 oficial) |
| Hardware nativo | GPUs Blackwell: sm_120 (RTX 5070 Ti) y sm_121 (DGX Spark / GB10) |
| Modelo base | speakleash/Bielik-11B-v3.1-Instruct |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de la familia Llama (etiqueta `llama` en los metadatos), ajustado para instrucciones por SpeakLeash y ACC Cyfronet AGH. Sobre ese checkpoint, kurcontko aplicó una cuantización post-entrenamiento con GPTQ y el toolkit llm-compressor, generando pesos en formato compressed-tensors. La innovación principal no está en el entrenamiento sino en la asignación no uniforme de precisión: las capas 0–20, 25–38 y 40 reciben FP8 en sus proyecciones de atención por ser las más sensibles a la cuantización agresiva, mientras que el resto de lineales se comprimen a NVFP4. La cabeza de salida se deja en BF16 para preservar la distribución del vocabulario.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base dentro de la información proporcionada. Sí se documenta que el checkpoint está preparado para decodificación especulativa DFlash con un modelo borrador independiente, lo que constituye una optimización de inferencia (no de entrenamiento). El chat template es idéntico al del modelo base e inyecta por defecto un system prompt de unos 1000 tokens que incluye la fecha actual; puede desactivarse con `provider_system_prompt: false`. El modo de razonamiento se controla con `reasoning_effort` (none por defecto; low, medium, high, max).

## Capacidades

- Generación de texto conversacional en polaco e inglés, con cobertura multilingüe adicional (la evaluación incluye datos en de, fr, es y uk).
- Razonamiento explícito mediante modo thinking activable por petición con `reasoning_effort`; el modelo emite etiquetas think que los parsers de Bielik separan en un campo `reasoning`.
- Tool calling / function calling con formato propio `<tool_call>…</tool_call>`, soportado en vLLM 0.24 o superior mediante los parsers de speakleash/bielik-tools.
- Comprensión lectora y conocimiento enciclopédico en polaco (Belebele, ARC Challenge, Global-MMLU, INCLUDE).
- Análisis de sentimiento en polaco (PolEmo2 in-domain y out-of-domain).
- Razonamiento matemático y generación de código, presentes en el conjunto de evaluación de fidelidad (9 dominios, incluidos code y math).
- Despliegue con decodificación especulativa DFlash2 (15 tokens especulativos, longitud media de aceptación 3,71 tokens por paso).
- Inferencia de alta concurrencia en GPUs Blackwell con kernels nativos W4A4.

## Casos de uso

- Atención al cliente en polaco: el modelo gestiona conversaciones multi-turno con hasta 8192 tokens de contexto en la configuración medida, suficiente para historiales de soporte con system prompt incluido; su fidelidad cercana a BF16 reduce respuestas degradadas por la cuantización.
- Asistentes con tool calling en producción: gracias al soporte de function calling vía parsers de Bielik en vLLM, puede integrarse en flujos que consulten APIs, bases de datos o sistemas internos y devuelvan `tool_calls` estructurados.
- Servicio de inferencia con múltiples clientes concurrentes: con DFlash2 alcanza 582 tok/s agregados en una RTX 5070 Ti con 4 clientes, lo que lo hace adecuado para endpoints compartidos de bajo coste por token.
- Procesamiento de documentos y clasificación: tareas de comprensión lectora y conocimiento (Belebele 84,7; Global-MMLU-PL 62,1) permiten usarlo para extracción de información y QA sobre corpus polacos.
- Análisis de opiniones y moderación de contenido en polaco: los resultados en PolEmo2 (F1 75,8 in-domain, 70,2 out-of-domain) lo hacen utilizable para clasificación de sentimiento, con la advertencia de que esta métrica es ruidosa.
- Despliegue en hardware de borde Blackwell: con 6,82 GiB cabe en una DGX Spark / GB10 (sm_121) o en una RTX 5070 Ti de 16 GB, habilitando asistentes locales en polaco sin depender de la nube.
- Evaluación comparativa de cuantizaciones: sirve como referencia de receta mixta NVFP4/FP8 para equipos que quieran replicar el pipeline con llm-compressor sobre otros modelos Llama.

## Benchmarks y rendimiento

Fidelidad frente a BF16 (datos del autor, intervalos de confianza al 95 % con 2000 remuestreos bootstrap):

| Métrica | Este modelo | NVFP4-GPTQ uniforme | NVFP4 oficial |
|---|---|---|---|
| KL(BF16‖Q), nats/token | 0,0310 [0,0290; 0,0333] | 0,0430 [0,0406; 0,0458] | 0,0593 [0,0562; 0,0626] |
| Concordancia top-1 con BF16 | 0,9615 | 0,9557 | 0,9473 |
| ΔNLL web polaco, nats/token | +0,0274 | +0,0287 | +0,0322 |

Tareas zero-shot con lm-eval 0.4.13 (loglikelihood):

| Tarea | BF16 | Este modelo | NVFP4 oficial |
|---|---|---|---|
| belebele_pol_Latn (acc) | 85,8 | 84,7 | 83,2 |
| arc_challenge_mt_pl (acc) | 49,1 | 47,7 | 47,4 |
| include_base_44_polish (acc) | 66,6 | 66,8 | 64,6 |
| global_mmlu_full_pl (acc) | 63,6 | 62,1 | 60,7 |
| polemo2_in (F1) | 74,8 | 75,8 | 75,2 |
| polemo2_out (F1) | 67,4 | 70,2 | 66,4 |

La diferencia emparejada frente a la NVFP4 oficial, agrupada sobre las 4 tareas de conocimiento (5470 preguntas), es de +1,26 pp [+0,48; +2,14]. En velocidad, con decodificación greedy, hasta 512 tokens nuevos, KV cache en BF16 y max-model-len 8192:

| Hardware | Configuración | 1 cliente (tok/s) | 4 clientes (tok/s) |
|---|---|---|---|
| RTX 5070 Ti 16 GB (vLLM 0.33.0) | sin especulación | 75,9 | 269 |
| RTX 5070 Ti 16 GB | + DFlash2 (15 tokens) | 188 | 582 |

No se han publicado resultados de MMLU estándar, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: 6,82 GiB de pesos; con KV cache BF16 y max-model-len 8192 cabe holgadamente en 16 GB, dejando margen para el modelo borrador DFlash2 y el estado de vLLM.
- GPUs recomendadas: Blackwell exclusivamente para kernels nativos W4A4, es decir, RTX 5070 Ti (sm_120) y DGX Spark / GB10 (sm_121), que son los entornos probados por el autor.
- Cabe en GPU de consumo: sí, en RTX 5070 Ti de 16 GB; no hay datos de funcionamiento en GPUs anteriores a Blackwell con kernels nativos.
- Opciones de despliegue: vLLM (versión 0.33.0 usada en las mediciones; 0.24 o superior para los parsers de tool calling y reasoning), con backend de atención flash_attn y soporte de decodificación especulativa DFlash. No se documenta soporte de llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 75,9 tok/s por petición sin especulación y 269 tok/s agregados con 4 clientes en RTX 5070 Ti; con DFlash2, 188 tok/s por petición y 582 tok/s agregados, con aceptación media de 3,71 tokens por paso.
- El autor no ha probado conjuntamente los parsers de Bielik con DFlash en este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bielik-11B-v3.1-NVFP4-mix (este) | 6,47 B reales | 8192 medido; 32768 en base | compressed-tensors mixto NVFP4/FP8, 6,82 GiB | Apache 2.0 | Hugging Face, comunidad |
| speakleash/Bielik-11B-v3.1-Instruct (BF16) | 11 B (nominal) | 32768 | BF16, 20,8 GiB | Apache 2.0 | Hugging Face, oficial |
| NVFP4 oficial de Bielik-11B-v3.1 | 11 B (nominal) | 32768 | NVFP4 uniforme, 6,20 GiB | Apache 2.0 | Hugging Face, oficial |
| NVFP4-GPTQ uniforme del autor | 11 B (nominal) | 32768 | NVFP4 uniforme | Apache 2.0 | No publicada como checkpoint separado en la información disponible |

Frente a las alternativas, este checkpoint ocupa 0,62 GiB más que la NVFP4 oficial pero mejora en las 9 áreas de prompt evaluadas y en las 4 tareas de conocimiento, con una KL un 47,7 % menor que la oficial (0,0310 frente a 0,0593). No se dispone de comparación con modelos de otros linajes (por ejemplo, Llama o Mistral en rango 7–13 B) en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización no oficial de comunidad; el crédito del modelo, entrenamiento y template pertenece a SpeakLeash y ACC Cyfronet AGH.
- Los kernels nativos W4A4 requieren GPU Blackwell; en hardware anterior el rendimiento y posiblemente el soporte quedan sin verificar.
- El contexto medido y recomendado por el autor es 8192 tokens, cuatro veces menor que el máximo del modelo base (32768); ampliarlo exige más memoria y no está validado.
- El chat template inyecta por defecto un system prompt de unos 1000 tokens con la fecha actual, lo que consume contexto y puede alterar el comportamiento si no se desactiva.
- Los parsers de tool calling y reasoning no modifican la generación; solo estructuran la respuesta, y su combinación con DFlash no ha sido probada por el autor.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible; la cuantización añade una degradación medible (KL 0,0310 nats/token, ΔNLL +0,0274 en web polaco).
- Las métricas de PolEmo2 son ruidosas según el propio autor y no deben interpretarse como diferencias reales de calidad.
- Cobertura lingüística centrada en polaco e inglés; el rendimiento en otros idiomas no está evaluado de forma específica.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los pesos derivados en despliegues de producción.
- Solo 133 descargas y 1 like en el momento de la consulta: ecosistema de validación muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kurcontko/Bielik-11B-v3.1-NVFP4-mix
- Modelo base: https://huggingface.co/speakleash/Bielik-11B-v3.1-Instruct
- Modelo borrador DFlash2: https://huggingface.co/speakleash/Bielik-11B-v3.1-DFlash2
- Parsers de tool calling y reasoning: https://github.com/speakleash/bielik-tools
- SpeakLeash: https://speakleash.org/
- ACC Cyfronet AGH: https://www.cyfronet.pl/
