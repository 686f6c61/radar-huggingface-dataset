# BOU-tech/ninjanamenet

## Resumen

NinjaNameNet v1 es un modelo de emparejamiento de nombres (name matching) diseñado específicamente para el contexto de KYC en Nigeria. Lo desarrolla B.O.U Technology International Limited (ninja.ng) y aborda un problema concreto: la resolución de identidades cuando los nombres en registros oficiales (NIN, BVN, CAC) presentan variantes ortográficas, reordenamientos, transliteraciones o errores tipográficos. El modelo se presenta como una alternativa a las métricas de similitud difusa clásicas (Levenshtein, Jaro-Winkler), que en nombres nigerianos producen tanto falsos negativos como falsos positivos.

Técnicamente es un Transformer siamés a nivel de carácter, construido desde cero y muy compacto: aproximadamente 426K parámetros, con `d_model=128`, 2 capas, 4 cabezas de atención y una longitud máxima de 64 caracteres sobre un vocabulario de 44 tokens. Su salida es un embedding L2-normalizado por nombre, de modo que la similitud entre dos nombres se obtiene comparando sus representaciones. El checkpoint en FP32 ocupa 1,63 MB y la versión cuantizada INT8 unos 484 KB.

Su relevancia radica en dos factores. Por un lado, el rendimiento declarado: un F1 de 0,9849 sobre 50.000 pares de validación con identidades disjuntas. Por otro, su política de datos: se entrenó exclusivamente con pares sintéticos, sin usar PII real de ciudadanos, lo que lo hace atractivo para entornos regulados por la NDPA 2023. Está pensado como una señal de similitud complementaria, no como verificación de identidad autónoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer siamés a nivel de carácter (2 capas, 4 cabezas, `d_model=128`, `d_ff=512`) |
| Parametros totales | ~426K |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 caracteres (`max_len=64`, nombres de hasta 63 caracteres) |
| Tipos de cuantizacion | FP32 (1,63 MB) e INT8 dinámica (484,7 KB) |
| Idiomas soportados | Inglés (nombres nigerianos en escritura latina) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch: `ninjanamenet_best_fp32.pt`, `ninjanamenet_int8.pt`) |

## Arquitectura y entrenamiento

El modelo es una red siamesa: dos ramas idénticas comparten pesos y procesan cada nombre carácter a carácter. Cada rama es un Transformer de 2 capas con 4 cabezas de atención, dimensión de modelo 128 y dimensión de feed-forward 512, con codificación posicional sinusoidal. Tras las capas de atención se aplica un masked mean pooling que agrega la secuencia en un único vector, que se normaliza con L2. La similitud entre dos nombres se calcula sobre esos embeddings normalizados. El vocabulario es de 44 tokens a nivel de carácter, lo que mantiene el modelo muy pequeño y rápido.

El entrenamiento se realizó sobre un `IterableDataset` de 100 millones de pares sintéticos, de los cuales el mejor checkpoint vio 97.280.000 en el paso 190.000. Los datos cubren patrones onomásticos hausa/fulani/árabe, yoruba, igbo, edo, cross river, akwa ibom, delta, rivers, bayelsa y del cinturón medio, combinando 271 raíces de nombre/pila con 170 apellidos y 54 grupos de confusión dura. Se incluyen nombres híbridos inglés+indígena y negativos difíciles del tipo `Oko` vs `Okoro`, `Chukwuemeka` vs `Chukwuebuka`, `Oluwaseun` vs `Oluwasegun` o `Aminu` vs `Amina`. La model card no menciona RLHF ni DPO; el objetivo de entrenamiento es de similitud/contraste sobre pares.

## Capacidades

- Puntuación de similitud entre dos nombres, devolviendo un valor comparable con un umbral de referencia de 0,65.
- Tolerancia a errores tipográficos y variantes ortográficas (`Benard` ↔ `Bernard`, `Okoh` ↔ `Oko`).
- Manejo de truncamiento de prefijos (`Emeka Okaffor` ↔ `CHUKWUEMEKA OKAFOR`).
- Robustez ante reordenamientos de palabras y transliteraciones (`Sani Abubakkar Mohammed` ↔ `MUHAMMADU ABUBAKAR SANI`).
- Discriminación de nombres distintos pero ortográficamente próximos, incluyendo pares por género (`Amina` vs `Aminu`).
- Procesamiento a nivel de carácter, sin dependencia de tokenizadores de subpalabras.
- Inferencia en CPU viable por el tamaño reducido del modelo.
- No soporta tool calling, agentes, visión ni audio: es un modelo de scoring, no un LLM generativo.

## Casos de uso

