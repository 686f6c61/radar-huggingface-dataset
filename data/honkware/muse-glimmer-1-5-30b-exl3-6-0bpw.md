# Honkware/Muse-Glimmer-1.5-30B-exl3-6.0bpw

## Resumen
Muse-Glimmer-1.5-30B-exl3-6.0bpw es una cuantización en formato EXL3 (ExLlamaV3) a 6,0 bits por peso del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, realizada por Honkware mediante su herramienta pack-llama. El modelo original es un modelo de tipo image-text-to-text con capacidad de vision, orientado a tareas conversacionales y de comprension de imagenes combinadas con texto. La cuantizacion reduce el peso del modelo a 24,1 GB (18,5 GiB de VRAM), manteniendo una divergencia KL de solo 0,0011 frente a la referencia BF16 en el conjunto wiki2, lo que permite ejecutar un modelo de 30B nominales en GPUs de consumo de gama alta.

El paquete proporciona una familia completa de variantes EXL3 desde 2,5 bpw hasta 6,0 bpw, con metricas de calidad (KL y perplejidad) medidas con la herramienta qbench de ExLlamaV3, y soporta decodificacion especulativa mediante draft models DFlash-2 del mismo autor. La licencia Apache 2.0 y la disponibilidad en el Hub lo convierten en una opcion practica para despliegue local y servidores con TabbyAPI o ExLlamaV3 >= 1.7.6.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text con vision) |
| Parametros totales | 30B nominales; 12.019.063.168 parametros de pesos completos segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3: 2,5 / 3,0 / 3,25 / 3,5 / 4,0 / 4,5 / 5,0 / 6,0 bpw (esta ficha: 6,0 bpw, H6) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento
No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, atencion, composicion de datos de entrenamiento, numero de tokens, RLHF/DPO) en la informacion proporcionada. Los metadatos indican unicamente que se trata de un modelo multimodal image-text-to-text con soporte de vision, derivado del modelo base meta-models/Muse-Glimmer-1.5-30B y cuantizado a EXL3.

La cuantizacion emplea asignacion de bits sensible a la sensibilidad (sensitivity-aware bit allocation) y un post-procesado de refinamiento (post-quantization polish) realizados con pack-llama. La model card incluye evaluaciones con qbench frente a la referencia BF16 (PPL wiki2 6,56; PPL self-gen 1,55), con divergencia KL de 0,0011 en wiki2 y 0,0017 en self-gen para esta variante de 6,0 bpw. Tambien existen builds EXL3-SC autocalibrados sobre las propias salidas del modelo, en una coleccion separada.

## Capacidades
- Comprension de imagenes y texto combinados (pipeline image-text-to-text) con modo conversacional.
- Generacion de texto en modo chat multi-turno.
- Capacidad de vision integrada en un modelo de ~30B nominales.
- Decodificacion especulativa compatible con drafters DFlash-2 de Honkware (por ejemplo, 2,8 bpw de 1,3 GB), usable en ExLlamaV3 >= 1.7.6 o TabbyAPI.
- Soporte de tool calling, agentes, razonamiento multi-paso, matematicas o codigo: no disponible en la informacion proporcionada.

## Casos de uso
- Asistente multimodal local: el modelo puede responder preguntas sobre imagenes en conversaciones multi-turno, ejecutandose en una unica GPU de gama alta con 18,5 GiB de VRAM.
- Analisis documental con imagenes: extraccion de informacion de capturas, diagramas o paginas escaneadas combinada con preguntas en texto en un flujo conversacional.
- Despliegue en servidor con TabbyAPI: la compatibilidad con ExLlamaV3 y la cuantizacion EXL3 permiten servirlo como API local con decodificacion especulativa para reducir latencia.
- Prototipado de investigacion con modelos multimodales: la familia de cuantizaciones de 2,5 a 6,0 bpw permite ajustar el compromiso entre calidad (KL 0,0011 a 0,0655) y huella de VRAM (8,3 a 18,5 GiB).
- Evaluacion de calidad de cuantizacion: los datos de KL y PPL publicados por el autor sirven para comparar el impacto de la compresion antes de elegir una variante en produccion.
- Despliegue en estaciones de trabajo con RTX 4090 o similares: la variante de 6,0 bpw cabe en 24 GB de VRAM, y variantes menores (4,0 bpw, 13,0 GiB) permiten dejar margen para contexto adicional.
- Uso comercial bajo Apache 2.0: la licencia permisiva facilita integrar el modelo en productos propietarios sin restricciones de uso comercial.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card proporciona exclusivamente metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Build | Huella | VRAM | KL wiki2 | PPL wiki2 (delta) | KL self-gen | PPL self-gen (delta) |
|---|---|---|---|---|---|---|
| 2,5 bpw H6 | 13,1 GB | 8,3 GiB | 0,0655 | 6,89 (+4,98%) | 0,1234 | 1,75 (+12,99%) |
| 3,0 bpw H6 | 14,6 GB | 9,7 GiB | 0,0333 | 6,72 (+2,38%) | 0,0633 | 1,64 (+5,95%) |
| 3,25 bpw H6 | 15,4 GB | 10,5 GiB | 0,0297 | 6,71 (+2,17%) | 0,0568 | 1,63 (+5,32%) |
| 3,5 bpw H8 | 16,5 GB | 11,5 GiB | 0,0187 | 6,65 (+1,32%) | 0,0334 | 1,59 (+2,97%) |
| 4,0 bpw H8 | 18,1 GB | 13,0 GiB | 0,0102 | 6,61 (+0,69%) | 0,0185 | 1,53 (-1,44%) |
| 4,5 bpw H6 | 19,3 GB | 14,1 GiB | 0,0080 | 6,60 (+0,48%) | 0,0153 | 1,57 (+1,55%) |
| 5,0 bpw H6 | 20,9 GB | 15,6 GiB | 0,0043 | 6,58 (+0,22%) | 0,0071 | 1,56 (+0,73%) |
| 6,0 bpw H6 (este) | 24,1 GB | 18,5 GiB | 0,0011 | 6,57 (+0,09%) | 0,0017 | 1,55 (+0,14%) |

