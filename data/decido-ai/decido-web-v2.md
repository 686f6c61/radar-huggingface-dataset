# decido-ai/decido-web-v2

## Resumen

Decido-Web v2 es un modelo especializado en la toma de decisiones para agentes de navegador, desarrollado por decido-ai. En cada paso de una tarea web, un agente debe decidir qué operación ejecutar (click, type, select, scroll, wait, done, blocked) y sobre qué elemento de la página, y este modelo responde a esas preguntas con una probabilidad calibrada para cada opción. Se presenta como el "modelo de decisión para agentes de navegador" y habla el formato de petición "System One" de Jev / TypeSafe (`POST /v1/systemone`) que utiliza el agente de código abierto Jev Ultrafast.

Técnicamente es un fine-tune de Gemma-4-26B-A4B (arquitectura MoE con 26B parámetros totales y aproximadamente 4B activos por token) con una LoRA fusionada, entrenado a partir de Decido-1 web sobre los propios rollouts del agente. Esto le permite aprender también cuándo detenerse (DONE), cuándo esperar (WAIT) y cómo salir de bucles. El modelo tiene 25.805.936.206 parámetros según los pesos en safetensors y un repo de 51,6 GB en bf16.

Su relevancia radica en que aborda un problema concreto y medible: la latencia y la fiabilidad de los pasos de decisión en agentes web. Frente a soluciones que delegan cada paso en un LLM generalista, este modelo ofrece decisiones calibradas con una latencia mediana de 525 ms en una A100, y puede combinarse con Claude Opus 5.5 como escalado para los pasos difíciles dentro del agente `decido agent`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), base Gemma-4-26B-A4B con LoRA fusionada |
| Parametros totales | 25.805.936.206 |
| Parametros activos | Aproximadamente 4B por token (26B-A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; sin build GGUF ni CPU) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer con mezcla de expertos de 26B parámetros totales y unos 4B activos por token. Sobre esa base se aplicó un fine-tune con LoRA que se fusionó en los pesos finales, partiendo de Decido-1 web (decido-ai/decido-1-web-26b-a4b). El entrenamiento se realizó sobre los propios rollouts del agente, lo que orienta el modelo hacia la política de decisión real de un agente de navegador en lugar de hacia la generación de texto genérica.

Los datasets declarados en la model card son stanfordnlp/nnetnav-live y osunlp/Multimodal-Mind2Web. El modelo está diseñado para producir respuestas estructuradas con probabilidades por opción (por ejemplo, la operación elegida con su distribución de probabilidades y un nivel de confianza, y el elemento objetivo del click con una probabilidad por elemento). No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Decisión de operación web: elige entre click, type, select, scroll, wait, done y blocked en cada paso de una tarea.
- Selección de elemento objetivo: identifica sobre qué elemento de la página actuar, con probabilidad por elemento.
- Calibración de confianza: devuelve probabilidades calibradas por opción, lo que permite umbralizar y derivar pasos inciertos.
- Gestión del ciclo de tarea: aprendió cuándo detenerse (DONE), cuándo esperar (WAIT) y cómo salir de bucles.
- Formato de petición System One: compatible con la API `POST /v1/systemone` de Jev / TypeSafe.
- Uso como servidor de agente: se puede desplegar con `decido serve` y consumirse desde cualquier cliente de la API Jev.
- Integración con escalado a Claude: dentro del agente `decido agent` puede delegar pasos difíciles a Claude Opus 5.5.
- Multilingüe: no disponible; el modelo declara únicamente inglés.

## Casos de uso

- Automatización de tareas web repetitivas: el modelo decide en cada paso la operación y el elemento sobre el que actuar, lo que permite construir agentes que rellenan formularios, navegan menús o extraen datos de sitios concretos con decisiones calibradas.
- Agente de navegador autónomo con control de bucles: gracias a que aprendió DONE y WAIT, puede gestionar tareas de varios pasos sin quedarse atascado, algo crítico en flujos con carga asíncrona o páginas que tardan en responder.
- Servidor de decisión para pipelines existentes: al exponer la API `POST /v1/systemone`, se integra como servicio detrás de cualquier cliente compatible con Jev y permite sustituir la política de decisión sin reescribir el agente.
- Escalado selectivo a un LLM mayor: en la configuración `decido agent`, el modelo resuelve los pasos rutinarios y deriva los difíciles a Claude Opus 5.5, lo que mejora la precisión en sitios autoalojados de WebArena (61,2% frente al 37,0% de Claude solo en la prueba citada).
- Evaluación y depuración de agentes web: las probabilidades por opción y por elemento permiten auditar por qué un agente eligió una acción y establecer umbrales de confianza para revisión humana.
- Pruebas de regresión de flujos web: se puede usar para recorrer flujos de una aplicación (login, checkout, búsqueda) de forma automatizada y detectar roturas, con una latencia mediana de 525 ms por decisión en una A100.
- Investigación en políticas de decisión: al ser un fine-tune sobre rollouts, sirve como base para estudiar calibración y comportamiento de agentes en entornos web reales con los datasets NNetNav y Mind2Web.

## Benchmarks y rendimiento

