# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2

## Resumen

SR2-NP-L8 es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro de la familia SemSimula. Se trata de un modelo de lenguaje conservativo, formulado como un sistema de mecánica lagrangiana con potencial escalar, que sustituye la arquitectura transformer por un integrador físico (BAOAB con gradientes vivos) libre de atención. Esta variante concreta ("ladder", "live", "owt", "d384-l8-none-norc-nophi-sr2") es la versión de ocho capas del núcleo conservativo SR2-NP, entrenada desde cero sobre OpenWebText con el mismo presupuesto de tokens, datos y semilla que su gemelo de dos capas.

El modelo tiene 76.594.057 parámetros y una longitud de contexto de bloque de 512 tokens durante la evaluación. Su interés radica en que es un estudio de ablación controlado: compara el efecto de la profundidad (2 frente a 8 capas) manteniendo el tiempo total de integración constante (T = L·Δt = 8), y lo contrasta con GPT-2 de igual profundidad y anchura. El resultado declarado es una perplejidad de validación de 49,27, un 15,8 % mejor que su gemelo de dos capas (58,51) y un 1,9 % por encima del GPT-2 emparejado en anchura (48,37).

Es relevante ahora porque documenta una línea de investigación alternativa a la atención: modelos de lenguaje basados en energía y mecánica lagrangiana, con gradientes vivos, geometría riemanniana y potencial gaussiano anisotrópico, que buscan demostrar si un núcleo conservativo puede competir con transformers a igualdad de presupuesto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no transformer, libre de atención; mecánica lagrangiana con potencial escalar, integrador BAOAB con gradientes vivos, potencial gaussiano anisotrópico, espacio de Fock, geometría riemanniana (geodésicas de Jacobi) |
| Parametros totales | 76.594.057 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de evaluación); longitud máxima de entrenamiento no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch); formatos concretos de fichero no disponibles |

## Arquitectura y entrenamiento

El modelo pertenece a la generación 3 de SemSimula y se describe como un "modelo de lenguaje conservativo" con potencial escalar, sin fuerza de pares enrutada ("no-pair-force", "none" en el identificador). La arquitectura es explícitamente no transformer y libre de atención ("non-transformer", "attention-free"). El flujo se integra mediante el esquema BAOAB (familia de integradores de dinámica molecular) con gradientes vivos ("live-gradients"), y el potencial es gaussiano anisotrópico sobre un espacio de Fock. La geometría subyacente es riemanniana, con geodésicas de Jacobi y métrica de Jacobi. El tiempo total de integración se mantiene constante entre variantes: T = L·Δt = 8, de modo que con 8 capas cada una aplica un paso de Δt = 1 frente a Δt = 4 en la versión de 2 capas.

El entrenamiento se realizó desde cero sobre OpenWebText (Skylion007/openwebtext) con exactamente 532.480.000 tokens: 32.500 pasos × 32 × 512. Se emplearon los mismos datos, planificación, lotes, tasa de aprendizaje y semilla que SR2-NP, sin cambios adicionales. El modelo tiene 159.750 parámetros más que SR2-NP, correspondientes a los códigos de profundidad de seis capas adicionales (11.520, los únicos pesos por capa del potencial) y seis compuertas de destrucción de registros adicionales (148.230), sin ruta hacia los tokens con el canal inverso desactivado. El potencial, los canales de contexto y los embeddings se comparten entre profundidades. El informe de salud del entrenamiento indica que no hubo pasos omitidos ni disparos de watchdog o de picos, con norma de gradiente global por debajo de 1,0 en los 661 pasos registrados, y una reanudación desde el paso 23.365 con el muestreador de lotes restaurado.

## Capacidades

- Generación de texto en inglés (pipeline text-generation).
- Modelo de investigación orientado a estudios de mecanismo y ablación de profundidad, no a uso general.
- Arquitectura libre de atención y no transformer, con formulación física conservativa.
- Entrenado sobre OpenWebText, por lo que su dominio esperado es texto web en inglés.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (solo inglés declarado).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en arquitecturas alternativas a la atención: el modelo sirve como punto de comparación controlado para estudiar si un núcleo conservativo con integrador BAOAB puede igualar a transformers a igual presupuesto de tokens; su valor está en la reproducibilidad del protocolo (mismos datos, lotes, tasa y semilla que SR2-NP).
- Estudios de ablación de profundidad: al compartir tiempo total de integración (T = 8) con la variante de dos capas, permite aislar el efecto de repartir el mismo cómputo en más capas con pasos más pequeños (Δt = 1 frente a 4).
- Benchmarking de modelos de lenguaje basados en energía: con una perplejidad de validación de 49,27 en OpenWebText (bloque 512), se puede usar como referencia para evaluar formulaciones de potencial escalar y geometría riemanniana.
- Reproducción de experimentos de mecánica lagrangiana aplicada a texto: los tags de integrador BAOAB, gradientes vivos y potencial gaussiano anisotrópico permiten a grupos de física computacional reutilizar el modelo como caso de estudio.
- Comparación con GPT-2 emparejado en parámetros: el modelo forma parte de una escalera ("ladder") que incluye un GPT-2 de 76,6 M de parámetros (FF14) y otro de 33,7 M (W2), útil para análisis de eficiencia paramétrica en igualdad de presupuesto de entrenamiento.
- Docencia y divulgación sobre modelos de lenguaje no transformer: su model card documenta de forma explícita curvas de perplejidad por paso frente a SR2-NP, lo que lo hace adecuado como material didáctico sobre dinámica de entrenamiento y fases de decaimiento de la tasa de aprendizaje.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Modelo | Capas | Parámetros | Perplejidad (OpenWebText val, bloque 512) | Diferencia frente a este modelo |
|---|---:|---:|---:|---:|
| **SR2-NP-L8 (este modelo)** | 8 | 76.594.057 | **49,27** | — |
| SR2-NP | 2 | 76.434.307 | 58,51 | −15,8 % |
| SR2 (con fuerza de pares) | 2 | 76.572.110 | 58,32 | −15,5 % |
| GPT-2 FF14 emparejado en parámetros | 8 | 76.614.144 | 44,07 | +11,8 % |
| GPT-2 W2 emparejado (misma planificación y tasa) | 8 | 33.691.776 | 48,37 | +1,9 % |
| Brazo gpt2-matched (planificación coseno propia a 6e-4) | 8 | 33.691.776 | 49,81 | −1,1 % |

Notas del autor: la perplejidad "settled" es la media de las tres últimas evaluaciones (49,25; 49,36; 49,19). El mejor valor fue 47,43 en el paso 31.000, pero el autor atribuye esa bajada a que el lote de evaluación de ese paso es fácil para todas las ejecuciones de la escalera. Frente a GPT-2 W2, el modelo iba por delante en la fase estable (aproximadamente 0,87 veces la perplejidad de W2) pero W2 ganó más durante el decaimiento. Las ejecuciones evalúan sobre lotes distintos, por lo que solo se comparan los valores settled.

Evolución frente a SR2-NP en los mismos pasos (perplejidad):

| Paso | Fase | SR2-NP | Este modelo | Diferencia (nats) | Ratio |
|---:|---|---:|---:|---:|---:|
| 500 | warm-up | 463,11 | 501,33 | +0,079 | 1,083 |
| 2.500 | estable | 135,50 | 133,72 | −0,013 | 0,987 |
| 5.000 | estable | 108,04 | 94,44 | −0,135 | 0,874 |
| 10.000 | estable | 86,00 | 70,30 | −0,202 | 0,817 |
| 20.000 | estable | 70,39 | 58,76 | −0,181 | 0,835 |
| 25.000 | estable | no disponible en la información proporcionada | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 76,6 M de parámetros, la inferencia en fp32 ocuparía aproximadamente 306 MB de pesos, y en fp16/bf16 unos 153 MB, pero el autor no publica cifras de memoria ni de cuantización.
- GPU recomendadas: no disponible. Por tamaño, el modelo cabría en cualquier GPU consumer moderna (el repositorio ocupa 0,9 GB), pero no hay recomendaciones del autor.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño de parámetros y del repositorio, aunque no se documentan requisitos específicos.
- Opciones de despliegue: librería pytorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. Al ser un modelo no transformer y libre de atención, es probable que no sea compatible con los motores de inferencia estándar sin código específico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Capas | Parámetros | Perplejidad (OpenWebText val) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| SR2-NP-L8 (este modelo) | 8 | 76.594.057 | 49,27 | CC-BY-4.0 | Hugging Face (dimitarpg13) |
| SR2-NP | 2 | 76.434.307 | 58,51 | no disponible en la información proporcionada | Hugging Face (dimitarpg13) |
| SR2 (con fuerza de pares) | 2 | 76.572.110 | 58,32 | no disponible en la información proporcionada | Hugging Face (dimitarpg13) |
| GPT-2 FF14 emparejado | 8 | 76.614.144 | 44,07 | no disponible en la información proporcionada | Hugging Face (dimitarpg13) |
| GPT-2 W2 emparejado | 8 | 33.691.776 | 48,37 | no disponible en la información proporcionada | Hugging Face (dimitarpg13) |

La comparativa relevante es interna a la escalera del autor: el modelo supera claramente a su gemelo de dos capas (mismo presupuesto de tokens y tiempo de integración) y queda ligeramente por encima del GPT-2 de igual anchura y profundidad, pero por detrás del GPT-2 emparejado en parámetros (FF14).

## Limitaciones y advertencias

- Modelo de investigación: los propios tags lo etiquetan como "research"; no está pensado para producción ni para uso general.
- Solo inglés: el campo `language` declara únicamente `en`; no hay soporte multilingüe documentado.
- Contexto corto: la evaluación se realiza con bloques de 512 tokens; no se documenta una ventana de contexto mayor.
- Perplejidad no verificada: el resultado de 49,27 está marcado como `verified: false` en el model-index.
- Comparaciones no estrictamente equivalentes: las ejecuciones de la escalera evalúan sobre lotes distintos, por lo que el autor solo compara valores settled; el mejor valor puntual (47,43 en el paso 31.000) se atribuye a la facilidad del lote, no a una mejora del modelo.
- Riesgo de alucinación y sesgos: no evaluados ni documentados; al entrenarse sobre OpenWebText, hereda los sesgos del corpus web.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero no se documentan condiciones adicionales ni avisos sobre el uso responsable.
- Compatibilidad de despliegue: al ser no transformer y libre de atención, no se garantiza compatibilidad con motores de inferencia estándar; requiere código PyTorch específico.
- Presupuesto de entrenamiento limitado: 532,48 M de tokens, muy por debajo de modelos de uso general; su rendimiento no es representativo de modelos de producción.
- Sin datos de cuantización ni de requisitos de memoria: no se puede planificar un despliegue en producción sin medir el consumo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- SR2-NP (gemelo de dos capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- SR2 (con fuerza de pares): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- GPT-2 FF14 emparejado en parámetros: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- GPT-2 W2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-w2
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (escalera de gradientes vivos): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección de plantillas semánticas: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-semantic-templates-6b09ef3b455cc520d1d3be78
- Nota de comparación con GPT-2 emparejado en parámetros: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/FF14_Parameter_Matched_GPT2.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