Referencia BF16: PPL wiki2 6,56; PPL self-gen 1,55 (evaluado con qbench de ExLlamaV3, wiki2 32x2048 untemplated y traza multi-dominio self-gen).

## Requisitos de hardware
- VRAM estimada para inferencia: 18,5 GiB para la variante de 6,0 bpw (24,1 GB de pesos en disco); 8,3 GiB para la variante minima de 2,5 bpw.
- GPU recomendadas: A100 40/80 GB, H100, L40S y tarjetas de 24 GB como RTX 4090 o RTX 3090 para la variante de 6,0 bpw; tarjetas de 12-16 GB para variantes de 3,5 a 4,5 bpw.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) para 6,0 bpw; en GPUs de 12-16 GB con cuantizaciones de 3,5 a 4,5 bpw.
- Opciones de despliegue: ExLlamaV3 (>= 1.7.6) y TabbyAPI; el formato EXL3 no es compatible con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica soporte de decodificacion especulativa con drafters DFlash-2 (por ejemplo, 2,8 bpw de 1,3 GB) para reducir latencia; no se publican cifras finales de tokens por segundo.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la informacion proporcionada. La unica comparativa interna disponible es entre variantes del mismo modelo base:

| Variante | Parametros (nominales) | Huella | VRAM | Calidad (KL wiki2) | Licencia |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B 6,0 bpw (este) | 30B | 24,1 GB | 18,5 GiB | 0,0011 | Apache 2.0 |
| Muse-Glimmer-1.5-30B 4,0 bpw | 30B | 18,1 GB | 13,0 GiB | 0,0102 | Apache 2.0 |
| Muse-Glimmer-1.5-30B 2,5 bpw | 30B | 13,1 GB | 8,3 GiB | 0,0655 | Apache 2.0 |
| Alternativas de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La cuantizacion a 6,0 bpw introduce una degradacion minima pero no nula (KL 0,0011 en wiki2; +0,09% de PPL), que puede ser mas visible en tareas de vision o de razonamiento que no fueron evaluadas.
- Solo se ofrecen metricas de perplejidad y KL; no hay evaluaciones de capacidades (vision, conversacion, tool calling) en la informacion disponible.
- No se especifican los idiomas soportados ni la longitud de contexto, por lo que el comportamiento multilingue y en contextos largos es desconocido.
- El formato EXL3 requiere ExLlamaV3 o TabbyAPI; no es portable a llama.cpp, Ollama ni otros runtimes.
- El campo inference: false en la model card indica que el repositorio no esta pensado para inferencia directa mediante la libreria estandar del Hub.
- Riesgo de alucinacion y sesgos del modelo base: no disponible en la informacion proporcionada.
- La licencia Apache 2.0 es permisiva para uso comercial, pero conviene verificar la licencia y condiciones del modelo base original (meta-models/Muse-Glimmer-1.5-30B).
- El uso de decodificacion especulativa requiere el drafter compatible y versiones concretas de software (ExLlamaV3 >= 1.7.6).
- El repositorio es una cuantizacion de terceros (Honkware), no publicada por el autor original del modelo; la trazabilidad de cambios en el modelo base puede ser limitada.

## Enlaces
- Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-6.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion de variantes EXL3: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- Coleccion EXL3-SC (autocalibrados): https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Herramienta pack-llama: https://github.com/Honkware/pack-llama
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Drafter 2,8 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw
- Variante 6,0 bpw (este repositorio): https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-6.0bpw
