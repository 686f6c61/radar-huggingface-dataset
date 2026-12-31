# ArvorAI/Advia-Bacharel

## Resumen

Advia Bacharel es un modelo de lenguaje ultraligero especializado en derecho brasileño, desarrollado por Arvor Intelligence (ArvorCo) y publicado en Hugging Face bajo el identificador `ArvorAI/Advia-Bacharel`. Está construido sobre `google/gemma-4-E2B-it` mediante destilación dual unificada (DKD + Top-K 262K) a partir del modelo Advia Doutor 31B. Su objetivo es ofrecer consulta y estudio jurídico en portugués brasileño de forma completamente offline, directamente en un teléfono móvil, sin enviar datos sensibles a la nube.

El modelo se distribuye en cuantizaciones GGUF verificadas (Q4_K_M de aproximadamente 2,0 GB y Q8_0 de aproximadamente 3,5 GB) y tiene una versión separada en MLX de 4 bits para Apple Silicon. Los metadatos del Hub indican 4.628.569.635 parámetros en los pesos completos y un tamaño de repositorio de 16,7 GB. El corte de conocimiento declarado para el dominio jurídico es diciembre de 2026. Su relevancia actual radica en que demuestra que un modelo de escala E2B, ejecutado en un dispositivo de gama media, supera a competidores abiertos de 2B a 3,8B en pruebas cegas de la OAB (Examen de la Orden de Abogados de Brasil), lo que lo convierte en una alternativa viable para aplicaciones legales en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de `google/gemma-4-E2B-it` (modelo base); no se detalla si es denso o MoE |
| Parametros totales | 4.628.569.635 (metadatos del Hub); el autor lo describe como un modelo de ~2B parámetros |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (~2,0 GB), GGUF Q8_0 (~3,5 GB), MLX 4-bit (repositorio separado) |
| Idiomas soportados | Portugues (pt), ingles (en), espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers), GGUF y MLX |

## Arquitectura y entrenamiento

Advia Bacharel parte del modelo instructivo `google/gemma-4-E2B-it` y lo especializa mediante una destilación dual unificada que combina DKD (destilación de conocimiento decoupled) con una destilación Top-K de 262K entradas procedente del modelo Advia Doutor 31B, según declara el autor. El conocimiento de dominio declarado tiene fecha de corte en diciembre de 2026. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del conjunto de datos ni si se aplicaron fases de RLHF o DPO.

La model card distingue dos modos de ejecución, modo directo y modo con etiquetas think, y reporta resultados distintos para cada uno. También menciona una comprobación de "identidad dual" con 13 prompts (13/13 en modo directo, 12/13 en modo con etiquetas think), orientada a evitar que el modelo se desvíe hacia respuestas genéricas. El modelo base es un modelo instructivo, por lo que se asume una alineación previa de tipo conversacional, aunque el proceso concreto no se detalla.

## Capacidades

- Generación de texto conversacional en portugués brasileño, inglés y español.
- Consulta y estudio de derecho brasileño: la model card reporta rendimiento en pruebas de la OAB y del ENAM.
- Modo con etiquetas think para razonamiento explícito, con resultados ligeramente inferiores al modo directo en el holdout reportado.
- Evaluaciones en tareas de programación y ciberseguridad defensiva en entornos Docker (AA/TBench con 100% en Coding en modo directo y 91,7% en modo con etiquetas think; CyberSec 75% en modo directo).
- Capacidad de ejecución 100% offline en dispositivo (etiqueta edge-ai / mobile).
- No se documentan capacidad de visión, audio, tool calling, function calling ni razonamiento multi-paso con agentes.

## Casos de uso

