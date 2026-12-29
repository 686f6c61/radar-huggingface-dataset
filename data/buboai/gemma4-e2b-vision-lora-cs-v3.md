# BuboAI/gemma4-e2b-vision-lora-cs-v3

## Resumen

`BuboAI/gemma4-e2b-vision-lora-cs-v3` es un adaptador LoRA en FP16 de rango 32 (`scale=1.0000`, `use_rslora=False`) desarrollado por BuboAI y entrenado sobre el modelo base `google/gemma-4-E2B-it`. El repositorio no contiene pesos completos, sino unicamente los tensores del adaptador (96,7 MB en 410 tensores distribuidos en 35 capas), empaquetados de forma unificada para tres runtimes: `mlx-swift-lm` mediante `LoRAContainer`, `BuboCoreMLRunner` con ANE IOSurface y el flujo estandar de `peft` en la subcarpeta `lora_adapter/`.

El adaptador se ha afinado sobre el conjunto `BuboAI/bubo-vlm-sft-v3` con el objetivo de mejorar cuatro capacidades concretas: tool calling con JSON-Schema de OpenAI, integracion con Home Assistant (`hyb5`), citas RAG mediante el bloque `# KNOWLEDGE` y respuestas breves en modo voz, manteniendo fluidez nativa en checo (cs) e ingles (en). La relevancia inmediata es practica: permite incorporar estas capacidades sobre el modelo base sin reentrenar, con un peso adicional de menos de 100 MB y compatibilidad con Apple Silicon.

