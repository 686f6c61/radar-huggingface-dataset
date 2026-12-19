# Harry0021/CAMEL

## Resumen

CAMEL (Capability-Aware Motif Self-Evolution for Video LLMs) es un framework de auto-evolucion en bucle cerrado para modelos de lenguaje de video, desarrollado por Yuchen Sun y colaboradores, que se aplica sobre el modelo base Qwen/Qwen3-VL-8B-Instruct. El repositorio Harry0021/CAMEL aloja los cinco checkpoints resultantes de cinco rondas recursivas de auto-evolucion (qwen3vl-8b/r1 a qwen3vl-8b/r5), entrenados exclusivamente con videos sin etiquetar. El problema que resuelve es la mejora de la comprension de video largo sin necesidad de anotaciones humanas ni profesores externos, mediante la construccion automatica de tareas y el diagnostico de capacidades.

La innovacion central es un espacio compartido de 11 motivos (motifs) de grafo espacio-temporal organizados en tres niveles de saltos (1-hop intra-evento, 2-hop inter-evento y cadenas multi-evento), que se usan tanto para construir las preguntas como para diagnosticar que estructuras domina el modelo en cada ronda. La supervision se dirige hacia las familias de motivos aun no dominadas, y la politica se actualiza mediante GRPO verificado por grafo. El modelo tiene 8.000 millones de parametros (base Qwen3-VL-8B-Instruct), es multimodal imagen-texto y video-texto, y se distribuye bajo licencia MIT en formato safetensors con la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3-VL-8B-Instruct), ajustado con GRPO en 5 rondas recursivas |
| Parametros totales | 8.000 millones (heredados del modelo base Qwen3-VL-8B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors, compatibles con cuantizacion estandar de transformers) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 87,7 GB (los cinco checkpoints) |
| Subcarpetas | qwen3vl-8b/r1, r2, r3, r4, r5 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-8B-Instruct (8B parametros, arquitectura transformer multimodal) y se somete a cinco rondas de auto-evolucion recursiva. El metodo consta de tres componentes. Primero, una construccion en dos pasadas de un grafo espacio-temporal de conocimiento (ST-KG): una pasada gruesa sobre el video completo establece una cronologia de eventos con identificadores persistentes de entidades, y una pasada fina inspecciona cada evento en detalle para extraer interacciones dirigidas y hechos visuales atomicos. Segundo, un diagnostico compartido de 11 motivos y un sondeo ciego (blind probing): tanto las preguntas como los perfiles de capacidad usan las mismas 11 familias de motivos en tres niveles (1-hop intra-evento: det, with, rel, cnt, wcnt; 2-hop inter-evento: fst, nxt, chg, post; cadenas multi-evento: ord, btw). Un conjunto de diagnostico congelado y disjunto en video asigna mas cuota a las familias debiles, mientras que un sondeo ciego de cero fotogramas descarta atajos resolubles solo con texto.

Tercero, se aplica GRPO (Group Relative Policy Optimization) sobre items verificados por grafo, y la politica actualizada regenera los ST-KG de la siguiente ronda sin profesores externos ni anotaciones humanas. El entrenamiento se realiza estrictamente sobre videos sin etiquetar. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO adicional.

## Capacidades

- Comprension de video largo: evaluado en cinco benchmarks de video largo bajo un protocolo de 32 fotogramas.
- Razonamiento espacio-temporal sobre grafos de eventos: relaciones intra-evento, inter-evento y cadenas multi-evento.
- Generacion de texto a partir de imagen y video (pipeline image-text-to-text).
- Analisis de interacciones dirigidas entre entidades y hechos visuales atomicos.
- Ordenacion cronologica de eventos y deteccion de cambios entre eventos.
- Auto-evolucion recursiva: cinco rondas con mejora progresiva verificada por grafo.
- Capacidades multimodales heredadas del modelo base Qwen3-VL-8B-Instruct (vision-lenguaje).
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada (depende del modelo base, no documentado en la model card).

## Casos de uso

