# arnomatic/NemoChonk-Flash-422B-A24B-Preview-EXL3-3.0bpw

## Resumen

NemoChonk-Flash-422B-A24B-Preview es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado conjuntamente por Mistral AI y NVIDIA dentro de la Nemotron Coalition. Con 422,1 mil millones de parametros totales y 24,1 mil millones activos en la parte textual, esta disenado para cargas de trabajo de razonamiento, generacion de codigo, matematicas y uso agentico con tool calling. La version documentada aqui es una cuantizacion EXL3 de 3,0 bpw (3,06 bpw efectivos) producida por Mia's AI Lab y replicada por arnomatic como espejo, ya que la pagina original deja de estar disponible desde el 24 de diciembre de 2026.

La cuantizacion ocupa 161,1 GiB en 37 shards safetensors (155 GiB del backbone de texto mas 6,07 GiB de un drafter MTP de 3 tokens para decodificacion especulativa). Esta dimensionada para ejecutarse en 2× NVIDIA RTX PRO 6000 Blackwell (192 GiB de VRAM) o 2× DGX Spark (256 GiB de memoria unificada). Segun la evaluacion del cuantizador sobre 204 conversaciones retenidas de hasta 8.192 tokens, la cuantizacion mantiene un Top-1 del 98,57% respecto a la referencia MXFP4 con un incremento de perplejidad del 0,01%, lo que la hace relevante para despliegues de produccion que necesitan modelos de gran escala con perdida de calidad minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con backbone transformer y capa MTP para decodificacion especulativa (etiqueta `mistral_large5`) |
| Parametros totales | 422,1 B (texto) |
| Parametros activos | 24,1 B |
| Longitud de contexto | No disponible en la informacion proporcionada (la evaluacion cubre hasta 8.192 tokens) |
| Tipos de cuantizacion | EXL3 3,06 bpw efectivos (codebook `mul1`); drafter MTP en EXL3 con expertos a 4 bits y capas lineales a 6 bits |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (atribucion: `2026 - Mistral`) |
| Formato de pesos | safetensors (EXL3, 37 shards, 161,1 GiB totales) |
| Biblioteca | exllamav3 (v1.7.1) |
| Tamano del repositorio | 181,4 GB |
| Voluntad de uso | `text-generation` |

## Arquitectura y entrenamiento

El modelo base es `mistralai/NemoChonk-Flash-422B-A24B-Preview`, un MoE de 422,1 B totales con 24,1 B activos por token. La implementacion de referencia esta publicada en `mistral/Mistral5-NemoChonk-Preview` y la arquitectura es de tipo `mistral_large5`, lo que indica la generacion Mistral 5. El checkpoint original se distribuyo en MXFP4, y la cuantizacion EXL3 aqui documentada se genero con ExLlamaV3 v1.7.1 usando un codebook `mul1`. Incluye un drafter MTP (Multi-Token Prediction) de 3 tokens en su variante nativa sin perdida (`model-mtp.safetensors`, 2.072 tensores, 6,07 GiB en MXFP4/BF16 original), que permite decodificacion especulativa para aumentar el throughput.

No se han detallado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion del cuantizador se realizo sobre 204 conversaciones retenidas de hasta 8.192 tokens que suman 747.569 tokens totales (441.573 tokens de asistente) con el formato Tekken v15 oficial, y compara la salida del modelo cuantizado frente a la referencia MXFP4 nativa.

## Capacidades

