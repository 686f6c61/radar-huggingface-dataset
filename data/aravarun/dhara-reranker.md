# AravArun/dhara-reranker

## Resumen

Dhara reranker es un cross-encoder de 22,7 millones de parámetros especializado en el dominio del derecho penal indio, desarrollado por AravArun. Su función es puntuar la relevancia de un pasaje legal (un fragmento de una sentencia del Tribunal Supremo de India o el texto de una sección de los códigos penales) respecto a una pregunta jurídica formulada en lenguaje natural. Se distribuye bajo licencia Apache 2.0 y forma parte de la herramienta de investigación Dhara, disponible públicamente en dhara.aravarun.in.

El modelo parte de MiniLM-L6 (cross-encoder/ms-marco-MiniLM-L-6-v2) y se destila a partir de bge-reranker-v2-m3, afinado sobre pares pregunta-pasaje extraídos del corpus Dhara. Resuelve un problema concreto: la sustitución, el 1 de julio de 2024, del Código Penal indio (IPC), el Código Procesal Penal (CrPC) y la Ley de Pruebas por el BNS, el BNSS y la BSA. Las preguntas se formulan con la numeración nueva, pero la mayoría de las sentencias citan la antigua, de modo que el modelo debe evaluar el contenido del pasaje y no el número de sección que cita.

Su relevancia práctica radica en que ofrece un rendimiento comparable a rerankers de tamaño base (decenas o cientos de millones de parámetros) con un coste de inferencia mucho menor: procesa 50 pasajes en aproximadamente 0,7 segundos sobre la CPU de un portátil, lo que lo hace viable en servidores sin GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en BERT (MiniLM-L6), destilado de bge-reranker-v2-m3 |
| Parámetros totales | 22.713.601 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length configurado) |
| Tipos de cuantización | No disponible (pesos en safetensors; compatible con cuantización estándar de sentence-transformers) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería sentence-transformers) |

## Arquitectura y entrenamiento

Se trata de un cross-encoder de tipo transformer encoder con 6 capas y 22,7 millones de parámetros, derivado de la arquitectura MiniLM-L6. A diferencia de un bi-encoder, procesa conjuntamente la pregunta y el pasaje para producir una puntuación de relevancia, lo que permite capturar interacciones léxicas y semánticas finas entre ambos. El modelo se destila de bge-reranker-v2-m3, un reranker considerablemente mayor.

El proceso de entrenamiento empleó 3.188 preguntas generadas para sentencias y secciones del split de entrenamiento (2.756 con pares utilizables, unos 14.200 pares en total), formuladas del mismo modo que las del benchmark DharaBench para evitar fugas entre splits. Los positivos son pasajes de la sentencia fuente que citan las provisiones detrás de la pregunta, o el texto de la propia provisión en preguntas normativas. Los negativos duros se obtuvieron de los mejores resultados del recuperador en producción que no eran la respuesta, junto con pasajes que citan una sección vecina del mismo código (por ejemplo, homicidio frente a homicidio culposo). El profesor (bge-reranker-v2-m3) se afinó con entropía cruzada binaria durante una época, learning rate 2e-5, batch efectivo 16, 512 tokens y precisión mixta sobre una T4. El estudiante (este modelo) se entrenó para reproducir las puntuaciones del profesor mediante error cuadrático medio sobre sus logits, durante dos épocas, learning rate 5e-5, batch 32 y 512 tokens.

## Capacidades

- Puntuación de relevancia pregunta-pasaje en el dominio del derecho penal indio (text-ranking).
- Manejo de la transición de códigos: evalúa el contenido del pasaje aunque cite la numeración antigua (IPC, CrPC, Evidence Act) frente a preguntas formuladas con la nueva (BNS, BNSS, BSA).
- Discriminación entre secciones vecinas del mismo código mediante negativos duros.
- Recuperación de precedentes: identificación de la sentencia del Tribunal Supremo que responde a una pregunta jurídica.
- Filtrado fuera de dominio: la puntuación máxima sobre las secciones recuperadas permite rechazar preguntas ajenas al derecho penal (civil, fiscal, familiar) mediante un umbral ajustado.
- Integración en pipelines de recuperación híbrida (fusión de rangos de BM25, grafo de citas y búsqueda densa/dispersa bge-m3).
- Ejecución en CPU, apta para entornos sin GPU.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un componente de ranking, no un modelo generativo.

## Casos de uso

- Búsqueda de precedentes en derecho penal indio: dado un caso concreto, el modelo reordena los 50 pasajes recuperados por la fusión de rangos para situar arriba la sentencia del Tribunal Supremo que lo responde, incluso si esta cita la numeración antigua del código.
- Herramientas de investigación jurídica para abogados y estudiantes: integrado en un asistente tipo Dhara, permite consultar jurisprudencia penal con preguntas en lenguaje natural y obtener referencias relevantes con baja latencia en CPU.
- Filtrado de candidatos en pipelines RAG legales: actúa como segunda etapa de reranking tras un recuperador denso o léxico, mejorando la precisión del contexto que se pasa a un LLM generador.
- Asistencia a la transición normativa: ayuda a localizar sentencias bajo el IPC que siguen siendo relevantes para preguntas formuladas con secciones del BNS, gracias a su evaluación por contenido y no por número de sección.
- Despliegue en servidores modestos: al ejecutarse en CPU en torno a 0,7 segundos para 50 pasajes, es adecuado para servicios con presupuesto de infraestructura limitado o entornos on-premise.
- Moderación de alcance en asistentes legales: usando el umbral calibrado sobre la puntuación máxima, el sistema puede declinar preguntas de derecho civil, fiscal o familiar y derivarlas a otro recurso.
- Evaluación y anotación de corpus jurídicos: puntuar pares pregunta-pasaje para priorizar revisiones humanas en la construcción de datasets de derecho penal.

