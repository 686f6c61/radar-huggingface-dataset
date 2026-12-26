# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-4b

## Resumen

SR2-NP-L8-4B es un modelo de lenguaje de investigación desarrollado por el usuario dimitarpg13 dentro de la familia "semsimula", una línea de trabajo que explora modelos de lenguaje conservativos (basados en potencial escalar y mecánica lagrangiana) como alternativa a la arquitectura transformer. Este modelo concreto es la variante de ocho capas sin fuerza de pares ("no-pair-force"), entrenada sobre OpenWebText hasta 4.26B tokens, y supone la extensión a mayor presupuesto de cómputo del modelo SR2-NP-L8-2B, del que hereda el checkpoint completo en el paso 82.500.

Con 76,6 millones de parámetros y una ventana de contexto evaluada en bloques de 512 tokens, el modelo es relevante no por su rendimiento absoluto frente a modelos de producción, sino por su valor experimental: forma parte de un estudio pre-registrado en escalera (ladder study) que compara, con presupuesto de datos idéntico, un núcleo conservativo de mecánica lagrangiana frente a un GPT-2 emparejado en parámetros (FF14). El resultado principal es una perplejidad de validación de 37,10, frente a 35,41 del transformer emparejado a 4.26B tokens.

La ficha describe un artefacto de investigación con licencia CC-BY-4.0, publicado en diciembre de 2026 y orientado a la reproducción y el análisis de mecanismos, no al despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer; núcleo conservativo basado en potencial escalar anisotrópico gaussiano, mecánica lagrangiana en espacio de Fock, integrador exacto BAOAB (cFC), geometría riemanniana con métrica de Jacobi; sin bloque de atención |
| Parametros totales | 76.594.057 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de evaluación); longitud de contexto máxima no disponible |
| Tipos de cuantizacion | No disponible (pesos en precisión completa PyTorch) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (tamaño de repo 4,0 GB) |

## Arquitectura y entrenamiento

El modelo abandona el bloque de atención y la arquitectura transformer en favor de un núcleo conservativo ("fully-conservative") de ocho capas que aplica mecánica lagrangiana sobre un potencial escalar anisotrópico gaussiano, integrado de forma exacta mediante el esquema BAOAB (descrito en la model card como cFC). El núcleo se formula en espacio de Fock y utiliza geometría riemanniana con geodésicas y métrica de Jacobi. Los 76,6 millones de parámetros no crecen con la profundidad: el potencial, los canales de contexto y los embeddings se comparten entre capas, y las ocho capas solo difieren en sus códigos de profundidad y compuertas de registro (las compuertas no tienen camino hacia los tokens con el canal inverso desactivado). El modelo no incorpora fuerza de pares ("no-pair-force", NP).

El entrenamiento se realizó sobre OpenWebText (conjunto Skylion007/openwebtext) durante 260.000 pasos × 32 × 512 = 4.259.840.000 tokens, unos 56 tokens por parámetro, con un pool de 4.000 millones de tokens que duplica el de ejecuciones anteriores y descarta el conjunto de validación. Los primeros 82.500 pasos son los del modelo SR2-NP-L8-2B (reanudado con estado de modelo, estado de AdamW y muestreador de batches, por lo que la continuación es equivalente a una ejecución ininterrumpida) y a partir de ahí las batches provienen del pool de 4B, leído aproximadamente 1,06 veces. La ejecución se llevó a cabo en una única sesión sobre una A100 de 80 GB alquilada, con 113,4 horas para los 177.500 pasos restantes, unos 2,30 s por paso con división 16 × 2 y un pico de memoria de entrenamiento de 44,2 GB; sin pasos saltados ni activaciones de watchdog, y con un aumento máximo entre evaluaciones de +0,063 nats (paso 169.000). No se documentan fases de RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva en inglés sobre la pipeline `text-generation`.
- Modelo de lenguaje puro: no se documentan capacidades de razonamiento avanzado, matemáticas, código ni visión.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Monolingüe en inglés.
- Capacidad especial: es un modelo de investigación con ablaciones de mecanismo pre-registradas y análisis de gradientes en vivo ("live-gradients"), pensado para estudiar dinámica conservativa en lugar de para tareas de usuario final.

## Casos de uso

- Estudio experimental de arquitecturas alternativas al transformer: el modelo permite comparar, con presupuesto de datos y parámetros idénticos, un núcleo lagrangiano frente a un GPT-2 emparejado (FF14) en el mismo dataset y la misma ventana de 512 tokens, sirviendo como punto de datos en una escalera de cómputo.
- Reproducción de investigación pre-registrada: los resultados de perplejidad (37,10 a 4,26B tokens) están vinculados a predicciones registradas de antemano (GN2, PA2), por lo que el modelo es utilizable para validar o refutar hipótesis sobre la convergencia de la brecha frente al transformer.
- Análisis de compartición de parámetros por profundidad: las ocho capas difieren solo en códigos de profundidad y compuertas de registro, lo que lo hace útil para estudiar cómo la profundidad afecta al rendimiento cuando el potencial y los embeddings son compartidos.
- Evaluación de integradores exactos y geometría riemanniana: el esquema BAOAB y la métrica de Jacobi pueden analizarse empíricamente con respecto a la estabilidad y la perplejidad en distintos puntos del entrenamiento.
- Docencia y divulgación sobre modelos basados en energía: el modelo sirve como ejemplo ejecutable de un language model conservativo con potencial escalar, en contraste con la autoatención.
- Ablación de la fuerza de pares: al estar entrenada la variante sin fuerza de pares, se puede comparar contra variantes de la misma familia con fuerza de pares para aislar el efecto de ese término en la calidad del modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Modelo | Tokens | Parámetros | Perplejidad de validación (settled, bloque 512) | Este modelo frente a él |
|---|---:|---:|---:|---:|
| SR2-NP-L8-4B (este modelo) | 4,26B | 76,6M | 37,10 | — |
| SR2-NP-L8-2B | 2,13B | 76,6M | 38,90 | −4,6% |
| SR2-NP-L8 | 0,53B | 76,6M | 49,27 | −24,7% |
| GPT-2 emparejado a 2B (G2B), 8 capas | 2,13B | 33,7M | 42,69 | −13,1% |
| FF14 (GPT-2 emparejado en parámetros) | 0,53B | 76,6M | 44,07 | −15,8% |
| FF14-2B | 2,13B | 76,6M | 37,22 | −0,3% |
| FF14-4B | 4,26B | 76,6M | 35,41 | +4,8% |

