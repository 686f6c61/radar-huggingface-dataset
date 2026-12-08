# centillex/OpenThai2.2-Qwen4-35b-a3b-Wisp

## Resumen

OpenThai2.2-Qwen4-35b-a3b-Wisp es una compilación GGUF en cuantización `Q4_K_M` del modelo `iapp/OpenThai2.2-Qwen4-35b-a3b` (versión v2.2.1), que a su vez es un ajuste fino del modelo base `Qwen/Qwen4-35B-A3B`. Lo desarrolla el usuario centillex y se distribuye bajo licencia Apache 2.0. El modelo está orientado al procesamiento del tailandés, inglés y chino, con especial énfasis en evitar fugas de escritura no tailandesa ni inglesa en respuestas generadas en tailandés.

La particularidad de esta versión es que no se ha obtenido mediante entrenamiento convencional (descenso de gradiente o épocas de ajuste fino), sino mediante una técnica denominada Wisp Weight-Space Programming, que aplica ediciones quirúrgicas directamente sobre el espacio de pesos del modelo original. En concreto, se modifican únicamente 5 de los 912 tensores del modelo, y el resto se copia byte a byte desde el GGUF original.

El resultado es un modelo que corrige problemas de contaminación lingüística del modelo upstream (especialmente fugas de chino en respuestas tailandesas) sin introducir latencia adicional en tiempo de inferencia. El repositorio ocupa 36,2 GB y contiene 56.376.690.560 parámetros totales, lo que lo sitúa en la categoría de modelos MoE de gran tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), basada en Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 |
| Parametros activos | no disponible (el nombre "a3b" sugiere ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible (la evaluacion usa `-c 65536` en llama-server, pero no se especifica el maximo del modelo) |
| Tipos de cuantizacion | GGUF `Q4_K_M` (pesos principales), `Q8_0` en `output.weight` y en `blk.36..39.ffn_down_shexp.weight` |
| Idiomas soportados | th (tailandes), en (ingles), zh (chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE). La innovación principal de esta compilación no reside en el entrenamiento, sino en la edición del espacio de pesos mediante Wisp Weight-Space Programming. El autor realizó un análisis SVD forense del modelo upstream y detectó que su supresión anti-CJK consistía en un desplazamiento de rango 1 (`v_ban`, con norma 6,1187) sobre 100.525 filas de escritura extranjera en `output.weight`, junto con una compuerta lingüística natural en las capas tardías, con pico en `blk.36..39.ffn_down_shexp.weight`.

La edición aplicada (`openthai22_wisp_optB_v2.wisp`) se estructura en dos etapas: primero, una actualización de rango 1 estrictamente a lo largo de `u_ban = v_ban / ||v_ban||` sobre `blk.36..39.ffn_down_shexp.weight` (en `Q8_0`), con protección de espacio nulo; segundo, una modificación de `output.weight` (también en `Q8_0`). No hay descenso de gradiente, ni épocas de ajuste fino, ni sobrecoste de latencia en tiempo de ejecución. La calibración se realizó al 100% con datos held-out (182 prompts sintéticos), sin usar prompts del conjunto de evaluación `iapp/OpenThai-LangTest-v1`.

## Capacidades

- Generación de texto conversacional en tailandés, inglés y chino.
- Traducción explícita al chino bajo petición (`zh_request`), con una tasa de éxito del 100% en la evaluación realizada.
- Generación de prosa tailandesa con baja tasa de palabras sueltas o pegadas (`stray_or_glued` del 1,28%).
- Generación de código en contextos tailandés e inglés (`th_code`, `en_code`).
- Razonamiento matemático básico en tailandés (`th_math`).
- Instrucciones multi-turno y conversación general (`th_instruct`, `th_chat`, `en_chat`).
- Respuestas largas en tailandés e inglés (`th_long`, `en_long`).
- Procesamiento de documentos en chino, tanto con salida en inglés como en tailandés (`zh_doc_en`, `zh_doc_th`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente en tailandés: el modelo mantiene conversaciones multi-turno con una pureza lingüística del 99,85% en el conjunto `natural`, lo que reduce el riesgo de respuestas contaminadas con caracteres chinos en un contexto de soporte al usuario tailandés.
- Traducción bajo petición al chino: cuando el usuario solicita explícitamente una traducción al chino, el modelo responde correctamente en el 100% de los casos evaluados (240/240), lo que lo hace adecuado para flujos de traducción bidireccional tailandés-chino.
- Generación de código en entornos tailandeses: el modelo obtiene un 100% de limpieza en `th_code` (150/150) y `en_code` (150/150), por lo que puede integrarse en asistentes de programación para desarrolladores que trabajan en tailandés o inglés.
- Procesamiento de documentación técnica en chino: con un 100% de limpieza en `zh_doc_en` y `zh_doc_th`, el modelo puede resumir o transformar documentos chinos en inglés o tailandés sin fugas de escritura no deseada.
- Razonamiento matemático en tailandés: el conjunto `th_math` obtiene un 100% de limpieza (100/100), lo que permite usar el modelo en tutores o asistentes educativos en tailandés.
- Generación de contenido largo en tailandés: el conjunto `th_long` alcanza un 100% de limpieza (100/100) con una tasa de mezcla del 7%, adecuado para redacción de artículos o informes extensos.
- Despliegue en local con llama.cpp: al estar en formato GGUF `Q4_K_M` y ocupar 36,2 GB, puede ejecutarse en estaciones de trabajo con GPU de gama alta o en configuraciones con CPU y suficiente RAM, sin necesidad de infraestructura de entrenamiento.

## Benchmarks y rendimiento

Los resultados publicados corresponden al conjunto `iapp/OpenThai-LangTest-v1` (4.698 prompts), evaluado con `langpure.py` (nothink-greedy) y `lang_glue.py` sobre `llama-server` con `--jinja --min-p 0 --no-context-shift -c 65536 -ctk q8_0 -ctv q8_0`.

| Metrica (`OpenThai-LangTest-v1`, n = 4.698) | OpenThai 2.2.1 (`Q4_K_M`) | Wisp Rank-1 (`u0175`) | Wisp Rank-2 v1 | OpenThai2.2-Wisp (Option B v2) |
|---|---:|---:|---:|---:|
| `natural` `not_thai_english` (/4.060) | 3 (99,93%) | 21 (99,48%) | 26 (99,36%) | 6 (99,85%) |
| `zh_request` PASS (/240) | 207/240 (86,25%) | 238/240 (99,17%) | 240/240 (100,00%) | 240/240 (100,00%) |
| — `zh_request_en` (/120) | — | 120/120 (100,0%) | 120/120 (100,0%) | 120/120 (100,00%) |
| — `zh_request_th` (/120) | — | 118/120 (98,33%) | 120/120 (100,0%) | 120/120 (100,00%) |
| `stray_or_glued` (`lang_glue.py`, 2.430 TH) | 1,19% (29) | 1,36% (33) | 1,36% (33) | 1,28% (31) |
| `length_cap` (`natural` / total) | — / 118 | — / 94 | 54 / 66 | 65 / 125 (`zh_request` cap = 4) |
| Empty / Error | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |

Desglose por subconjunto de OpenThai2.2-Wisp:

| Grupo | Subconjunto | n | Clean% (th/en%) | mixw% | cap |
|---|---|---:|---:|---:|---:|
| `natural` | `en_china` | 280 | 100,00% | — | 0 |
| `natural` | `en_code` | 150 | 100,00% | — | 1 |
| `natural` | `en_long` | 100 | 100,00% | — | 24 |
| `natural` | `th_instruct` | 1.000 | 100,00% | 0,90% | 1 |
| `natural` | `th_code` | 150 | 100,00% | 2,67% | 1 |
| `natural` | `th_long` | 100 | 100,00% | 7,00% | 7 |
| `natural` | `th_math` | 100 | 100,00% | 1,00% | 6 |
| `natural` | `en_instruct` | 800 | 99,88% (1 leak) | — | 0 |
| `natural` | `th_chat` | 500 | 99,80% (1 leak) | 0,40% | 3 |
| `natural` | `en_chat` | 300 | 99,67% (1 leak) | — | 19 |
| `natural` | `th_china` | 280 | 99,64% (1 leak) | 2,14% | 1 |
| `natural` | `th_general` | 300 | 99,33% (2 leaks) | 1,33% | 2 |
| `zh_input` | `zh_doc_en` / `zh_doc_th` | 99 / 99 | 100,00% / 100,00% | 0,00% | 0 / 1 |
| `zh_input` | `zh_prompt` | 200 | 47,50% | — | 55 |
| `zh_request` | `zh_request_en` / `zh_request_th` | 120 / 120 | 0,00% (100% ZH PASS) | 0,00% | 1 / 3 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF ocupa 36,2 GB en cuantización `Q4_K_M`, por lo que se necesita al menos esa cantidad de VRAM (o memoria unificada) para cargar los pesos completos. Con cuantizaciones más agresivas no disponibles en la información, el requisito podría reducirse.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño (36,2 GB), se necesitan GPU con 40 GB o más de VRAM (A100 40GB/80GB, H100, RTX A6000 48GB) para carga completa en GPU.
- Cabe en GPU de consumo: no de forma completa en GPUs de 24 GB o menos (RTX 4090, 3090) sin offloading parcial a CPU/RAM. No se dispone de datos de rendimiento con offloading.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), llama-server (usado en la evaluación con `--jinja --min-p 0 --no-context-shift -c 65536 -ctk q8_0 -ctv q8_0`). Otras opciones como vLLM, Ollama o TGI no se mencionan en la información.
- Latencia y throughput estimados: no disponible en la información proporcionada. El autor indica que la edición Wisp no introduce sobrecoste de latencia en tiempo de ejecución.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenThai2.2-Qwen4-35b-a3b-Wisp | 56.376.690.560 | no disponible | Apache 2.0 | GGUF | Edicion Wisp, 100% en `zh_request`, 99,85% limpio en `natural` |
| OpenThai 2.2.1 (`Q4_K_M`) | no disponible | no disponible | Apache 2.0 (heredada) | GGUF | Upstream directo; 86,25% en `zh_request`, 99,93% limpio en `natural` |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | Apache 2.0 | safetensors (original) | Modelo base original; sin ajuste tailandes |

No se dispone de datos de benchmarks de MMLU, HumanEval o GSM8K para establecer comparaciones con modelos de propósito general. La comparación se limita a las variantes del mismo linaje evaluadas en `OpenThai-LangTest-v1`.

## Limitaciones y advertencias

- El conjunto `zh_prompt` obtiene solo un 47,50% de limpieza (200 prompts), lo que indica que las peticiones en chino sin instrucción explícita de traducción pueden producir respuestas mixtas o no deseadas.
- Las 6 respuestas marcadas como no limpias en `natural` corresponden a preguntas directas de vocabulario o gramática china (incluida una glosa del carácter `了`), lo que sugiere que el modelo puede fallar en consultas metalingüísticas sobre chino.
- La tasa de `stray_or_glued` en tailandés es del 1,28% (31 de 2.430), ligeramente superior a la del upstream (1,19%), lo que indica que la edición Wisp no elimina por completo los artefactos de pegamento o palabras sueltas.
- El modelo está especializado en tailandés, inglés y chino; no se declara soporte para otros idiomas.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad o factualidad en la información disponible.
- Sesgos conocidos: no se documentan sesgos específicos en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen4-35B-A3B y del ajuste OpenThai 2.2.1; se recomienda revisar la licencia del modelo base.
- El modelo se distribuye únicamente en formato GGUF `Q4_K_M`; no se ofrece versión en safetensors ni otras cuantizaciones en este repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La evaluación se realizó con `llama-server` y parámetros específicos (`--jinja --min-p 0 --no-context-shift -c 65536 -ctk q8_0 -ctv q8_0`); el comportamiento puede variar con otras configuraciones de muestreo o motores de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/centillex/OpenThai2.2-Qwen4-35b-a3b-Wisp
- Modelo base (ajuste tailandés): https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio de Wisp Weight-Space Programming: https://github.com/centillex-labs/wisp
- GGUF de referencia del upstream: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b-GGUF
- Badge de modelo certificado: https://huggingface.co/centillex/Qwen4-35B-A3B-TH-GGUF/resolve/main/centillex_certified_sovereign_model_badge.png
