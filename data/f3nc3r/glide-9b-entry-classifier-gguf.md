# f3nc3r/GLiDE-9B-entry-classifier-GGUF

## Resumen

GLiDE-9B-entry-classifier-GGUF es la distribucion en formato GGUF cuantizado del clasificador multi-tarea f3nc3r/GLiDE-9B-entry-classifier, un modelo derivado de fastino/GLiDE-9B afinado especificamente para analizar y etiquetar datasets de entrenamiento de modelos. No es un modelo generativo de proposito general: es un "System One entry classifier", es decir, un modelo de decision que asigna a cada registro de entrenamiento una clase de dominio (taxonomia de 15 clases), una clase de formato (22 clases), una puntuacion calibrada de calidad de respuesta en escala 0-99 y una deteccion de rechazo (refusal). El autor es f3nc3r, que publica tanto el modelo base como esta version cuantizada con calibracion imatrix.

El modelo tiene 8.953.803.264 parametros (aproximadamente 9B) y emplea una arquitectura que el autor denomina `qwen35`, con 379 tensores e incluyendo una cabeza de lectura congelada de 255 vias (`readout`). Esta version GGUF se ha convertido a BF16 y cuantizado con un fork especifico de llama.cpp (fencerJP/llama.cpp-glide) usando un fichero de calibracion imatrix sobre 24 fragmentos de dominio, formato, calidad y rechazo.

Su relevancia actual radica en la curacion de datos: permite clasificar y filtrar grandes corpus de entrenamiento antes de usarlos en SFT o RLHF, detectar respuestas de rechazo y estimar calidad de forma calibrada. El repositorio acumula 7040 descargas y se distribuye bajo licencia fastino-community, con pesos en GGUF para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen35 (transformer, 379 tensores, cabeza `readout` de 255 vias congelada) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XS, IQ3_S, IQ4_XS, Q4_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | no disponible |
| Licencia | fastino-community (license: other) |
| Formato de pesos | GGUF (BF16 y cuantizados con imatrix) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura que el autor etiqueta como `qwen35`, un transformer de aproximadamente 9B parametros con 379 tensores. Incluye una cabeza de lectura congelada de 255 vias (`readout`) que se usa para producir las salidas de clasificacion multi-tarea. La cuantizacion se realizo convirtiendo primero a BF16 GGUF y aplicando despues cuantizacion con calibracion imatrix mediante el fork fencerJP/llama.cpp-glide, usando un fichero imatrix.gguf calibrado sobre 24 fragmentos que cubren dominio, formato, calidad y rechazo.

El entrenamiento se realizo sobre 209.303 registros deduplicados y auditados contra fuga de datos, mas trayectorias SFT de ciberseguridad y programacion de frontera. Las fuentes incluyen WebOrganizer/Corpus-200B, nvidia/Nemotron-Post-Training-Dataset-v2, glaiveai/glaive-function-calling-v2, nvidia/HelpSteer2, nvidia/HelpSteer3, ToxicityPrompts/wildguard-train, Human-CentricAI/chatbot-arena-llm-refusal, LibrAI/do-not-answer y bench-llm/or-bench, con jailbreakbench/JBB-Behaviors reservado estrictamente para test_hidden. El autor menciona prompts "RRSI-evolved" y una taxonomia detallada documentada en TAXONOMY_PROMPTS_DATA.txt, aunque no se detalla el numero exacto de tokens ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion de dominio en 15 clases sobre registros de entrenamiento.
- Clasificacion de formato en 22 clases.
- Puntuacion calibrada de calidad de respuesta en escala 0-99.
- Deteccion de rechazo (refusal detection) en respuestas de modelos.
- Analisis de datasets de entrenamiento para curacion y filtrado.
- Salidas multi-tarea en una sola pasada (dominio, formato, calidad y rechazo).
- Integracion en cascada de dos niveles con GLiDE-0.4B-entry-classifier-GGUF como Tier 1 y este modelo como Tier 2 de escalado.
- Servicio mediante el endpoint `/v1/systemone` de llama.cpp-glide.
- No se documentan capacidades generativas de texto libre, vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Curacion de datasets de SFT: clasificar cada registro por dominio y formato para equilibrar la mezcla de entrenamiento antes de lanzar un fine-tuning, usando las 15 clases de dominio y 22 de formato.
- Filtrado por calidad: puntuar respuestas en la escala calibrada 0-99 y descartar por debajo de un umbral, con el modelo como etapa de scoring en un pipeline de datos.
- Deteccion de rechazos: identificar respuestas de rechazo en datasets de seguridad o alineamiento para separar ejemplos utiles de negativas y evitar sesgos en el entrenamiento.
- Auditoria de datasets de seguridad: combinar la deteccion de rechazo con las fuentes de toxicidad y jailbreak para revisar corpus antes de su publicacion o uso.
- Cascada de bajo coste: usar GLiDE-0.4B como Tier 1 para la mayoria de registros y escalar a este 9B solo en los casos ambiguos, reduciendo coste computacional.
- Etiquetado de corpus web a gran escala: procesar Corpus-200B u otros corpus con el endpoint `/v1/systemone` para generar metadatos de dominio y formato reutilizables en busquedas y filtros.
- Control de calidad en produccion de datos sinteticos: puntuar respuestas generadas por modelos y descartar las de baja calidad antes de incorporarlas a un dataset de entrenamiento.

## Benchmarks y rendimiento

La model card proporciona metricas de acuerdo entre cada cuantizacion y el BF16 de referencia sobre 300 prompts estratificados de test_public (100 de dominio, 100 de formato, 50 de calidad, 50 de rechazo).

