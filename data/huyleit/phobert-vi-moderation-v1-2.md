# huyleit/phobert-vi-moderation-v1.2

## Resumen

PhoBERT Contextual Content Moderation v1.2 es un modelo de clasificacion de texto en vietnamita desarrollado por el usuario huyleit, obtenido mediante ajuste fino de vinai/phobert-base-v2 para moderacion de contenido en redes sociales. Clasifica cada texto en cuatro categorias con accion asociada: CLEAN (permitir), PROFANITY_VENTING (permitir con aviso), HATE_SPEECH (bloqueo duro o aviso) y SELF_HARM_CRISIS (permitir con apoyo).

El modelo resuelve un problema concreto de los sistemas de moderacion en vietnamita: distinguir entre lenguaje soez de desahogo, discurso de odio y crisis de autolesion, un matiz dificil de capturar para clasificadores binarios. La version 1.2 es relevante porque corrige un atajo de fuente de datos detectado en v1.1: el modelo anterior lograba un F1 de 98,13% en el conjunto de prueba dentro de dominio pero clasificaba erroneamente frases corrientes con el pronombre "toi" como crisis emocional en produccion. La v1.2 amplia el dataset a 17.838 muestras con negativos duros traducidos, reduciendo las falsas alertas de crisis en un feed de produccion de 243/1378 (17,6%) a 14/1378 (1,0%), una caida del 94,2%.

El modelo tiene 135.001.348 parametros, deriva de una arquitectura RoBERTa (PhoBERT-base-v2) y se distribuye tanto en PyTorch como en ONNX FP32 e INT8, con una version cuantizada de 129,56 MB que alcanza 16,7 req/s en CPU de 4 hilos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer codificador (RoBERTa), fine-tuned para clasificacion de secuencias, 4 clases |
| Parametros totales | 135.001.348 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP32 (PyTorch y ONNX), INT8 dinamica (ONNX) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de vinai/phobert-base-v2, un transformer codificador tipo RoBERTa preentrenado en vietnamita, y se ajusta como clasificador de secuencias con cuatro etiquetas. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; la informacion disponible no menciona estas tecnicas.

La innovacion destacable de la v1.2 esta en la construccion del dataset de ajuste fino, publicado en huyleit/vietnamese-social-moderation con 17.838 muestras. Respecto a v1.1, se eliminaron 550 registros duplicados antes del split (sin solapamiento exacto entre train, val y test), se anadieron 2.400 negativos duros de "traduccion-ese" vietnamita filtrados desde GoEmotions-Vi-Augmented (1.492) y GoEmotions-Translated (908) dentro de la clase CLEAN, lo que subio la proporcion de textos con "toi" en CLEAN del 5,0% al 28,1% y la proporcion de textos acabados en punto del 6,1% al 20,3%, y se excluyeron muestras de prod-feed-moderated.json de los negativos duros para mantener una evaluacion fuera de distribucion libre de fugas.

## Capacidades

- Clasificacion de texto en vietnamita en cuatro clases: CLEAN, PROFANITY_VENTING, HATE_SPEECH y SELF_HARM_CRISIS.
- Moderacion contextual de contenido de redes sociales, con mapeo de cada clase a una accion (permitir, permitir con aviso, bloqueo duro, permitir con apoyo).
- Deteccion de discurso de odio y de lenguaje soez de desahogo diferenciados.
- Deteccion de crisis de autolesion con alta sensibilidad (recall de 0,9489 en SELF_HARM_CRISIS sobre el test).
- Soporte de inferencia en PyTorch y en ONNX (FP32 e INT8 dinamica) para despliegue en CPU.
- No es un modelo generativo: no soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Moderacion automatica de comentarios en redes sociales vietnamitas: el modelo clasifica cada comentario en una de las cuatro categorias y permite aplicar la accion correspondiente (permitir, avisar, bloquear o mostrar recursos de apoyo) con latencia de 59,9 ms en CPU con ONNX INT8.
- Triaje de crisis de autolesion en plataformas comunitarias: gracias a un recall de 0,9489 en SELF_HARM_CRISIS, puede flagear publicaciones que requieren intervencion o derivacion a recursos de apoyo con falsos positivos reducidos en la v1.2.
- Filtrado previo de discurso de odio en pipelines de moderacion: la clase HATE_SPEECH obtiene un F1 de 0,7264, lo que permite bloquear o marcar contenido antes de que llegue a moderacion humana.
- Deteccion de lenguaje soez de desahogo no agresivo: la clase PROFANITY_VENTING permite aplicar un aviso suave en lugar de un bloqueo duro, evitando la sobrecensure de comentarios no daninos.
- Clasificacion por lotes en entornos sin GPU: la version ONNX INT8 de 129,56 MB alcanza 16,7 req/s en CPU de 4 hilos, adecuada para servidores modestos o despliegues edge.
- Investigacion sociolinguistica sobre contenido vietnamita: el modelo y el dataset asociado (17.838 muestras con etiquetas finas) sirven como base para estudios de moderacion o para entrenar clasificadores derivados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test reservado (2.676 muestras) del Vietnamese Social Media Moderation Dataset v1.2:

| Clase | Precision | Recall | F1-Score | Support |
|---|---|---|---|---|
| CLEAN | 0,8785 | 0,8933 | 0,8859 | 1.490 |
| PROFANITY_VENTING | 0,5856 | 0,4968 | 0,5375 | 310 |
| HATE_SPEECH | 0,7207 | 0,7321 | 0,7264 | 504 |
| SELF_HARM_CRISIS | 0,9145 | 0,9489 | 0,9314 | 372 |
| Accuracy | — | — | 0,8247 | 2.676 |
| Macro Avg | 0,7748 | 0,7678 | 0,7703 | 2.676 |
| Weighted Avg | 0,8199 | 0,8247 | 0,8218 | 2.676 |

Benchmark de cuantizacion ONNX en CPU (4 hilos):

| Metrica | PyTorch FP32 | ONNX FP32 | ONNX INT8 |
|---|---|---|---|
| Tamano en disco | 515,01 MB | 515,25 MB | 129,56 MB (-74,8%) |
| Latencia media CPU | 94,26 ms | 78,10 ms | 59,90 ms (+36,5% faster) |
| Latencia P95 | 104,06 ms | 86,08 ms | 63,70 ms |
| Throughput | 10,6 req/s | 12,8 req/s | 16,7 req/s |
| Accuracy | 82,47% | 82,47% | 81,58% |
| Macro F1 | 77,03% | 77,03% | 75,86% |
| Weighted F1 | 82,18% | 82,18% | 81,17% |

Comprobacion fuera de distribucion sobre 1.378 publicaciones no-regex del feed de produccion:

| Metrica | v1.1 | v1.2 | Cambio |
|---|---|---|---|
| Publicaciones EMOTIONAL_CRISIS marcadas | 243 (17,6%) | 14 (1,0%) | -94,2% |
| Publicaciones con "toi" marcadas como crisis | 163/299 (54,5%) | 5/299 (1,7%) | -96,9% |
| Publicaciones dominadas por joy marcadas como crisis | 3/200 (1,5%) | 0/200 (0,0%) | — |

Los valores de la metrica "verified" figuran como false en el model-index, es decir, son resultados declarados por el autor y no verificados externamente.

## Requisitos de hardware

- VRAM estimada para inferencia en PyTorch FP32: aproximadamente 515 MB de pesos mas overhead de activaciones; con 1-2 GB de VRAM es suficiente.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente; el modelo tambien se ejecuta en CPU.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 2 GB de VRAM, dado su tamano de 135 M de parametros.
- Opciones de despliegue: PyTorch con transformers, ONNX Runtime (FP32 o INT8), y los formatos safetensors y ONNX incluidos en el repositorio.
- Latencia y throughput: en CPU con 4 hilos, ONNX INT8 ofrece 59,90 ms de latencia media, 63,70 ms en P95 y 16,7 req/s; PyTorch FP32 ofrece 94,26 ms de latencia media y 10,6 req/s. No se han proporcionado datos de latencia en GPU.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks de modelos comparables en la informacion disponible. Como referencia de la misma familia, el modelo base vinai/phobert-base-v2 y sus derivados cuantizados figuran como ancestros declarados, pero no se dispone de metricas comparativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| phobert-vi-moderation-v1.2 | 135.001.348 | no disponible | Accuracy 0,8247; Macro F1 0,7703 | MIT | Hugging Face, PyTorch + ONNX |
| vinai/phobert-base-v2 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El rendimiento en la clase PROFANITY_VENTING es el mas debil, con un F1 de 0,5375 y un recall de 0,4968; cerca de la mitad de las muestras de esta clase no se detectan.
- Los resultados de benchmarks estan declarados por el autor con "verified: false"; no han sido verificados de forma independiente.
- El modelo esta entrenado unicamente en vietnamita; no soporta otros idiomas.
- El modelo se basa en un dataset propio y en un feed de produccion concreto; la generalizacion a otras plataformas o dominios no esta documentada.
- La cuantizacion INT8 reduce ligeramente la precision (accuracy de 82,47% a 81,58% y Macro F1 de 77,03% a 75,86%), lo que debe tenerse en cuenta en produccion.
- Al ser un modelo de clasificacion, no genera texto ni ofrece explicaciones; no soporta tool calling ni agentes.
- La licencia MIT permite uso comercial, pero el autor no incluye garantias sobre precisión ni sobre el tratamiento de contenido sensible.
- No se dispone de informacion sobre sesgos linguisticos, sesgos de genero o etnicos, ni sobre el comportamiento con textos cortos o jerga no representada en el dataset.
- No se dispone de datos sobre la longitud maxima de secuencia soportada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huyleit/phobert-vi-moderation-v1.2
- Modelo base: https://huggingface.co/vinai/phobert-base-v2
- Dataset de moderacion: https://huggingface.co/datasets/huyleit/vietnamese-social-moderation
- Repositorio y demos, papers o blogs adicionales: no disponibles en la informacion proporcionada.