El estado reportado por el autor es `FINAL COMPLETE`, con una eval loss minima de 1.0038 en el paso 400, una evaluacion posterior al entrenamiento de 8/8 sondas superadas y un diagnostico de rango SVD clasificado como `HEALTHY_MULTI_SUBSPACE` (`eff_rank=13.88/32`, `top1=38.8%`, `||dW||_F=1.0602`). El repositorio tiene 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32, scale 1.0000, `use_rslora=False`) sobre transformer `google/gemma-4-E2B-it`; formato unificado FP16 para MLX y CoreML ANE |
| Parametros totales | No disponible (del adaptador: 96,7 MB en FP16, 410 tensores en 35 capas) |
| Parametros activos | No disponible (el modelo base `gemma-4-E2B-it` no se describe como MoE en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en FP16 |
| Idiomas soportados | Checo (cs) e ingles (en), segun los tags del repositorio y la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (raiz del repo: `adapters.safetensors` + `adapter_config.json`; subcarpeta `lora_adapter/` para PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 con factor de escala 1.0000 y sin RS-LoRA, aplicado sobre las capas del modelo base `google/gemma-4-E2B-it`. El adaptador se exporta en FP16 como un unico fichero de 96,7 MB con 410 tensores repartidos en 35 capas, disenado para ser intercambiable en tiempo de ejecucion por tres runtimes distintos: `mlx-swift-lm` (a traves de `LoRAContainer`), `BuboCoreMLRunner` (mediante `lora_pack` en ANE IOSurface) y PEFT de Hugging Face (subcarpeta `lora_adapter/`). Esta unificacion evita recompilar el adaptador para cada backend y permite alternar entre aceleracion en GPU de Apple Silicon (MLX) y la Neural Engine (CoreML).

El entrenamiento se realizo sobre el conjunto `BuboAI/bubo-vlm-sft-v3`, orientado a instrucciones y formato de salida estructurado. La model card indica que el ajuste cubre tool calling con JSON-Schema de OpenAI, integracion Home Assistant (`hyb5`), citas RAG mediante `# KNOWLEDGE` y concision en modo voz, ademas de fluidez en checo e ingles. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. El autor reporta una eval loss minima de 1.0038 en el paso 400, 8/8 sondas superadas en la evaluacion posterior al entrenamiento y un diagnostico SVD con rango efectivo 13.88 sobre 32, top-1 del 38.8 % y norma de Frobenius del delta de pesos de 1.0602.

## Capacidades

- Generacion de texto y ajuste de estilo conversacional sobre el modelo base `google/gemma-4-E2B-it`.
- Tool calling con esquemas JSON de OpenAI, segun la model card.
- Integracion con Home Assistant mediante el formato `hyb5` citado por el autor.
- Citacion de fuentes en flujos RAG mediante el bloque `# KNOWLEDGE`.
- Respuestas breves orientadas a modo voz.
- Fluidez en checo (cs) e ingles (en).
- Capacidades de vision heredadas del modelo base, segun el nombre del repositorio (`vision`) y el conjunto de entrenamiento (`bubo-vlm-sft-v3`); el detalle no consta en la model card.
- Compatibilidad con tres runtimes: `mlx-swift-lm`, `BuboCoreMLRunner` y PEFT.

## Casos de uso

- Asistentes de voz locales en macOS e iOS: el adaptador se ha ajustado explicitamente para concision en modo voz y se carga como `lora_pack` en CoreML ANE o como `LoRAContainer` en MLX, lo que permite respuestas cortas con latencia baja sin salir del dispositivo.
- Automatizacion de Home Assistant: el ajuste sobre el formato `hyb5` habilita que el modelo traduzca peticiones en lenguaje natural a llamadas a servicios del hogar, gestionando entidades y estados con el esquema propio de la integracion.
- Agentes con tool calling en produccion: la alineacion con JSON-Schema de OpenAI permite enchufar el adaptador a motores de function calling ya existentes sin reescribir los esquemas de herramientas.
- Respuestas RAG con trazabilidad: el bloque `# KNOWLEDGE` permite que el modelo cite el material recuperado dentro de la respuesta, util en asistentes documentales donde el usuario necesita saber de donde sale cada afirmacion.
- Aplicaciones multilingues checo-ingles: el ajuste nativo en ambos idiomas evita traduccion intermedia en productos dirigidos a usuarios checos que consultan documentacion tecnica en ingles.
- Prototipado rapido sobre Apple Silicon: al ser un adaptador de 96,7 MB con configuracion de rango y escala fijas, se puede intercambiar en tiempo de ejecucion entre distintos adaptadores sobre el mismo modelo base sin recargar los pesos completos.
- Analisis de imagenes en local: gracias a la herencia del modelo VLM base y al pipeline `bubo-vlm-sft-v3`, el adaptador se puede usar para tareas que combinen texto e imagen en entornos sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas internas de entrenamiento y validacion del adaptador:

| Metrica | Valor |
|---|---|
| Eval loss minima | 1.0038 (paso 400) |
| Sondas post-entrenamiento | 8/8 superadas |
| Rango efectivo SVD | 13.88 / 32 |
| Top-1 del diagnostico SVD | 38.8 % |
| Norma de Frobenius del delta de pesos | 1.0602 |
| Diagnostico de salud de rango | `HEALTHY_MULTI_SUBSPACE` |

## Requisitos de hardware

- VRAM adicional del adaptador: aproximadamente 96,7 MB en FP16, que se suman a la memoria necesaria para los pesos completos de `google/gemma-4-E2B-it`.
- GPU recomendadas: no disponibles de forma explicita; el repositorio esta etiquetado para Apple Silicon (`apple-silicon`, `mlx`, `coreml`), por lo que el entorno previsto son Macs con chip M.
- Compatibilidad con GPU de consumo: no se documenta. El uso previsto es Apple Silicon y la Neural Engine de Apple via CoreML, no GPUs NVIDIA.
- Opciones de despliegue: `mlx-swift-lm` mediante `LoRAContainer`, `BuboCoreMLRunner` con `lora_pack` en ANE IOSurface y PEFT de Hugging Face con la subcarpeta `lora_adapter/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `BuboAI/gemma4-e2b-vision-lora-cs-v3` | Adaptador LoRA de 96,7 MB sobre `gemma-4-E2B-it` | No disponible | Eval loss 1.0038; 8/8 sondas internas | Apache 2.0 | Hugging Face (0 descargas, 1 like) |
| `google/gemma-4-E2B-it` (modelo base) | No disponible en la informacion | No disponible | No disponible | No disponible | Hugging Face |
| Adaptadores LoRA PEFT genericos de la misma clase | No disponible | No disponible | No disponible | Variable | Hugging Face |

No se dispone de datos publicados para comparar este adaptador con alternativas equivalentes en tamano o tarea.

## Limitaciones y advertencias

- Repositorio sin traccion: 0 descargas y 1 like en el momento de la consulta, lo que reduce la validacion por parte de terceros.
- Las unicas metricas de calidad son internas del autor (eval loss y 8/8 sondas); no hay benchmarks publicados de MMLU, HumanEval, GSM8K ni similares.
- No se documentan sesgos conocidos, pero el entrenamiento sobre un dataset propio (`bubo-vlm-sft-v3`) puede introducir sesgos ligados a la distribucion de ese corpus, sobre todo en formato Home Assistant y citas RAG.
- Riesgo de alucinacion: inherente a un adaptador de instrucciones sobre un VLM de 2B; no hay mediciones de fidelidad de las citas `# KNOWLEDGE`.
- Cobertura de idiomas limitada a checo e ingles segun los tags; no se garantiza un comportamiento correcto en castellano ni en otras lenguas.
- Longitud de contexto no disponible; las tareas multi-turno largas dependen del limite del modelo base, que no se especifica.
- Licencia Apache 2.0 del adaptador, pero conviene verificar las condiciones del modelo base `google/gemma-4-E2B-it` antes de un despliegue comercial.
- Con compatibilidad declarada con MLX y CoreML, el adaptador esta pensado para Apple Silicon; su uso en GPUs NVIDIA no esta documentado.
- Configuracion fija (`r=32`, `scale=1.0000`, `use_rslora=False`): cambiar el rango o la escala exige reentrenar o revisar el adaptador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BuboAI/gemma4-e2b-vision-lora-cs-v3
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Conjunto de entrenamiento citado: `BuboAI/bubo-vlm-sft-v3` (no se ha facilitado URL directa en la informacion disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
