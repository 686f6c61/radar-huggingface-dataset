# byjameson/atom-zero-63m

## Resumen

Atom Zero 63M es un checkpoint de investigación de la serie Atom Zero, publicado por el autor `byjameson` en Hugging Face bajo licencia Apache 2.0. Se trata de un Transformer decoder-only de 63.389.184 parámetros obtenido mediante "depth upcycling": se parte del checkpoint de 49,2M, se duplican capas interpolando bloques hasta pasar de 6 a 8 capas, y se reentrena de forma completa sobre un currículo de tareas de copia más 153 filas verificadas de un modelo maestro ("teacher").

El autor lo describe explícitamente como un artefacto de investigación y no como la base de producto ni como un asistente general: los pesos de producto siguen siendo `atom-zero-49m` en su versión `0.8.0`. Su propósito es medir si la ampliación de profundidad mejora la capacidad de copiar claves y valores en tareas sintéticas de longitud controlada.

Es relevante ahora porque documenta una metodología reproducible de upcycling a escala pequeña (entrenamiento de 3000 pasos en una GPU doméstica) y publica resultados held-out por dificultad, además de un conjunto fuera de distribución que delimita con honestidad el alcance real de la capacidad aprendida (0/30 en claves con prefijos `field_` y `k_`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (depth upcycled de 6 a 8 capas mediante copias de bloque interpoladas) |
| Parametros totales | 63.389.184 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (`max_seq`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tokenizador `chat_en_bpe8k.json` con vocabulario de 8192 tokens, aparentemente orientado a inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (state dict de PyTorch con las claves `config` y `state`, cargado con `weights_only=False`); tokenizador en JSON |

Otras especificaciones de arquitectura: dimensión de modelo 768, 12 cabezas de atención, vocabulario de 8192 tokens. Tamaño del repositorio: 0,3 GB. Descargas registradas: 36; likes: 0. Fecha de creación: 2026-11-25; última actualización: 2026-12-24.

## Arquitectura y entrenamiento

La arquitectura es un Transformer autoregresivo estándar de 8 capas, dimensión 768 y 12 cabezas de atención, derivado del checkpoint Atom Zero de 49,2M. El procedimiento de depth upcycling consiste en expandir de 6 a 8 capas insertando copias de bloque interpoladas y, a continuación, aplicar un ajuste fino completo de todos los parámetros (no es un adaptador y no puede cargarse como tal sobre la base de 49M: debe instanciarse como checkpoint base nuevo con la clase `TransformerLM` del paquete `atomzero`).

El entrenamiento comprende 3000 pasos con tasa de aprendizaje 5e-5, tamaño de lote 4 y peso de contenido 2, ejecutado en una GPU doméstica ("host GPU"). Los datos consisten en un currículo de copia ("copy curriculum") más 153 filas verificadas procedentes de un modelo maestro. No se documentan en la información proporcionada el número total de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF o DPO.

## Capacidades

- Copia de claves y valores en tareas sintéticas: el modelo reproduce pares clave-valor con exactitud declarada del 89,5% (etapa 2short), 77,0% (3short) y 65,5% (4short) sobre 200 filas held-out por etapa con claves y valores nuevos.
- Copia parcial de claves ("key-copy"): 91,5% / 83,5% / 74,0% en las mismas etapas.
- Gramática de claves limitada: funciona con claves alfanuméricas en minúsculas de 3 a 6 caracteres, dentro del dominio entrenado.
- Generación de texto en general: no descrita ni demostrada en la información disponible.
- Razonamiento, matemáticas, código: no descritos ni demostrados.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el tokenizador se denomina `chat_en_bpe8k.json`, lo que sugiere foco en inglés.
- Capacidades especiales (modo pensamiento, visión, audio): no disponibles.

## Casos de uso

Dado que el autor lo declara un artefacto de investigación y no un asistente general, los casos de uso realistas son de evaluación y experimentación, no de producción:

- Validación de técnicas de depth upcycling: el checkpoint permite reproducir el experimento de 6 a 8 capas sobre una base de 49,2M y medir el impacto en la tarea de copia con el protocolo held-out publicado (200 filas por etapa), lo que sirve para calibrar qué ganancia esperar al escalar profundidad en modelos pequeños.
- Estudio de currículos sintéticos: los resultados del currículo de copia (89,5% / 77,0% / 65,5% de exactitud según longitud) frente al estudiante destilado de 49M (32% / 12% / 0%) permiten analizar cómo la profundidad y el reentrenamiento completo afectan a la retención de secuencias largas.
- Análisis de generalización fuera de distribución: el conjunto de 30 filas con claves prefijadas `field_` y `k_` (0/30) sirve como caso de estudio de sobreajuste a la gramática de claves y de diseño de pruebas de robustez.
- Benchmarking de harnesses de carga de checkpoints: al usar un formato propio (`model.pt` con `config` y `state` y una clase `TransformerLM` externa), es útil para probar utilidades de carga, serialización y compatibilidad de tokenizadores `tokenizers` en JSON.
- Línea base para estudiantes destilados: los números de exactitud por etapa pueden emplearse como referencia al entrenar modelos más pequeños que deban reproducir la tarea de copia con longitud de contexto de 512 tokens.
- Prototipado de investigación en una sola GPU doméstica: con 0,3 GB de repo y 3000 pasos de entrenamiento documentados, el checkpoint demuestra un flujo de trabajo completo (upcycling, ajuste fino, evaluación) factible en hardware de consumo para experimentos académicos o de laboratorio.
- Evaluación de la degradación por longitud: la caída de exactitud de 89,5% a 65,5% entre las etapas 2short y 4short lo convierte en una sonda útil para estudiar cómo decae la fidelidad de copia con la longitud de la secuencia dentro de la ventana de 512 tokens.

## Benchmarks y rendimiento

Resultados held-out publicados en la model card (200 filas por etapa, claves y valores nuevos):

| Etapa | Exact (este modelo, 63M, 8 capas) | Key-copy (este modelo, 63M, 8 capas) | Exact (estudiante destilado 49M) |
|---|---:|---:|---:|
| 2short | 89,5% | 91,5% | 32% |
| 3short | 77,0% | 83,5% | 12% |
| 4short | 65,5% | 74,0% | 0% |
| OOD con prefijos `field_` y `k_` (30 filas) | 0/30 | no disponible | no disponible |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible; el autor indica explícitamente que el modelo no demuestra copia general, razonamiento ni calidad de asistente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 63,4M de parámetros, el peso en precisión de entrenamiento (probablemente FP32, dado el tamaño de 0,3 GB del repo) ocupa aproximadamente 0,25 GB en memoria, y en BF16/FP16 en torno a 0,13 GB más los estados de la clave/valor para 512 tokens de contexto.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre para la carga del checkpoint; el entrenamiento de referencia se hizo en una GPU doméstica ("host GPU"), según el autor.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual (por ejemplo, serie RTX 20/30/40 de NVIDIA), al ser un modelo de 63M de parámetros con contexto de 512 tokens.
- Opciones de despliegue: no disponibles vía vLLM, llama.cpp, Ollama o TGI, ya que el repo no publica GGUF ni pesos en safetensors; la carga documentada es mediante PyTorch (`torch.load("model.pt", map_location="cpu", weights_only=False)`) y la clase `TransformerLM` del paquete `atomzero`, con el tokenizador `chat_en_bpe8k.json` cargado con la librería `tokenizers`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Capas | Contexto | Licencia | Disponibilidad | Resultado en copia (protocolo del autor) |
|---|---:|---:|---:|---|---|---|
| Atom Zero 63M (este) | 63,4M | 8 (upcycled) | 512 | Apache 2.0 | Hugging Face + GitHub `byjameson/atom-zero` | 89,5% / 77,0% / 65,5% exact |
| Atom Zero 49,2M (`atom-zero-49m`, estudiante destilado) | 49,2M | 6 (base) | no disponible | Apache 2.0 (según series del mismo autor) | Hugging Face | 32% / 12% / 0% exact |
| Alternativas de 50-70M orientadas a propósito general | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Como la model card y los metadatos no citan modelos comparables externos, la única referencia directa es el checkpoint base de 49,2M del mismo autor, que obtiene resultados sensiblemente peores en la tarea de copia en las mismas etapas.

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica explícitamente que no es la base de producto ni un asistente general; los pesos de producto son `atom-zero-49m` en `0.8.0`.
- Dominio estrecho: solo copia dentro de la gramática de claves entrenada (3-6 caracteres alfanuméricos en minúsculas).
- Falla fuera de distribución: 0/30 en el conjunto de 30 filas con claves prefijadas `field_` y `k_`.
- No demuestra copia general, razonamiento ni calidad de asistente; no hay resultados en benchmarks estándar.
- Riesgo de alucinación: no evaluado en la información disponible; un modelo de 63M con vocabulario de 8192 tokens y sin datos de evaluación general presenta un riesgo alto de generaciones incorrectas fuera de la tarea de copia.
- Limitación de contexto: ventana máxima de 512 tokens; los resultados de copia decaen con la longitud (de 89,5% a 65,5% de la etapa 2short a la 4short).
- Idioma: no se declaran idiomas soportados; el tokenizador (`chat_en_bpe8k.json`) y la documentación están en inglés.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero dado que el autor lo clasifica como artefacto de investigación sin calidad verificada de asistente, no es adecuado para producción.
- Interfaz de carga no estándar: no es un adaptador y no se carga sobre el modelo de 49M; requiere `weights_only=False` al hacer `torch.load`, lo que contradice las prácticas estrictas de seguridad de PyTorch y exige precaución con archivos de origen no verificado.
- Advertencia de seguridad: el repositorio contiene un `model.pt` serializado que puede ejecutar código arbitrario al cargarse; conviene inspeccionarlo en un entorno aislado.

## Enlaces

- Hugging Face: https://huggingface.co/byjameson/atom-zero-63m
- Evidencia de resultados (JSON): https://github.com/byjameson/atom-zero/blob/main/research/results/upcycle_8l_capability_summary.json
- Documentación de upcycling: https://github.com/byjameson/atom-zero/blob/main/docs/UPCYCLE.md
- Repositorio principal: https://github.com/byjameson/atom-zero
- Soporte de cómputo (Hessian): https://www.hessian.ai/
- Soporte de cómputo (Lium): https://lium.io/