- Consulta jurídica offline en móvil: un abogado o estudiante puede resolver dudas sobre normativa brasileña sin conexión, con el modelo en Q4_K_M (~2,0 GB), lo que evita enviar información de clientes a servicios en la nube.
- Preparación de exámenes de la OAB: el modelo sirve como banco de preguntas comentadas y simulaciones, dado que la model card reporta 2/2 exámenes OAB 2026 aprobados en el holdout ciego (53/80 y 48/80).
- Asistencia en estudios de grado y posgrado en derecho: resúmenes de sentencias, explicación de figuras procesales y repaso de conceptos, con la advertencia de que no sustituye a un abogado colegiado.
- Integración en aplicaciones de escritorio o móviles tipo Ollama: el formato GGUF permite desplegar el modelo en Modelfile (el repositorio de ArvorCo incluye `Modelfile.bacharel`) para asistentes legales embebidos en la app.
- Clasificación y respuesta a preguntas de opción múltiple en pipelines internos de despachos: el autor reporta 50,42% en el panel de 355 MCQs en modo directo y 56,99% en el subconjunto OAB (193 preguntas).
- Evaluación comparativa de modelos legales en el borde: útil como referencia para investigadores que necesiten un baseline especializado de ~2B en derecho brasileño frente a modelos generalistas de 2B–3,8B.
- Despliegue en entornos con requisitos de privacidad estrictos (bufetes, asesoría jurídica interna), donde el procesamiento local y la licencia Apache 2.0 facilitan la auditoría y el uso comercial.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (holdout ciego 2026, 318 preguntas válidas de 320 oficiales, OAB 46/47 y ENAM 5/6):

| Modelo | Tamaño / modo | Acierto (318) | OAB 47 (/80) | OAB 46 (/80) | OAB 2026 (159q) | ENAM 6 (/80) | ENAM 5 (/80) | Pruebas aprobadas |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Advia Bacharel v15.5 | E2B ~2 GB, directo | 56,29% (179/318) | 53 | 48 | 62,89% | 38 | 42 | 2/4 (2/2 OAB) |
| Advia Bacharel v15.5 | E2B ~2 GB, think | 50,94% (162/318) | 50 | 40 | 56,60% | 37 | 37 | 2/4 (2/2 OAB) |
| google/gemma-4-E2B-it | E2B, base | no disponible | no disponible | no disponible | 55,97% | no disponible | no disponible | no disponible |
| mistralai/Ministral-3-3B-Instruct-2512 | 3B | no disponible | no disponible | no disponible | 54,09% | no disponible | no disponible | no disponible |
| Qwen/Qwen3.5-2B | 2B | no disponible | no disponible | no disponible | 50,31% | no disponible | no disponible | no disponible |
| HuggingFaceTB/SmolLM3-3B | 3B | no disponible | no disponible | no disponible | 47,17% | no disponible | no disponible | no disponible |
| microsoft/Phi-4-mini-instruct | 3.8B | no disponible | no disponible | no disponible | 45,28% | no disponible | no disponible | no disponible |

Panel jurídico y dominios adicionales reportados por el autor:

| Benchmark | Directo | Think | Gemma-4-E2B-it base | Delta directo vs base |
|---|---:|---:|---:|---:|
| 355 MCQs general | 50,42% (179/355) | 44,79% (159/355) | 43,94% | +6,48 pp |
| OAB (193) | 56,99% | no disponible | 49,22% | +7,77 pp |
| Columna 2 dos planos (legal_eval_160) | 74,38% (0,93% alucinación) | no disponible | no disponible | no disponible |
| Identidad dual (13 prompts) | 13/13 (100%) | 12/13 (92,3%) | no disponible | no disponible |
| CyberSec defensivo (20, Docker) | 75,00% (15/20) | 60,00% (12/20) | 60,00% | +15,00 pp |
| AA/TBench 4 pilares (Docker) | 75,88% (Coding 100%) | 77,32% (Coding 91,7%) | no disponible | no disponible |
| ML & RSI (28, Docker) | 57,14% (16/28) | 57,14% (16/28) | 64,29% | -7,15 pp |
| ENAMED 2025 Medicina (90q) | 36,67% (33/90) | 42,22% (38/90) | 53,33% | -16,66 pp |