| Prueba | Decido-Web v2 (modelo solo) | v2 + Claude Opus 5.5 (`decido agent`) | Claude Opus 5.5 solo | Jev 1.14 |
|---|---:|---:|---:|---:|
| Sitios web públicos, 100 tareas cortas × 2 ejecuciones | 79,5% | 89,0% | 89,0% | 70,0% |
| Sitios WebArena autoalojados, 300 tareas nuevas × 2 ejecuciones | 11,0% | 61,2% | 37,0% | no ejecutado |
| Mind2Web, 1.500 pasos humanos (operación y elemento correctos) | 78,2% | – | – | 59,9% |
| Tiempo por decisión, p50 | 525 ms | ~2,7 s | ~2,0 s | ~80 ms (API alojada) |

Notas de la model card: la columna "v2 + Claude" no es el modelo solo, sino un agente en el que Decido-Web v2 toma las decisiones rutinarias y cede los pasos difíciles a Claude Opus 5.5, con memoria de notas y plan y un presupuesto de 60 acciones; requiere clave de API de Claude. Las latencias del modelo solo se midieron en una A100 inactiva, una petición a la vez, sobre páginas de WebArena. Con el motor transformers por defecto, en un conjunto mixto de 150 peticiones del agente, el tiempo por paso fue de aproximadamente 0,9 s con vLLM y 2,6 s con el motor por defecto (1× A100).

## Requisitos de hardware

- VRAM estimada: los pesos en bf16 ocupan 52 GB (48 GiB), por lo que se necesita una GPU de 80 GB para inferencia sin cuantizar.
- GPU recomendadas: una A100 80 GB o una H100 80 GB; la model card indica explícitamente una A100/H100 de 80 GB.
- GPU de consumo: no cabe en GPU de consumo con los pesos bf16 publicados; no hay build GGUF ni de CPU para portátil.
- Motores de despliegue: vLLM es la vía rápida medida (`--engine vllm`); el motor transformers por defecto funciona pero es aproximadamente 3 veces más lento. El paquete `decido-ai` incluye el servidor (`decido serve`) y el agente (`decido agent`).
- Latencia y throughput: mediana de 525 ms por decisión con vLLM en una A100; aproximadamente 0,9 s por paso con vLLM y 2,6 s con transformers en un conjunto mixto de 150 peticiones. No se publica throughput agregado.
- Requisitos de entorno: Linux con GPU NVIDIA y Python ≥ 3.10 para el servidor; Python ≥ 3.11 en la máquina con Chrome para ejecutar el agente. El agente solo necesita además un modelo de texto pequeño (se usó Qwen3-4B-Instruct-2507) para redactar lo que se escribe en los formularios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decido-Web v2 | 25,8B totales, ~4B activos (MoE) | no disponible | Decisión de agente web con probabilidades calibradas | apache-2.0 | Hugging Face, paquete `decido-ai` |
| Decido-Web v2-Fast | Qwen3-4B | no disponible | Estudiante rápido del mismo enfoque, 0,2 s por paso | no disponible en la información | Hugging Face |
| Claude Opus 5.5 | no disponible | no disponible | LLM generalista usado como escalado en `decido agent` | propietaria | API de Anthropic |
| Jev 1.14 | no disponible | no disponible | Agente de navegador de referencia (Jev Ultrafast) | no disponible en la información | API alojada |

En las pruebas citadas, Decido-Web v2 supera a Jev 1.14 en sitios públicos (79,5% frente a 70,0%) y en Mind2Web (78,2% frente a 59,9%), y queda por debajo de Claude Opus 5.5 solo en sitios públicos (79,5% frente a 89,0%), aunque con una latencia por decisión mucho menor (525 ms frente a ~2,0 s). En WebArena autoalojado, el modelo solo obtiene un 11,0%, muy por debajo del 37,0% de Claude solo, diferencia que se compensa cuando se combinan en el agente.

## Limitaciones y advertencias

- El modelo solo está entrenado y declarado para inglés; el rendimiento en otros idiomas no está caracterizado.
- En sitios WebArena autoalojados, el modelo solo alcanza un 11,0%, lo que indica una generalización limitada fuera de los dominios vistos; su uso en producción requiere validación en los sitios objetivo.
- La model card marca `inference: false` y no ofrece build GGUF ni de CPU, por lo que no es desplegable en portátiles ni en entornos sin GPU NVIDIA de 80 GB.
- No se dispone de información sobre sesgos, riesgo de alucinación específico del dominio ni sobre el número de tokens y composición del entrenamiento.
- La configuración "v2 + Claude" depende de una clave de API de Anthropic y de un LLM externo; los resultados de esa columna no son atribuibles al modelo por sí solo.
- El agente necesita un modelo de texto auxiliar para redactar los valores que se escriben en formularios, lo que añade otra dependencia de despliegue.
- La licencia apache-2.0 permite uso comercial, pero deben revisarse las condiciones del modelo base google/gemma-4-26B-A4B-it, ya que el fine-tune hereda sus restricciones.
- El modelo está pensado para decidir operaciones y elementos, no para generar texto libre; usarlo fuera de ese rol puede dar resultados poco fiables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/decido-ai/decido-web-v2
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo predecesor: https://huggingface.co/decido-ai/decido-1-web-26b-a4b
- Estudiante rápido: https://huggingface.co/decido-ai/decido-web-v2-fast
- Agente Jev Ultrafast: https://github.com/browser-use/jev-ultrafast
- Dataset NNetNav: https://huggingface.co/datasets/stanfordnlp/nnetnav-live
- Dataset Multimodal-Mind2Web: https://huggingface.co/datasets/osunlp/Multimodal-Mind2Web