## Benchmarks y rendimiento

DharaBench, 450 preguntas de precedentes por split, cada una respondida por una sentencia conocida del Tribunal Supremo; métrica: sentencia correcta en el top 10 tras reordenar el top 50 de la fusión de rangos.

| Configuración | Dev | Test |
|---|---|---|
| Fusión de rangos, sin reranker | 0,37 | 0,36 |
| bge-reranker-base, sin ajuste | 0,41 | No disponible |
| bge-reranker-v2-m3, sin ajuste | 0,47 | No disponible |
| bge-reranker-base, ajustado | 0,38 | 0,42 |
| bge-reranker-v2-m3, ajustado (el profesor) | 0,38 | 0,41 |
| Reranker basado en LLM | 0,40 | 0,40 |
| Este modelo | 0,40 | 0,45 |
| Este modelo, orden fusionado con el de recuperación (como se sirve) | 0,43 | 0,44 |

Con 450 preguntas, cada cifra conlleva un ruido aproximado de ±0,023. En dev, el modelo empata con los rerankers de tamaño base y queda por detrás de bge-reranker-v2-m3 sin ajuste, que es 25 veces mayor y demasiado lento para un servidor en CPU. Se eligió sobre dev por igualar en precisión a los modelos de tamaño base con una quinta parte de su coste; el test se evaluó a posteriori.

En 40 preguntas formuladas como las haría un usuario (mayoritariamente sin número de sección y respondidas por sentencias emblemáticas ausentes del entrenamiento), la configuración servida de Dhara sitúa la sentencia emblemática en el top 10 en 33 casos (0,83), frente a 26 del orden de este modelo por sí solo y 27 de la búsqueda densa sola.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (22,7 millones de parámetros); en la práctica funciona en CPU sin GPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier GPU consumer (RTX 3060, RTX 4090) si se desea mayor throughput.
- Cabe holgadamente en cualquier GPU consumer e incluso en dispositivos de gama baja.
- Opciones de despliegue: sentence-transformers (CrossEncoder), Text Embeddings Inference (TEI), endpoints compatibles indicados en los tags del repositorio.
- Latencia y throughput: aproximadamente 0,7 segundos para reordenar 50 pasajes sobre la CPU de un portátil, según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento (DharaBench dev) | Disponibilidad |
|---|---|---|---|---|---|
| Dhara reranker (este modelo) | 22,7 M | 512 tokens | Apache 2.0 | 0,40 (0,43 fusionado) | Hugging Face |
| bge-reranker-base | No disponible | No disponible | No disponible | 0,41 sin ajuste; 0,38 ajustado | Hugging Face |
| bge-reranker-v2-m3 | No disponible (unas 25 veces mayor) | No disponible | No disponible | 0,47 sin ajuste; 0,38 ajustado | Hugging Face |
| cross-encoder/ms-marco-MiniLM-L6-v2 (base) | 22,7 M | 512 tokens | Apache 2.0 | No evaluado en DharaBench | Hugging Face |

## Limitaciones y advertencias

- Entrenado únicamente con sentencias penales del Tribunal Supremo de India y los seis códigos penales; otros tribunales y áreas del derecho quedan fuera de su dominio.
- Solo inglés; no soporta consultas en otros idiomas.
- Las preguntas de entrenamiento se generaron a partir de sumarios (headnotes), por lo que son más limpias que las consultas reales de los usuarios.
- Es una ayuda de ranking para investigación, no asesoramiento jurídico; no debe usarse como fuente de decisiones legales.
- Riesgo de alucinación no aplica en sentido generativo (no produce texto), pero puede ordenar mal pasajes ambiguos o de secciones vecinas del código.
- El filtrado fuera de dominio solo rechaza 9 de 20 preguntas ajenas (civil, fiscal, familiar) con un umbral calibrado para responder el 95 % de las consultas dentro de alcance.
- Las cifras de benchmark conllevan un ruido de ±0,023 con 450 preguntas por split.
- Licencia Apache 2.0 permite uso comercial, pero la precisión en dominios distintos al penal indio no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AravArun/dhara-reranker
- Dataset Dhara: https://huggingface.co/datasets/AravArun/dhara-indian-criminal-law
- Repositorio del proyecto Dhara: https://github.com/Arav-Arun/Dhara
- Resultados de evaluación: https://github.com/Arav-Arun/Dhara/tree/main/eval/results
- Demo en producción: https://dhara.aravarun.in
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2
- Modelo profesor: https://huggingface.co/BAAI/bge-reranker-v2-m3
