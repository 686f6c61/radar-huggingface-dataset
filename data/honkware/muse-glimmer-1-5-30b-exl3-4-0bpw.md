# Honkware/Muse-Glimmer-1.5-30B-exl3-4.0bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-4.0bpw es una cuantizacion EXL3 de 4,0 bits por peso (configuracion H8) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por Honkware el 18 de diciembre de 2026. La cuantizacion se ha generado con la herramienta pack-llama y esta pensada para su carga en ExLlamaV3 (y servidores compatibles como TabbyAPI), reduciendo el peso en disco a 18,1 GB y el requisito de VRAM a unos 13,0 GiB.

El modelo base es un image-text-to-text de la familia Muse-Glimmer 1.5, orientado a conversacion multimodal (vision + texto). La cuantizacion conserva la tarea original del modelo base y prioriza una perdida minima de calidad: segun la model card, la perplexity en wiki2 pasa de 6,56 (BF16) a 6,61 (+0,69 %) y la divergencia KL es 0,0102, lo que la situa como una opcion practica para desplegar un modelo de 30B en GPUs de consumo de gama alta.

Es relevante ahora porque permite ejecutar un modelo multimodal de 30B con cuantizacion de 4 bits en tarjetas de 16 GB o 24 GB, con soporte de decodificacion especulativa mediante los drafters DFlash-2 del mismo autor y una licencia Apache 2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer multimodal; la cuantizacion es EXL3 de ExLlamaV3) |
| Parametros totales | 30B (modelo base; metadatos del Hub: 9.041.754.496 parametros en los pesos cuantizados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 4,0 bpw (H8); el autor publica variantes de 2,5 a 6,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 / exllamav3), herramienta pack-llama |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, atencion, numero de capas o cabezas, datos de entrenamiento, tokens vistos, composicion del dataset ni si hubo RLHF o DPO). La model card de esta ficha solo describe el proceso de cuantizacion: una compresion EXL3 a 4,0 bits por peso con asignacion de bits sensible a la sensibilidad (sensitivity-aware bit allocation) y un pulido posterior a la cuantizacion (post-quantization polish), ejecutada con pack-llama.

La cuantizacion mantiene la funcionalidad image-text-to-text del modelo base y se evalua con la herramienta qbench de ExLlamaV3 frente a la referencia BF16. La model card indica que existe tambien una coleccion de builds autocallibrados (EXL3-SC) afinados sobre las propias salidas del modelo, pero no se aportan detalles adicionales del entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline image-text-to-text).
- Comprension de imagenes y texto combinados (vision-language).
- Razonamiento y generacion de codigo: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Decodificacion especulativa con drafters DFlash-2 del mismo autor (compatible con ExLlamaV3 >= 1.7.6 y TabbyAPI).

## Casos de uso

- Asistente multimodal conversacional en local: el modelo procesa imagenes y texto en un pipeline image-text-to-text, por lo que puede atender consultas sobre capturas, documentos escaneados o fotografias desde una estacion de trabajo con una GPU de 16 GB o 24 GB.
- Analisis de documentos escaneados: extraccion de informacion de facturas, formularios o tickets mediante prompts de vision, desplegando el modelo con ExLlamaV3 o TabbyAPI y 13,0 GiB de VRAM.
- Atencion al cliente con soporte de imagenes: el modelo puede gestionar conversaciones multi-turno donde el usuario adjunta capturas de errores o productos; la cuantizacion de 4,0 bpw mantiene la perplexity muy cercana a BF16 (+0,69 % en wiki2).
- Prototipado de aplicaciones de vision en investigacion: al ser una cuantizacion ligera con licencia Apache 2.0, es adecuada para iterar rapido en entornos academicos con GPUs de consumo.
- Despliegue en servidores con GPU unica: 18,1 GB en disco y 13,0 GiB de VRAM permiten servir el modelo en una A100 40GB, H100 o RTX 4090 sin necesidad de paralelismo de tensor.
- Aceleracion de inferencia con decodificacion especulativa: combinado con un drafter DFlash-2 (por ejemplo, el de 2,8 bpw de 1,3 GB), el autor reporta un factor tau de 4,13 en modo greedy (100,3 % respecto a BF16), lo que reduce la latencia en generacion interactiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). Los unicos datos cuantitativos disponibles son las metricas de calidad de la cuantizacion frente a la referencia BF16, evaluadas con qbench de ExLlamaV3:

