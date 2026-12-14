# decido-ai/decido-web-3

## Resumen

Decido-Web 3 es un modelo de decisión especializado en agentes de navegador, desarrollado por decido-ai mediante fine-tuning de `google/gemma-4-26B-A4B-it`. Su función es responder, en cada paso de una tarea web, qué operación debe ejecutarse (CLICK, TYPE, SELECT, SCROLL_DOWN, WAIT, DONE, BLOCKED) y sobre qué elemento de la página, devolviendo una probabilidad calibrada para cada opción en el formato de petición "System One" de Jev / TypeSafe (`POST /v1/systemone`), compatible con el agente open source Jev Ultrafast.

El modelo parte de una arquitectura Mixture-of-Experts de 26.000 millones de parámetros totales con 4.000 millones activos por token, y se distribuye bajo licencia Apache-2.0 con pesos en safetensors (bf16, 52 GB) y una cuantización GGUF de 8 bits (27 GB) para CPU o Mac. La propuesta es relevante porque sustituye el uso de modelos frontera en el bucle de decisión del agente: según la model card, alcanza un 87,0 % de tareas completadas en sitios públicos en vivo frente al 68,5 % de Jev 1.14 el mismo día, con una latencia mediana de 472 ms por decisión en una A100.

El modelo está orientado a un pipeline concreto (un agente de navegador tipo Jev más un modelo de texto auxiliar para redactar lo que se escribe en los campos) y no a conversación general, razonamiento abierto ni generación de código.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (base: `google/gemma-4-26B-A4B-it`) |
| Parámetros totales | 26B (según model card; recuento del repo sin verificar) |
| Parámetros activos | 4B por token |
| Longitud de contexto | 32.768 tokens por petición (las páginas más largas se truncan por el final) |
| Tipos de cuantización | bf16 (safetensors, 52 GB) y GGUF de 8 bits (27 GB) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 78,5 GB |
| Modalidad de entrada | texto de página, lista de elementos interactivos y acciones recientes (etiqueta `image-text-to-text`, sin detalles de entrada visual en la model card) |
| Motor de inferencia recomendado | vLLM (GPU NVIDIA) o GGUF en CPU/Mac vía `decido-ai` |

## Arquitectura y entrenamiento

Decido-Web 3 es un fine-tuning de `google/gemma-4-26B-A4B-it`, un modelo Mixture-of-Experts con 26B parámetros totales y 4B activos por token. La model card no detalla la composición del dataset de fine-tuning, el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO; tampoco describe innovaciones de arquitectura propias más allá de la herencia del modelo base.

La particularidad del modelo no está en la arquitectura sino en la formulación de la tarea: en lugar de generar texto libre, responde a preguntas de opción múltiple definidas por el agente (`operation`, `click_target`, `type_target`, etc.) y devuelve, para cada una, la opción elegida, un vector de probabilidades que suma 1 y un valor de confianza. El estado de la página se pasa como datos no confiables (texto visible, URL, título, elementos interactivos con índice, rol, etiqueta, valor actual y operaciones permitidas, más las acciones recientes). Existe una variante destilada o acelerada, Decido-Web 3 Fast, con aproximadamente 2,5 veces menos latencia y precisión casi idéntica.

## Capacidades

- Decisión de operación en agentes de navegador: CLICK, TYPE, SELECT, SCROLL_DOWN, WAIT, DONE y BLOCKED, con probabilidades calibradas por opción.
- Selección de elemento objetivo para cada operación (`click_target`, `type_target`, etc.) con una probabilidad por elemento.
- Verificación opcional de finalización mediante pregunta sí/no (`done_check`).
- Salida estructurada con `choice`, `probabilities` y `confidence`, apta para umbrales de confianza y estrategias de escalado o reintento.
- Manejo de páginas largas: hasta 32.768 tokens por petición, con truncado por el final en lugar de error.
- Tratamiento del texto de la página como datos no confiables (mitigación de inyección de instrucciones en el contenido web).
- Integración con el agente Jev Ultrafast mediante API compatible (`POST /v1/systemone`, `GET /health`).
- No incluye generación de texto libre, razonamiento abierto, código, matemáticas ni capacidades de visión más allá de la etiqueta del pipeline.

## Casos de uso

- Automatización de tareas de navegación en sitios públicos: el modelo decide en cada paso qué elemento pulsar o qué campo rellenar; en la evaluación del autor resolvió el 87,0 % de 100 tareas cortas en sitios como Wikipedia, GitHub, Hacker News o documentación de Python y Rust.
- Agentes de compra y administración de tiendas: en el conjunto WebArena autoalojado (shop, shop admin, forum, GitLab, Wikipedia) con tareas largas de hasta 30 acciones, obtuvo un 18,2 %, por encima del 11,0 % de la versión v2, lo que lo hace adecuado para flujos multi-paso con presupuesto de acciones acotado.
- Extracción y navegación en documentación técnica: los mayores márgenes frente a Jev 1.14 se dieron en crates.io (100 % vs 25 %) y documentación de Rust (100 % vs 33 %), escenarios típicos de búsqueda de API y ejemplos de código.
- Agentes con umbral de confianza: al devolver probabilidades calibradas, permite escalar a un modelo mayor o pedir confirmación humana cuando la confianza cae por debajo de un umbral, en lugar de ejecutar acciones dudosas.
- Ejecución en entornos sin GPU: la cuantización GGUF de 8 bits (27 GB) permite servir el modelo en CPU o Mac con `decido serve`, útil para desarrollo, pruebas de integración y despliegues en estaciones de trabajo.
- Integración en pipelines de CI/CD para pruebas de regresión de agentes: el servidor compatible con Jev permite sustituir el decisor y medir tasas de finalización sobre conjuntos de tareas fijos, como hizo el autor con Mind2Web (1.500 pasos humanos, 78,7 %).
- Investigación en calibración de decisiones: el formato de salida con probabilidades por opción y confianza facilita estudios de calibración y de selección de acciones en agentes web.

