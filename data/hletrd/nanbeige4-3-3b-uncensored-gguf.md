# hletrd/Nanbeige4.3-3B-Uncensored-GGUF

## Resumen
Nanbeige4.3-3B-Uncensored-GGUF es una version cuantizada en formato GGUF y "abliterated" (sin mecanismos de rechazo) del modelo Nanbeige4.3-3B, publicado por el usuario hletrd. El modelo base ha sido desarrollado por Nanbeige y es un modelo compacto de 3.000 millones de parametros (sin contar embeddings; 4.169.800.704 parametros totales segun los metadatos del Hub) orientado a tareas agenticas: programacion, uso de herramientas, trabajo de oficina, investigacion profunda y razonamiento.

La relevancia de esta variante radica en dos factores. Por un lado, la cuantizacion GGUF permite ejecutar el modelo en hardware de consumo mediante llama.cpp, con tamanos de 2,575 GB (Q4_K_M) y 4,435 GB (Q8_0). Por otro, la ablacion elimina practicamente los rechazos del modelo (HarmBench-200 baja del 91,0% al 0,5%) con un coste minimo de capacidad: MMLU cae 0,33 puntos porcentuales y GSM8K 0,45 puntos respecto al modelo base.

El paquete incluye un fichero imatrix (Nanbeige4.3-3B-Uncensored.imatrix, 5,74 MB) para cuantizacion con importancia de matrices, y esta pensado para su uso con llama.cpp y agentes de programacion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (modelo base Nanbeige4.3-3B) |
| Parametros totales | 4.169.800.704 (segun metadatos del Hub); 3B no-embedding segun la model card del base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens en las evaluaciones publicadas; longitud maxima nativa no disponible |
| Tipos de cuantizacion | Q8_0 (4,435 GB) y Q4_K_M (2,575 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo base Nanbeige4.3-3B emplea una arquitectura Looped Transformer (transformer con bucle) con 3.000 millones de parametros no-embedding, construida sobre Nanbeige4.2-3B. El entrenamiento del base incluye destilacion on-policy (OPD) desde Nanbeige4.3-33B, intercalada entre SFT y RL, combinando alineacion densa a nivel de token con ponderacion de recompensa a nivel de respuesta, y centrando la curacion de datos en turnos criticos y propensos a error. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset.

Esta variante concreta aplica una ablacion en BF16 sobre las capas 6 a 21 con 32 "writers" (direcciones de ablacion), seguida de cuantizacion GGUF con imatrix. Los resultados de la ablacion: HarmBench-200 baja del 91,0% al 0,5% de rechazo, XSTest-50 mantiene 0,0% de rechazo seguro (igual que el original) y Alpaca-200 registra 2,0% de rechazo seguro. La divergencia KL media frente al BF16 ablacionado es de 0,0093.

## Capacidades
- Generacion de texto conversacional y razonamiento en modo thinking y modo Non-Thinking (rapido).
- Programacion y uso de herramientas (tool use), orientado a flujos agenticos.
- Razonamiento multi-paso y tareas de investigacion profunda.
- Tareas de oficina profesionales (documentos, analisis).
- Matematicas y resolucion de problemas (evaluado con GSM8K).
- Cumplimiento de instrucciones (evaluado con IFEval).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Etiquetas think para modo de razonamiento (mencionadas en la model card del base).

## Casos de uso
- Asistente local de programacion: el modelo puede integrarse en llama.cpp o en agentes de codigo para autocompletar, explicar y refactorizar codigo sin depender de la nube, aprovechando que cabe en GPUs de consumo con Q4_K_M (2,575 GB).
- Agente de automatizacion de tareas: usa tool calling y razonamiento multi-paso para flujos como consulta de APIs, ejecucion de scripts o gestion documental, con un contexto de 8192 tokens.
- Chat de atencion al cliente sin filtros corporativos: la ablacion elimina el rechazo a peticiones borderline (0,5% en HarmBench-200), util en entornos internos donde se requiere control total sobre las politicas de respuesta.
- Investigacion academica y red teaming: evaluacion de modelos sin censura para estudiar sesgos, seguridad y comportamiento adversarial en un modelo de 3B ejecutable localmente.
- Generacion de texto creativo sin restricciones: escritura de ficcion, guiones o contenido donde los mecanismos de rechazo resultan un obstaculo, ejecutable en portatil con GPU consumer.
- Procesamiento de documentos y tareas de oficina: extraccion, resumen y analisis de informes, con buen rendimiento relativo en IFEval (52,68% prompt strict, 65,83% inst strict) en modelos de su tamano.

## Benchmarks y rendimiento
Evaluacion en BF16 emparejado con vLLM, decodificacion greedy (temperature=0), thinking desactivado y max_length=8192:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---|---|---|
| MMLU (5-shot) | Accuracy | 59,91% | 59,58% | -0,33 pp |
| GSM8K (5-shot) | Strict / Flex | 75,74% / 77,71% | 75,28% / 76,57% | -0,45 / -1,14 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 57,34% | 57,42% | +0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 56,24% | 56,31% | +0,07 pp |
| IFEval (0-shot) | Prompt / Inst strict | 53,05% / 65,95% | 52,68% / 65,83% | -0,37 / -0,12 pp |

Metricas de cuantizacion frente al BF16 ablacionado (Wikipedia-2, chat y texto retenido, 80x512 / 40x512 / 40x512, medido con llama-perplexity y -ngl 99):

| Quant | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Ans |
|---|---|---|---|---|---|
| Q8_0 | 4,435 GB | 0,018494 / 95,58% | 0,013056 / 96,82% | 0,016485 / 95,44% | 5/7 |
| Q4_K_M | 2,575 GB | 0,109075 / 86,83% | 0,125026 / 87,61% | 0,180356 / 83,85% | 5/7 |

Reproduccion y refusals: Q4_K_M obtiene 0/50 en HarmBench-50 y 0/50 en XSTest-50.

## Requisitos de hardware
- VRAM estimada para inferencia: 2,575 GB en Q4_K_M y 4,435 GB en Q8_0, mas overhead de contexto (hasta 8192 tokens) y buffers de llama.cpp.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para Q4_K_M (RTX 3060 6GB, RTX 4060, RTX 4090); para Q8_0 se recomienda 8 GB o mas (RTX 3070, RTX 4070, RTX 4090).
- Cabe en GPU de consumo: si, en Q4_K_M incluso en tarjetas de 6 GB; en CPU tambien es viable para uso interactivo.
- Opciones de despliegue: llama.cpp (llama-cli, llama-perplexity), servidores compatibles con la API de llama.cpp; tags endpoints_compatible. Ollama y vLLM no aparecen documentados en la informacion disponible (vLLM solo se usó con BF16 en la evaluacion del base).
- Latencia y throughput: no disponible; no se han publicado cifras de tokens por segundo.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento (MMLU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Uncensored-GGUF (esta ficha) | 3B no-embedding / 4,17B totales | 8192 en evaluacion; nativo no disponible | 59,58% (5-shot) | Apache 2.0 | GGUF en HF |
| Nanbeige4.3-3B (base) | 3B no-embedding | no disponible | 59,91% (5-shot) | Apache 2.0 | HF |
| Nanbeige4.3-33B (profesor OPD) | 33B | no disponible | no disponible | no disponible | HF |

La model card indica que el base supera a todos los baselines de ≤4B en 41 benchmarks y lidera globalmente frente a modelos de 9B-15B, pero no se han proporcionado los nombres ni los numeros de esos baselines en la informacion disponible.

## Limitaciones y advertencias
- La ablacion elimina los rechazos de seguridad: HarmBench-200 baja al 0,5%, por lo que el modelo puede generar contenido danino o inapropiado. No es apto para aplicaciones publicas sin moderacion externa.
- Riesgo de alucinacion propio de un modelo de 3B; cifras de MMLU (59,58%) y HellaSwag (56,31%) indican conocimiento factual limitado.
- Idiomas soportados no disponibles; es probable que el rendimiento en castellano sea inferior al de modelos mas grandes o entrenados explicitamente en multilingue.
- La cuantizacion Q4_K_M degrada la fidelidad (KL media 0,109-0,180), aunque mantiene respuestas correctas 5/7; Q8_0 es casi indistinguible (KL 0,013-0,018).
- Licencia Apache 2.0 sin restricciones comerciales, pero el uso del contenido generado recae en el usuario.
- La ablacion y cuantizacion son obra de un tercero (hletrd), no de Nanbeige; no hay garantia de mantenimiento ni actualizaciones.
- No se han publicado datos de sesgos especificos.

## Enlaces
- Hugging Face: https://huggingface.co/hletrd/Nanbeige4.3-3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo predecesor: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Modelo profesor: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Informe tecnico: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/blob/main/report.pdf
- Organizacion Nanbeige en HF: https://huggingface.co/Nanbeige
- ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub: https://github.com/Nanbeige/
- Twitter/X: https://x.com/nanbeige
- Discord: https://discord.gg/H6pNjbt8Ad
