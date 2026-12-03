# LTM-Lab/Inkling-2-Mini-Uncensored-V20-Tess-RSE-Loop5-MemoryV20-v3

## Resumen

Inkling-2-Mini-Uncensored-V20-Tess-RSE-Loop5-MemoryV20-v3 es un modelo multimodal de tipo imagen-texto desarrollado por LTM-Lab, especializado en memoria a largo plazo y aprendizaje continuo. Se trata de un transformer con arquitectura MoE (mezcla de expertos) de 26.715.940.847 parámetros totales y un bucle de cinco pasadas (5-pass looped transformer), disenado para mantener estados de memoria latente portables en formato `.safetensors` que pueden guardarse en disco, recargarse entre sesiones y consultarse incluso despues de borrar los transcriptos de conversacion originales.

El modelo resuelve el problema de la memoria persistente en asistentes conversacionales: en lugar de depender unicamente de la ventana de contexto o de sistemas RAG textuales, incorpora una memoria hibrida de doble canal (Canal A nativo + Canal B de archivo) que combina recuperacion cronologica alineada con fechas, BM25F de dos campos y estados latentes parametricos de 4 MiB (FP16) o 8 MiB (FP32). Segun la model card, supera a modelos de hasta 554B parametros en el benchmark MemT-1.0-Pro con 21 veces menos parametros.

La relevancia actual del modelo radica en su enfoque de memoria parametrica portable: demuestra que un modelo de 26B puede competir con sistemas mucho mayores en tareas de memoria conversacional, y que un estado latente de solo 4 MiB puede retener informacion util sin necesidad de conservar los transcriptos crudos. Esta disponible en Hugging Face con 41 descargas y 2 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de 5 pasadas (5-pass looped transformer), multimodal imagen-texto |
| Parametros totales | 26.715.940.847 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se evalua con PersonaMem-32K y MemBench 0-10K) |
| Tipos de cuantizacion | 8-bit (modelopt); FP16 y FP32 para estados de memoria latente |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura combina un transformer MoE con un mecanismo de bucle de cinco pasadas, lo que permite al modelo reprocesar representaciones internas antes de generar la salida. El componente diferencial es el sistema de memoria hibrida de doble canal: el Canal A realiza recuperacion de archivo alineada con linea temporal y multi-sesion, con alineamiento explicito de fechas de calendario y fechas relativas (canonico `date=YYYY-MM-DD (Dow)`, offset relativo a la consulta `offset=±Nd` y resolucion determinista de fechas relativas en ingles y chino). El Canal B consiste en estados latentes parametricos portables de 4 MiB (FP16) o 8 MiB (FP32) que se guardan como `.safetensors` y pueden recargarse entre sesiones.

