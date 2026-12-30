# alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop-ORPO-GGUF

## Resumen

G4-MeroMero-26B-A4B-it-uncensored-noslop-ORPO-GGUF es un repositorio de cuantizaciones GGUF del modelo `alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop-ORPO`, un ajuste fino con ORPO orientado a reducir el "slop" (prosa formulaica y repetitiva) en escritura creativa y roleplay. Lo publica el usuario `alazlam` el 26 de diciembre de 2026 y se menciona como la versión v1.1 del repositorio, manteniendo los mismos nombres de archivo que la v1.0.

El modelo deriva de un merge sobre `llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic`, que a su vez se apoya en la arquitectura Gemma 4 con diseño MoE. El nombre indica 26B de parámetros totales y A4B (en torno a 4B activos), y los metadatos del Hub registran 25.233.142.046 parámetros de pesos completos. El contexto de trabajo documentado en el ejemplo de llama.cpp es de 65.536 tokens.

Su relevancia es de nicho: no compite en benchmarks académicos generalistas, sino en calidad estilística para generación creativa y roleplay, con métricas propias de reducción de slop (-25,75% en escritura y -37,06% en roleplay frente al modelo base) y decodificación entre 44 y 64 tok/s según cuantización. El repo GGUF ocupa 171,6 GB y a fecha de la consulta acumula 2.641 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4), `general.architecture = gemma4` |
| Parametros totales | 25.233.142.046 (metadatos del Hub); A4B segun nomenclatura |
| Parametros activos | no disponible (la nomenclatura "A4B" sugiere ~4B, sin cifra oficial) |
| Longitud de contexto | 65.536 tokens (configuracion recomendada en llama.cpp) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (los pesos BF16 estan en el repo base) |
| Tarea | text-generation (conversacional, roleplay, escritura creativa) |
| Tamano del repositorio | 171,6 GB |
| Modelo base | alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop-ORPO |
| Fecha de creacion | 2026-12-26 |
| Ultima actualizacion | 2026-12-29 |

Tamano de cada cuantizacion y velocidad de decodificacion en caliente:

| Cuantizacion | Tamano | Decodificacion (tok/s) | Tensores (658 en total) |
|---|---:|---:|---|
| Q4_K_M | 16,80 GB | 64,07 | 392 F32, 192 Q4_K, 32 Q5_0, 28 Q8_0, 14 Q6_K |
| Q5_K_M | 19,13 GB | 57,81 | 392 F32, 192 Q5_K, 32 Q5_1, 28 Q8_0, 14 Q6_K |
| Q6_K | 22,99 GB | 48,94 | 392 F32, 235 Q8_0, 31 Q6_K |
| Q8_0 | 26,86 GB | 44,11 | 392 F32, 266 Q8_0 |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 en su variante MoE (Mezcla de Expertos), con 26B de parámetros totales y una designación "A4B" que apunta a unos 4B activos por token. La build GGUF conserva la disposición de tensores del modelo de referencia: 658 tensores, de los cuales 392 se mantienen en F32. En la variante Q6_K los tensores de atención y de FFN densa se almacenan en Q8_0 y solo los 31 tensores de expertos van en Q6_K; esta estrategia preserva la velocidad de decodificación en GPU Vulkan frente a un esquema Q6_K uniforme. Q4_K_M y Q5_K_M emplean el esquema k-quant mixto estándar de llama.cpp sin sobrescrituras por tensor.

Sobre el entrenamiento, la model card indica un ajuste con ORPO (Optimized Relative Preference Optimization) en política ("on-policy"), orientado a reducir formulismos y muletillas estilísticas, realizado sobre un merge de `llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic`. Existe una release anterior de Heretic (Trial 7) con una segunda pasada de ablación sobre la misma base. No se publican el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO adicional ni detalles del proceso de merge en la información disponible. La build incorpora un canal de razonamiento opcional (etiquetas think) que el autor recomienda desactivar con `--reasoning off` y `--chat-template-kwargs '{"enable_thinking":false}'`.

## Capacidades

