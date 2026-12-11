# Lumnus/Qwen4-35B-A3B-W4A8-AutoRound

## Resumen

Qwen4-35B-A3B-W4A8-AutoRound es un checkpoint cuantizado del modelo multimodal Qwen4-35B-A3B desarrollado por el equipo Qwen. La cuantización la firma Lumnus, un tercero no afiliado a Qwen, Intel ni al proyecto vLLM, usando una bifurcación propia de la herramienta AutoRound de Intel. El resultado es un modelo en formato compressed-tensors con expertos enrutados en INT4, partes densas en INT8 (W8A8), cabecera MTP y tabla n-gram PLE también en INT8, y activaciones INT8 dinámicas por token. El router y la torre de visión se mantienen en BF16.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con arquitectura qwen4_moe y pipeline image-text-to-text, lo que indica capacidades multimodales de entrada imagen-texto. El nombre comercial sugiere 35B parámetros totales con 3B activos, aunque los pesos safetensors del repositorio suman 8.157.080.211 parámetros, un dato que conviene contrastar con la model card del modelo base. El contexto anunciado en los presets del kit de Lumnus alcanza 262.144 tokens.

La relevancia de esta ficha es doble: por un lado, documenta una cuantización W4A8 pensada para hardware Intel Arc Pro B70 y GPUs con soporte INT4/INT8 (incluidas NVIDIA Ampere como la RTX 3090); por otro, expone resultados medidos de decodificación especulativa y capacidad de caché KV que permiten evaluar su viabilidad en producción. El repositorio tiene, en el momento de la consulta, cero descargas y cero likes, por lo que se trata de un artefacto reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 8.157.080.211 (según safetensors del repo); el nombre indica 35B, discrepancia no aclarada |
| Parametros activos | 3B (según nomenclatura A3B del nombre); no confirmado en la model card |
| Longitud de contexto | 262.144 tokens (presets del kit b70.8-rc2) |
| Tipos de cuantizacion | W4A8: expertos enrutados INT4, densas/MTP/PLE en INT8, activaciones INT8 dinámicas por token, router y visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors; tabla PLE en `ple_ngram_int8_rowscale.safetensors` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con arquitectura qwen4_moe y capacidades multimodales (pipeline image-text-to-text). La model card del checkpoint cuantizado no detalla la composición del dataset de entrenamiento ni el número de tokens, y tampoco indica si hubo RLHF o DPO; esa información correspondería a la model card del modelo base, que no se ha proporcionado. Sí se menciona la existencia de una cabecera MTP (multi-token prediction) integrada y de una tabla n-gram PLE (probablemente positional language encoding o similar) empaquetada como INT8 con 21 GB.

La innovación técnica de esta ficha es la cuantización: Lumnus aplica AutoRound con el redondeo de activaciones INT8 dentro del bucle de ajuste (200 iteraciones), lo que produce un checkpoint W4A8 en formato compressed-tensors. Los expertos enrutados quedan en INT4, mientras que las capas densas, la cabecera MTP y la tabla PLE se mantienen en INT8; el router y la torre de visión permanecen en BF16 para preservar la calidad de enrutamiento y de percepción visual. El autor incluye además un drafter de decodificación especulativa (Qwen4-35B-A3B-Dflash2-INT8) y señala que la cabecera MTP INT8 integrada también funciona como alternativa.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, con modo de pensamiento (thinking) desactivable en las mediciones del autor.
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque la visión está presente en el checkpoint pero no probada según el autor.
- Predicción multi-token (MTP) para decodificación especulativa y aceleración de inferencia.
- Decodificación especulativa con drafter externo DFlash2 INT8, con tasas medidas de 5,58 tokens por paso de draft en código y 2,05 en prosa.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Servicio de chat conversacional de contexto largo: con 262.144 tokens de ventana y una caché KV medida de 2.533.834 tokens en 2 tarjetas Arc Pro B70, el modelo puede mantener sesiones extensas o procesar documentos completos sin truncar.
- Asistente de código en producción: la decodificación medida de 373,7 tok/s en el conjunto de código con 5,58 tokens por paso de draft lo hace adecuado para autocompletado y generación de parches en pipelines de CI/CD.
- Procesamiento de documentación técnica extensa: la ventana de 262K tokens permite resumir y consultar manuales, contratos o bases de conocimiento sin fragmentación agresiva.
- Despliegue en hardware Intel Arc: el kit b70-flash-next con presets para 1 o 2 tarjetas Arc Pro B70 permite servir el modelo en estaciones de trabajo con GPU Intel, un nicho con pocas alternativas cuantizadas optimizadas.
- Inferencia en GPUs de consumo con soporte INT4/INT8: el autor indica compatibilidad con NVIDIA Ampere (RTX 3090) y posteriores, lo que abre la puerta a prototipos y demos en hardware asequible.
- Evaluación comparativa de cuantizaciones: al publicar MMLU (0,789) y TruthfulQA MC1 (0,799) con configuración concreta, sirve como referencia para medir la degradación de una cuantización W4A8 frente al modelo base en BF16.
- Generación de prosa y contenido editorial a mayor velocidad: 133,4 tok/s en el conjunto de prosa con 2,05 tokens por paso de draft, suficiente para borradores y resúmenes interactivos.

