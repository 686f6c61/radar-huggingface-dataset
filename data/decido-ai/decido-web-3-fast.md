# decido-ai/decido-web-3-fast

## Resumen

Decido-Web 3 Fast es un modelo de decisión especializado en agentes de navegador, desarrollado por decido-ai. Su función no es generar texto libre, sino responder en cada paso de una tarea web qué operación debe ejecutarse (click, type, select, scroll, wait, done, blocked) y sobre qué elemento, devolviendo una probabilidad calibrada para cada opción en el formato de petición "System One" (`POST /v1/systemone`) que utiliza el agente open source Jev Ultrafast. El modelo está construido sobre Qwen3-4B mediante un ajuste fino completo y se distribuye con licencia Apache-2.0.

La propuesta es relevante porque elimina la dependencia de modelos frontera en el bucle de decisión de un agente web: según la model card, alcanza un 86,0 % de tareas completadas en sitios públicos con 178 ms por decisión (p50 en una A100), frente al 68,5 % de Jev 1.14 el mismo día. Además, imita parcialmente a Decido-Web 3 (26B-A4B), siendo 2,5 veces más rápido con una precisión casi idéntica (86,0 % frente a 87,0 %). Con 4.411.424.256 parámetros y una ventana de 32.768 tokens, puede ejecutarse tanto en GPU NVIDIA (pesos bf16, 8,8 GB) como en CPU o Mac mediante un GGUF de 8 bits (4,7 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B, fine-tune completo) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | bf16 (8,8 GB) y GGUF de 8 bits (4,7 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer denso de 4.411.424.256 parámetros, y se somete a un ajuste fino completo (base_model_relation: finetune). Según la model card, parte del entrenamiento imita a Decido-Web 3 (26B-A4B), el modelo grande de la misma familia, lo que explica que un modelo de 4B se acerque a su precisión en tareas web en vivo (86,0 % frente a 87,0 %). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal no está en la arquitectura sino en la interfaz y el objetivo de entrenamiento: el modelo responde a peticiones en el formato "System One" de Jev / TypeSafe, devolviendo una distribución de probabilidad calibrada sobre la operación a ejecutar y sobre el elemento objetivo. Esa calibración permite usar el modelo en cascada (configuración Fast+): cuando el producto de la probabilidad máxima de operación por la probabilidad del objetivo elegido cae por debajo de 0,4, la petición se deriva a Decido-Web 3, lo que ocurre en aproximadamente el 28 % de los pasos.

## Capacidades

- Decisión de operaciones en agentes de navegador: click, type, select, scroll, wait, done y blocked.
- Selección de elemento objetivo con probabilidad calibrada por opción.
- Salida estructurada en el formato "System One" (`POST /v1/systemone`), compatible con Jev Ultrafast.
- Ejecución en cascada con un modelo mayor (Fast+) mediante umbral de confianza configurable.
- Manejo de páginas largas: ventana de 32.768 tokens con truncado por el final en lugar de fallo.
- Integración con agentes que controlan Chrome, usando un modelo de texto auxiliar para escribir contenido (en las evaluaciones se empleó Qwen3-4B-Instruct-2507).
- No es un modelo de generación de texto libre ni de conversación general; su uso está orientado a la toma de decisiones paso a paso.
- Capacidades multilingües: no disponible (solo inglés declarado).
- Tool calling, visión, audio o modo de razonamiento explícito: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de navegación en sitios públicos: el modelo decide en cada paso la operación y el elemento sobre páginas de Wikipedia, GitHub, Hacker News, documentación de Python y Rust, etc., con 86,0 % de tareas completadas en las pruebas del autor y 178 ms por decisión.
- Agentes de búsqueda y navegación de bajo coste: al no requerir un modelo frontera en inferencia, permite desplegar agentes web en infraestructura propia con una GPU de 24 GB o incluso en CPU mediante el GGUF de 8 bits.
- Rellenado de formularios y tareas administrativas en sitios self-hosted: en WebArena (shop, shop admin, forum, GitLab, Wikipedia) obtiene un 20,5 % en tareas largas de múltiples pasos con un presupuesto de 30 acciones y 10 minutos.
- Cascada de precisión variable (Fast+): sirviendo Decido-Web 3 Fast y Decido-Web 3 en dos GPU, el router `fast_plus.py` deriva al modelo grande los pasos con confianza inferior a 0,4, útil cuando se prioriza precisión en Mind2Web (80,2 % frente a 79,3 %).
- Evaluación de agentes web en investigación: el formato de petición y el arnés son idénticos a los de Decido-Web 3, lo que facilita reproducir comparativas entre modelos de decisión sobre Mind2Web, WebArena y sitios públicos.
- Integración en pipelines de agentes existentes: el servidor `decido serve` expone un endpoint compatible con Jev, de modo que un agente basado en Jev Ultrafast puede sustituir su backend de decisión sin cambiar el resto del flujo.
- Despliegue en portátiles Mac o servidores sin GPU: la librería `decido-ai` selecciona automáticamente el GGUF de 8 bits cuando no detecta GPU NVIDIA, lo que permite probar agentes web en entornos de desarrollo locales.

## Benchmarks y rendimiento

| Test | Decido-Web 3 Fast | Fast+ (3 Fast → 3) | Decido-Web 3 | Decido-Web v2-Fast | Jev 1.14 | Claude Opus 5.5 alone |
|---|---:|---:|---:|---:|---:|---:|
| Sitios públicos, 100 tareas cortas × 2 ejecuciones | 86,0 % | 83,5 % | 87,0 % | 67,5 % | 68,5 % | 89,0 % |
| WebArena self-hosted, 300 tareas nuevas × 2 | 20,5 % | 18,0 % | 18,2 % | 8,7 % | no ejecutado | 37,0 % |
| Mind2Web, 1.500 pasos humanos | 79,3 % | 80,2 % | 78,7 % | 75,2 % | 59,9 % | – |
| Tiempo por decisión, p50 (1× A100, una petición) | 178 ms | 260 ms | 472 ms | 209 ms | ~80 ms (API) | ~2,0 s |

Diferencias declaradas por el autor: +17,5 puntos frente a Jev 1.14 en sitios públicos (IC 95 % de +10,5 a +25,0, emparejado por tarea); +19,4 en Mind2Web; +11,8 frente a Decido-Web v2-Fast en WebArena (IC 95 % de +7,7 a +16,3). En WebArena, las tareas de estilo plantilla alcanzan un 31,7 % y las tareas reales de WebArena-Verified un 9,3 %.

## Requisitos de hardware

- VRAM estimada: 8,8 GB con pesos bf16; 4,7 GB con el GGUF de 8 bits.
- GPU recomendada: 24 GB o más para la ventana completa de 32.768 tokens; las mediciones de latencia se realizaron en una A100.
- Compatibilidad con GPU de consumo: no se indica explícitamente, pero los 8,8 GB en bf16 y los 4,7 GB en GGUF permiten inferencia en tarjetas de consumo con esa VRAM; el autor no publica una lista de modelos concretos.
- CPU y Mac: soportados mediante el GGUF de 8 bits incluido en el repositorio, seleccionado automáticamente por la librería `decido-ai` cuando no hay GPU NVIDIA.
- Opciones de despliegue: vLLM mediante `decido serve --engine vllm` (motor medido por el autor), servidor `decido-ai[server]` en CPU/Mac, y el router `fast_plus.py` para la configuración en cascada. La model card marca `inference: false` en los metadatos de transformers.
- Latencia: 178 ms p50 por decisión en una A100 con una sola petición; 260 ms en Fast+; 472 ms para Decido-Web 3.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Sitios públicos | Mind2Web | Licencia |
|---|---|---|---|---|---|
| Decido-Web 3 Fast | 4,4B (denso) | 32.768 | 86,0 % | 79,3 % | Apache-2.0 |
| Decido-Web 3 | 26B-A4B (MoE) | 32.768 | 87,0 % | 78,7 % | no disponible en la información |
| Decido-Web v2-Fast | no disponible | no disponible | 67,5 % | 75,2 % | no disponible en la información |
| Jev 1.14 | no disponible (API) | no disponible | 68,5 % | 59,9 % | no disponible en la información |
| Claude Opus 5.5 (solo) | no disponible | no disponible | 89,0 % | no ejecutado | propietaria |

Decido-Web 3 Fast ofrece prácticamente la misma precisión que Decido-Web 3 en sitios públicos con 2,5 veces menos latencia, y supera a Decido-Web 3 en WebArena (20,5 % frente a 18,2 %) y en Mind2Web (79,3 % frente a 78,7 %). Frente a Jev 1.14 la ventaja es de 17,5 puntos en sitios públicos y 19,4 en Mind2Web. Claude Opus 5.5 mantiene la mejor cifra en sitios públicos (89,0 %) y WebArena (37,0 %), pero con un coste por decisión de unos 2,0 s.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el modelo no genera texto libre, pero puede elegir operaciones o elementos incorrectos; la calibración de probabilidades permite mitigarlo con umbrales de confianza o cascadas.
- Cobertura de idiomas: solo inglés declarado; el rendimiento en páginas en otros idiomas no está documentado.
- Tareas largas: en WebArena self-hosted el rendimiento cae al 20,5 % (y al 9,3 % en tareas reales de WebArena-Verified), muy por debajo del 37,0 % de Claude Opus 5.5.
- Páginas que exceden los 32.768 tokens se truncan por el final, lo que puede eliminar información relevante.
- La configuración Fast+ no superó a ninguno de los dos modelos por separado en las pruebas en vivo, por lo que el autor recomienda el modelo simple por defecto.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-4B.
- Los metadatos del repositorio indican `inference: false`; el despliegue requiere la librería `decido-ai` o vLLM, no una carga directa con transformers.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y fue creado el 14 de diciembre de 2026; la validación externa es escasa.
- Los resultados de benchmarks proceden del propio autor y de una única fecha de evaluación (2026-12-14).

## Enlaces

- Hugging Face: https://huggingface.co/decido-ai/decido-web-3-fast
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Decido-Web 3: https://huggingface.co/decido-ai/decido-web-3
- Jev Ultrafast: https://github.com/browser-use/jev-ultrafast
- Documentación: https://getdecido.ai
- Paquete PyPI: https://pypi.org/project/decido-ai/