- Verificación KYC en onboarding financiero: el modelo puntúa la similitud entre el nombre declarado por el cliente y el registrado en NIN/BVN, y el sistema aplica el umbral 0,65 junto con fecha de nacimiento y selfie para decidir si requiere revisión manual.
- Deduplicación de clientes en bases de datos: comparar pares de registros para detectar la misma persona con variantes ortográficas, usando el embedding L2-normalizado y búsqueda por similitud coseno.
- Enriquecimiento de registros CAC: cruzar nombres de empresas o representantes legales entre fuentes con formatos distintos y detectar coincidencias que las métricas difusas clásicas pierden.
- Screening de sanciones y listas de vigilancia: reducir falsos positivos en coincidencias de nombres, descartando pares que el modelo puntúa bajo aunque Levenshtein sea alto (por ejemplo, `Oluwasegun` vs `Oluwaseun`).
- Resolución de entidades en pipelines de datos: como paso previo a la fusión de registros, generando una señal de similitud que alimente reglas de negocio o un clasificador posterior.
- Despliegue en entornos con recursos limitados: al ocupar menos de 0,5 MB en INT8, puede ejecutarse en CPU en servicios de validación de alta concurrencia sin GPU.
- Auditoría de calidad de datos: detectar inconsistencias sistemáticas de captura en formularios comparando los nombres introducidos con los registros de referencia.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| F1 en validación disjunta (50.000 pares de identidades no vistas) | 0,9849 |
| Umbral de referencia | 0,65 |
| Pares sintéticos vistos en el mejor checkpoint | 97.280.000 (paso 190.000) |

Ejemplos de scoring comparado con métricas difusas clásicas (umbral 0,65):

| Nombre A | Nombre B | Esperado | Fuzzy clásico | NinjaNameNet v1 |
|---|---|---|---|---|
| `Benard Ariku Okoh` | `Bernard Ariku Oko` | Variante tipográfica | 0,8824 | 0,9913 |
| `Emeka Okaffor` | `CHUKWUEMEKA OKAFOR` | Coincidencia | 0,6111 (fallo) | 0,9658 |
| `Sani Abubakkar Mohammed` | `MUHAMMADU ABUBAKAR SANI` | Coincidencia | 0,3043 (fallo) | 0,7047 |
| `Chukwuebuka Okafor` | `CHUKWUEMEKA OKAFOR` | Rechazo | 0,8889 (fuga) | 0,3375 |
| `Bernard Ariku Okoro` | `Bernard Ariku Oko` | Rechazo | 0,8947 (fuga) | 0,4178 |
| `Oluwasegun Adeyemi` | `Oluwaseun Adeyemi` | Rechazo | 0,9444 (fuga) | 0,4629 |
| `Amina Danladi` | `AMINU DANLADI` | Rechazo | 0,9231 (fuga) | 0,1905 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo en FP32 ocupa 1,63 MB y en INT8 484,7 KB, por lo que cabe en memoria de cualquier equipo.
- GPU recomendadas: ninguna necesaria. Cualquier GPU (A100, H100, RTX 4090 o inferior) puede ejecutarlo, pero es sobredimensionada para la tarea.
- Cabe en GPU de consumo: sí, en todas, e incluso en CPU y dispositivos embebidos.
- Opciones de despliegue: PyTorch directamente (`pip install torch` y `python inference.py`), exportación a TorchScript u ONNX para servir en producción. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño y la naturaleza siamesa, se espera baja latencia en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de modelos comparables directos en la información proporcionada. Como referencia cualitativa, las alternativas habituales para esta tarea son las métricas de similitud de cadenas (Levenshtein, Jaro-Winkler) y modelos de embeddings de nombres genéricos, pero no se han aportado datos de parámetros, contexto ni licencia de esos sistemas en la información disponible.

| Criterio | NinjaNameNet v1 | Métricas difusas clásicas | Embeddings genéricos de nombres |
|---|---|---|---|
| Parámetros | ~426K | no aplica | no disponible |
| Contexto | 64 caracteres | cadena completa | no disponible |
| Enfoque | Siamese Transformer por carácter | Distancia de edición | Embeddings de texto |
| Licencia | Apache 2.0 | variable | variable |
| Datos de entrenamiento | Sintéticos, sin PII | no aplica | no disponible |

## Limitaciones y advertencias

- Diseñado como señal de similitud, no como verificación de identidad: no debe usarse solo para confirmar identidad cuando apellidos próximos (`Oko` vs `Okoh`) puedan corresponder a personas distintas. Debe combinarse con NIN/BVN, fecha de nacimiento y selfie.
- Optimizado para nombres nigerianos en escritura latina de hasta 63 caracteres; fuera de ese dominio su comportamiento no está validado.
- Solo soporta inglés como idioma declarado; no cubre otras escrituras ni sistemas onomásticos no nigerianos.
- Riesgo de sesgo derivado de la distribución sintética: los patrones onomásticos incluidos determinan qué variantes reconoce; grupos no representados pueden puntuarse de forma subóptima.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos o negativos en la puntuación de similitud.
- La model card no documenta calibración del umbral 0,65 fuera del conjunto de validación sintético; conviene recalibrarlo con datos reales del dominio de despliegue.
- Licencia Apache 2.0 permite uso comercial, pero el cumplimiento de la NDPA 2023 y otras normativas de protección de datos recae en el integrador.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, lo que indica adopción temprana y poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BOU-tech/ninjanamenet
- Demo interactiva en navegador: https://demo.ninja.ng/ai.html
- Notebook de entrenamiento reproducible en Kaggle: https://www.kaggle.com/code/bernardarikuoko/ninjanamenet
- Sitio del desarrollador: https://ninja.ng