- Analisis de video largo para vigilancia y monitorizacion: el modelo puede resumir cronologias de eventos con entidades persistentes a lo largo de 32 fotogramas, gracias a la construccion de grafos espacio-temporales que capturan relaciones entre eventos.
- Generacion de preguntas y respuestas sobre video educativo: las 11 familias de motivos permiten formular preguntas sobre conteo, relaciones, orden y cambios en el contenido, util para sistemas de evaluacion automatica.
- Indexacion y recuperacion semantica de archivos de video: los ST-KG generados por el modelo sirven como estructura intermedia para buscar eventos y entidades concretas dentro de videos largos.
- Investigacion en auto-entrenamiento de modelos de video: CAMEL se puede usar como referencia para reproducir el bucle de auto-evolucion con GRPO verificado por grafo sobre videos sin etiquetar.
- Evaluacion de modelos de video en produccion: los cinco checkpoints (r1 a r5) permiten comparar el efecto de las rondas de auto-evolucion en benchmarks de video largo.
- Asistente multimodal de analisis de escenas: al heredar Qwen3-VL-8B-Instruct, puede responder preguntas sobre imagenes y videos en aplicaciones de asistencia visual.
- Deteccion de cambios y anomalias en secuencias de video: los motivos chg y post estan disenados para capturar cambios entre eventos, aplicable a monitorizacion de procesos industriales.

## Benchmarks y rendimiento

Resultados publicados por el autor bajo protocolo de 32 fotogramas en cinco benchmarks de video largo (media completa, F) y Video-Oasis (media O). Las cifras entre parentesis indican la mejora respecto al modelo base Qwen3-VL-8B-Instruct.

| Subcarpeta | Ronda | Media 5-Bench (F) | Video-Oasis (O) |
|---|---|---|---|
| qwen3vl-8b/r1 | R1 | 52,55 (+0,34) | 26,12 (+0,22) |
| qwen3vl-8b/r2 | R2 | 52,48 (+0,27) | 26,11 (+0,21) |
| qwen3vl-8b/r3 | R3 | 52,67 (+0,46) | 26,96 (+1,06) |
| qwen3vl-8b/r4 | R4 | 52,78 (+0,57) | 27,12 (+1,22) |
| qwen3vl-8b/r5 | R5 | 52,67 (+0,46) | 27,20 (+1,30) |

No se han publicado resultados de benchmarks individuales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El mejor resultado en la media de cinco benchmarks corresponde a la ronda R4 (52,78), mientras que R5 obtiene el mejor resultado en Video-Oasis (27,20).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Para un modelo de 8B en safetensors en precision completa se requieren aproximadamente 16 GB de VRAM; en cuantizacion de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB (estimaciones genericas para 8B, no confirmadas por el autor).
- GPU recomendadas: no disponible. Por tamano (8B), cabria en GPUs de consumo como RTX 4090 (24 GB) en precision completa o cuantizada, y en GPUs de datacenter como A100 y H100.
- Cabe en GPU de consumo: previsiblemente si en RTX 4090 y GPUs con 16 GB o mas en cuantizacion; no confirmado por el autor.
- Opciones de despliegue: transformers (documentado en la model card con AutoModelForImageTextToText y AutoProcessor). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.
- Nota: el repositorio ocupa 87,7 GB porque aloja los cinco checkpoints; para cargar una ronda concreta se debe especificar el parametro subfolder.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAMEL (Harry0021/CAMEL) | 8B | No disponible | Video LLM con auto-evolucion (GRPO + ST-KG) | MIT | Hugging Face |
| Qwen3-VL-8B-Instruct (modelo base) | 8B | No disponible en la informacion | Vision-lenguaje general | No disponible en la informacion | Hugging Face |
| Otros modelos de video largo de ~8B | No disponible | No disponible | Video LLM | No disponible | No disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye datos de otros modelos de video comparables. CAMEL mejora al modelo base Qwen3-VL-8B-Instruct en +0,57 puntos en la media de cinco benchmarks (R4) y +1,30 en Video-Oasis (R5), segun los datos del autor.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como modelo de lenguaje multimodal hereda el riesgo tipico de su base.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial con atribucion; no obstante, conviene revisar las condiciones del modelo base Qwen3-VL-8B-Instruct.
- Caveat importante: las mejoras sobre el modelo base son moderadas (entre +0,27 y +0,57 en la media de cinco benchmarks), por lo que el beneficio practico puede ser limitado fuera de los benchmarks de video largo evaluados.
- El repositorio pesa 87,7 GB por alojar cinco checkpoints; es necesario especificar subfolder al cargar para evitar descargar o cargar el conjunto completo.
- El protocolo de evaluacion se limita a 32 fotogramas; el rendimiento con videos mas largos o con otro numero de fotogramas no esta documentado.
- La model card no documenta cuantizaciones, soporte de tool calling ni requisitos de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harry0021/CAMEL
- Paper (arXiv): https://arxiv.org/abs/2612.12962
- PDF del paper: https://arxiv.org/pdf/2612.12962
- Pagina del proyecto: https://harry0021.github.io/CAMEL/
- Codigo y evaluacion: https://github.com/harry0021/CAMEL
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
