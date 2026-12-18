# decido-ai/decido-web-3-fast

## Resumen

Decido-Web 3 Fast es un modelo de decisión especializado en agentes de navegador, desarrollado por decido-ai. Su función no es generar texto libre, sino responder en cada paso de una tarea web qué operación debe ejecutarse (click, type, select, scroll, wait, done, blocked) y sobre qué elemento, devolviendo una probabilidad calibrada para cada opción en el formato de petición "System One" (`POST /v1/systemone`) que utiliza el agente open source Jev Ultrafast.

El modelo es un fine-tuning completo de Qwen3-4B (4.411.424.256 parámetros) que imita parcialmente a Decido-Web 3 (26B-A4B). Según la model card, consigue el 86,0% de éxito en tareas sobre sitios web públicos en vivo con 178 ms por decisión (p50 en una A100), frente al 68,5% de Jev 1.14, y se sitúa cerca del 87,0% de su hermano mayor siendo 2,5 veces más rápido. Es relevante porque permite ejecutar el bucle de decisión de un agente web sin depender de un modelo frontera en inferencia, en GPU NVIDIA (bf16, 8,8 GB) o en CPU/Mac mediante un GGUF de 8 bits (4,7 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning completo de Qwen3-4B) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | bf16 y GGUF de 8 bits incluido en el repositorio |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |
| Modelo base | Qwen/Qwen3-4B (finetune) |
| Tamano del repositorio | 13,5 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de 4.411.424.256 parámetros, y se somete a un fine-tuning completo para convertirlo en un modelo de decisión. La model card indica que el entrenamiento imita parcialmente a Decido-Web 3 (arquitectura 26B-A4B), lo que explica que un modelo 6 veces menor en parámetros totales alcance una precisión en vivo muy cercana (86,0% frente a 87,0%). El modelo no genera texto conversacional: produce respuestas estructuradas con probabilidades calibradas para cada operación y cada elemento candidato de la página.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card sí destaca la calibración de probabilidades como propiedad central del modelo, que habilita el modo cascada "Fast+": se consulta primero a Decido-Web 3 Fast y, si el producto de la probabilidad máxima de operación por la probabilidad del objetivo elegido es inferior a 0,4 (umbral fijado en tareas de desarrollo), la petición se reenvía a Decido-Web 3, lo que ocurre en aproximadamente el 28% de los pasos.

## Capacidades

- Decisión de operaciones de navegador: click, type, select, scroll, wait, done y blocked, con selección del elemento objetivo.
- Probabilidades calibradas por opción, aptas para umbrales y cascadas entre modelos.
- Formato de petición "System One" (`POST /v1/systemone`) compatible con el agente Jev Ultrafast.
- Gestión de páginas largas: ventana de 32.768 tokens; las páginas más extensas se recortan por el final en lugar de fallar.
- Integración con un agente de navegador que controla Chrome; la escritura de texto se delega en un modelo de texto pequeño (Qwen3-4B-Instruct-2507 en las evaluaciones).
- Modo cascada Fast+ con Decido-Web 3 mediante el router `fast_plus.py` incluido en el repositorio.
- Sin capacidades de visión, audio ni generación de texto libre documentadas.

## Casos de uso

- Automatización de tareas de navegación en sitios públicos: el modelo decide cada paso (operación y elemento) en unos 178 ms, lo que permite completar tareas de navegación y búsqueda con un agente ligero sin modelo frontera en inferencia.
- Agentes de navegador autoalojados: despliegue con `decido serve` y vLLM en GPU NVIDIA, o en CPU/Mac con el GGUF de 8 bits, manteniendo los datos de navegación dentro de la infraestructura propia.
- Evaluación y benchmarking de agentes web: el modelo sirve como política de decisión reproducible en Mind2Web y WebArena, con resultados publicados (79,3% en Mind2Web, 20,5% en WebArena autoalojado) que permiten comparar harnesses.
- Cascada de precisión variable: en flujos donde la precisión importa más que la latencia, el router Fast+ deriva a Decido-Web 3 el 28% de pasos con baja confianza, a cambio de 260 ms p50 por decisión.
- Rellenado y selección de formularios: la decisión tipada (type, select) con elemento objetivo permite construir agentes que completan formularios en sitios de comercio o administración.
- Investigación en calibración de modelos de decisión: las probabilidades por opción y el umbral 0,4 documentado facilitan experimentos sobre confianza y enrutado entre modelos de distinto tamaño.

## Benchmarks y rendimiento