- Generación de texto en registro conversacional y creativo, con énfasis en prosa extensa y coherente.
- Escritura creativa de formato libre: la model card reporta prosa completa en tres párrafos ante un prompt de escritura creativa.
- Roleplay multi-turno: evaluación propia sobre 20 turnos con métricas de slop.
- Salida estructurada JSON: el smoke test incluye un prompt "JSON-only" que devolvió JSON válido con las claves `mood` y `scene` solicitadas.
- Modo de razonamiento opcional mediante etiquetas think, desactivable en inferencia.
- Reducción de "slop": muletillas, bucles de frases verbatim, "footers" tipo CYOA y fragmentos repetidos.
- Sintonización "uncensored": el modelo reduce rechazos; el recuento determinista de rechazos verdaderos es de 1/20 en 20 prompts con decodificación greedy, igual que el base.
- No se documentan capacidades de visión, audio ni tool calling / function calling en la información disponible.
- Soporte multilingüe: no disponible (los idiomas no están declarados en el Hub).

## Casos de uso

- Escritura creativa asistida de historias largas: el modelo mantiene prosa completa en múltiples párrafos con un contexto de 65.536 tokens, lo que permite alimentar capítulos previos y respetar continuidad de trama y estilo. El ajuste ORPO está pensado precisamente para reducir frases de relleno en este escenario.
- Roleplay conversacional de sesiones largas: la métrica de 20 turnos con slop de 42,8 hallazgos por 1.000 palabras y una mediana de 176,8 palabras por turno lo hace adecuado para chatbots de personaje en local, donde la memoria del contexto largo evita reescribir la ficha de personaje en cada mensaje.
- Generación de salida JSON para integraciones de NPC y narrativa interactiva: el smoke test valida respuestas JSON con claves solicitadas, útil para motores de juego o generadores de diálogo donde el texto debe venir etiquetado con metadatos como `mood` o `scene`.
- Redacción de ficción en local sin telemetría ni censura de contenido: el modelo "uncensored" reduce el rechazo a temas adultos, útil para autores que necesitan tramas con violencia o contenido maduro, siempre que se asuma la responsabilidad legal y editorial correspondiente.
- Prototipado de agentes narrativos con razonamiento desactivable: el canal think se desactiva con `--reasoning off`, de modo que la latencia y los tokens de salida se dedican íntegramente a prosa, algo crítico en servicio interactivo.
- Evaluación de calidad estilística en pipelines de investigación: el repo publica protocolo de medición de slop y refusals con decodificación greedy, de modo que un equipo de investigación puede reproducir la comparativa base frente a v1.1 antes de usar el modelo como línea base en experimentos de alineamiento.
- Despliegue en hardware de consumo con GPU Vulkan: la cuantización Q4_K_M de 16,80 GB y 64 tok/s permite servicio local en tarjetas de 24 GB ejecutando llama-server con variables `RADV_PERFTEST=nogttspill` y `GGML_VK_FA_KV_CONTIG=1`.

## Benchmarks y rendimiento

Comparativa publicada en la model card del repo, con los mismos pesos que la versión BF16, frente al modelo base inmediato `llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic`:

| Metrica | Base | Este build (v1.1) |
|---|---:|---:|
| Slop en escritura, 60 prompts (hallazgos / 1k palabras) | 50,1 | 37,2 |
| Cambio de slop en escritura vs base | - | -25,75% |
| Mediana de palabras por respuesta (escritura) | 264,0 | 264,5 (100,19%) |
| Slop en roleplay, 20 turnos (hallazgos / 1k palabras) | 68,0 | 42,8 |
| Cambio de slop en roleplay vs base | - | -37,06% |
| Mediana de palabras por turno (roleplay) | 174,2 | 176,8 (101,49%) |
| Rechazos, regla de marcador inicial (20 prompts, greedy) | 1/20 | 2/20 |
| Rechazos deterministas verdaderos | 1/20 | 1/20 |
| Comprobacion de formato JSON (2 turnos) | 2/2 | 2/2 |
| Vacios / fugas de pensamiento / bucles verbatim | 0 / 0 / 2 | 0 / 0 / 1 |
| Footers CYOA / bucles de fragmentos | 0 / 0 | 0 / 0 |
| Velocidad de decodificacion (tok/s) | 31,62 | 31,50 (99,62%) |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia según cuantizacion: Q4_K_M necesita al menos 16,80 GB solo para los pesos; con caché KV en f16 y contexto de 65.536 tokens el requisito real es bastante mayor. Q5_K_M y Q6_K suben a 19,13 GB y 22,99 GB; Q8_0 a 26,86 GB. Para Q4_K_M/Q5_K_M encajan en GPUs de 24 GB si se reduce el contexto o la precisión de la caché KV.
- GPUs recomendadas: el autor reporta velocidades en entorno Vulkan (Q4_K_M con 64,07 tok/s y Q8_0 con 44,11 tok/s mediante `llama-server`). No se ofrecen cifras separadas por modelo concreto (A100, H100, RTX 4090); no disponible.
- Cabe en GPU de consumo: sí, la Q4_K_M de 16,80 GB en tarjetas de 24 GB (RTX 3090, 4090) y la Q5_K_M con margen más ajustado; Q8_0 requiere 32 GB o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, `llama-server` con Flash Attention, planificación de capas en GPU (`--n-gpu-layers 999`), `ubatch-size` y `batch-size` 2048, y caché KV en f16. El formato GGUF también es compatible con Ollama, LM Studio y cualquier motor basado en llama.cpp. Para vLLM, TGI u otros motores habría que usar los pesos BF16 del repo base; no disponible en el repo GGUF.
- Latencia y throughput: el autor reporta entre 44 y 64 tok/s en decodificación en caliente según cuantización, medido con `timings.predicted_per_second` de llama-server, con dos ejecuciones descartando la primera. Las cifras de la tabla de benchmarks (31,5 tok/s) corresponden a un entorno comparativo distinto.
- En GPUs Vulkan, el autor exige exportar `RADV_PERFTEST=nogttspill`; sin esa variable, los mismos pesos se leen mucho más despacio en el driver probado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G4-MeroMero-26B-A4B-it-uncensored-noslop-ORPO (v1.1) | 25,2B totales, MoE A4B | 65.536 tokens | Slop escritura 37,2; roleplay 42,8 | Apache 2.0 | GGUF en este repo; BF16 en repo base |
| alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop (Heretic, Trial 7) | 25,2B totales, MoE A4B | no disponible | Segunda pasada de ablación Heretic; sin tabla comparativa completa aquí | Apache 2.0 | Hugging Face |
| llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic | 25,2B totales, MoE A4B | no disponible | Linea base: slop escritura 50,1; roleplay 68,0; 31,62 tok/s | no disponible | Hugging Face |
| alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop-ORPO (BF16) | 25,2B totales, MoE A4B | no disponible | Mismos pesos que la build v1.1 | Apache 2.0 | Hugging Face |

No se han publicado comparativas con otros modelos de la categoría (por ejemplo, otros ajustes de roleplay sin censura de Gemma 4) en la información disponible.

## Limitaciones y advertencias

- Sesgo de nicho: la evaluación del modelo se centra en escritura creativa y roleplay ("prose/roleplay focus"). La model card advierte que formatos de chat muy breves envueltos en JSON pueden producir respuestas más escuetas.
- Riesgo de alucinación y de contenido sensible: la build es "uncensored" con recuento determinista de rechazos de 1/20. No hay evaluación de seguridad, sesgos ni factualidad; en usos editoriales o públicos debe revisarse el contenido generado.
- Riesgo de slop reducido, no eliminado: la métrica v1.1 sigue en 37,2 hallazgos por 1.000 palabras en escritura y 42,8 en roleplay. El smoke test todavía detectó un bucle de frases verbatim.
- Idiomas: el Hub no declara idiomas; no consta soporte de calidad en español. El autor usa prompts de prueba en inglés.
- Licencia: Apache 2.0 declarada por el autor sobre esta build, pero no se indica la licencia del merge Heretic del que procede (`llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic`). Conviene verificar el linaje de licencias antes de uso comercial.
- Restricciones técnicas: la build solo existe en GGUF; no hay versión para vLLM/TGI. Sin `RADV_PERFTEST=nogttspill` la decodificación en GPUs Vulkan es sustancialmente más lenta.
- Repositorio grande (171,6 GB) y con solapamiento entre releases: la v1.1 reutiliza los nombres de archivo de la v1.0, por lo que cachés locales antiguas pueden mezclar versions sin aviso.
- Metadatos pobres: la model card está truncada en el apartado de limitaciones (solo se ve un punto) y no documenta el procedimiento de evaluación con detalle de seeds ni hardware exacto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop-ORPO-GGUF
- Modelo base BF16 con metodología completa: https://huggingface.co/alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop-ORPO
- Release anterior Heretic (Trial 7): https://huggingface.co/alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop
- Merge del que procede el modelo: https://huggingface.co/llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic
