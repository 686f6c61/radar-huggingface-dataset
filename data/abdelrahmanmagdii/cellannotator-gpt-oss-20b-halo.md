# abdelrahmanmagdii/cellannotator-gpt-oss-20b-halo

## Resumen

CellAnnotator es un ajuste fino de gpt-oss-20b, el modelo abierto de OpenAI de arquitectura Mixture-of-Experts (MoE) con 20.900 millones de parámetros totales y unos 3.600 millones activos por token. Lo desarrolla abdelrahmanmagdii como envío a la competición White Circle Halo, en la pista `ft-gpt-oss`, y está pensado para una tarea muy concreta: anotar el tipo celular de un cluster de célula única a partir de un tejido humano y 15 genes marcadores, devolviendo un identificador de la Cell Ontology (CL).

El modelo no responde de memoria: opera en un bucle de herramientas con dos funciones, `search_cl` y `get_cl_parents`, que consultan una ontología congelada y un panel de referencia de marcadores. El entrenamiento combina SFT con LoRA (Halo v4, dos épocas, 19.101 filas) y GRPO offline (54 pasos de una programación coseno de 108), sobre rollouts del propio modelo SFT y con recompensas basadas en la distancia dentro de la ontología. Los pesos LoRA están fusionados y el repositorio contiene pesos completos en BF16.

Su relevancia es doble: por un lado, demuestra que un ajuste fino pequeño y dirigido puede reducir drásticamente el razonamiento especulativo de un modelo base en tareas de recuperación estructurada (las políticas de grounding de White Circle marcan el 34,66 % de las respuestas del base frente al 1,00 % de este modelo); por otro, expone con claridad los límites del enfoque, ya que generaliza peor que el base en etiquetas no vistas durante el entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (gpt-oss), ajuste fino con LoRA fusionado |
| Parámetros totales | 20.914.757.184 (20,9 B) |
| Parámetros activos | no disponible (gpt-oss-20b activa aproximadamente 3,6 B según el modelo base; el autor no lo detalla) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repositorio publica pesos completos en BF16) |
| Idiomas soportados | no disponible (el modelo base es multilingüe; el ajuste es específico de inglés técnico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), compatible con transformers |
| Modelo base | unsloth/gpt-oss-20b-BF16 (copia BF16 de openai/gpt-oss-20b) |
| Tamaño del repositorio | 83,7 GB |
| Librería | transformers |
| Pipeline | text-generation |
| Dataset de entrenamiento | abdelrahmanmagdii/cellannotator-halo-data |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de gpt-oss-20b y añade un post-entrenamiento en dos fases con el toolkit Halo de White Circle. La primera fase es un SFT con LoRA (v4) de dos épocas sobre 19.101 filas: 14.221 son turnos de CellAnnotator sobre la herramienta de búsqueda (6.931 llamadas de profesor a `search_cl` y a la consulta de padres, y 7.290 respuestas con la etiqueta dorada o su padre directo cuando solo se muestra este), y las 3.501 restantes son filas de chat general y de tool calling, de las cuales 1.379 se repiten una vez y cuyas respuestas regeneró el modelo base conservando su razonamiento. Las notas del profesor las generó `deepseek-ai/DeepSeek-V4.1-Flash` y las juzgó `openai/gpt-oss-120b`.

La segunda fase es un GRPO offline de 54 pasos sobre una programación coseno de 108, con 524 grupos (3.249 completaciones) de rollouts del propio modelo SFT. La recompensa combina la distancia dentro de la ontología con los veredictos de política de White Circle. Todo el entrenamiento se ejecutó en una B200 sobre Modal con semilla 42. Los pesos publicados son el checkpoint del paso 54, con el LoRA ya fusionado en BF16. La innovación principal no es arquitectónica sino de comportamiento: el ajuste enseña al modelo a buscar antes de razonar sobre identificadores, en lugar de recuperarlos de memoria.

## Capacidades

- Generación de texto y razonamiento con modo de razonamiento configurable (`reasoning_effort` low o medium en las evaluaciones).
- Uso de herramientas (tool calling) con dos funciones específicas: `search_cl`, que devuelve coincidencias de nombre de la ontología y los cinco tipos celulares con mayor solapamiento de marcadores, y `get_cl_parents`, que recupera los padres de un término CL.
- Bucle de agente de un solo paso: por cada ítem realiza una llamada a `search_cl` y responde con un identificador CL.
- Anotación de tipos celulares sobre la Cell Ontology (release 2026-11-13) a partir de tejido y 15 genes marcadores.
- Conocimiento biológico general conservado del modelo base: en MMLU college_biology-100 obtiene 92 % (effort low) y 96 % (effort medium) en modo estricto.
- Razonamiento matemático conservado: GSM8K-100 estricto con 95 % (low) y 94 % (medium).
- Capacidades generales de chat y tool calling, aunque con una suite general de 28 prompts solo supera 25, frente a 27 del base.
- Capacidades multilingües: no documentadas para este ajuste.

## Casos de uso

- Anotación asistida de clusters en pipelines de scRNA-seq: dado un cluster con tejido y marcadores, el modelo devuelve un identificador CL trazable mediante la ontología, lo que permite integrarlo como paso de sugerencia en flujos de análisis existentes.
- Auditoría de anotaciones manuales: comparar la etiqueta CL propuesta por el modelo con la asignada por un biólogo para detectar discrepancias sistemáticas en un lote de clusters.
- Generación de candidatos para revisión humana: usar la llamada a `search_cl` como mecanismo de recuperación y presentar al revisor las coincidencias de ontología y los cinco tipos con mayor solapamiento de marcadores.
- Enriquecimiento de metadatos en repositorios tipo CELLxGENE: mapear etiquetas libres de tipo celular a identificadores CL normalizados antes de publicar un dataset.
- Evaluación comparativa de métodos de anotación: servir como referencia ajustada frente a baselines de kNN por solapamiento de marcadores en experimentos internos de benchmarking.
- Investigación sobre post-entrenamiento con herramientas: el par SFT + GRPO con recompensa basada en ontología sirve como caso de estudio reproducible para diseñar recompensas estructuradas en dominios con taxonomías.
- Docencia y prototipado en bioinformática: desplegado con vLLM, permite demostrar en un cuaderno o demo web cómo un LLM consulta una ontología en lugar de alucinar identificadores.

## Benchmarks y rendimiento

Evaluación Frozen-300: 300 ítems de 46 colecciones del Census que no aparecen en ningún dato de entrenamiento. La precisión ponderada de la Cell Ontology da 1,0 para un identificador exacto y 0,5 para el padre a un salto; media de las semillas 0, 1 y 2. Servido con vLLM 0.32.0 en una H100, temperatura 0 y `reasoning_effort` low.

| Punto | Base | Este modelo | kNN de marcadores |
|---|---|---|---|
| Ponderado %, media de 3 semillas | 29,56 | 46,16 | 44,00 |
| Identificador exacto %, media de 3 semillas | 26,00 | 42,88 | 37,67 |
| Etiquetas vistas en entrenamiento (238 ítems), ponderado % | 33,06 | 55,53 | 53,58 |
| Etiquetas no vistas en entrenamiento (62 ítems), ponderado % | 16,13 | 10,21 | 7,26 |
| Ítems marcados por 3 políticas de grounding de White Circle en cualquier turno, semilla 0, % | 34,66 | 1,00 | no disponible |
| GSM8K-100 estricto %, effort low / medium | 93 / 94 | 95 / 94 | no disponible |
| MMLU college_biology-100 estricto %, effort low / medium | 90 / 94 | 92 / 96 | no disponible |

Comparación emparejada por ítems (media de las 3 semillas, intervalo del 95 % por remuestreo de colecciones): +16,61 puntos sobre el base en la puntuación ponderada [+11,16, +22,16]. Frente al kNN de marcadores, +2,16 puntos ponderados [-2,24, +6,89] (el intervalo incluye 0) y +5,22 puntos en identificadores exactos [+0,68, +10,06]. White Circle marcó 104 de 300 ítems del base y 3 de 300 de este modelo (test de signos bilateral exacto, p = 2,05e-29); de esos 3, 2 son reales y 1 es un falso positivo. Una reejecución en frío sobre los pesos de este repositorio desde caché vacía (528,5 s en una H100, descarga incluida) dio 46,16, 45,33 y 46,33 ponderados (media 45,94); la decodificación por lotes de vLLM a temperatura 0 no es repetible bit a bit, con variaciones de hasta 1,5 puntos por semilla.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 42 GB solo para pesos, más caché KV y overhead; el repositorio ocupa 83,7 GB, lo que sugiere pesos en BF16 con posible material adicional.
- GPU recomendadas: H100 (configuración usada en la evaluación), B200 (usada en entrenamiento) y A100 de 80 GB. Una A100 de 40 GB no es suficiente en BF16 sin cuantización.
- GPU de consumo: no cabe en BF16 en tarjetas de 24 GB (RTX 4090); requeriría cuantización a 8 o 4 bits, no publicada por el autor.
- Despliegue: vLLM 0.32.0 con la imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0` y la plantilla de chat del repositorio, que incluye el prompt, las dos herramientas, la ontología vendorizada y la referencia de marcadores. No se documentan opciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: una pasada completa de evaluación de 300 ítems con 3 semillas en una H100, incluyendo descarga desde caché vacía, tarda 528,5 s; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CellAnnotator gpt-oss-20b Halo | 20,9 B (MoE) | no disponible | 46,16 % ponderado; 42,88 % exacto en Frozen-300 | Apache-2.0 | Hugging Face |
| gpt-oss-20b (base) | 20,9 B (MoE) | no disponible | 29,56 % ponderado; 26,00 % exacto en Frozen-300 | Apache-2.0 | Hugging Face, OpenAI |
| kNN de marcadores (baseline sin modelo) | no aplica | no aplica | 44,00 % ponderado; 37,67 % exacto en Frozen-300 | no aplica | código en el repo del autor |

No se dispone de comparación con otros ajustes finos de la misma competición ni con modelos especializados en anotación celular.

## Limitaciones y advertencias

- Generalización limitada: en los 62 ítems cuya etiqueta no aparece en ningún dato de entrenamiento obtiene 10,21 %, por debajo del 16,13 % del modelo base. Aprendió las etiquetas con las que se entrenó.
- La ventaja sobre el baseline kNN de marcadores está dentro del ruido en la puntuación ponderada (intervalo [-2,24, +6,89]) y es ajustada en identificadores exactos.
- Realiza una sola llamada a `search_cl` por ítem y nunca retrocede a un término padre, lo que limita la recuperación en casos ambiguos.
- Frozen-300 se midió solo con `reasoning_effort` low; el comportamiento con effort medium o alto no está documentado.
- En una suite general de 28 prompts supera 25, frente a 27 del base; sus 3 respuestas de código son correctas pero empiezan con un token `code` espurio (el base también lo emite en 1 de 3).
- El modelo se entrenó y evaluó únicamente dentro del bucle de herramientas con la ontología y la referencia de marcadores incluidas; fuera de ese contexto su comportamiento no está caracterizado.
- Riesgo de alucinación en identificadores CL fuera del bucle de herramientas; el ajuste mitiga la especulación previa a la búsqueda, no la elimina por completo.
- Sesgos: no documentados por el autor; hereda los del modelo base y los del dataset de entrenamiento.
- Licencia Apache-2.0, que permite uso comercial, pero el autor lo declara explícitamente un artefacto de investigación y no una herramienta clínica ni de diagnóstico.
- Dependencia de versiones concretas: Cell Ontology 2026-11-13, CELLxGENE Census 2025-11-08 y vLLM 0.32.0 con una imagen específica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdelrahmanmagdii/cellannotator-gpt-oss-20b-halo
- Dataset de entrenamiento: https://huggingface.co/datasets/abdelrahmanmagdii/cellannotator-halo-data
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Modelo original: https://huggingface.co/openai/gpt-oss-20b
- Toolkit Halo: https://github.com/whitecircle/halo
- Repositorio del autor (rama `work`, directorio `cellannotator/`): https://github.com/abdelrahmanmagdii/halo/tree/work
- Demo y writeup: https://cellannotator.lovable.app/
- Cell Ontology: https://obofoundry.org/ontology/cl.html
- CELLxGENE Census: https://cellxgene.cziscience.com/census
- Dataset UltraChat 200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset Hermes function calling v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