| Test | Decido-Web 3 Fast | Fast+ (cascada) | Decido-Web 3 | Jev 1.14 | Claude Opus 5.5 solo |
|---|---:|---:|---:|---:|---:|
| Sitios web publicos, 100 tareas cortas x 2 ejecuciones | 86,0% | 83,5% | 87,0% | 68,5% | 89,0% |
| WebArena autoalojado, 300 tareas nuevas x 2 ejecuciones | 20,5% | 18,0% | 18,2% | no ejecutado | 37,0% |
| Mind2Web, 1.500 pasos humanos | 79,3% | 80,2% | 78,7% | 59,9% | no disponible |
| Tiempo por decision, p50 (1x A100, una peticion) | 178 ms | 260 ms | 472 ms | ~80 ms (API) | ~2,0 s |

La diferencia de Decido-Web 3 Fast frente a Jev 1.14 es de +17,5 puntos en sitios públicos (IC 95% de +10,5 a +25,0, emparejado por tarea) y de +19,4 puntos en Mind2Web. En WebArena, las tareas de estilo plantilla alcanzan el 31,7% y las tareas reales de WebArena-Verified el 9,3%. En Mind2Web, el desglose por elemento es 81,6 (el dato de operación queda truncado en la información disponible). Los resultados de sitios públicos corresponden a una misma jornada (2026-12-14) con el mismo harness, modelo de texto auxiliar y verificador de página final.

## Requisitos de hardware

- VRAM en bf16: 8,8 GB de pesos; se recomienda una GPU de 24 GB o más para la ventana completa de 32.768 tokens.
- Alternativa en CPU/Mac: GGUF de 8 bits de 4,7 GB incluido en el repositorio; la librería `decido-ai` lo selecciona automáticamente cuando no hay GPU NVIDIA.
- GPU recomendadas: A100 para las mediciones publicadas (178 ms p50 por decisión); no se especifican otras GPU en la información disponible.
- Despliegue: vLLM como motor medido en Linux con GPU NVIDIA (Python ≥ 3.10), servidor `decido serve` con API compatible con Jev, y modo agente con `decido agent serve`; el agente de navegador requiere además un modelo de texto (Qwen3-4B-Instruct-2507 en las evaluaciones) servido con vLLM.
- En el modo agente se documentan los parámetros `--gpu-memory-utilization 0.15` para el modelo de texto y `DECIDO_GPU_MEM=0.5` para el modelo de decisión.
- Latencia: 178 ms p50 por decisión en una A100 con una petición; 260 ms en cascada Fast+; 472 ms para Decido-Web 3. No se documenta throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Sitios publicos | Mind2Web | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Decido-Web 3 Fast | 4,4B | 32.768 | 86,0% | 79,3% | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Decido-Web 3 | 26B-A4B | 32.768 | 87,0% | 78,7% | no disponible | Hugging Face |
| Jev 1.14 | no disponible | no disponible | 68,5% | 59,9% | no disponible | API (~80 ms por paso) |
| Claude Opus 5.5 | no disponible | no disponible | 89,0% | no disponible | propietaria | API (~2,0 s por paso) |

Decido-Web 3 Fast ofrece la mejor relación precisión-latencia del grupo en sitios públicos: casi iguala a Decido-Web 3 siendo 2,5 veces más rápido y con un tamaño apto para una sola GPU, y supera en 17,5 puntos a Jev 1.14 con una latencia de 178 ms frente a los ~80 ms de la API de Jev.

## Limitaciones y advertencias

- El modelo solo está entrenado y evaluado en inglés; no hay soporte multilingüe documentado.
- No es un modelo conversacional ni genera texto libre: su salida son decisiones estructuradas con probabilidades; el texto que se escribe en la página lo produce un modelo auxiliar.
- En tareas largas de múltiples pasos el rendimiento cae notablemente: 20,5% en WebArena autoalojado y 9,3% en tareas reales de WebArena-Verified, lejos del 37,0% de Claude Opus 5.5.
- La cascada Fast+ no mejoró a ninguno de los dos modelos por separado en las pruebas en vivo, aunque sí en Mind2Web; la model card recomienda el modelo simple por defecto.
- Las páginas que superan los 32.768 tokens se recortan por el final, lo que puede eliminar información relevante para la decisión.
- El modo agente requiere servir además un modelo de texto; el modelo de decisión por sí solo no controla el navegador.
- No se documentan sesgos conocidos ni tasas de alucinación específicas; al ser un modelo de decisión, el riesgo principal es la elección errónea de operación o elemento, mitigable con el umbral de confianza de la cascada.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-4B y las dependencias del agente deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/decido-ai/decido-web-3-fast
- Modelo hermano Decido-Web 3: https://huggingface.co/decido-ai/decido-web-3
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Modelo de texto auxiliar usado en evaluaciones: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Agente Jev Ultrafast: https://github.com/browser-use/jev-ultrafast
- Documentación de la plataforma: https://getdecido.ai
- Paquete Python: https://pypi.org/project/decido-ai/
