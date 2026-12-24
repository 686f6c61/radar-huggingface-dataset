# cometadata/funding-extraction-inkling-2-mini-pedagogical-rl-multiformat-multilingual-peft

## Resumen

El modelo `funding-extraction-inkling-2-mini-pedagogical-rl-multiformat-multilingual-peft` es un adaptador LoRA PEFT desarrollado por cometadata sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su función es extraer metadatos estructurados de financiación (financiadores, identificadores de subvenciones, esquemas de financiación y títulos de adjudicación) a partir de declaraciones de financiación en artículos académicos, en 24 idiomas.

Se trata de una conversión bit a bit en FP32 del ganador de la ronda 4 del entrenamiento Pedagogical RL (`prl_student_rl/final`), entrenado con el dataset `cometadata/funding-entity-extraction-dataset-mix-multi-format-multilingual`. El adaptador emplea rango 64, `lora_alpha=32` y dropout cero en las proyecciones de atención de las 24 capas, en los expertos MoE enrutados y en la cabeza de salida (`lm_head`).

Su relevancia radica en que resuelve un problema concreto de la extracción de información científica multilingüe: normalizar declaraciones de financiación heterogéneas en un JSON estructurado utilizable para bases de datos bibliográficas. Al ser un adaptador PEFT, permite reutilizar los pesos del modelo base sin duplicar el coste de almacenamiento completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer con capas MoE (modelo base Inkling-2-Mini, 24 capas) |
| Parametros totales | No disponible para el modelo base; adaptador de 6,55 GB en FP32 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador PEFT; existe versión fusionada con pesos MXFP8 (UE8M0) para vLLM |
| Idiomas soportados | 24: bg, ca, cs, de, en, es, fr, gl, hu, id, it, ja, ko, ms, nl, pl, pt, ru, sk, sr, tr, uk, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT, 386 tensores); exportación nativa Tinker de 434 tensores en la rama `tinker-adapter-v4` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `thinkingmachines/Inkling-2-Mini`, un modelo con 24 capas y arquitectura MoE. El LoRA cubre las proyecciones de atención, los expertos MoE enrutados (`mlp.experts.gate_up_proj`, `mlp.experts.down_proj`) y `lm_head`, con rango 64, `lora_alpha=32` y dropout cero. El archivo `adapter_model.safetensors` ocupa 6.550.154.496 bytes y la conversión desde el export Tinker de 434 tensores al layout PEFT de 386 tensores es sin pérdida en FP32, eliminando 966 filas de vocabulario en `lm_head` con relleno de ceros más allá de la posición 200.058.

El entrenamiento se realizó con Pedagogical RL (ronda 4), empleando el razonamiento nativo de Inkling con `reasoning_effort=0.5`. El dataset es `cometadata/funding-entity-extraction-dataset-mix-multi-format-multilingual`, con múltiples formatos de entrada (declaraciones degradadas, con contexto, desnudas) y cobertura multilingüe. La evaluación se realizó de forma voraz (`temperature=0.0`, `reasoning_effort=0.5`, `max_tokens=12288`) sobre 8 conjuntos de extracción (7.228 filas) y 470 artículos de `award_ownership`.

## Capacidades

- Extracción de entidades de financiación en formato JSON estructurado: `funder_name`, `awards` con `award_ids`, `funding_scheme` y `award_title`.
- Procesamiento multilingüe en 24 idiomas, incluyendo lenguas minoritarias como gallego, catalán, serbio, eslovaco y húngaro.
- Manejo de declaraciones de financiación degradadas (texto ruidoso, truncado o sin contexto) y con contexto adicional.
- Generación de texto con razonamiento nativo del modelo base mediante `reasoning_effort`.
- Soporte de plantillas de chat y plantilla de razonamiento a través de `apply_chat_template`.
- Capacidad de procesar entradas multimodales heredada del modelo base (`AutoModelForImageTextToText`), aunque la tarea objetivo es textual.
- No se documenta tool calling, function calling ni comportamiento de agente multi-paso.

## Casos de uso

- **Población de bases de datos bibliográficas**: extraer automáticamente financiadores e identificadores de subvenciones de repositorios como arXiv u OpenAlex para enriquecer registros de publicaciones con metadatos de financiación normalizados.
- **Cumplimiento de mandatos de financiación**: procesar declaraciones de agradecimiento de artículos para verificar si un trabajo cita correctamente los identificadores de subvención exigidos por agencias financiadoras.
- **Análisis de financiación científica multilingüe**: agregar financiadores en 24 idiomas para estudios bibliométricos comparativos entre países y disciplinas, aprovechando la cobertura lingüística del adaptador.
- **Pipelines de importación de manuscritos**: integrar la extracción en un flujo de revisión editorial que convierta texto libre de agradecimientos en registros estructurados antes de la publicación.
- **Detección de financiación no declarada**: cruzar el JSON extraído con registros de agencias para detectar publicaciones sin declaración de financiación cuando existe evidencia de patrocinio.
- **Construcción de grafos de financiación**: enlazar autores, instituciones y subvenciones generando un grafo navegable a partir de las extracciones estructuradas de miles de artículos.
- **Procesamiento de declaraciones degradadas**: aplicar el adaptador a texto OCR o parcialmente corrupto (evaluado en el split `degraded/test`) para recuperar información de financiación en corpus históricos.

