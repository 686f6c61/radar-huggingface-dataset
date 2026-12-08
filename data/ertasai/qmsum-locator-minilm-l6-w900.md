# ErtasAI/qmsum-locator-minilm-l6-w900

## Resumen

QMSum locator es un cross-encoder de reordenación (reranker) de 22,7 millones de parámetros desarrollado por Ertas AI. Su función es actuar como primera etapa de un pipeline de dos fases para resumen de reuniones orientado a consulta sobre el corpus QMSum: puntúa ventanas fijas de 900 palabras extraídas de una transcripción de reunión frente a una consulta del usuario, y las ventanas mejor puntuadas se empaquetan de forma voraz hasta un presupuesto de 3.000 palabras que se entrega, en orden de transcripción, a un adaptador sumarizador independiente.

El modelo parte de `cross-encoder/ms-marco-MiniLM-L-6-v2` y se afina con un objetivo de relevancia binaria sobre pares consulta-ventana construidos a partir de los spans dorados del split de entrenamiento de QMSum. Es la pieza que sostiene la configuración denominada "protocol-exact" del artículo *Retrieved-Span Training for Efficient Query-Focused Meeting Summarization on QMSum* (arXiv:2609.25028), con un ROUGE-1 de 33,39 en el test oficial completo (n=281).

La relevancia práctica del modelo es doble: por un lado, demuestra que un reranker minúsculo (22,7 M de parámetros, 0,1 GB de repo) puede formar parte de un sistema de resumen extractivo competitivo; por otro, su model card documenta de forma explícita una limitación de truncamiento deliberadamente no corregida, lo que lo convierte en un caso interesante para quien quiera entender cómo se reportan protocolos congelados antes de conocer los resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (MiniLM-L6), cross-encoder con `num_labels=1` |
| Parametros totales | 22.713.601 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (límite arquitectónico de MiniLM-L6); ventanas de 900 palabras en entrenamiento e inferencia |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, SHA256 `6588d79e1db83bc0b8aa9901311371927e4e2bfe155d2965d965c6815acccfad`) |
| Libreria | sentence-transformers |
| Pipeline | text-ranking |
| Modelo base | cross-encoder/ms-marco-MiniLM-L-6-v2 |
| Tamano del repo | 0,1 GB |
| Descargas / likes | 50 / 1 |

## Arquitectura y entrenamiento

Se trata de un cross-encoder basado en MiniLM-L6: un encoder transformer BERT de 6 capas y 22,7 M de parámetros que recibe el par (consulta, ventana de transcripción) de forma conjunta y produce un logit único de relevancia sin normalizar. No hay cabeza de generación ni embeddings separados; la salida es una puntuación de ranking que solo es comparable dentro de una misma consulta.

El entrenamiento se realizó sobre pares consulta-ventana construidos a partir de los spans dorados del split de entrenamiento de QMSum, con etiqueta positiva cuando la ventana solapa con un span dorado. Se usaron 2 épocas, batch de 32, 100 pasos de warmup y semilla 20260723 fijada por el protocolo congelado, con la clase `CrossEncoder` de `sentence-transformers` y `num_labels=1`. El coste declarado es de aproximadamente 1,5 minutos en una NVIDIA RTX 5070 Ti con un pico de 2,82 GB de memoria. No se menciona RLHF, DPO ni decodificación especulativa; la innovación técnica del trabajo reside en el esquema de entrenamiento con spans recuperados y en el diseño de pipeline locate-then-summarize, no en el reranker en sí.

## Capacidades

- Puntuación de relevancia consulta-ventana: devuelve logits de relevancia para pares (consulta, fragmento de transcripción) orientados a ranking.
- Localización de evidencia en transcripciones de reunión: identifica las ventanas de 900 palabras que probablemente contienen la respuesta a una consulta.
- Integración en pipelines de dos etapas: diseñado para alimentar un sumarizador posterior tras empaquetar las ventanas top hasta 3.000 palabras en orden de transcripción.
- Dominios cubiertos: transcripciones académicas, de diseño de producto y de comité parlamentario (los tres dominios de QMSum).
- Compatibilidad con `sentence-transformers` y con Text Embeddings Inference (tag `text-embeddings-inference`, `endpoints_compatible`).
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento; es exclusivamente un scorer de ranking.

## Casos de uso

