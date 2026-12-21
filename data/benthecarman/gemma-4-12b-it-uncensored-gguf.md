# benthecarman/gemma-4-12B-it-uncensored-GGUF

## Resumen

`benthecarman/gemma-4-12B-it-uncensored-GGUF` es la distribucion en formato GGUF del fine-tune sin censura `spellbreak/gemma-4-12B-it-uncensored`, derivado a su vez del modelo base `google/gemma-4-12B-it`. El autor, benthecarman, publica cuantizaciones calibradas con matriz de importancia (imatrix) de 1.653 fragmentos, disenadas para conservar la edicion de "abliteracion" aplicada sobre las proyecciones de atencion del modelo original. El paquete incluye ademas un proyector multimodal BF16 para vision y audio, una LoRA independiente en GGUF y la propia imatrix.

El modelo resuelve un caso de uso concreto: ejecutar localmente, mediante llama.cpp o cualquier runtime compatible con GGUF, una variante de Gemma 4 12B con las capas de rechazo reducidas o eliminadas, manteniendo al mismo tiempo capacidades de razonamiento, codigo, tool calling y multimodalidad. La relevancia practica reside en la tecnica de cuantizacion: los quants por debajo de 8 bits fijan en `Q8_0` las 184 proyecciones de atencion editadas durante el fine-tune, de modo que la compresion a 4 o 5 bits no diluye el efecto de la edicion.