| Cuantizacion | Tamano (MiB) | Top-1 vs BF16 | Top-2 vs BF16 | Top-3 vs BF16 | KL media | MAE de calidad vs BF16 |
|---|---:|---:|---:|---:|---:|---:|
| IQ2_XXS | 3074,96 | 89,67% | 96,00% | 98,67% | 0,13525 | 5,636 |
| IQ2_XS | 3238,15 | 92,00% | 97,67% | 100,00% | 0,06007 | 4,951 |
| IQ2_S | 3374,17 | 92,00% | 99,33% | 100,00% | 0,04348 | 4,381 |
| IQ3_XS | 4097,84 | 96,33% | 99,33% | 100,00% | 0,01696 | 2,635 |
| IQ3_S | 4219,34 | 96,67% | 99,00% | 100,00% | 0,01215 | 2,318 |
| IQ4_XS | 5015,71 | 99,00% | 99,67% | 100,00% | 0,00269 | 0,894 |
| Q4_K_M | 5417,84 | 97,67% | 99,67% | 100,00% | 0,00317 | 0,740 |
| Q6_K | 7018,34 | 99,67% | 100,00% | 100,00% | 0,00051 | 0,375 |
| Q8_0 | 9086,13 | 99,33% | 100,00% | 100,00% | 0,00022 | 0,161 |
| BF16 | 17090,51 | 100,00% | 100,00% | 100,00% | 0,00000 | 0,000 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde unos 3,1 GiB en IQ2_XXS hasta unos 17,1 GiB en BF16; Q4_K_M ocupa unos 5,4 GiB y Q8_0 unos 9,1 GiB.
- Cabe en GPUs de consumo: IQ2_XXS, IQ2_XS, IQ2_S e IQ3_XS/S en tarjetas de 4-6 GB; IQ4_XS y Q4_K_M en GPUs de 6-8 GB; Q6_K y Q8_0 en GPUs de 8-12 GB; BF16 requiere 24 GB o mas.
- GPUs recomendadas: RTX 3060/4060 para cuantizaciones bajas, RTX 4070/4080 para Q4_K_M y Q6_K, RTX 4090, A100 o H100 para BF16 y despliegues de alto throughput.
- Despliegue: llama.cpp-glide (endpoint `/v1/systemone`), en modo standalone o como Tier 2 de una cascada con GLiDE-0.4B-entry-classifier-GGUF; no se documenta soporte de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLiDE-9B-entry-classifier-GGUF | ~9B | no disponible | Clasificador multi-tarea de datasets (dominio, formato, calidad, rechazo) | fastino-community | GGUF en Hugging Face |
| GLiDE-0.4B-entry-classifier-GGUF | ~0,4B | no disponible | Clasificador Tier 1 de la misma cascada | fastino-community | GGUF en Hugging Face |
| fastino/GLiDE-9B | ~9B | no disponible | Modelo base del que deriva este clasificador | fastino-community | Hugging Face |

No se dispone de datos de rendimiento comparativo con clasificadores alternativos de curacion de datos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce etiquetas de dominio, formato, calidad y rechazo; no debe usarse como chatbot ni para generacion de texto libre.
- Las cuantizaciones bajas degradan la calibracion de calidad: IQ2_XXS tiene un MAE de 5,636 puntos sobre 99 y un Top-1 del 89,67%; para scoring fino conviene Q4_K_M o superior.
- La licencia fastino-community es de tipo "other"; es necesario revisar LICENSE y NOTICE antes de uso comercial.
- No se documentan idiomas soportados; el rendimiento fuera de los idiomas presentes en los datasets de entrenamiento es incierto.
- La longitud de contexto no esta publicada; no se puede garantizar el procesamiento de registros largos.
- El modelo esta afinado sobre una taxonomia concreta de 15 dominios y 22 formatos; clases fuera de esa taxonomia no se representan correctamente.
- Riesgo de sesgo heredado de los datasets de origen (HelpSteer, WildGuard, do-not-answer, etc.) en las etiquetas de calidad y rechazo.
- Requiere el fork llama.cpp-glide para el endpoint `/v1/systemone`; otros runners GGUF estandar pueden no exponer la interfaz de clasificacion.
- El repositorio ocupa 64,6 GB por incluir todas las cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/f3nc3r/GLiDE-9B-entry-classifier-GGUF
- Modelo base: https://huggingface.co/f3nc3r/GLiDE-9B-entry-classifier
- Modelo original: https://huggingface.co/fastino/GLiDE-9B
- Licencia: https://huggingface.co/fastino/GLiDE-9B/blob/main/LICENSE
- Fork de llama.cpp: https://github.com/fencerJP/llama.cpp-glide
- Modelo Tier 1 de la cascada: https://huggingface.co/f3nc3r/GLiDE-0.4B-entry-classifier-GGUF
- Dataset WebOrganizer/Corpus-200B: https://huggingface.co/datasets/WebOrganizer/Corpus-200B
- Dataset nvidia/Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Dataset glaiveai/glaive-function-calling-v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Dataset nvidia/HelpSteer2: https://huggingface.co/datasets/nvidia/HelpSteer2
- Dataset nvidia/HelpSteer3: https://huggingface.co/datasets/nvidia/HelpSteer3
- Dataset ToxicityPrompts/wildguard-train: https://huggingface.co/datasets/ToxicityPrompts/wildguard-train
- Dataset Human-CentricAI/chatbot-arena-llm-refusal: https://huggingface.co/datasets/Human-CentricAI/chatbot-arena-llm-refusal
- Dataset LibrAI/do-not-answer: https://huggingface.co/datasets/LibrAI/do-not-answer
- Dataset bench-llm/or-bench: https://huggingface.co/datasets/bench-llm/or-bench
- Dataset jailbreakbench/JBB-Behaviors: https://huggingface.co/datasets/jailbreakbench/JBB-Behaviors