## Benchmarks y rendimiento

| Prueba | Decido-Web 3 | Decido-Web 3 Fast | Decido-Web v2 | Jev 1.14 | Claude Opus 5.5 solo |
|---|---:|---:|---:|---:|---:|
| Sitios públicos, 100 tareas cortas × 2 ejecuciones | 87,0 % | 86,0 % | 79,5 % | 68,5 % | 89,0 % |
| WebArena autoalojado, 300 tareas nuevas × 2 | 18,2 % | 20,5 % | 11,0 % | no ejecutado | 37,0 % |
| Mind2Web, 1.500 pasos humanos | 78,7 % | 79,3 % | 78,2 % | 59,9 % | no disponible |
| Tiempo por decisión, p50 (1× A100, una petición) | 472 ms | 178 ms | 547 ms | ~80 ms (API) | ~2,0 s |

Diferencias reportadas por el autor: +18,5 puntos frente a Jev 1.14 en sitios públicos (IC 95 % +11,5 a +25,5, emparejado por tarea), +18,8 en Mind2Web y +7,2 frente a Decido-Web v2 en WebArena (IC 95 % +3,2 a +11,5). En sitios públicos, los mayores márgenes se dieron en navegación de GitHub (93 % vs 14 %), crates.io (100 % vs 25 %) y documentación de Rust (100 % vs 33 %); ningún sistema resolvió las tareas de Lichess y Open Library (4 de 100).

## Requisitos de hardware

- VRAM para inferencia en bf16: 52 GB de pesos, lo que requiere una GPU de 80 GB (A100, H100) para ejecutar con vLLM.
- Alternativa en CPU o Mac: GGUF de 8 bits de 27 GB, seleccionado automáticamente por `decido-ai` cuando no hay GPU NVIDIA; la model card advierte de que es más lento y no publica cifras de latencia para este modo.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en bf16; la model card no documenta cuantizaciones de menor precisión que permitan ejecutarlo en 24 GB.
- Despliegue: vLLM como motor medido por el autor, servidor `decido serve` con API compatible con Jev (`POST /v1/systemone`, `GET /health`) y modo agente `decido agent serve` con Chrome.
- En el modo agente se recomienda un modelo de texto auxiliar OpenAI-compatible para redactar lo que se escribe; en las evaluaciones se usó `Qwen/Qwen3-4B-Instruct-2507` con `--gpu-memory-utilization 0.15` y `DECIDO_GPU_MEM=0.75` para el decisor.
- Latencia medida: 472 ms de mediana por decisión en una A100 con una petición concurrente; 178 ms para la variante Fast. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Sitios públicos | Mind2Web | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Decido-Web 3 | 26B totales / 4B activos | 32.768 tokens | 87,0 % | 78,7 % | Apache-2.0 | Hugging Face, safetensors + GGUF |
| Decido-Web 3 Fast | no disponible (variante del anterior) | 32.768 tokens | 86,0 % | 79,3 % | Apache-2.0 | Hugging Face |
| Decido-Web v2 | no disponible | no disponible | 79,5 % | 78,2 % | no disponible | Hugging Face |
| Jev 1.14 | no disponible (servicio API) | no disponible | 68,5 % | 59,9 % | no disponible | API, ~80 ms por decisión |
| Claude Opus 5.5 solo | no disponible | no disponible | 89,0 % | no disponible | propietaria | API, ~2,0 s por decisión |

La comparativa se limita a los sistemas evaluados por el autor en su propio arnés; no hay datos de otros modelos de decisión web en la información disponible.

## Limitaciones y advertencias

- Solo admite inglés (`en`); no hay soporte multilingüe declarado.
- El contexto efectivo es de 32.768 tokens por petición y las páginas más largas se truncan por el final, lo que puede eliminar información relevante de la parte inferior de la página.
- El rendimiento en tareas largas de varios pasos es bajo: 18,2 % en WebArena autoalojado, muy por debajo del 37,0 % de Claude Opus 5.5 solo, aunque por encima de versiones anteriores.
- La model card no documenta sesgos, tasas de alucinación ni evaluación de robustez frente a contenido web adversario más allá de tratar el texto de la página como datos no confiables.
- El modelo no es un modelo de propósito general: no genera texto libre ni código; requiere un modelo de texto auxiliar para redactar entradas y un arnés de agente compatible con el formato System One.
- Los resultados de sitios públicos se obtuvieron con 100 tareas cortas y 2 ejecuciones por tarea, con la lista de tareas fijada antes de ejecutar ningún sistema; la muestra es pequeña y los márgenes tienen intervalos de confianza amplios (+11,5 a +25,5 puntos frente a Jev 1.14).
- El recuento de parámetros del repositorio está sin verificar y el tamaño del repo (78,5 GB) incluye varios formatos de pesos; no debe inferirse VRAM a partir de ese dato.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base `google/gemma-4-26B-A4B-it` tiene sus propias condiciones que conviene revisar antes de desplegar en producción.
- El campo `inference: false` en los metadatos indica que el modelo no se puede usar directamente con el pipeline estándar de transformers sin el cliente `decido-ai`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/decido-ai/decido-web-3
- Variante rápida: https://huggingface.co/decido-ai/decido-web-3-fast
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Documentación y paquete: https://getdecido.ai
- Paquete PyPI: https://pypi.org/project/decido-ai/
- Agente Jev Ultrafast: https://github.com/browser-use/jev-ultrafast
