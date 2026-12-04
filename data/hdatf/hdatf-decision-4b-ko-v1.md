# Hdatf/hdatf-Decision-4B-ko-v1

## Resumen

hdatf-Decision-4B-ko-v1 es un modelo de decisión de 4B parámetros desarrollado por HDATF (LabChin) y optimizado para tareas de juicio y clasificación en coreano. A diferencia de un modelo generativo convencional, no produce texto libre: recibe una situación descrita en texto y hasta cuatro imágenes junto con un conjunto de opciones, y devuelve una distribución de probabilidad sobre esas opciones. Esto lo encuadra en la categoría de modelos de decisión o jueces (LLM-as-a-judge), útiles para enrutamiento, triaje, moderación, grading y verificaciones de respuesta en pipelines RAG.

El modelo parte de newsbang/adjudex-4b-v7, a su vez construido sobre la base Qwen3.5-4B, y se afina mediante tres ejecuciones LoRA de rango 16 (semillas 21, 22 y 23) sobre datos de decisión en coreano, cuyos pesos se promedian y fusionan. Incorpora una temperatura de probabilidad de 2,5324 aplicada sobre la salida. Cuenta con 4.539.265.536 parámetros y un repositorio de 9,1 GB en formato safetensors.

Su relevancia inmediata radica en que cubre un nicho poco atendido: la toma de decisiones estructurada en coreano con soporte multimodal ligero. Declara 72,02 puntos en el Korean Jev Decision Index v0.2 (82.452 ítems), la puntuación más alta entre los modelos de decisión coreanos incluidos en su evaluación interna, aunque se trata de una medición propia y no verificada por terceros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B) con adaptadores LoRA fusionados; decodificación restringida a distribución de probabilidad sobre opciones |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la información proporcionada |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0, con NOTICE del modelo base |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Adjudex-4B v7, cuyo backbone es Qwen3.5-4B. Sobre esa base se aplican tres entrenamientos LoRA de rango 16 con semillas distintas (21, 22 y 23) sobre datos de decisión en coreano; los adaptadores resultantes se promedian y se fusionan en los pesos del modelo. La cabeza de salida no genera texto: el modelo produce una probabilidad por cada opción presentada, con una temperatura de calibración de 2,5324. La entrada admite texto y hasta cuatro imágenes en PNG, JPEG o WEBP, y la pregunta puede ser de tipo `choice` (hasta 255 opciones), `noul` (sí/no) o `score` (entre 2 y 10 niveles).

Los datos de entrenamiento provienen de conjuntos coreanos públicos: skt/kobest_v1, KorQuAD/squad_kor_v1, klue/klue, miracl/miracl y e9t/nsmc. La model card advierte que el 42 % del conjunto de entrenamiento corresponde al benchmark de evaluación, lo que constituye un caveat importante sobre la validez de la puntuación declarada. El repositorio no incluye texto de entrenamiento, solo los pesos y las licencias de los datos. No se detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Decisión sobre opciones múltiples: devuelve una distribución de probabilidad sobre hasta 255 opciones de respuesta.
- Preguntas de sí/no (`noul`) y puntuación en escala (`score`) de 2 a 10 niveles.
- Entrada multimodal ligera: acepta hasta cuatro imágenes junto al texto de la situación.
- Clasificación zero-shot, alineada con su pipeline declarado.
- Función de juez (LLM-as-a-judge) para evaluar respuestas, reranking y verificaciones de calidad.
- Soporte bilingüe coreano-inglés; el autor declara que el rendimiento en inglés se mantiene estable frente al modelo base (192 frente a 192 en los 231 ítems públicos de JevBench, y -0,76 puntos en un conjunto de desarrollo de políticas en inglés de 656 ítems).
- No genera texto libre: su salida es siempre una probabilidad por opción.
- No se documenta soporte de tool calling ni de razonamiento multi-paso en la información disponible.

## Casos de uso

- Reranking de candidatos en búsqueda por embeddings: el modelo puntúa cada candidato recuperado y permite reordenarlos según la probabilidad de ser la respuesta correcta; el área de recuperación (MIRACL coreano) del benchmark subió de 56,74 a 67,92 frente al modelo base.
- Verificación de respuesta en RAG: dada una pregunta, un contexto y una respuesta candidata, decide si la respuesta es respondible o correcta, reduciendo respuestas sin fundamento antes de mostrarlas al usuario.
- Triaje y enrutamiento de tickets: clasifica una consulta entrante entre un conjunto acotado de categorías o departamentos, con la ventaja de devolver una probabilidad calibrada que permite fijar umbrales de derivación.
- Moderación de contenido en coreano: evalúa si un texto o una imagen cumple una política concreta mediante preguntas de tipo sí/no, aunque el autor advierte de una caída de precisión en la calificación de toxicidad (RTP-LX).
- Elección de relaciones en ontologías: selecciona la relación semántica adecuada entre un conjunto predefinido para la construcción o enriquecimiento de grafos de conocimiento.
- Detección de duplicados en wikis o bases documentales: compara pares de entradas y decide si son duplicadas o equivalentes mediante una pregunta de sí/no.
- Grading automático de exámenes o cuestionarios: asigna una puntuación en escala a respuestas abiertas o de opción múltiple, aprovechando el modo `score`.

## Benchmarks y rendimiento

Resultados declarados por el autor en el Korean Jev Decision Index v0.2 (82.452 ítems, script oficial `score.py`, autoevaluación no verificada):

