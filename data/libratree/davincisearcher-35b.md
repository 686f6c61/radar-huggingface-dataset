# LibraTree/davinciSearcher-35B

## Resumen

daVinci-Searcher-35B es un ajuste fino (finetune) de Qwen3.5-35B-A3B desarrollado por LibraTree (en colaboración con GAIR-NLP) orientado a tareas de deep research: el modelo actúa como agente que busca en la web, lee páginas y ejecuta Python para responder preguntas que requieren evidencia de múltiples fuentes. Se entrenó mediante aprendizaje supervisado sobre 2.000 trayectorias curadas, sin refuerzo ni DPO, y hereda la arquitectura MoE de su modelo base.

El modelo destaca por su eficiencia de datos: con solo 2.000 trayectorias logra 66,4 % en BrowseComp y una media macro de 62,8 % en seis benchmarks de deep research, frente al 46,9 % del Qwen3.5-35B-A3B sin ajustar. Es relevante porque demuestra que un ajuste fino ligero sobre un modelo MoE abierto puede igualar o superar a agentes de búsqueda propietarios en tareas de investigación multi-salto, y se distribuye con licencia Apache 2.0 y pesos en safetensors (15 shards BF16, ~72 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Qwen3.5-35B-A3B) |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | A3B (aproximadamente 3B activos, según nomenclatura del base) |
| Longitud de contexto | 262.144 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (15 shards, ~72 GB en BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-35B-A3B, un transformer de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token. El ajuste fino se realizó durante dos épocas con una longitud máxima de secuencia de 262.144 tokens, calculando la pérdida únicamente sobre los tokens del asistente (no sobre los del usuario ni las observaciones de herramientas).

Los datos de entrenamiento consisten en 2.000 trayectorias multi-salto generadas a partir de Wikidata: se ocultaron nombres de entidades y se encadenaron pistas entre entidades para construir preguntas que exigen varias búsquedas. Las trayectorias del profesor se filtraron por la longitud de su turno de razonamiento más largo para reducir razonamiento repetitivo, y se conservaron ejemplos con respuestas finales tanto correctas como incorrectas. No se empleó RLHF ni DPO; el entrenamiento fue exclusivamente supervisado (SFT). El agente resultante combina el modelo con herramientas externas: Serper para búsqueda web y extracción de páginas, un modelo separado para resumir páginas (gpt-oss-120b en la configuración de referencia) y SandboxFusion para ejecución de Python.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a investigación.
- Búsqueda web agéntica mediante tool calling (Serper) y lectura/extracción de páginas.
- Ejecución de código Python en sandbox (SandboxFusion) para cálculos y verificación.
- Soporte de tool calling / function calling como parte del bucle agéntico.
- Razonamiento multi-salto con planificación y reintentos (hasta cinco intentos desde contexto limpio en la evaluación).
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text heredado del base).
- Capacidades multilingües: no disponibles de forma explícita; el benchmark BrowseComp-zh sugiere manejo de chino además de inglés.
- Modo de razonamiento con etiquetas think heredado del modelo base.

## Casos de uso

- Investigación web automatizada: el agente descompone una pregunta en subconsultas, busca en Serper, lee páginas y sintetiza una respuesta con evidencia de múltiples fuentes, aprovechando su contexto de 262.144 tokens para mantener el historial completo de búsquedas.
- Verificación de hechos con fuentes oficiales: el modelo puede ejecutar consultas y contrastar fechas o datos contra fuentes primarias, como en el ejemplo del README sobre la fecha de lanzamiento de Python 3.0.
- Análisis de datos con ejecución de código: al integrar SandboxFusion, el agente puede escribir y ejecutar Python para calcular, agregar o validar resultados numéricos antes de responder.
- Asistentes de investigación para analistas: consultas multi-salto sobre entidades enlazadas (estilo Wikidata) donde se requiere encadenar pistas entre varios conceptos.
- Automatización de informes con evidencia: generación de resúmenes con trazabilidad completa del recorrido (llamadas a herramientas y observaciones) gracias al registro de trayectorias.
- Preguntas y respuestas sobre documentación técnica: el agente localiza páginas relevantes, extrae fragmentos y responde con citas, útil en soporte interno o bases de conocimiento.
- Evaluación y benchmarking de agentes: sirve como referencia reproducible para medir capacidades de deep research en entornos con herramientas externas configurables.