## Benchmarks y rendimiento

Los siguientes resultados corresponden a la evaluación greedy (`temperature=0.0`, `reasoning_effort=0.5`, `max_tokens=12288`) con coincidencia Unicode equilibrada, F1 (precisión/recall) en porcentaje:

| Split de test | Filas | Funder F1 (P/R) | Award ID F1 (P/R) | Scheme F1 (P/R) | Title F1 (P/R) |
|---|---:|---:|---:|---:|---:|
| `degraded/test` | 2.050 | 91,94 (93,22/90,69) | 88,67 (87,63/89,74) | 74,39 (73,87/74,92) | 70,33 (75,26/66,00) |
| `with_context/test` | 1.084 | 91,97 (93,48/90,51) | 91,32 (90,49/92,18) | 79,46 (78,93/80,00) | 74,05 (79,69/69,15) |
| `bare/test` | 1.109 | 91,04 (93,84/88,40) | 88,62 (88,24/89,00) | 70,36 (65,91/75,46) | 54,01 (66,54/45,45) |
| `bare/arxiv_test` | 300 | 92,76 (94,47/91,11) | 93,02 (93,71/92,33) | 73,61 (66,89/81,82) | 73,27 (69,81/77,08) |
| `degraded_openalex/test` | 762 | 91,91 (94,70/89,27) | 88,01 (87,62/88,40) | 81,16 (83,57/78,88) | 78,05 (90,00/68,90) |
| `topup_multilingual/bare_test` | 641 | 95,12 (97,08/93,23) | 91, (truncado en la información disponible) | no disponible | no disponible |

El split `topup_multilingual/bare_test` está parcialmente truncado en la model card proporcionada. No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- **VRAM para el adaptador completo**: aproximadamente 53 GB de GPU para los pesos base en BF16, más memoria adicional para la fusión del adaptador y la generación.
- **GPU recomendadas**: A100 80 GB o H100 para la carga completa en BF16 del adaptador PEFT.
- **Consumer GPU**: no cabe en GPUs de consumo estándar (RTX 4090 con 24 GB) sin cuantización extrema; no se documentan mediciones con cuantización en la información disponible.
- **Despliegue en producción**: la versión fusionada MXFP8 (`cometadata/funding-extraction-inkling-2-mini-pedagogical-rl-multiformat-multilingual`) está preparada para servicio standalone con vLLM usando configuración `1 x 32` UE8M0 MXFP8.
- **Servido con Transformers y PEFT**: requiere `transformers==5.24.1` y `peft==0.22.0`, con `attn_implementation="eager"` y `experts_implementation="eager"`.
- **Latencia y throughput**: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos comparativos con modelos de extracción de financiación o de extracción de entidades en la información disponible. La arquitectura base es MoE sobre transformer de 24 capas con adaptador LoRA de rango 64. Alternativas comparables no disponibles en la documentación revisada.

## Limitaciones y advertencias

- El adaptador exige la revisión exacta del modelo base (`c9d028302cd0f035fdf8e7e91f089a4ce94d2195`); cargar sobre otra revisión puede producir resultados distintos o fallos de verificación estricta.
- La carga estricta utiliza `strict_adapter_check="error"`; otros modos de carga no están verificados y pueden introducir desalineaciones bit a bit.
- El F1 de títulos (`award_title`) es notablemente más bajo que el de financiadores, especialmente en el split `bare/test` (54,01), lo que indica fragilidad con declaraciones sin contexto.
- La extracción de esquemas y títulos cae en splits degradados; en producción se recomienda aportar contexto adicional (`with_context`) cuando sea posible.
- El adaptador fue entrenado para devolver exclusivamente un array JSON; el incumplimiento del formato en salidas largas (hasta 2048 tokens nuevos) puede requerir post-procesado.
- Riesgo de alucinación en identificadores de subvención cuando la declaración es ambigua o incompleta; los splits `bare` muestran precisión considerablemente menor.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base y de los datasets de origen.
- No hay documentación sobre sesgos lingüísticos ni sobre rendimiento en lenguas con poca representación en el dataset de entrenamiento.
- El tamaño del repositorio es de 6,6 GB solo para el adaptador; no es viable en entornos con almacenamiento o memoria limitados.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-pedagogical-rl-multiformat-multilingual-peft)
- [Versión fusionada MXFP8 para vLLM](https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-pedagogical-rl-multiformat-multilingual)
- [Rama del export Tinker](https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-pedagogical-rl-multiformat-multilingual/tree/tinker-adapter-v4)
- [Modelo base Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [Dataset de entrenamiento](https://huggingface.co/datasets/cometadata/funding-entity-extraction-dataset-mix-multi-format-multilingual)