## Benchmarks y rendimiento

Resultados publicados por el autor con 2 x Arc Pro B70, motor del kit l35 (línea vLLM 0.35.0rc2), atención densa, drafter DFlash2 INT8 y thinking desactivado:

| Medida | Resultado |
|---|---|
| MMLU (800 preguntas) | 0,789 |
| TruthfulQA MC1 (790 preguntas) | 0,799 |
| Decodificación, conjunto de código | 373,7 tok/s (5,58 tokens por paso de draft) |
| Decodificación, conjunto de prosa | 133,4 tok/s (2,05 tokens por paso de draft) |
| Prompt de 32K, tiempo hasta el primer token | 3,36 s (9.477 tok/s) |
| Capacidad de caché KV | 2.533.834 tokens |

No se han publicado en la información disponible resultados de HumanEval, GSM8K ni comparaciones directas con el modelo base en BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 42,9 GB, de los cuales 21 GB corresponden a la tabla PLE en INT8. Como orientación, el checkpoint completo requiere al menos esa huella más la caché KV, que en la configuración medida alcanza 2,5 millones de tokens.
- GPU recomendadas por el autor: Intel Arc Pro B70 (1 o 2 tarjetas) con el kit b70-flash-next, rama b70.8-rc2.
- Otras GPU compatibles: cualquier GPU con soporte INT4/INT8, incluidos otros modelos Intel, AMD y NVIDIA Ampere (RTX 3090) o posteriores.
- ¿Cabe en GPU de consumo? No confirmado; la RTX 3090 (24 GB) se menciona como compatible con la cuantización, pero el tamaño del checkpoint (42,9 GB) sugiere que no cabe entera en una sola tarjeta de 24 GB sin offload o sharding.
- Opciones de despliegue: vLLM (`vllm serve ... --trust-remote-code`), kit b70-flash-next con presets para 1 o 2 tarjetas, y cualquier motor que cargue checkpoints AutoRound/compressed-tensors INT4/INT8.
- Latencia y throughput: 3,36 s hasta el primer token con prompt de 32K y 9.477 tok/s de prefill; 373,7 tok/s en código y 133,4 tok/s en prosa en la configuración de 2 x Arc Pro B70.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4A8-AutoRound (este) | 8,16B en safetensors (nombre 35B-A3B) | 262.144 | Apache 2.0 | safetensors compressed-tensors W4A8 | Cuantización de tercero, optimizada para Intel Arc |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos según nombre | no disponible | Apache 2.0 | safetensors BF16 | Referencia de calidad sin cuantizar; sin datos de benchmarks en la información disponible |
| Lumnus/Qwen4-35B-A3B-Dflash2-INT8 (drafter) | no disponible | no disponible | Apache 2.0 | safetensors INT8 | Drafter de decodificación especulativa, no un modelo completo comparable |
| RadixArk/Qwen4-35B-A3B-Dflash2 (upstream del drafter) | no disponible | no disponible | Apache 2.0 | no disponible | Origen del drafter; sin datos de rendimiento en la información disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, licencia y formato.

## Limitaciones y advertencias

- La visión está presente en el checkpoint pero no ha sido probada; el motor medido por el autor funciona solo con lenguaje.
- El codificador de chat del modelo base rechaza algunos valores de `reasoning_effort`; el autor recomienda mapearlos en la pasarela de despliegue.
- Discrepancia entre el nombre (35B-A3B) y los parámetros reales de los safetensors (8,16B): conviene verificar la model card del modelo base antes de dimensionar infraestructura.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta; es un artefacto reciente y sin validación comunitaria.
- La cuantización W4A8 puede degradar la calidad frente al modelo base en BF16; los benchmarks publicados (MMLU 0,789, TruthfulQA MC1 0,799) no incluyen comparación directa con el base.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de los modelos generativos.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero Lumnus no está afiliado a Qwen, Intel ni al proyecto vLLM; la atribución al modelo base y a las herramientas de cuantización es responsabilidad del usuario.
- El rendimiento medido corresponde a una configuración muy concreta (2 x Arc Pro B70, motor l35, drafter DFlash2); no es extrapolable a otros motores o hardware sin medición propia.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Lumnus/Qwen4-35B-A3B-W4A8-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2 INT8: https://huggingface.co/Lumnus/Qwen4-35B-A3B-Dflash2-INT8
- Drafter upstream (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Kit de despliegue b70-flash-next (rama b70.8-rc2): https://github.com/Lumnus/b70-flash-next/tree/b70.8-rc2
- Bifurcación de AutoRound de Lumnus: https://github.com/Lumnus/auto-round
- AutoRound de Intel: https://github.com/intel/auto-round