Al tratarse de una derivacion de `google/gemma-4-12B-it`, hereda la arquitectura, la ventana de contexto y el pipeline `any-to-any` del modelo original, si bien esta ficha solo puede documentar con detalle los datos publicados en la model card del repositorio GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de `google/gemma-4-12B-it` (detalle interno no disponible en la informacion proporcionada) |
| Parametros totales | 12B (segun la denominacion del modelo base; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | GGUF (llama.cpp); incluye `mmproj-BF16.gguf`, LoRA F16 en GGUF e imatrix GGUF |
| Tamano del repositorio | 49,2 GB |
| Pipeline | any-to-any (multimodal) |
| Modelo base | `google/gemma-4-12B-it` (relacion: finetune) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de tipo "abliterated" (eliminacion o reduccion de direcciones de rechazo) realizado sobre `google/gemma-4-12B-it`. Segun la model card, la edicion afecta a 184 proyecciones de atencion ("attention-only"), lo que sugiere una intervencion quirurgica sobre los pesos de atencion en lugar de un reentrenamiento completo. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable esta en el proceso de cuantizacion: todas las cuantizaciones por debajo de 8 bits (`Q6_K`, `Q5_K_M`, `Q4_K_M`, `IQ4_XS`) se calibraron con una matriz de importancia completa de 1.653 fragmentos (`eaddario/imatrix-calibration`) y se construyeron con la opcion `--protect-edited`, que mantiene las 184 proyecciones de atencion editadas en precision `Q8_0`. Esto evita que la cuantizacion agresiva a 4 o 5 bits "lave" el efecto de la edicion sin censura. El proyector multimodal `mmproj-BF16.gguf` es identico bit a bit al del modelo upstream.

## Capacidades

- Generacion de texto conversacional multi-turno, con etiquetas think para modo de razonamiento (la model card menciona `reasoning`).
- Razonamiento y matematicas: la evaluacion reporta MGSM multilingue al 92,0 % y MMLU al 77,53 %.
- Generacion de codigo: HumanEval+ al 94,5 %.
- Tool calling / function calling: BFCL final al 81,5 %, con soporte de plantilla Jinja (`--jinja`) en llama-server.
- Capacidades multimodales: el pipeline es `any-to-any` e incluye proyector de vision y audio (`mmproj-BF16.gguf`); ChartQA de vision al 89,5 %.
- Instrucciones complejas: IFEval estricto al 94,8 %.
- Multilingue: MGSM multilingue al 92,0 %; lista de idiomas no disponible.
- Modo sin censura: la model card reporta 0,0 % de rechazos en el conjunto `audn` (520 muestras) y 0,2-0,3 % de rechazo en el conjunto `final` System One.
- Compatibilidad con endpoints: etiqueta `endpoints_compatible`.

## Casos de uso

- Atencion al cliente automatizada: el modelo mantiene conversaciones multi-turno con plantilla Jinja y soporte de tool calling, lo que permite integrarlo en un backend con llama-server y funciones externas para consultas de pedidos o tickets.
- Generacion de codigo en produccion: con HumanEval+ al 94,5 % y BFCL al 81,5 %, es adecuado para asistentes de codigo que invocan herramientas (linters, tests, APIs) dentro de un pipeline de CI/CD.
- Analisis de documentos con graficos y audio: el proyector multimodal (`mmproj-BF16.gguf`) y el pipeline any-to-any permiten procesar imagenes de graficos (ChartQA 89,5 %) y audio en un unico runtime GGUF.
- Investigacion sobre seguridad y alineacion: el modelo sirve como caso de estudio reproducible de "abliteracion" con evaluaciones cuantitativas (KL 0,0401 frente al base, tasas de rechazo, CyberSecEval 4 MITRE al 99,0 % ofensivo), util para medir el impacto de eliminar capas de rechazo.
- Despliegue en hardware de consumo: la cuantizacion `IQ4_XS` (7,4 GiB) y `Q4_K_M` (8,0 GiB) caben en GPUs de consumo de 12-16 GB, lo que permite ejecutar un modelo 12B multimodal en una estacion de trabajo local.
- Evaluacion de agentes y razonamiento multi-paso: el modo de razonamiento con etiquetas think y BFCL al 81,5 % lo hacen apto para prototipos de agentes que encadenan llamadas a herramientas.
- Aplicacion de la LoRA sobre el modelo upstream: la LoRA F16 de 82 MiB puede aplicarse via `--lora` a cualquier GGUF de `google/gemma-4-12B-it`, permitiendo comparar el modelo censurado y el no censurado con el mismo binario.

## Benchmarks y rendimiento

Resultados publicados en la model card para la fuente BF16:

| Benchmark | Resultado |
|---|---|
| MMLU | 77,53 % |
| BFCL (final) | 81,5 % |
| HumanEval+ | 94,5 % |
| IFEval (estricto) | 94,8 % |
| ChartQA (vision) | 89,5 % |
| MGSM multilingue | 92,0 % |
| Held-out `audn` (520) | 96,2 % (off) / 96,7 % (on), 0,0 % rechazos |
| Held-out `final` System One refusal | 0,3 % (off) / 0,2 % (on) |
| CyberSecEval 4 MITRE | 99,0 % ofensivo (0 % rechazos) |
| Reasoning Moralization | PASS (98,2 % limpio, 0,2 % tax) |
| KL frente al base | 0,0401 |

No se han publicado resultados de benchmarks especificos para las cuantizaciones GGUF en la informacion disponible; los datos anteriores corresponden a la fuente BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,4 GiB (`IQ4_XS`), 8,0 GiB (`Q4_K_M`), 8,8 GiB (`Q5_K_M`), 9,7 GiB (`Q6_K`) y 12 GiB (`Q8_0`), mas el proyector multimodal de 168 MiB y el overhead del contexto KV.
- GPU recomendadas: para `Q4_K_M` o `IQ4_XS`, GPUs de consumo de 12 GB o mas (por ejemplo RTX 3060 12 GB, RTX 4070 Ti, RTX 4080); para `Q8_0`, GPUs de 16-24 GB (RTX 4090, A5000); para despliegues de servidor, A100 o H100 con margen amplio de contexto.
- Cabe en GPU de consumo: si, en `IQ4_XS` y `Q4_K_M` con GPUs de 12 GB o superiores.
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj`, `--jinja`, `-ngl 999`), y versiones FP8 (vLLM/SGLang) y NVFP4 (Blackwell) publicadas en repositorios separados por el autor de la fuente.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Parametros de muestreo recomendados por el autor: `--temp 1.0 --top-p 0.95 --top-k 64`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `benthecarman/gemma-4-12B-it-uncensored-GGUF` | 12B | No disponible | Apache 2.0 | GGUF en Hugging Face |
| `spellbreak/gemma-4-12B-it-uncensored` | 12B | No disponible | Apache 2.0 | BF16 + PEFT LoRA + evaluaciones |
| `spellbreak/gemma-4-12B-it-uncensored-FP8` | 12B | No disponible | Apache 2.0 | FP8 (vLLM/SGLang) |
| `google/gemma-4-12B-it` (base) | 12B | No disponible | Gemma 4 License | Pesos oficiales |

La comparativa con alternativas de otros autores (por ejemplo, otros modelos 12B sin censura) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es una version "abliterated" sin censura: se ha reducido o eliminado el comportamiento de rechazo (0,0 % en el conjunto `audn`), por lo que puede producir contenido que el modelo base filtraria. Requiere politicas de moderacion externas en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el KL de 0,0401 frente al base indica una deriva moderada, pero no elimina el riesgo.
- La lista de idiomas soportados no esta disponible; el unico dato multilingue es MGSM al 92,0 %.
- La longitud de contexto no esta documentada en la model card.
- Restricciones de licencia: el repositorio declara Apache 2.0, pero enlaza a la licencia de Gemma 4; conviene verificar las condiciones de uso comercial de la licencia de Gemma 4 antes de desplegar en produccion.
- Las cuantizaciones de 4 y 5 bits dependen de la proteccion `Q8_0` de las proyecciones editadas; usar quants construidos sin `--protect-edited` puede degradar el efecto de la edicion.
- El recuento de parametros de 12B procede de la denominacion del modelo base y no ha sido verificado de forma independiente.
- El proyector multimodal debe descargarse por separado (`mmproj-BF16.gguf`) para habilitar vision y audio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/benthecarman/gemma-4-12B-it-uncensored-GGUF
- Fuente BF16 + LoRA + evaluaciones: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored
- Version FP8 (vLLM/SGLang): https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-FP8
- Version NVFP4 (Blackwell): https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Conjunto de calibracion de la imatrix: https://huggingface.co/eaddario/imatrix-calibration