- Resumen de reuniones orientado a consulta: el modelo puntúa ventanas de la transcripción frente a preguntas como "¿qué se decidió sobre el presupuesto?" y las mejores ventanas se pasan al sumarizador `ErtasAI/qmsum-summarizer-lfm2.5-1.2b-lora` para producir el resumen final. Es su caso de uso nativo y el que reproduce los resultados publicados.
- Búsqueda de evidencia en actas parlamentarias: dado que QMSum incluye transcripciones de comités parlamentarios, el reranker puede localizar los turnos relevantes para una moción o intervención concreta antes de resumirlos.
- Prefiltrado barato en pipelines RAG sobre documentos largos: con 22,7 M de parámetros y 0,1 GB de repo, puede desplegarse como primera etapa de filtrado en CPU o GPU de gama baja antes de un modelo generativo más caro.
- Análisis de reuniones de diseño de producto: localización de discusiones sobre requisitos, decisiones o compromisos técnicos dentro de transcripciones extensas.
- Evaluación de sistemas de recuperación: al devolver logits de relevancia comparables dentro de una consulta, sirve para medir la calidad de la etapa de localización de forma aislada del sumarizador.
- Prototipado de asistentes de actas: integración en herramientas internas que reciben una pregunta sobre una reunión y necesitan devolver los fragmentos fuente antes de generar una respuesta.
- Docencia e investigación en recuperación: ejemplo reproducible de cross-encoder afinado con spans dorados, con coste de entrenamiento de minutos y protocolo congelado documentado.

## Benchmarks y rendimiento

Resultados sobre el split de test oficial completo de QMSum (n=281), decodificación voraz, con el mismo adaptador sumarizador en ambas filas:

| Configuracion | Localizador | Presupuesto | R1 | R2 | R-L | R-Lsum | BERTScore |
|---|---|---|---|---|---|---|---|
| Protocol-exact (este localizador) | MiniLM L6, ventanas de 900 palabras | 3.000 palabras | 33,39 | 10,65 | 22,83 | 29,30 | 0,8680 |
| Desviada, promocionada | MiniLM L12, ventanas de 375 palabras | 2.000 palabras | 35,41 | 12,28 | 24,63 | 31,36 | 0,8733 |

La model card advierte que la diferencia entre ambas filas no es demostrablemente robusta al reseeding del entrenamiento: el rango de semillas del sumarizador en este benchmark es de 1,59 puntos de ROUGE-1. No se publican resultados de benchmarks generales (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,5 GB en fp32 para los 22,7 M de parámetros; el pico declarado durante el entrenamiento fue de 2,82 GB (incluye activaciones y batch).
- GPU recomendadas: cualquier GPU con al menos 1 GB libre; el entrenamiento se completó en una RTX 5070 Ti en 1,5 minutos.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: `sentence-transformers` (`CrossEncoder`), Text Embeddings Inference (tag `text-embeddings-inference`), integración vía endpoints compatibles; no se documenta soporte de llama.cpp, Ollama ni vLLM para este modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QMSum locator MiniLM L6 w900 (este) | 22,7 M | 512 tokens (ventanas de 900 palabras) | Cross-encoder de ranking para QMSum | apache-2.0 | Hugging Face |
| ErtasAI/qmsum-locator-minilm-l12-w375 | no disponible (MiniLM L12) | no disponible (ventanas de 375 palabras) | Cross-encoder de ranking para QMSum | no disponible | Hugging Face |
| cross-encoder/ms-marco-MiniLM-L-6-v2 | 22,7 M | 512 tokens | Cross-encoder de ranking para MS MARCO | apache-2.0 | Hugging Face |
| ErtasAI/qmsum-summarizer-lfm2.5-1.2b-lora | no disponible (LFM 2.5 1.2B + LoRA) | no disponible | Sumarizador de la segunda etapa | no disponible | Hugging Face |

## Limitaciones y advertencias

- Truncamiento documentado: el protocolo congela ventanas de 900 palabras, pero la arquitectura lee 512 tokens. Una ventana de 900 palabras tokeniza a una mediana de unas 1.150 tokens, por lo que el 97,3 % de las ventanas se truncan y se lee de media el 47,7 % de cada una. La fila "protocol-exact" incluye este comportamiento de forma deliberada.
- El modelo promocionado por el propio autor es el hermano `qmsum-locator-minilm-l12-w375`, con ventanas que sí caben en su contexto y mejores métricas (R1 35,41 frente a 33,39).
- Entrenado y evaluado solo con transcripciones de reunión en inglés de los tres dominios de QMSum; otros tipos de documento no están probados.
- La noción de relevancia hereda los criterios de anotación de los spans dorados de QMSum, con los juicios subjetivos que ello implica.
- Las puntuaciones son logits sin normalizar: solo son comparables dentro de una misma consulta, no entre consultas distintas.
- Riesgo de alucinación no aplica directamente al ser un scorer, pero un ranking erróneo puede propagar evidencia irrelevante al sumarizador y degradar el resumen final.
- No se documentan sesgos específicos más allá de los heredados del corpus QMSum y del modelo base.
- Licencia apache-2.0, permisiva para uso comercial; conviene citar el paper y QMSum según la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ErtasAI/qmsum-locator-minilm-l6-w900
- Modelo promocionado (hermano): https://huggingface.co/ErtasAI/qmsum-locator-minilm-l12-w375
- Sumarizador de la segunda etapa: https://huggingface.co/ErtasAI/qmsum-summarizer-lfm2.5-1.2b-lora
- Paper: https://arxiv.org/abs/2609.25028
- Repositorio del pipeline: https://github.com/ErtasAI/qmsum-retrieved-span-training
- Paper de QMSum: https://arxiv.org/abs/2104.05938
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2
- Sitio del autor: https://www.ertas.ai
