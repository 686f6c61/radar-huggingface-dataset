# Bytesflow/Qwen3.8-27B-4x

## Resumen

Qwen3.8-27B-4x es una compresion del modelo multimodal Qwen/Qwen3.8-27B desarrollada por Bytesflow.ai, orientada a despliegue en una sola GPU con bajo consumo de VRAM. No se trata de un reentrenamiento: el autor declara "zero training" y una compresion directa orientada a preservar la calidad, empaquetada en un unico archivo `model.safetensors` de 13,82 GB frente a los 55,56 GB del BF16 original (4,02x menor en disco).

La compresion reduce el numero de entradas contadas (pesos, escalas y normas) de 27,78B a 3,54B (7,84x menos), lo que se traduce en una reduccion de 4x en trafico de memoria por token durante la inferencia. Mantiene la modalidad image-text-to-text del modelo base y se distribuye con licencia Apache-2.0.

Su relevancia actual es que permite ejecutar un modelo de clase 27B multimodal en hardware de consumo o en una unica GPU de servidor, a costa de una degradacion notable en tareas de razonamiento de frontera: el autor reporta caidas severas en GPQA-Diamond (39,39% frente al 89,2% de referencia), AIME 25 (0,00%) y LiveCodeBench v6 (33,33% frente al 90,3%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), derivada de Qwen/Qwen3.8-27B; arquitectura interna del formato comprimido no disponible |
| Parametros totales | 3.543.983.456 entradas contadas en `model.safetensors` (modelo base: 27.781.427.952 entradas, 27,78B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Compresion propietaria Bytesflow 4x en un unico `model.safetensors`; no se listan formatos GGUF/AWQ/GPTQ |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (sujeta a los terminos del modelo base) |
| Formato de pesos | safetensors (archivo unico sellado, 13.822.644.488 bytes); requiere `modeling_bytesflow_4x.py` incluido en el repo |

## Arquitectura y entrenamiento

El modelo es una compresion sin entrenamiento ("zero training") del Qwen/Qwen3.8-27B multimodal. Bytesflow empaqueta todos los tensores (pesos, escalas y normas) en un unico archivo `model.safetensors` con un codigo de decodificacion propio (`modeling_bytesflow_4x.py`), que se carga de forma perezosa (`load_archive` con `lazy=True`) y decodifica entradas individuales a GPU (`decode_entry`). El autor no detalla el algoritmo de compresion (cuantizacion, factorizacion o esquema mixto) ni la arquitectura interna mas alla de indicar que proviene de Qwen3.8-27B.

No se reporta informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni etapas de RLHF/DPO, ya que no hubo entrenamiento adicional. El repo incluye el script de modelado y un SVG de comparativa de benchmarks. Los tags del Hub indican `qwen3_5` como arquitectura de transformers, `image-text-to-text` como pipeline y `single-gpu`, `compression`, `efficient-inference` como casos de uso. El SHA-256 del archivo es `282d7a4b01c6eb02dd750d426bfb9e406af768c55f68d6e015829210e29920e2`.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `conversational`).
- Procesamiento de imagen y texto (`image-text-to-text`); el modelo base es vision-language.
- Razonamiento y matematicas: el autor reporta GSM8K-30 al 70,00% en modo directo, pero AIME 25 al 0,00% y 3,33% con modo think.
- Generacion de codigo: MBPP-25 al 92,00% (pass@1 ejecutable), LiveCodeBench v6 al 33,33% en modo directo y 26,67% con think.
- Conocimiento cientifico: GPQA-Diamond al 39,39% en modo directo.
- Seguimiento de instrucciones: IFBench-40 al 55,00%.
- Competencias por dominio (OOD-9): codigo de repositorio, algoritmos, desarrollo web, terminal/sistemas, ciencia/CS/matematicas, circuitos analogicos, finanzas/fiscalidad/economia, agentes con herramientas y chat general.
- No dispone de torres nativas de audio ni de profundidad (el autor lo indica explicitamente como "N/A").
- Soporte de tool calling / function calling: no documentado de forma explicita en la informacion disponible.

## Casos de uso

- Despliegue en una sola GPU de consumo: con 13,82 GB de pesos en disco y 4x menos trafico de memoria por token, el modelo cabe en GPUs de 16-24 GB de VRAM, permitiendo inferencia local de un modelo de clase 27B multimodal.
- Prototipado de pipelines vision-language: carga perezosa de tensores con `load_archive(..., lazy=True)` y decodificacion bajo demanda (`decode_entry(..., device="cuda")`) para experimentar con capas concretas sin cargar todo el modelo.
- Generacion de codigo asistida en entornos con VRAM limitada: el 92,00% en MBPP-25 lo hace util para autocompletado y funciones cortas, aunque no para tareas de razonamiento de frontera.
- Clasificacion y resumen de imagenes en produccion de bajo coste: la similitud coseno de 0,99998 en Vision-40 frente al BF16 indica que la rama visual se preserva practicamente intacta.
- Evaluacion comparativa de tecnicas de compresion: el repo incluye auditoria de tamano exacta, SHA-256 y desglose por dominio, util como referencia para investigar trade-offs de compresion 4x.
- Chat conversacional general en local: el dominio `09_general_chat` tiene PPL de 50,61 y 34,67% de acierto top-1, similar al base, por lo que sirve para asistencia conversacional basica sin requisitos de razonamiento profundo.
- Procesamiento de documentos tecnicos con imagen y texto (circuitos, graficos, tablas): el dominio `06_ee_analog_circuits` mantiene 71,39% de acierto top-1 (frente a 71,29% del base).