| Modelo | Repositorio | Puntuación |
|---|---|---:|
| hdatf-Decision-4B-ko-v1 (Ours) | — | 72,02 |
| Adjudex-4B v7 (modelo de partida) | newsbang/adjudex-4b-v7 | 66,21 |
| nari-decision-9b | blackmallangcow/nari-decision-9b | 63,89 |
| nari-decision-4b | blackmallangcow/nari-decision-4b | 62,68 |
| Torchcast Decision 4B | torchcast-ai/torchcast-decision-4b | 61,67 |
| Xevn-4B | quevirus/Xevn-4B | 61,50 |
| kd-4b-ko-v0 | ThakiCloud/kd-4b-ko-v0 | 58,65 |
| K-Decision-9B-v2 | ONYULTEA/K-Decision-9B-v2 | 57,70 |
| Kanana decide 3B | kakaocorp/kanana-2-v-decide-3b-2611 | 57,64 |
| CoCo-Decision-4B-Ko | corners-ai/CoCo-Decision-4B-Ko | 57,23 |
| CoCo-Decision-2.4-4B | corners-ai/CoCo-Decision-2.4-4B | 57,17 |
| Qwen3.5-4B (base, evaluación textual) | Qwen/Qwen3.5-4B | 51,92 |
| kojev-4b | yblee-dacon/kojev-4b | 50,16 |
| KoJev-v0 | NomaDamas/KoJev-v0 | 1,35 |

Significancia estadística (bootstrap agrupado emparejado, 1.000 iteraciones, sobre la versión previa a la temperatura, 70,60 puntos):

| Comparación | Diferencia | IC 95 % |
|---|---:|---:|
| Adjudex-4B v7 | +4,39 | [+3,40, +5,44] |
| nari-decision-9b | +6,71 | [+5,51, +7,83] |
| nari-decision-4b | +7,92 | [+6,68, +9,13] |
| Xevn-4B | +9,10 | [+7,97, +10,25] |

Otras métricas declaradas: 192 frente a 192 en los 231 ítems públicos de JevBench (inglés); -0,76 puntos en un conjunto de desarrollo de políticas en inglés de 656 ítems; precisión en toxicidad (RTP-LX) de 39,0 frente a 44,4 del base; KMMLU de 59,2 frente a 59,7 del base. La evaluación de imágenes no se ha puntuado aún en ningún benchmark coreano.

## Requisitos de hardware

- VRAM estimada: con 4.539 millones de parámetros, en FP16 requiere aproximadamente 9 GB de VRAM; en cuantización de 8 bits, unos 4,5-5 GB; en 4 bits, unos 2,5-3 GB. Estas cifras son estimaciones por tamaño y no están confirmadas en la información proporcionada.
- GPU recomendadas: A100 o H100 para despliegue de alta concurrencia; RTX 4090, RTX 3090 o RTX A6000 para servidores de una sola GPU.
- GPU de consumo: cabe en GPUs de consumo con 8 GB o más en cuantizaciones de 4-8 bits; en FP16 requiere al menos 12 GB.
- Opciones de despliegue: el autor indica servir el modelo con el código original en `source/src/autojev`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Puntuación Jev v0.2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hdatf-Decision-4B-ko-v1 | 4,54 B | no disponible | 72,02 (autoevaluado) | Apache 2.0 | Hugging Face |
| Adjudex-4B v7 | 4 B | no disponible | 66,21 | no disponible | Hugging Face |
| nari-decision-9b | 9 B | no disponible | 63,89 | no disponible | Hugging Face |
| Kanana decide 3B | 3 B | no disponible | 57,64 | no disponible | Hugging Face |
| Qwen3.5-4B (base) | 4 B | no disponible | 51,92 | no disponible | Hugging Face |

## Limitaciones y advertencias

- La puntuación de 72,02 es una autoevaluación del autor, sin verificación independiente ni leaderboard oficial; el propio script declara `official_jev_index=False`.
- El 42 % del conjunto de entrenamiento corresponde al benchmark de evaluación, lo que puede inflar la puntuación declarada.
- La calificación de toxicidad (RTP-LX) empeora respecto al modelo base: 39,0 frente a 44,4.
- KMMLU baja ligeramente: 59,2 frente a 59,7 del base.
- La capacidad de juicio sobre imágenes no se ha evaluado en ningún benchmark coreano, por lo que su fiabilidad multimodal es desconocida.
- No genera texto libre: no sirve para tareas de generación, resumen o diálogo abierto.
- El soporte de idiomas se limita a coreano e inglés; no hay evidencia de rendimiento en castellano.
- Riesgo de alucinación en la asignación de probabilidades cuando la situación es ambigua o las opciones no cubren la respuesta correcta.
- Licencia Apache 2.0 con NOTICE del modelo base; conviene revisar las licencias de los datos de entrenamiento (KorQuAD, KLUE, MIRACL, NSMC) antes de un uso comercial.
- El despliegue requiere el código propietario `autojev`, lo que limita la portabilidad a stacks estándar de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hdatf/hdatf-Decision-4B-ko-v1
- Repositorio de evaluación y predicciones: https://github.com/hdatf-admin/hdatf-Decision-4B-ko-v1
- Modelo base: https://huggingface.co/newsbang/adjudex-4b-v7
- Benchmark Korean Jev Decision Index: https://huggingface.co/datasets/bzantium/korean-jev-decision-index
- Modelo base del backbone: https://huggingface.co/Qwen/Qwen3.5-4B