- Generacion de texto conversacional en contextos multi-turno.
- Razonamiento sobre codigo (Code Reasoning) y edicion de codigo (Code Edit).
- Razonamiento matematico (Math Reasoning).
- Uso de herramientas en modo single-step y multi-step (formato Hermes).
- Razonamiento agentico para tareas de ingenieria de software (Agentic SWE) hasta 8K tokens.
- Decodificacion especulativa mediante el drafter MTP nativo de 3 tokens.
- Capacidad multimodal de vision en la version base (los pesos de vision se incluyen en `spule/vision.safetensors` para el runtime spule).
- Soporte en runtime spule para AMD Strix Halo, ademas de ExLlamaV3.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con degradacion minima de calidad (Top-1 del 97,51% y delta de PPL del 0,45% en dominio General Chat), lo que lo hace adecuado para dialogos de servicio con contexto largo.
- Generacion de codigo en produccion: la evaluacion en Code Reasoning (Top-1 98,69%, delta de PPL 0,00%) y Code Edit (Top-1 98,64%) indica que puede integrarse en pipelines de revision o generacion de parches sin perdida apreciable frente al modelo original en MXFP4.
- Agentes de ingenieria de software: el rendimiento en Agentic SWE 8K (Top-1 99,06%, delta de PPL 0,03%) y el soporte de tool calling Hermes permiten construir agentes que resuelvan tareas multi-paso en repositorios.
- Orquestacion multi-herramienta: en Tools (Multi-Step) mantiene Top-1 97,76% y delta de PPL de -0,16%, por lo que es viable para flujos donde el modelo encadena llamadas a funciones.
- Asistencia matematica: el dominio Math Reasoning (Top-1 98,86%) permite integrarlo en tutores o pipelines de verificacion simbolica con poca deriva respecto al modelo base.
- Despliegue en hardware de empresa o workstation: con 161,1 GiB cabe en 2× RTX PRO 6000 Blackwell y 2× DGX Spark, lo que facilita ejecuciones on-premise para datos sensibles.
- Razonamiento extenso en contexto largo: la evaluacion Sparse-DSA para prompts mayores de 2.048 tokens (112 filas, 273.052 tokens de asistente) registra un delta de PPL de -0,001% y Top-1 del 98,72%, adecuado para analisis de documentos largos.

## Benchmarks y rendimiento

Evaluacion de la cuantizacion EXL3 3,06 bpw frente a la referencia MXFP4 nativa, sobre 204 conversaciones retenidas de hasta 8.192 tokens:

| Dominio | Filas | Tokens asistente | KL medio | KL mediano | Top-1 match | Ref Top-1 en Q Top-5 | PPL MXFP4 -> EXL3 | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Tools (Hermes) | 28 | 13.993 | 0,00167 | 0,00129 | 99,19% | 100,00% | 1,593 -> 1,589 | -0,26% |
| Code Reasoning | 28 | 118.196 | 0,00168 | 0,00166 | 98,69% | 100,00% | 1,675 -> 1,675 | +0,00% |
| Math Reasoning | 28 | 139.033 | 0,00188 | 0,00189 | 98,86% | 100,00% | 1,451 -> 1,451 | +0,02% |
| Agentic SWE (8K) | 30 | 49.349 | 0,00230 | 0,00207 | 99,06% | 100,00% | 1,377 -> 1,378 | +0,03% |
| Code Edit | 30 | 18.699 | 0,00317 | 0,00236 | 98,64% | 99,99% | 1,678 -> 1,682 | +0,23% |
| General Chat | 30 | 26.298 | 0,00534 | 0,00470 | 97,51% | 100,00% | 2,621 -> 2,632 | +0,45% |
| Tools (Multi-Step) | 30 | 76.005 | 0,00543 | 0,00540 | 97,76% | 100,00% | 2,366 -> 2,362 | -0,16% |
| **Overall (204 filas)** | **204** | **441.573** | **0,00274** | **0,00216** | **98,57%** | **100,00%** | **1,7046 -> 1,7048** | **+0,01%** |

Long-context Sparse-DSA (>2.048 tokens, 112 filas, 273.052 tokens de asistente): KL medio 0,00241 (p50 0,00003, p95 0,01107), Top-1 98,72%, Ref Top-1 en Top-5 100,00%, PPL 1,5936 -> 1,5936 (-0,001% de delta PPL).