## Benchmarks y rendimiento

| Benchmark | Base BF16 | Qwen3.8-27B-4x | Notas |
|---|---:|---:|---|
| OOD-9 Macro PPL / Top-1 Acc | 5,62 / 65,29% | 5,68 / 65,01% | 9 dominios |
| OOD-9 Teacher Top-1 Agreement | 100,00% | 91,03% | — |
| MMLU-120 (6 asignaturas) | 68,33% (82/120) | 65,83% (79/120) | — |
| GSM8K-30 (exact match, @256) | — | 70,00% (21/30) | modo directo |
| MBPP-25 (pass@1 ejecutable, @256) | — | 92,00% (23/25) | modo directo |
| Vision-40 Cosine Sim / Rel-L2 | 1,00000 / 0,00000 | 0,99998 / 0,01182 | rama visual |
| GPQA-Diamond (198, direct) | 89,2% (ref.) | 39,39% (78/198) | — |
| GPQA-Diamond-40 (THINK-768) | 89,2% (ref.) | 2,50% (1/40) | 6/40 cerrados |
| AIME 25 (30, direct @384) | 96,7% (ref.) | 0,00% (0/30) | — |
| AIME 25 (30, THINK-768) | 96,7% (ref.) | 3,33% (1/30) | 2/30 cerrados |
| LiveCodeBench v6 (30, direct @384) | 90,3% (ref.) | 33,33% (10/30) | — |
| LiveCodeBench v6 (30, THINK-768) | 90,3% (ref.) | 26,67% (8/30) | 9/30 cerrados |
| IFBench-40 (verifiable subset) | 79,5% (ref.) | 55,00% (22/40) | checkers deterministas |
| AA-Omniscience-60 | — | 8,33% (5/60, net -21,7) | split publico |

Datos de referencia del modelo base publicados por el autor (contexto): AA Intelligence Index 52, SWE-bench Pro 61,7, LiveCodeBench v6 90,3%, Terminal-Bench 2.1 73,0%.

## Requisitos de hardware

- VRAM estimada: 13,82 GB de pesos (archivo unico); con overhead de activaciones y KV cache, se situa en el rango de 16-24 GB para inferencia en contexto moderado (estimacion; el autor no publica cifras de VRAM en ejecucion).
- Cabe en GPU de consumo de 16 GB o mas (RTX 4080/4090, RTX 5080) y en GPUs de centro de datos (A100 40/80 GB, H100, L40S) con margen amplio.
- Opciones de despliegue: requiere el script `modeling_bytesflow_4x.py` del repositorio y carga perezosa con `huggingface_hub.snapshot_download`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato es una compresion propietaria con decodificador propio.
- Latencia y throughput estimados: no disponible; el autor solo indica 4x menos trafico de memoria por token frente al BF16.
- El autor etiqueta el modelo como `single-gpu` y `efficient-inference`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B (BF16, base) | 27,78B entradas | no disponible | MMLU-120 68,33%; GPQA 89,2%; LCB v6 90,3% | Apache-2.0 | Hugging Face (multi-shard) |
| Qwen3.8-27B-4x (este) | 3,54B entradas contadas | no disponible | MMLU-120 65,83%; GPQA 39,39%; LCB v6 33,33% | Apache-2.0 | Hugging Face (archivo unico) |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion severa en tareas de razonamiento de frontera: GPQA-Diamond cae del 89,2% (base) al 39,39%, AIME 25 del 96,7% al 0,00% y LiveCodeBench v6 del 90,3% al 33,33%. El modelo no debe usarse para matematicas avanzadas, ciencia de frontera ni competicion de codigo.
- Modo think especialmente degradado: con THINK-768, GPQA-Diamond baja al 2,50%, AIME 25 al 3,33% y LiveCodeBench v6 al 26,67%, con preguntas sin cerrar (6/40, 2/30 y 9/30).
- AA-Omniscience-60 al 8,33% con net -21,7 indica alta propension a respuestas incorrectas y alucinaciones en conocimiento factual.
- La compresion "zero training" no garantiza que el modelo siga el chat template, el formato de herramientas ni el razonamiento del modelo base; no hay informacion sobre soporte de tool calling ni de agentes multi-paso.
- Riesgo de sesgo y de alucinacion heredado del modelo base, agravado por la compresion sin calibracion reportada.
- No se documentan idiomas soportados; la cobertura multilingue no esta garantizada.
- La licencia Apache-2.0 esta sujeta a los terminos del modelo base Qwen/Qwen3.8-27B; verificar su cumplimiento en uso comercial.
- El formato de compresion es propietario (requiere `modeling_bytesflow_4x.py`); no hay garantia de compatibilidad con ecosistemas estandar de inferencia (vLLM, llama.cpp, Ollama, TGI).
- Repositorio con 0 descargas y 0 likes, creado el mismo dia de la consulta; la madurez y el soporte comunitario son nulos.
- No hay torres nativas de audio ni de profundidad.
- Los benchmarks están mayoritariamente medidos sobre conjuntos pequenos (30-198 items), por lo que la varianza de los resultados es elevada.

## Enlaces

- Hugging Face: https://huggingface.co/Bytesflow/Qwen3.8-27B-4x
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Sitio del autor: https://bytesflow.ai
- Referencias de rendimiento citadas por el autor: https://artificialanalysis.ai/