| Build | Huella en disco | VRAM | KL (wiki2) | PPL wiki2 (delta) | KL (self-gen) | PPL self-gen (delta) |
|---|---:|---:|---:|---:|---:|---:|
| 2,5 bpw (H6) | 13,1 GB | 8,3 GiB | 0,0655 | 6,89 (+4,98 %) | 0,1234 | 1,75 (+12,99 %) |
| 3,0 bpw (H6) | 14,6 GB | 9,7 GiB | 0,0333 | 6,72 (+2,38 %) | 0,0633 | 1,64 (+5,95 %) |
| 3,25 bpw (H6) | 15,4 GB | 10,5 GiB | 0,0297 | 6,71 (+2,17 %) | 0,0568 | 1,63 (+5,32 %) |
| 3,5 bpw (H8) | 16,5 GB | 11,5 GiB | 0,0187 | 6,65 (+1,32 %) | 0,0334 | 1,59 (+2,97 %) |
| **4,0 bpw (H8)** | **18,1 GB** | **13,0 GiB** | **0,0102** | **6,61 (+0,69 %)** | **0,0185** | **1,53 (-1,44 %)** |
| 4,5 bpw (H6) | 19,3 GB | 14,1 GiB | 0,0080 | 6,60 (+0,48 %) | 0,0153 | 1,57 (+1,55 %) |
| 5,0 bpw (H6) | 20,9 GB | 15,6 GiB | 0,0043 | 6,58 (+0,22 %) | 0,0071 | 1,56 (+0,73 %) |
| 6,0 bpw (H6) | 24,1 GB | 18,5 GiB | 0,0011 | 6,57 (+0,09 %) | 0,0017 | 1,55 (+0,14 %) |

Referencia BF16: wiki2 32x2048 untemplated PPL = 6,56; self-gen multi-domain trace PPL = 1,55.

Datos de decodificacion especulativa con drafters DFlash-2 (parciales en la informacion disponible):

| Drafter | Tamano | Greedy tau (% BF16) | t=0,6 tau (% BF16) |
|---|---:|---:|---:|
| 2,8 bpw | 1,3 GB | 4,13 (100,3 %) | 3,74 (dato truncado en la fuente) |

## Requisitos de hardware

- VRAM estimada para inferencia: 13,0 GiB para la cuantizacion de 4,0 bpw (segun la model card).
- GPU recomendadas: RTX 4090 (24 GB), A100 40GB, H100; el modelo cabe en una unica GPU de 16 GB o superior.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB (con margen) y de forma holgada en 24 GB (RTX 4090, RTX 3090).
- Opciones de despliegue: ExLlamaV3 (libreria nativa), TabbyAPI; el formato EXL3 no es compatible con llama.cpp, Ollama ni TGI (no confirmado en la informacion, pero el tag exllamav3 indica dependencia de ese runtime).
- Latencia y throughput: no disponible de forma directa; se reporta un factor de aceptacion tau de 4,13 en greedy y 3,74 a temperatura 0,6 usando el drafter DFlash-2 de 2,8 bpw (1,3 GB).

## Comparativa con modelos similares

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada. La comparativa interna entre variantes de cuantizacion del mismo modelo se muestra en la tabla de benchmarks (2,5 a 6,0 bpw). Como referencia de tamano y contexto, el modelo base es meta-models/Muse-Glimmer-1.5-30B, pero no constan sus especificaciones completas ni datos comparativos con terceros.

## Limitaciones y advertencias

- La cuantizacion a 4,0 bpw introduce una perdida pequena pero medible: +0,69 % de perplexity en wiki2 y +0,69 % en self-gen; la divergencia KL en wiki2 es 0,0102. Para tareas sensibles a la precision conviene valorar variantes de 4,5 o 5,0 bpw.
- El campo `inference: false` de la model card indica que el modelo no es ejecutable directamente con librerias de inferencia genericas; requiere ExLlamaV3 o TabbyAPI.
- No se dispone de informacion sobre sesgos, idiomas soportados, riesgo de alucinacion ni limitaciones de contexto del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base (meta-models/Muse-Glimmer-1.5-30B) antes de desplegarlo en produccion.
- El formato EXL3 es especifico de ExLlamaV3; no es portable a otros runtimes sin reconvertir los pesos al modelo base.
- La cuantizacion esta etiquetada como "Standard" (no autocallibrada); el autor ofrece variantes EXL3-SC afinadas sobre las salidas del modelo que podrian comportarse mejor en dominios concretos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-4.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Herramienta pack-llama: https://github.com/Honkware/pack-llama
- Coleccion ExLlamaV3 de Honkware: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- Coleccion EXL3-SC (autocallibrados): https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Drafter DFlash-2 de 2,8 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw
