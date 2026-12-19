# MATLOWAI/platoear-moss-to-qwen4-35b

## Resumen

PlatoEar v4 es un puente de audio neuronal directo (Direct Neural Audio Bridge) publicado por MATLOWAI bajo el identificador `MATLOWAI/platoear-moss-to-qwen4-35b`. No es un modelo de lenguaje completo, sino un proyector de 51,89 MB en BF16 (27,20 M de parámetros) que conecta un codificador de audio congelado `OpenMOSS-Team/MOSS-Audio-8B-Instruct` (0,6 B, 12,5 Hz) con el modelo de lenguaje congelado `Qwen/Qwen4-35B-A3B`, sin etapa intermedia de transcripción voz-a-texto.

El problema que resuelve es dotar de percepción continua de voz y prosodia a un modelo de lenguaje sin codificador de audio nativo, evitando el coste de reentrenar un modelo de 35 B y la pérdida de información de tono y ritmo que introduce un pipeline ASR en cascada. El proyector comprime las representaciones de audio de 12,5 Hz a 6,25 Hz y las inyecta como vectores continuos junto a cuatro tokens de prosodia en el espacio de embeddings del modelo base.

Es relevante ahora porque propone un patrón de integración multimodal de bajo coste (0 MiB de VRAM extra, 0 actualizaciones de pesos de Qwen4) con licencia Apache-2.0, aunque se encuentra en estado de alfa de investigación y con métricas publicadas únicamente por el propio autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Proyector temporal de audio (TemporalAudioToQwen4ProjectorV4Universal) sobre codificador MOSS-Audio congelado y LLM Qwen4-35B-A3B congelado; compresor SoftBlankCosineCompressor2x y flujo paralelo de prosodia |
| Parámetros totales | 27,20 M (solo el puente; el modelo base Qwen4-35B-A3B y el codificador MOSS-Audio-8B-Instruct se usan congelados) |
| Parámetros activos | No disponible (el puente no es MoE; el modelo base Qwen4-35B-A3B sí lo es, sin datos de activos en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (pesos del puente); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 0,1 GB) |

## Arquitectura y entrenamiento

PlatoEar v4 es un adaptador de proyección, no un transformer completo. El flujo toma audio crudo en WAV, lo procesa con el codificador continuo de MOSS-Audio-8B-Instruct a 12,5 Hz extrayendo bloques brutos [8, 16, 24, 31] con RMSNorm por profundidad (4 × 1280 dimensiones) y características DSP relativas al hablante de 8 × 10 ms (F0, pendiente, sonoridad y energía). Después, el proyector aplica un compresor coseno con relleno suave (`SoftBlankCosineCompressor2x`, 1,58 M de parámetros) que reduce la tasa de 12,5 Hz a 6,25 Hz, y un flujo paralelo de prosodia continua con 4 tokens `<prosody_tokens>` (1,90 M de parámetros).

La salida se inyecta como secuencia `[<audio_start>, <prosody_0..3>, <content_0..T2-1>, <audio_end>]` de forma `[T_total, 2048]` mediante `audio_embeds_spans` en la implementación compilada `matlowai/hyperflare-inference` (commit `bac220a1`), reutilizando `VisionFeatureState.arena` con `placeholder_token_id = 248044`. El modelo Qwen4-35B-A3B permanece congelado (0 actualizaciones de pesos) y el puente no requiere reexportar el núcleo. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Percepción de voz continua sin etapa ASR: el modelo base recibe vectores neuronales BF16 en lugar de transcripciones, preservando información acústica que un pipeline voz-a-texto elimina.
- Percepción de prosodia: cuatro tokens continuos dedicados capturan tono (pitch) y ritmo (pace) del hablante.
- Respuesta a preguntas habladas (spoken QA): el informe del autor cita un 90,62 % de exact match en el conjunto C2a con hablantes no vistos.
- Clasificación de atributos vocales: el autor reporta AUROC de 0,953 en pitch y de 0,910–0,945 en pace.
- Preservación del comportamiento de texto: el autor declara una KL de `code2k` de 0,00000000, es decir, el razonamiento y la generación de código en modo solo texto no se alteran.
- Concurrencia con otros componentes: el autor indica que el puente coexiste con bricks `.kvcore/` (HTTP 200, 22,45 ms en `/v1/kv/extract`).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada (dependería del modelo base Qwen4-35B-A3B, no documentado aquí).
- Capacidades multilingües: no disponible.

## Casos de uso

- Análisis de llamadas de atención al cliente: el puente permite que Qwen4-35B-A3B procese directamente la señal de voz y detecte cambios de tono o ritmo asociados a frustración o urgencia, sin depender de una transcripción que perdería esas señales.
- Evaluación de entrevistas y triaje clínico preliminar: la clasificación de pitch y pace con AUROC superior a 0,9 permite construir indicadores objetivos de estado emocional o fatiga sobre audio real, siempre como apoyo y no como diagnóstico.
- Búsqueda y recuperación sobre archivos de audio: al inyectar embeddings continuos en el espacio del LLM, se pueden indexar grabaciones y consultarlas con preguntas en lenguaje natural sin transcribir previamente todo el corpus.
- Sistemas de accesibilidad para personas con dificultades de habla: el enfoque de puente directo evita la cascada ASR, que suele degradarse con habla atípica, y mantiene la información prosódica para desambiguar intención.
- Moderación de contenido en audio generado: la detección de patrones de prosodia anómalos o sintéticos puede integrarse en pipelines de revisión de audio publicado, aprovechando que el modelo base no se modifica.
- Investigación en modelos multimodales con presupuesto de VRAM limitado: al añadir solo 51,89 MB y 0 MiB de VRAM extra sobre un despliegue existente de Qwen4-35B-A3B, es un banco de pruebas para experimentos de percepción de audio sin reentrenar el LLM.
- Prototipado de asistentes de voz con razonamiento: combinando el puente con las capacidades de razonamiento del modelo base se pueden construir asistentes que respondan a preguntas habladas (el autor reporta 90,62 % de EM en spoken QA).

## Benchmarks y rendimiento

Los datos proceden exclusivamente del informe del autor en la model card, evaluados sobre un split de hablantes no vistos (`eval_unseen_spk`, n=32, 10 hablantes, sin solapamiento de hablante ni de enunciado).

| Sistema / Runtime | Tamaño del puente | WER ↓ | CER ↓ | Word F1 ↑ | C2a Spoken QA EM ↑ | Pitch (Acc / AUROC) ↑ | Pace (Acc / AUROC) ↑ | KL texto `code2k` | Rechazos |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| PlatoEar v4 — PyTorch (`v0.4-alpha`, por defecto) | 51,89 MB | 10,34 % | 5,47 % | 0,8864 | 90,62 % | 87,50 % / 0,953 | 78,12 % / 0,910 | 0,00000000 | 0 |
| PlatoEar v4 — Flare compilado `MTP-0` (C8) | 51,89 MB | 13,48 % | 7,81 % | 0,8622 | 87,50 % | 75,00 % / 0,898 | 84,38 % / 0,945 | 0,00000000 | 0 |
| PlatoEar v3 — PyTorch (`v0.3-alpha`, preservado) | 52,41 MB | 15,67 % | 9,34 % | 0,8419 | 93,75 % | 81,25 % / 0,888 | 90,62 % / 0,927 | 0,00000000 | 0 |
| PlatoEar v3 — Flare compilado `MTP-0` (C8) | 52,41 MB | 17,55 % | 11,00 % | 0,8435 | 87,50 % | 75,00 % / 0,914 | 87,50 % / 0,912 | 0,00000000 | 0 |
| MOSS-Audio-8B-Instruct autónomo (techo de 9 B) | completo (8 B + 0,6 B) | 2,82 % | 0,61 % | 0,9667 | 53,12 % | 78,12 % / 0,906 | 50,00 % / 0,702 | nativo 8 B | 0 |

El autor reporta además, en el subconjunto `eval_unseen_utt` (n=32), un WER del 11,05 %, Word F1 de 0,8969, 90,62 % de EM en C2a, AUROC de 0,996 en C2b, 0,982 en pitch y 0,996 en pace. La mejora de v4 frente a v3 en hablantes no vistos se cifra en un -34,0 % relativo de WER en PyTorch y un -23,2 % relativo en Flare compilado. No hay benchmarks independientes publicados.

## Requisitos de hardware

- VRAM del puente: 51,89 MB en BF16; el autor declara 0 MiB de VRAM extra sobre el despliegue existente de Qwen4-35B-A3B, ya que reutiliza `VisionFeatureState.arena`.
- VRAM total: no disponible en la información proporcionada; depende íntegramente del despliegue de Qwen4-35B-A3B y del codificador MOSS-Audio-8B-Instruct.
- GPU recomendadas: no disponibles; el autor menciona ejecución en PyTorch y en Flare compilado (`matlowai/hyperflare-inference`), sin listar modelos de GPU concretos.
- GPU de consumo: no disponible; no se indica si cabe en RTX 4090 u otras.
- Opciones de despliegue: `hyperflare-inference` (compilado, commit `bac220a1`) y PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor cita 22,45 ms por petición en `/v1/kv/extract` para la coexistencia con bricks `.kvcore/`; no se publican cifras de tokens por segundo ni latencia de extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER (hablantes no vistos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlatoEar v4 (este modelo) | 27,20 M (puente) + Qwen4-35B-A3B congelado | No disponible | 10,34 % (PyTorch) / 13,48 % (Flare) | Apache-2.0 | Hugging Face, alfa de investigación |
| PlatoEar v3 | 27,20 M aprox. (puente de 52,41 MB) | No disponible | 15,67 % (PyTorch) / 17,55 % (Flare) | Apache-2.0 | Preservado en el mismo repo |
| MOSS-Audio-8B-Instruct | 8 B + 0,6 B (completo) | No disponible | 2,82 % | No disponible | Modelo base en Hugging Face |
| Qwen4-35B-A3B (sin puente) | 35 B totales, MoE | No disponible | Sin capacidad de audio nativa | No disponible | Modelo base en Hugging Face |

La comparativa muestra el compromiso del enfoque: PlatoEar v4 no iguala la precisión de transcripción del MOSS-Audio-8B-Instruct completo, pero obtiene un rendimiento muy superior en spoken QA (90,62 % frente a 53,12 %) y en clasificación de ritmo (AUROC 0,910 frente a 0,702), con un coste de 51,89 MB y sin modificar el LLM.

## Limitaciones y advertencias

- Estado alfa de investigación (`v0.4-alpha`): el propio autor recomienda leer la sección de limitaciones en siete dominios antes de desplegar y anuncia un currículo de tres fases (`v5`) en curso.
- Métricas autoinformadas: todos los resultados proceden del informe del autor, sin replicación independiente ni benchmarks de terceros.
- Precisión de transcripción limitada: el WER de 10,34 % en PyTorch y 13,48 % en Flare compilado está muy por encima del 2,82 % del MOSS-Audio-8B-Instruct completo, por lo que no es adecuado para tareas que exijan transcripción literal fiable.
- Dependencia de un runtime concreto: la integración requiere `matlowai/hyperflare-inference` en el commit `bac220a1` y el contrato `placeholder_token_id = 248044`; no se documenta compatibilidad con otros motores de inferencia.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; el autor solo reporta 0 rechazos, lo que no equivale a ausencia de alucinación.
- Idiomas soportados: no disponibles; no se especifica cobertura multilingüe.
- Longitud de contexto: no disponible, lo que impide estimar el máximo de audio procesable por petición.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las licencias de los modelos base (Qwen4-35B-A3B y MOSS-Audio-8B-Instruct) no se detallan en la información proporcionada y deben verificarse por separado.
- Métricas de popularidad nulas en Hugging Face (0 descargas, 0 likes) y fecha de creación en 2026, lo que indica un artefacto muy reciente y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MATLOWAI/platoear-moss-to-qwen4-35b
- Modelo base de audio: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-8B-Instruct
- Modelo base de lenguaje: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del runtime: https://github.com/matlowai/hyperflare-inference
- Repositorio de la familia de puentes: https://github.com/matlowai/KVDeck