El Canal A incorpora BM25F de dos campos con normalizacion de longitud independiente para el campo de enunciado `user:` junto al texto completo del fragmento, eliminacion de envoltorios de instrucciones, adaptacion de `k` segun la intencion de la consulta y recuperacion de doble objetivo con division de clausulas. El modelo fue afinado con DPO (Direct Preference Optimization) y se distribuye con codigo personalizado (`custom_code`). La model card menciona estados de memoria `MemT-1.0-Pro-style` y evaluacion en SGLang con DSPARK, SM120 FP8 KV y FA4. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno con memoria persistente entre sesiones.
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`).
- Memoria a largo plazo mediante estados latentes portables en `.safetensors` (4 MiB FP16 / 8 MiB FP32) que sobreviven al borrado de los transcriptos.
- Recuperacion cronologica y multi-sesion con alineamiento de fechas absolutas y relativas.
- Razonamiento temporal (mejora de +40.50 puntos en la categoria temporal de LoCoMo segun la model card).
- Capacidades multilingues en ingles, chino, japones y coreano.
- Modo sin censura (`uncensored`), segun los tags del modelo.
- Compatibilidad con endpoints (`endpoints_compatible`) y despliegue en SGLang.
- Soporte de aprendizaje continuo (`continual-learning`).
- No se menciona soporte explicito de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Asistentes conversacionales con memoria entre sesiones: el modelo puede guardar un estado latente de 4 MiB al final de cada conversacion y recargarlo en la siguiente sesion, manteniendo preferencias y hechos del usuario sin conservar los transcriptos crudos.
- Atencion al cliente personalizada: gracias a la recuperacion multi-sesion del Canal A y al alineamiento de fechas, el modelo puede recordar interacciones previas, actualizaciones de datos y cronologia de incidencias de un cliente a lo largo del tiempo.
- Agentes de acompanamiento con evolucion de preferencias: el benchmark PersonaMem-32K mide la capacidad de rastrear la evolucion completa de preferencias (77.70% en `track_full_preference_evolution`), util para asistentes personales que deben adaptarse a cambios de gustos del usuario.
- Analisis de conversaciones con razonamiento temporal: la mejora en la categoria temporal de LoCoMo (19.00% a 59.50%) lo hace adecuado para tareas que requieren situar hechos en el tiempo, como resumenes cronologicos de historiales.
- Procesamiento de documentos e imagenes con memoria: al ser un modelo imagen-texto, puede ingerir capturas o documentos y almacenar la informacion relevante en su estado latente para consultas posteriores.
- Investigacion en memoria parametrica: sirve como referencia reproducible para estudiar la viabilidad de estados latentes portables frente a sistemas RAG textuales, con resultados publicados frente a MemOS-DS, Graphiti-DS y DenseRAG-DS.
- Despliegue en produccion con SGLang: la model card documenta su servicio en SGLang con DSPARK y FP8 KV, lo que facilita su integracion en infraestructuras de inferencia existentes.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion en SGLang con `loop_num_passes=5`; MemBench y PersonaMem-32K con MCQ determinista, LoCoMo y LongMemEval-S con juez LLM `gpt-6-luna`):

| Sistema | Tipo / Tamano | MemBench (0-10K) | PersonaMem-32K | LoCoMo (non-adv) | LongMemEval-S | Media 3 bench | Media 4 bench |
|---|---:|---:|---:|---:|---:|---:|---:|
| MemOS-DS | Memoria textual (288B) | 78.38 | 67.06 | 85.65 | 83.20 | 77.03 | 78.57 |
| Inkling-2-Mini V20-v3 (hibrido A+B) | Hibrido nativo+archivo (26B) | 79.04 | 69.61 | 63.05 | 55.40 | 70.57 | 66.78 |
| MemT-1.0-Pro | Estado parametrico 13M (554B) | 71.40 | 67.70 | 64.60 | no disponible | 67.90 | no disponible |
| DenseRAG-DS | Memoria textual (DeepSeek) | 69.30 | 59.42 | 58.31 | 69.40 | 62.34 | 64.11 |
| Inkling-2-Mini V20-v2 (hibrido A+B) | Hibrido (26B) | 77.43 | 60.78 | 51.62 | 54.80 | 63.28 | 61.16 |
| MemT-1.0-Flash | Estado parametrico 336M (288B) | 73.48 | 61.63 | 65.13 | 37.20 | 66.75 | 59.36 |
| Graphiti-DS | Grafo textual (DeepSeek) | 49.58 | 53.65 | 66.69 | 57.00 | 56.64 | 56.73 |
| MemT-1.0-Nano | Estado parametrico 10M (36B) | 71.75 | 52.29 | 57.53 | 32.60 | 60.52 | 53.54 |
| Inkling-2-Mini V20-v1 (hibrido A+B) | Hibrido (26B) | 65.97 | 45.50 | 20.84 | no disponible | 44.10 | no disponible |
| Inkling-2-Mini V20-v3 (latente puro B) | Estado parametrico 4 MiB (26B) | 41.81 | 58.23 | 13.12 | 15.60 | 37.72 | 32.19 |
| Temp-LoRA-35B | Memoria parametrica (35B) | 44.25 | 57.39 | 25.13 | 13.40 | 42.26 | 35.04 |
| Doc-to-LoRA-4B | Memoria parametrica (4B) | 57.19 | 33.96 | 24.48 | 14.60 | 38.54 | 32.56 |
| MemoryLLM-8B | Memoria parametrica (8B) | 22.71 | 41.09 | 46.62 | 15.60 | 36.81 | 31.50 |
| SHINE-8B | Memoria parametrica (8B) | 40.70 | 39.90 | 26.69 | 13.80 | 35.76 | 30.27 |
| delta-mem-4B | Memoria parametrica (4B) | 37.48 | 46.86 | 20.26 | 14.80 | 34.87 | 29.85 |

Desglose por categoria en la model card: MemBench `observation_factual 86.43%`, `observation_reflective 83.33%`, `participation_factual 76.39%`, `participation_reflective 70.00%`; PersonaMem-32K `recalling_the_reasons_behind_previous_updates 90.91%`, `recalling_facts_mentioned_by_the_user 82.35%`, `provide_preference_aligned_recommendations 80.00%`; LoCoMo `temporal 59.50%`, `single_hop 74.67%`, `open_domain 46.88%`, `multi_hop 37.94%`; LongMemEval-S `single-session-user 84.29%`, `single-session-assistant 83.93%`, `knowledge-update 76.92%`, `temporal-reasoning 41.35%`, `multi-session 38.35%`, `single-session-preference 16.67%`.

## Requisitos de hardware

- VRAM estimada para inferencia: con 26.715.940.847 parametros, en FP16 requiere aproximadamente 53 GB de VRAM solo para pesos; en 8-bit (modelopt) alrededor de 27 GB; en cuantizaciones de 4 bits no documentadas, alrededor de 14 GB.
- GPU recomendadas: A100 80 GB o H100 80 GB para FP16 sin cuantizar; A100 40 GB o L40S 48 GB para 8-bit; no se documentan pruebas en RTX 4090 (24 GB) con el modelo completo en FP16, que no cabria sin cuantizacion agresiva.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) solo con cuantizacion de 4 bits, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: SGLang (documentado en la model card con la imagen `lovewin10/sglang-v17:nightly-cu134-20261122-3117f58-v20-v3-dspark-fp8kv`, DSPARK + SM120 FP8 KV + FA4). Compatible con transformers y con endpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo de memoria | Media 4 bench | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Inkling-2-Mini V20-v3 | 26B | Hibrido nativo + archivo | 66.78 | other | Hugging Face (41 descargas) |
| MemOS-DS | 288B | Memoria textual | 78.57 | no disponible | no disponible |
| MemT-1.0-Pro | 554B (estado 13M) | Estado parametrico | no disponible (media 3 bench 67.90) | no disponible | paper arXiv:2610.26825 |
| DenseRAG-DS | no disponible | Memoria textual (DeepSeek) | 64.11 | no disponible | no disponible |
| MemT-1.0-Flash | 288B (estado 336M) | Estado parametrico | 59.36 | no disponible | paper arXiv:2610.26825 |

El modelo destaca por ofrecer resultados competitivos con 26B parametros frente a sistemas de 288B y 554B, con la ventaja adicional de estados de memoria portables de 4 MiB. Su punto debil relativo es LongMemEval-S (55.40 frente a 83.20 de MemOS-DS) y LoCoMo (63.05 frente a 85.65 de MemOS-DS).

## Limitaciones y advertencias

- Licencia `other`: es necesario revisar los terminos exactos en el repositorio antes de cualquier uso comercial; no se especifican restricciones concretas en la informacion disponible.
- Modelo marcado como `uncensored`: puede generar contenido sin los filtros habituales de seguridad, lo que exige moderacion adicional en produccion.
- Riesgo de alucinacion: no se documentan tasas de alucinacion; los benchmarks de memoria no miden fidelidad factual general.
- Limitaciones de idioma: solo se declaran en, zh, ja y ko; no se garantiza un rendimiento equivalente en castellano.
- Rendimiento desigual por categoria: `single-session-preference` en LongMemEval-S es solo 16.67% y `multi_hop` en LoCoMo 37.94%, lo que limita casos de razonamiento multi-salto.
- El estado latente puro (Canal B) sin recuperacion de archivo cae notablemente en LoCoMo (13.12) y LongMemEval-S (15.60); el rendimiento alto depende del modo hibrido A+B.
- Longitud de contexto no documentada: no se puede planificar el uso en funcion de una ventana maxima conocida.
- Modelo con muy poca traccion (41 descargas, 2 likes) y creado recientemente (2026-12-01): la validacion por parte de la comunidad es practicamente nula.
- Requiere codigo personalizado (`custom_code`) y una imagen de SGLang especifica, lo que complica el despliegue estandar.
- No se documentan sesgos conocidos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LTM-Lab/Inkling-2-Mini-Uncensored-V20-Tess-RSE-Loop5-MemoryV20-v3
- Paper de referencia MemT-1.0: https://arxiv.org/abs/2610.26825
- Imagen de SGLang documentada: `lovewin10/sglang-v17:nightly-cu134-20261122-3117f58-v20-v3-dspark-fp8kv` (no se proporciona URL directa)
- No se han encontrado otros enlaces (blogs, repos, demos) en la informacion disponible.