Detalles declarados: la perplejidad settled de 37,10 es la media de las tres últimas evaluaciones (36,53; 37,29; 37,47). El mejor valor fue 35,65 en el paso 254.500 y el final 37,47. La métrica es perplejidad de validación a bloque 512 sobre el fichero de validación propio de la escalera de OpenWebText. La única fila comparable a igual número de tokens es FF14-4B. El modelo es 1,048 veces FF14-4B (brecha que no se cerró respecto a 2,13B tokens, donde era 1,045 veces). No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El model card reporta un pico de entrenamiento de 44,2 GB en A100 80 GB con división 16 × 2; no se especifica el peor caso de inferencia.
- Con 76,6 millones de parámetros y pesos en precisión completa, el peso del checkpoint es del orden de cientos de megabytes (el repo ocupa 4,0 GB, probablemente por incluir estados del optimizador); cabe holgadamente en cualquier GPU consumer, aunque el requisito real depende del tamaño de los estados del integrador durante la generación, no documentado.
- GPU recomendadas: el autor entrenó en A100 80 GB; para inferencia no se indican GPU concretas.
- Caben en GPU consumer (RTX 4090, RTX 3090, etc.) por tamaño de parámetros, aunque la compatibilidad real del integrador BAOAB no está verificada en la información disponible.
- Opciones de despliegue: PyTorch (library name declarado). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y al no ser transformer con atención es improbable el soporte directo en esas herramientas estándar.
- Latencia y throughput: no disponibles. En entrenamiento se reportan 2,30 s por paso (batch 16 × 2) en A100 80 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (OpenWebText val., bloque 512) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| SR2-NP-L8-4B (este) | 76,6M | 512 (evaluado) | 37,10 (4,26B tokens) | CC-BY-4.0 | Hugging Face |
| FF14-4B (GPT-2 emparejado) | 76,6M | 512 (evaluado) | 35,41 (4,26B tokens) | No disponible en la información | Hugging Face (dimitarpg13) |
| SR2-NP-L8-2B | 76,6M | 512 (evaluado) | 38,90 (2,13B tokens) | CC-BY-4.0 | Hugging Face |
| GPT-2 emparejado a 2B (G2B) | 33,7M | 512 (evaluado) | 42,69 (2,13B tokens) | No disponible en la información | Hugging Face (dimitarpg13) |

La comparación relevante es dentro de la propia escalera semsimula: a igual presupuesto de 4,26B tokens, el transformer emparejado FF14-4B obtiene 35,41 frente a 37,10 del modelo conservativo, una diferencia de 1,048× en perplejidad que se mantiene respecto a la brecha observada a 2,13B tokens. No se dispone de comparación con modelos externos de la literatura en la información proporcionada.

## Limitaciones y advertencias

- Perplejidad de validación de 37,10 en un dataset (OpenWebText) de dominio general: no es un modelo de producción y su calidad de generación no está evaluada con benchmarks estándar ni con evaluación humana.
- Arquitectura no transformer sin bloque de atención: no es compatible con la mayoría de runtimes optimizados (vLLM, TGI, llama.cpp) y requiere el código PyTorch propio del autor.
- Ventana de contexto evaluada en bloques de 512 tokens; no se documenta longitud máxima de contexto.
- Monolingüe en inglés; no hay evidencia de capacidades multilingües.
- Licencia CC-BY-4.0: permite uso comercial y modificación con atribución, pero no se documentan términos adicionales específicos del autor.
- No verificado: el resultado de perplejidad está marcado como `verified: false` en el model-index; la única fuente es el autor.
- Sin RLHF/DPO: el modelo no está alineado y puede producir texto incoherente o sesgado; no se documenta análisis de sesgos.
- Riesgo de alucinación alto, junto con las limitaciones propias de un modelo de 76,6M parámetros entrenado sobre 4,26B tokens (about 56 tokens por parámetro).
- Los otros modelos GPT-2 de la tabla comparativa no están en el mismo número de tokens; solo FF14-4B es comparable en presupuesto.
- La ventana de contexto y el esquema de integración limitan la generación más allá de bloques cortos; no se ofrecen recomendaciones de post-procesado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-4b
- Modelo antecesor: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b
- Variante de 0,53B: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- Transformer emparejado FF14-4B: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14-4b
- Transformer emparejado FF14-2B: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14-2b
- Transformer emparejado GPT-2 a 2B: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-2b
- Colección 4B tokens (generación 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-4b-training-tokens-6b2b0988de0f4ed00b82b3fd
- Colección 2B tokens: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-2b-training-tokens-6ad56f3d2a560dd121e59b60
- Colección Gen 3 (escalera 0,53B): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
- Script de extensión del pool (referenciado en la card): `scaleup/debug/extend_owt_pool.py` (sin URL pública indicada)