Los datos son los publicados por el autor; no se ha realizado verificación independiente en esta ficha.

## Requisitos de hardware

- VRAM/RAM estimada: en Q4_K_M (~2,0 GB de pesos) cabe en la memoria de un smartphone moderno de gama media-alta; en Q8_0 (~3,5 GB) requiere un dispositivo con más de 4 GB libres. El tamaño del repositorio completo (16,7 GB) corresponde a los pesos completos en safetensors, no a inferencia en el borde.
- GPU recomendadas: para el modelo cuantizado, dispositivo móvil o Apple Silicon (existe MLX 4-bit); para los pesos completos, GPU con al menos 10–12 GB de memoria, aunque no se han documentado cifras exactas de inferencia de los safetensors.
- Cabe en GPU de consumo: sí, en cuantización Q4_K_M cabe en tarjetas de 4–6 GB y en memoria unificada de Apple Silicon; los safetensors completos (16,7 GB de repositorio) requieren más memoria.
- Opciones de despliegue: llama.cpp y Ollama mediante GGUF (el repositorio de ArvorCo incluye un Modelfile), MLX en Apple Silicon, y la librería `transformers` para los pesos safetensors. No se documenta soporte explícito de vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | OAB 2026 (159q) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Advia Bacharel v15.5 | E2B (~4,6B según metadatos) | no disponible | 62,89% | Apache 2.0 | Hugging Face + GGUF + MLX |
| google/gemma-4-E2B-it | E2B | no disponible | 55,97% | no disponible | Modelo base |
| mistralai/Ministral-3-3B-Instruct-2512 | 3B | no disponible | 54,09% | no disponible | Modelo generalista |
| Qwen/Qwen3.5-2B | 2B | no disponible | 50,31% | no disponible | Modelo generalista |
| microsoft/Phi-4-mini-instruct | 3.8B | no disponible | 45,28% | no disponible | Modelo generalista |

Comparativa limitada a los datos que aparecen en la model card; la celda de contexto y las licencias de los competidores no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Trade-off de capacidad: la especialización en derecho brasileño y en programación/ciberseguridad reduce el rendimiento en medicina (ENAMED 36,67% en directo frente al 53,33% del base) y en redacción extensa de escritos de la segunda fase de la OAB sin consulta (1/14 según el autor).
- El autor recomienda usar los modelos Advia Pós-graduado (E4B), Advia Mestre (26B-A4B) o Advia Doutor (31B) para medicina, escritos procesales complejos o magistratura.
- Riesgo de alucinación: el autor reporta 0,93% en el benchmark `legal_eval_160`, pero en el resto de tareas no hay métrica de alucinación y el modelo no sustituye a un abogado inscrito en la OAB.
- El modo con etiquetas think obtiene resultados inferiores al modo directo en el holdout principal (50,94% frente a 56,29%), lo que desaconseja su uso por defecto en pruebas OAB.
- Idioma: solo portugués, inglés y español; el dominio especializado es únicamente el derecho brasileño.
- En tareas de ML & RSI el modelo pierde 7,15 pp frente al base (57,14% frente a 64,29%).
- No se documentan en la información disponible el contexto máximo, el número de tokens de entrenamiento, ni política de seguridad frente a usos indebidos más allá de las advertencias de la model card.
- Licencia Apache 2.0: permite uso comercial con las condiciones habituales de atribución y aviso; revise el texto completo de la licencia antes de redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArvorAI/Advia-Bacharel
- Variante MLX 4-bit: https://huggingface.co/ArvorAI/Advia-Bacharel-MLX-4bit
- Repositorio oficial de benchmarks y suite reproducible: https://github.com/ArvorCo/advia
- Guía de inferencia: https://github.com/ArvorCo/advia/blob/main/inference/README.md
- Modelfile para Ollama: https://github.com/ArvorCo/advia/blob/main/inference/modelfiles/Modelfile.bacharel
