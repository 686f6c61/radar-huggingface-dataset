# mradermacher/molmoweb2_9B-i1-GGUF

## Resumen

molmoweb2_9B-i1-GGUF es la versión cuantizada con GGUF del modelo allenai/molmoweb2_9B, un modelo multimodal de 8.953.803.264 parámetros (aproximadamente 9B) desarrollado por el Allen Institute for AI (AI2) y especializado en tareas de agente web, automatización de navegador y computer-use. Esta variante concreta ha sido producida por mradermacher mediante cuantización con imatrix (etiqueta i1), lo que permite ejecutar el modelo en hardware de consumo con pérdidas de calidad controladas.

El modelo base está diseñado para interpretar capturas de pantalla y contenido de páginas web, y para emitir acciones sobre el navegador (clics, escritura, navegación), lo que lo sitúa en la categoría de modelos de agentes visuales para automatización de interfaz. Se entrenó sobre los datasets MolmoWebMix2, MolmoWebMix2-VQA y MolmoWebMix2-Grounding, todos ellos publicados por AI2, y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que ofrece un conjunto amplio de cuantizaciones GGUF (desde IQ1_S de 3,0 GB hasta Q6_K de 7,5 GB) que hacen viable el despliegue local del modelo en GPUs de consumo, algo poco habitual en modelos de agentes web multimodales. El repositorio tiene un tamaño total de 111,7 GB y acumula 4.824 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal de AI2; la model card del cuantizador no detalla la arquitectura interna) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas con imatrix, etiqueta i1) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

La model card del cuantizador no proporciona detalles sobre la arquitectura interna del modelo base (tipo de transformer, mecanismo de atención, número de capas o dimensión oculta). Por los tags y el pipeline declarado (multimodal, web-agent, computer-use) se deduce que se trata de un modelo vision-language que procesa imágenes de interfaz y genera texto y acciones estructuradas, pero no se especifica si emplea atención lineal, decodificación especulativa u otras innovaciones.

Respecto al entrenamiento, la información disponible indica únicamente los datasets utilizados: allenai/MolmoWebMix2, allenai/MolmoWebMix2-VQA y allenai/MolmoWebMix2-Grounding. No se detalla el número de tokens, la composición exacta del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. Tampoco se documenta en esta ficha el proceso de cuantización más allá de que se usaron pesos imatrix y la versión de cuantización 2.

## Capacidades

- Procesamiento multimodal: interpretación de capturas de pantalla e imágenes de interfaz web (visión).
- Agente web y computer-use: generación de acciones de navegación y control de interfaz (clics, escritura, scroll, navegación).
- Browser automation: orientado a la automatización de tareas repetitivas en navegador.
- Grounding visual: el dataset MolmoWebMix2-Grounding sugiere capacidad de localizar elementos en pantalla a partir de descripciones.
- VQA (visual question answering): respuesta a preguntas sobre contenido visual, según el dataset MolmoWebMix2-VQA.
- Conversacional: el tag "conversational" indica soporte de diálogo multi-turno.
- Compatibilidad con endpoints: el tag "endpoints_compatible" indica que puede servirse mediante infraestructura de endpoints compatible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo language.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Automatización de pruebas de interfaz web: el modelo puede interpretar capturas de pantalla de una aplicación y emitir acciones de clic y escritura para recorrer flujos de usuario, lo que permite construir suites de pruebas end-to-end sin selectores frágiles.
- Extracción de datos de portales web: dado su entrenamiento en grounding visual y VQA, puede localizar y leer campos concretos en páginas renderizadas, útil para scraping de sitios con JavaScript pesado donde el HTML plano no basta.
- Asistentes de navegación para usuarios: integrado en un agente, puede guiar a un usuario paso a paso por trámites online interpretando la pantalla en cada momento.
- Rellenado automatizado de formularios: la combinación de visión y generación de acciones permite completar formularios en portales legacy sin API, escribiendo en los campos correctos identificados visualmente.
- Monitorización de dashboards: el modelo puede revisar capturas periódicas de un panel de control y responder preguntas sobre el estado de los indicadores (VQA), adecuado para alertas ligeras.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones desde 3,0 GB (IQ1_S) hasta 7,5 GB (Q6_K), es viable ejecutar el agente en una GPU de consumo para tareas de automatización personal o prototipado sin depender de la nube.
- Investigación en agentes visuales: al ser Apache 2.0 y estar disponible en GGUF, sirve como base reproducible para experimentos de computer-use en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 3,5 y 4 GB para la cuantización IQ1_S (3,0 GB de pesos) y en torno a 8-9 GB para Q6_K (7,5 GB de pesos), añadiendo overhead de contexto y del proyector multimodal (mmproj).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090 para las cuantizaciones altas; A100 o H100 para servir el modelo base sin cuantizar o con alta concurrencia.
- Cabe en GPU de consumo: sí, desde cuantizaciones IQ2/IQ3 en GPUs de 6-8 GB y Q4_K_M en GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; el tag endpoints_compatible sugiere compatibilidad con servidores de endpoints; para el modelo base, transformers. vLLM y TGI no están confirmados para esta variante GGUF en la información disponible.
- Latencia y throughput estimados: no disponible.
- Nota: los ficheros mmproj (proyector visual) se encuentran en el repositorio estático https://huggingface.co/mradermacher/molmoweb2_9B-GGUF, no en este repositorio i1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| molmoweb2_9B-i1-GGUF (este) | ~8,95B | no disponible | Apache 2.0 | GGUF (i1) | Agente web multimodal, cuantizaciones con imatrix |
| allenai/molmoweb2_9B (base) | ~8,95B | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| mradermacher/molmoweb2_9B-GGUF (estático) | ~8,95B | no disponible | Apache 2.0 | GGUF (estático) | Misma base, cuantizaciones estáticas y mmproj |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento.

## Limitaciones y advertencias

- Idioma: el modelo está entrenado y declarado únicamente para inglés; su rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos: no se documentan en la información disponible; al ser un modelo entrenado sobre datos web, es probable que herede sesgos de ese corpus, pero no se detalla.
- Alucinación: no hay evaluación publicada; en tareas de grounding visual y acciones sobre interfaz, un error de localización puede provocar acciones incorrectas en el navegador.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datasets de entrenamiento por si imponen restricciones adicionales.
- Cuantizaciones extremas: IQ1_S e IQ2_XXS sacrifican calidad de forma notable; para producción se recomienda Q4_K_M o superior.
- Ficheros mmproj: no están en este repositorio; hay que descargarlos del repositorio estático para usar la parte visual.
- Contexto: se desconoce la longitud máxima de contexto, lo que dificulta planificar tareas que requieran historiales largos de interacción.
- Producción: no hay datos de latencia, throughput ni benchmarks que permitan estimar el coste operativo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/molmoweb2_9B-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#molmoweb2_9B-i1-GGUF
- Repositorio de cuantizaciones estáticas y mmproj: https://huggingface.co/mradermacher/molmoweb2_9B-GGUF
- Modelo base: https://huggingface.co/allenai/molmoweb2_9B
- Dataset MolmoWebMix2: https://huggingface.co/datasets/allenai/MolmoWebMix2
- Dataset MolmoWebMix2-VQA: https://huggingface.co/datasets/allenai/MolmoWebMix2-VQA
- Dataset MolmoWebMix2-Grounding: https://huggingface.co/datasets/allenai/MolmoWebMix2-Grounding
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