La evaluacion se realizo con 110.425 posiciones KL exactas sobre un vocabulario de 262.144 tokens en formato Tekken v15, sin solapamiento con datos de calibracion y sin exclusión de outliers. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 161,1 GiB de checkpoint EXL3 (155 GiB backbone + 6,07 GiB MTP). No se proporciona presupuesto exacto de memoria de trabajo adicional, pero el cuantizador lo dimensiona para 192 GiB de VRAM.
- GPU recomendadas: 2× NVIDIA RTX PRO 6000 Blackwell (192 GiB) o 2× NVIDIA DGX Spark (256 GiB de memoria unificada). Tambien funciona en 2× AMD Strix Halo de 128 GB cada uno mediante spule.
- Cabe en GPU consumer: no. El tamano (161,1 GiB) excede la VRAM de cualquier GPU consumer individual.
- Opciones de despliegue: ExLlamaV3 (v1.7.1) como runtime principal; spule para AMD Strix Halo y para aprovechar el drafter MTP y los pesos de vision.
- Latencia y throughput: no disponible en la informacion proporcionada. Se menciona decodificacion especulativa de 3 tokens via MTP drafter, pero sin cifras de rendimiento publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview (MXFP4) | 422,1 B / 24,1 B | No disponible | Mistral 5 Ecosystem Open-Weight License | Checkpoint original de Mistral AI y NVIDIA; referencia frente a la cual se evalua la cuantizacion EXL3 |
| NemoChonk-Nano-95B-A7B-Preview (EXL3 4,12 bpw) | 95 B / 7 B (segun nomenclatura) | No disponible | Mistral 5 Ecosystem Open-Weight License | Variante mas pequena de la misma familia; util para despliegues con menor presupuesto de memoria |
| NemoChonk-Flash-422B-A24B-Preview EXL3 3,00 bpw (Mia-AiLab original) | 422,1 B / 24,1 B | No disponible | Mistral 5 Ecosystem Open-Weight License | Origen de esta cuantizacion; pesos identicos, pagina original no accesible desde 24/12/2026 |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se documenta en la informacion disponible; el modelo es de texto generativo y no hay evaluacion de factualidad publicada.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto: la informacion no especifica la ventana de contexto maxima; la evaluacion se limita a 8.192 tokens.
- Idiomas soportados: no disponible, lo que impide garantizar un rendimiento multilingue mas alla del evaluado.
- Licencia: Mistral 5 Ecosystem Open-Weight License. No es una licencia permisiva estandar; las condiciones de uso comercial, atribucion y redistribucion deben revisarse en `LICENSE.md` antes de produccion.
- Es un espejo de una cuantizacion de terceros (Mia's AI Lab) alojada tras la caida de la pagina original; conviene validar la integridad de los pesos si se usa en produccion.
- El despliegue exige 192 GiB o mas de memoria agregada (dos aceleradores profesionales), lo cual excluye configuraciones de single GPU consumer.
- Los archivos anadidos (`chat_template.jinja`, `generation_config.json`, `preprocessor_config.json`, pesos de vision y MTP) no forman parte de la cuantizacion original de Mia-AiLab y provienen de otros repositorios.
- Algunos parametros del modelo (idiomas, contexto, sesgos, latencia) no estan disponibles en la informacion proporcionada y no deben asumirse.
- El campo de recuento de parametros del repositorio no esta verificado; el dato 422,1 B / 24,1 B proviene de la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arnomatic/NemoChonk-Flash-422B-A24B-Preview-EXL3-3.0bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Cuantizador original: https://huggingface.co/Mia-AiLab
- Referencia de cuantizacion NemoChonk-Nano (plantillas y configs): https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3/tree/sc_4.12bpw
- Implementacion de referencia: https://github.com/mistral/Mistral5-NemoChonk-Preview
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- spule (runtime para AMD Strix Halo y MTP): https://github.com/spule-dev/spule#running-nemochonk-flash
- Licencia: LICENSE.md en el repositorio de Hugging Face
