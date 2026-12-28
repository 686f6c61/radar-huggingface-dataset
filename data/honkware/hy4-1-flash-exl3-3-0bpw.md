# Honkware/Hy4.1-flash-exl3-3.0bpw

## Resumen

Hy4.1-flash-exl3-3.0bpw es una cuantización EXL3 de 3,0 bits por peso del modelo multimodal `tencent/Hy4.1-flash`, publicada por Honkware. El modelo base es una arquitectura MoE de 155B parámetros con un módulo Engram de 63,5B, un encoder de visión ViT y un drafter MTP DFly2-LC para decodificación especulativa. La cuantización reduce el peso en disco a 88,6 GB y la VRAM estimada a 56,4 GiB, manteniendo un incremento de perplejidad del 6,38% en `wiki2` y del 4,05% en `self-gen` frente a BF16.

La ficha es relevante para desarrolladores que necesitan desplegar un modelo MoE multimodal de gran tamaño en hardware con 64 GB de VRAM o más, sin recurrir a un clúster multi-GPU. El formato EXL3 de ExLlamaV3 y el drafter MTP embebido permiten inferencia con decodificación especulativa y una aceptación media de 1,96 tokens por ronda en modo greedy, equivalente al 98,4% del aceptado por el drafter BF16 original.

La publicación es de diciembre de 2026, con 90 descargas y 4 likes en el momento de la consulta. No se dispone de resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (155B) + Engram (63,5B) + ViT + DFly2-LC MTP |
| Parametros totales | 155B MoE + 63,5B Engram (recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3,0 bpw (3,13 bpw efectivos), esquema H6; MTP a 4,00 bpw mixto |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (EXL3, librería exllamav3) |

## Arquitectura y entrenamiento

El modelo base `tencent/Hy4.1-flash` combina una mezcla de expertos (MoE) de 155B parámetros con un módulo Engram de 63,5B, un encoder de visión ViT y un drafter MTP DFly2-LC. La cuantización EXL3 se ha construido con la herramienta `pack-llama` aplicando asignación de bits sensible a la sensibilidad y un pulido posterior a la cuantización. El drafter MTP embebido (`mtp.safetensors`, 506 MB) se ha optimizado con activaciones calibradas, asignación sensible a la sensibilidad y un pulido ridge `.svh`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación técnica destacable de esta publicación es la cuantización a 3,0 bpw con un esquema H6 y un drafter MTP optimizado que mantiene el 98,4% de aceptación greedy respecto al drafter BF16, con talla dinámica de draft (`-dds`, `confidence_head_with_lc`) verificada.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (`image-text-to-text`) mediante el encoder ViT.
- Decodificación especulativa con drafter MTP DFly2-LC embebido.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con entrada de imagen y texto gracias al pipeline `image-text-to-text` y al encoder ViT. Es adecuado cuando el soporte requiere interpretar capturas o documentos adjuntos.
- Asistente de código en producción: el drafter MTP embebido acelera la generación en tareas de código (1,87 tokens aceptados por ronda en modo greedy, 95,5% respecto a BF16) y permite integrarse en pipelines de autocompletado o revisión.
- Automatización de agentes con llamadas a herramientas: la categoría `Agentic, code` alcanza 5,06 tokens aceptados por ronda en greedy (101,3% respecto a BF16), lo que reduce la latencia en bucles de razonamiento multi-paso.
- Traducción automática de documentos: la categoría `Translation` logra 1,68 tokens aceptados por ronda en greedy (108,6% respecto a BF16) y 2,05 en `t=0,6` (103,6%), adecuada para pipelines de traducción por lotes.
- Generación creativa asistida: la categoría `Creative` alcanza 1,27 tokens aceptados por ronda en greedy (101,6% respecto a BF16), útil para redacción y resúmenes con latencia reducida.
- Despliegue en servidor con 64 GB de VRAM: con 56,4 GiB de VRAM estimada (más ~0,5 GiB si se activa MTP y excluyendo la tabla Engram residente en CPU con `K=4`), el modelo cabe en una GPU de 64 GB o en un nodo con dos GPU de 48 GB.
- Evaluación comparativa de cuantizaciones: la tabla de calidad KL y perplejidad frente a BF16 permite seleccionar el nivel de cuantización (2,0, 3,0, 3,5 o 4,0 bpw) según el presupuesto de VRAM y la tolerancia a la pérdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible. Sí se publican métricas de calidad de cuantización y de aceptación del drafter MTP.

| Build | Huella | KL wiki2 | PPL wiki2 (Δ) | KL self-gen | PPL self-gen (Δ) |
|---|---|---|---|---|---|
| 2,0 bpw (H5) | 61,4 GB / 38,5 GiB VRAM | 0,2872 | 8,99 (+14,53%) | 0,1545 | 1,99 (+15,62%) |
| 3,0 bpw (H6, esta) | 88,6 GB / 56,4 GiB VRAM | 0,1066 | 8,35 (+6,38%) | 0,0440 | 1,79 (+4,05%) |
| 3,5 bpw (H6) | 106,3 GB / 65,6 GiB VRAM | 0,0587 | 8,04 (+2,38%) | 0,0231 | 1,75 (+2,05%) |
| 4,0 bpw (H6) | 116,0 GB / 74,6 GiB VRAM | 0,0399 | 7,84 (-0,19%) | 0,0140 | 1,70 (-1,19%) |

Referencias BF16: PPL wiki2 = 7,85; PPL self-gen = 1,72. Medido con `qbench`, `wiki2` templado (`32x2048`) y traza `self-gen`.

Aceptación del drafter MTP (tokens aceptados por ronda de verificación, `-mtp -ndt 7`, 22 prompts en 8 categorías):

| Categoría | Greedy acc/draft (% BF16) | t=0,6 acc/draft (% BF16) |
|---|---|---|
| Agentic, code | 5,06 (101,3%) | 4,27 (91,8%) |
| Agentic, curl | 3,52 (94,7%) | 3,40 (88,1%) |
| Coding | 1,87 (95,5%) | 1,73 (92,9%) |
| Creative | 1,27 (101,6%) | 1,22 (93,1%) |
| Creative (reasoning) | 1,23 (97,4%) | 1,32 (110,0%) |
| Translation | 1,68 (108,6%) | 2,05 (103,6%) |
| Translation (reasoning) | 1,49 (92,1%) | 2,12 (129,5%) |
| Trivial repetition | 1,88 (94,9%) | 1,59 (80,2%) |
| Overall | 1,96 (98,4%) | 2,02 (100,7%) |

## Requisitos de hardware

- VRAM estimada para inferencia: 56,4 GiB con MTP desactivado; ~56,9 GiB con MTP activado (~0,5 GiB adicional). Excluye la tabla Engram residente en CPU (`K=4`).
- GPU recomendadas: GPU de 64 GB o superior (por ejemplo, H100 80 GB o A100 80 GB) para una sola tarjeta; dos GPU de 48 GB en configuración multi-GPU.
- Cabe en GPU de consumo: no en tarjetas de 24 GB o 32 GB; requiere al menos 64 GB de VRAM agregada.
- Opciones de despliegue: ExLlamaV3 (`exllamav3 >= 1.7.6`), TabbyAPI como loader recomendado en la model card; con `exllamav3 v1.7.5` hay que fijar `"dfly_num_hidden_layers": 0` en `config.json` para cargar texto y visión sin MTP.
- Latencia y throughput estimados: no disponible. La aceptación del drafter MTP (1,96 tokens por ronda en greedy) es el único indicador de aceleración publicado.
- Descarga: `hf download Honkware/Hy4.1-flash-exl3-3.0bpw --local-dir ./Hy4.1-flash-exl3-3.0bpw`; tamaño del repo 88,5 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad de cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-exl3-3.0bpw (esta) | 155B MoE + 63,5B Engram | no disponible | KL wiki2 0,1066; PPL +6,38% | other | Hugging Face, EXL3 |
| Hy4.1-flash-exl3-2.0bpw | 155B MoE + 63,5B Engram | no disponible | KL wiki2 0,2872; PPL +14,53% | other | Hugging Face, EXL3 |
| Hy4.1-flash-exl3-4.0bpw | 155B MoE + 63,5B Engram | no disponible | KL wiki2 0,0399; PPL -0,19% | other | Hugging Face, EXL3 |
| tencent/Hy4.1-flash (BF16) | 155B MoE + 63,5B Engram | no disponible | referencia PPL 7,85 wiki2 | other | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible en la información proporcionada; el modelo base es conversacional y multimodal, por lo que conviene validar salidas en producción.
- Limitaciones de contexto o idioma: no disponible; no se especifica la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: licencia `other`; no se detallan condiciones de uso comercial en la información disponible, por lo que hay que revisar la licencia del modelo base `tencent/Hy4.1-flash` antes de desplegar en producción.
- El recuento de parámetros está sin verificar y no debe usarse para inferir tamaño de pesos ni VRAM.
- Requiere `exllamav3 >= 1.7.6`; con la versión 1.7.5 hay que desactivar el MTP mediante `"dfly_num_hidden_layers": 0` en `config.json`.
- La VRAM estimada excluye la tabla Engram residente en CPU (`K=4`) y suma ~0,5 GiB si se activa MTP.
- El formato EXL3 es específico de ExLlamaV3; no es portable a llama.cpp, Ollama o TGI sin reconversión.
- El estado de la publicación es reciente (diciembre de 2026) con 90 descargas; no hay validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Honkware/Hy4.1-flash-exl3-3.0bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Colección de variantes EXL3: https://huggingface.co/collections/Honkware/hy41-flash-exl3-6b2d1b14c9173d0a8bf9cc8d
- Variante 2,0 bpw: https://huggingface.co/Honkware/Hy4.1-flash-exl3-2.0bpw
- Variante 3,5 bpw: https://huggingface.co/Honkware/Hy4.1-flash-exl3-3.5bpw
- Variante 4,0 bpw: https://huggingface.co/Honkware/Hy4.1-flash-exl3-4.0bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
- TabbyAPI: https://github.com/the