## Benchmarks y rendimiento

Resultados de pass@1 promediado sobre tres ejecuciones en los subconjuntos de texto de la evaluación (macro media con igual peso por benchmark):

| Benchmark | Qwen3.5-35B-A3B | daVinci-Searcher-35B |
| --- | ---: | ---: |
| BrowseComp | 34,6 % | 66,4 % |
| BrowseComp-zh | 43,8 % | 60,8 % |
| BrowseComp-Plus | 63,9 % | 73,6 % |
| HLE Verified | 36,4 % | 39,7 % |
| GAIA (text) | 66,7 % | 82,0 % |
| xbench-DeepSearch 2510 | 36,0 % | 54,0 % |
| Macro average | 46,9 % | 62,8 % |

En los tres benchmarks BrowseComp se empleó la estrategia discard-all con hasta cinco reintentos desde contexto limpio; las respuestas se juzgaron con gpt-oss-120b agregando cinco votos por respuesta.

## Requisitos de hardware

- VRAM estimada para inferencia: ~72 GB en BF16 para los pesos (15 shards); hay que añadir memoria para la caché KV y el runtime. La configuración de referencia usa dos GPU con tensor parallelism 2 (`--tp-size 2`).
- GPU recomendadas: dos GPU NVIDIA de clase数据中心 (A100/H100 de 80 GB, o similar) para BF16 con TP=2. No se documentan configuraciones en GPU de consumo.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en BF16; no se proporcionan pesos cuantizados oficiales.
- Opciones de despliegue: SGLang (servidor de referencia con `--tp-size 2`), transformers; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el agente depende además de servicios externos (Serper, SandboxFusion, modelo de resumen) que condicionan la latencia total.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento deep research | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| daVinci-Searcher-35B | 35B totales / ~3B activos (MoE) | 262.144 tokens | Macro 62,8 %; BrowseComp 66,4 % | Apache 2.0 | Hugging Face (safetensors) |
| Qwen3.5-35B-A3B (base) | 35B totales / ~3B activos (MoE) | 262.144 tokens | Macro 46,9 %; BrowseComp 34,6 % | Apache 2.0 (según base) | Hugging Face |
| Otros agentes de deep research | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa más fiable es contra su propio modelo base, del que mejora 15,9 puntos en la macro media y 31,8 puntos en BrowseComp. No se dispone de datos de otros agentes comparables en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: como todo LLM, puede generar respuestas incorrectas; el diseño agéntico mitiga pero no elimina el problema, y el propio autor conserva trayectorias con respuestas incorrectas en el entrenamiento.
- Dependencia de servicios externos: requiere Serper (clave API), un modelo de resumen separado (gpt-oss-120b en la referencia) y un endpoint de SandboxFusion; sin ellos el agente no funciona.
- Sesgos conocidos: no disponibles explícitamente; hereda los sesgos del modelo base y de los datos de Wikidata utilizados para construir las preguntas.
- Limitaciones de idioma: no se detallan los idiomas soportados; la evaluación incluye chino (BrowseComp-zh), pero no hay garantía para otros idiomas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3.5-35B-A3B y los términos de los servicios externos (Serper, SandboxFusion).
- Recuento de parámetros sin verificar: el tamaño de 35B proviene del nombre del modelo; no se debe inferir VRAM exacta a partir de él.
- Requisitos de cómputo elevados: ~72 GB en BF16 y configuración multi-GPU, lo que limita el despliegue en entornos modestos.
- Fecha de creación futura (2026-12-10): dato atípico en la metadata; verificar la vigencia del checkpoint antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/LibraTree/davinciSearcher-35B
- Repositorio GitHub: https://github.com/GAIR-NLP/daVinci-Searcher
- Dataset de trayectorias: https://huggingface.co/datasets/LibraTree/davinciSearcher-Trajectory-2K
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Licencia del checkpoint: https://huggingface.co/LibraTree/davinciSearcher-35B/blob/main/LICENSE
- Guía de inferencia: https://github.com/GAIR-NLP/daVinci-Searcher/blob/main/docs/inference.md
- Protocolo de evaluación: https://github.com/GAIR-NLP/daVinci-Searcher/blob/main/docs/evaluation.md
- Paper (pendiente de arXiv): no disponible
