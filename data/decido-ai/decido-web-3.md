# decido-ai/decido-web-3

## Resumen

Decido-Web 3 es un modelo de decisión especializado en agentes de navegador, desarrollado por decido-ai. Se trata de un fine-tuning de `google/gemma-4-26B-A4B-it`, un modelo de arquitectura Mixture-of-Experts (MoE) con 26.000 millones de parámetros totales y 4.000 millones activos por token. El modelo resuelve un problema concreto: en cada paso de una tarea web, el agente debe decidir qué operación ejecutar (click, type, select, scroll, wait, done, blocked) y sobre qué elemento, y Decido-Web 3 devuelve una probabilidad calibrada para cada opción en lugar de texto libre.

Su relevancia radica en que sustituye la llamada a un modelo frontera por un modelo local especializado con un formato de petición compatible con el agente open source Jev Ultrafast (`POST /v1/systemone`). Según la model card, alcanza un 87,0% de tareas completadas en sitios web públicos frente al 68,5% de Jev 1.14 en la misma fecha, con una latencia mediana de 472 ms por decisión en una A100. El modelo se distribuye en safetensors (bf16, 52 GB) y en un GGUF de 8 bits (27 GB) para CPU o Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), fine-tuning de google/gemma-4-26B-A4B-it |
| Parametros totales | 26B (según model card) |
| Parametros activos | 4B por token |
| Longitud de contexto | 32.768 tokens por petición (las páginas más largas se truncan por el final) |
| Tipos de cuantizacion | bf16 (52 GB) y GGUF de 8 bits (27 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un transformer con arquitectura Mixture-of-Experts de 26B parámetros totales y 4B activos por token, y ha sido ajustado mediante fine-tuning por decido-ai. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; estos datos figuran como no disponibles.

La innovación principal no está en la arquitectura sino en la formulación de la tarea: el modelo recibe un estado de página estructurado (`url`, `title`, texto visible, lista de elementos interactivos con rol, etiqueta, valor actual y operaciones permitidas, y acciones recientes) junto con preguntas de elección (`operation`, `click_target`, `type_target`, etc.) y devuelve, para cada pregunta, una opción, un vector de probabilidades que suma 1 y un nivel de confianza. El texto de la página se trata como dato no confiable. El modelo está diseñado para integrarse como "System One" en el agente Jev Ultrafast, de modo que ninguna llamada a un modelo frontera ocurra durante la inferencia.

## Capacidades

- Decisión de operaciones de navegador con probabilidades calibradas: CLICK, TYPE, SELECT, SCROLL_DOWN, WAIT, DONE y BLOCKED.
- Selección del elemento objetivo para cada operación (`click_target`, `type_target`, etc.) con una probabilidad por elemento.
- Verificación opcional de finalización de tarea mediante preguntas sí/no (`done_check`).
- Procesamiento de estado de página estructurado con hasta 32.768 tokens por petición.
- Integración con el formato de petición System One de Jev / TypeSafe (`POST /v1/systemone`).
- Soporte de inferencia en GPU NVIDIA (vLLM) y en CPU o Mac mediante GGUF de 8 bits.
- Capacidad de agente multi-paso cuando se combina con un modelo de texto auxiliar (en las evaluaciones se usó Qwen3-4B-Instruct-2507) para escribir el contenido que se introduce en los campos.
- Capacidades multilingües: solo inglés según la model card.
- Capacidades de visión: el pipeline declarado es image-text-to-text, aunque la model card no describe el uso de imágenes.

## Casos de uso

- Automatización de navegación web de propósito general: un agente que recibe una tarea en lenguaje natural y decide en cada paso la operación y el elemento sobre el que actuar, con la ventaja de que las decisiones se toman localmente sin depender de una API de modelo frontera.
- Rellenado de formularios y flujos de compra: el modelo elige entre TYPE, SELECT y CLICK sobre los elementos interactivos de la página, y un modelo de texto auxiliar genera el contenido a introducir; el formato de estado incluye el valor actual de cada campo.
- Navegación de documentación técnica y repositorios: según la model card, los mayores incrementos frente a Jev 1.14 se dieron en GitHub (93% vs 14%), crates.io (100% vs 25%) y documentación de Rust (100% vs 33%), lo que lo hace adecuado para tareas de búsqueda y consulta en sitios de desarrolladores.
- Agentes de investigación en sitios públicos: tareas cortas de navegación y búsqueda en Wikipedia, Wiktionary, Hacker News, Project Gutenberg o Open Library, con una tasa de finalización del 87,0% en el conjunto de 100 tareas evaluadas.
- Evaluación y benchmarking de agentes de navegador: el modelo sirve como referencia reproducible en Mind2Web (78,7% sobre 1.500 pasos humanos) y en WebArena autoalojado (18,2% en 300 tareas), con el harness y el checker publicados por el autor.
- Despliegue en entornos sin GPU: la inclusión de un GGUF de 8 bits (27 GB) y la selección automática del mismo por parte de `decido-ai` cuando no hay GPU NVIDIA permiten ejecutar el agente en CPU o Mac, a costa de mayor latencia.
- Control de acciones bloqueadas o inseguras: la operación BLOCKED y el tratamiento del texto de página como dato no confiable permiten al agente detenerse ante contenido sospechoso en lugar de ejecutar una acción.

## Benchmarks y rendimiento

| Test | Decido-Web 3 | Decido-Web 3 Fast | Jev 1.14 | Claude Opus 5.5 alone |
|---|---:|---:|---:|---:|
| Sitios web públicos, 100 tareas cortas × 2 ejecuciones | 87,0% | 86,0% | 68,5% | 89,0% |
| WebArena autoalojado, 300 tareas nuevas × 2 ejecuciones | 18,2% | 20,5% | no ejecutado | 37,0% |
| Mind2Web, 1.500 pasos humanos | 78,7% | 79,3% | 59,9% | no disponible |
| Tiempo por decisión, p50 (1× A100, una petición) | 472 ms | 178 ms | ~80 ms (API) | ~2,0 s |

Notas de la model card: la comparación con Claude Opus 5.5 se realizó en un día anterior con las mismas tareas, harness y checker (Jev 1.14 obtenía entonces 70,0% frente al 68,5% actual, sin deriva). El resto de cifras de sitios públicos son del mismo día (2026-12-14). La diferencia frente a Jev 1.14 en sitios públicos es de +18,5 puntos (IC 95% +11,5 a +25,5, emparejado por tarea); en Mind2Web, +18,8 puntos. En WebArena, las tareas de estilo plantilla alcanzaron 27,7% y las tareas reales de WebArena-Verified, 8,7%. Ningún sistema resolvió las tareas de Lichess y Open Library (4 de 100).

## Requisitos de hardware

- VRAM estimada: 52 GB en bf16 (pesos), lo que requiere una GPU de 80 GB; 27 GB con el GGUF de 8 bits para CPU o Mac.
- GPU recomendadas: una A100 de 80 GB para el despliegue en bf16 con vLLM, que es el motor con el que se midieron los resultados.
- GPU de consumo: no disponible; el tamaño en bf16 (52 GB) excede la VRAM de las GPU de consumo habituales, y la model card no documenta una variante cuantizada que quepa en ellas.
- Opciones de despliegue: vLLM (`decido serve ... --engine vllm`), servidor propio de `decido-ai` compatible con la API de Jev (`POST /v1/systemone`, `GET /health`), y modo CPU/Mac con el GGUF incluido. En el flujo de agente se recomienda reservar `DECIDO_GPU_MEM=0.75` para el modelo y `--gpu-memory-utilization 0.15` para el modelo de texto auxiliar.
- Latencia y throughput: 472 ms de mediana por decisión en una A100 con una petición (Decido-Web 3) y 178 ms para Decido-Web 3 Fast. El throughput no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Sitios públicos | Mind2Web | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Decido-Web 3 | 26B totales / 4B activos | 32.768 tokens | 87,0% | 78,7% | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Decido-Web 3 Fast | no disponible | no disponible | 86,0% | 79,3% | no disponible | Hugging Face |
| Jev 1.14 | no disponible | no disponible | 68,5% | 59,9% | no disponible | API |
| Claude Opus 5.5 alone | no disponible | no disponible | 89,0% | no disponible | propietaria | API |

Decido-Web 3 Fast es la alternativa del mismo autor, 2,5 veces más rápida según la model card (178 ms frente a 472 ms) con una precisión casi idéntica en sitios públicos (86,0% frente a 87,0%) y ligeramente superior en Mind2Web (79,3% frente a 78,7%). Jev 1.14 es el agente de referencia con el que se compara en el formato System One. Claude Opus 5.5 solo se incluye como referencia de modelo frontera en sitios públicos y WebArena.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el modelo no genera texto libre, sino elecciones con probabilidades; el riesgo se traslada a la selección de elementos y operaciones incorrectas, mitigado parcialmente por la calibración y el campo `confidence`.
- Limitaciones de contexto: las páginas de más de 32.768 tokens se truncan por el final (se conservan el inicio de la página y todas las preguntas), lo que puede eliminar elementos interactivos relevantes en páginas muy largas.
- Limitaciones de idioma: solo inglés según la model card.
- Restricciones de licencia: Apache-2.0, lo que permite uso comercial con las obligaciones de atribución y aviso de la licencia.
- Caveats para producción: la model card declara `inference: false` en los metadatos, por lo que el uso previsto es a través de `decido-ai` y no de la librería transformers directamente. El modelo requiere un modelo de texto auxiliar para escribir contenido en los campos. En WebArena autoalojado la tasa de éxito es baja (18,2% frente al 37,0% de Claude Opus 5.5), por lo que no es adecuado para tareas largas de múltiples pasos sin supervisión. El modelo base es Gemma 4, cuyos términos deben verificarse además de la licencia Apache-2.0 declarada. Los resultados de sitios públicos se obtuvieron sobre un conjunto de tareas fijado antes de ejecutar ningún sistema, pero el tamaño (100 tareas) implica intervalos de confianza amplios.

## Enlaces

- Hugging Face: https://huggingface.co/decido-ai/decido-web-3
- Decido-Web 3 Fast: https://huggingface.co/decido-ai/decido-web-3-fast
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Paquete PyPI: https://pypi.org/project/decido-ai/
- Documentación: https://getdecido.ai
- Jev Ultrafast: https://github.com/browser-use/jev-ultrafast
- Modelo de texto auxiliar usado en las evaluaciones: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
