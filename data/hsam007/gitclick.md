# hsam007/Gitclick

## Resumen

Gitclick es un modelo de visión-lenguaje orientado a la interacción con interfaces gráficas (GUI), publicado por el usuario hsam007 como vista previa de investigación. Se trata de un fine-tune de tencent/WeMM-Video-2B, un modelo multimodal de aproximadamente 3.280 millones de parámetros que combina audio, vídeo e imagen para ejecutar acciones sobre un navegador web a partir de una orden hablada o escrita.

Su particularidad es que no necesita un paso separado de reconocimiento de voz: ingiere directamente audio de 16 kHz junto con un clip de vídeo de la página (8 fotogramas por segundo) y una captura de pantalla de 1280 x 800, y responde con una única acción discreta (`click`, `type`, `key`, `scroll`, `back`, `answer`, `done` o `wait`). Está diseñado para un bucle de streaming que consulta al modelo unas cuatro veces por segundo, de modo que el modelo devuelve `wait()` hasta que la orden termina y la página se estabiliza.

Es relevante ahora porque propone un enfoque de agente de navegador de bajo coste computacional (unos 8 GB de VRAM en bfloat16) que integra voz y control visual extremo a extremo, publicado con licencia Apache 2.0 pero con un alcance muy restringido: fue entrenado y evaluado exclusivamente sobre github.com.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetada como `qwen3_5` en los metadatos del Hub; multimodal con entrada de audio, vídeo e imagen y código personalizado `trust_remote_code=True`) |
| Parámetros totales | 3.283.624.264 (3,28 mil millones) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en bfloat16 según las instrucciones de uso) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repositorio de 6,6 GB; pesos completos, no adaptador LoRA) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna más allá de la etiqueta `qwen3_5` en los metadatos y del modelo base declarado, tencent/WeMM-Video-2B. El flujo de inferencia descrito en la model card es explícito sobre las modalidades de entrada: un clip de vídeo a 8 fps con lo ocurrido desde la acción anterior, una captura de pantalla de 1280 x 800, la orden (audio de 16 kHz o texto) y un texto con el historial de acciones previas. La salida es una única acción con coordenadas sobre una rejilla normalizada de 0 a 1000. El modelo requiere código personalizado (`trust_remote_code=True`) y no funciona solo con la librería estándar de transformers.

Los datos de entrenamiento proceden de tres fuentes: tareas grabadas automáticamente sobre páginas públicas de GitHub mediante un grabador que conduce un navegador real a 1280 x 800 y registra clip, captura y acción correcta (algunos episodios incluyen un paso erróneo deliberado y su recuperación); datos de señalamiento de un solo clic procedentes de OS-Atlas, usados en las fases tempranas; y comandos de voz exclusivamente sintéticos generados con voces Kokoro, la mayoría pasados por una simulación de micrófono de portátil (ganancia, silencios, reverberación de sala, limitación de banda y ruido de fondo). Además hay filas de entrenamiento específicas para streaming, con momentos en los que la respuesta correcta es `wait()` porque la voz aún no ha terminado o la página no ha cargado. Se declara que no se usaron grabaciones de usuarios reales ni se detalla el número total de tokens, el uso de RLHF/DPO ni innovaciones arquitectónicas adicionales.

## Capacidades

- Percepción multimodal conjunta: audio de 16 kHz, vídeo a 8 fps, captura de pantalla de 1280 x 800 y texto en un mismo paso de inferencia.
- Comprensión directa de voz sin etapa separada de transcripción (según el autor).
- Acciones estructuradas de agente de navegador: `click(x, y)`, `type("text")`, `key("enter")`, `scroll(x, y, "down"|"up", n)`, `back()`, `answer("text")`, `done()` y `wait()`.
- Señalamiento de elementos de interfaz (GUI grounding) mediante coordenadas sobre una rejilla de 0 a 1000.
- Resolución de tareas de múltiples pasos: el modelo recibe el historial (`Previous actions: ...`) y decide el siguiente paso.
- Modo streaming con sondeo aproximadamente cuatro veces por segundo, devolviendo `wait()` mientras la orden o la página están incompletas.
- Respuesta a preguntas sobre el contenido visible de la página mediante la acción `answer("text")`.
- Capacidad de recuperación tras un paso incorrecto (introducida en los datos de entrenamiento).
- Capacidad multilingüe: solo inglés en los datos y la model card.

## Casos de uso

- Automatización de navegación en GitHub: abrir pestañas, navegar a repositorios y ejecutar tareas de varios pasos con un solo comando, aprovechando que el modelo está entrenado específicamente sobre la estructura de github.com y resuelve 115 de 120 tareas de prueba encadenadas.
- Asistencia por voz en escritorio con manos libres: el cliente de macOS reproduce el patrón de "ditado + acción" enviando la orden hablada sin transcripción previa y el modelo ejecuta el control visible, con un tiempo mediano de primera acción de unos 0,7 s en el escenario medido.
- Prototipado de agentes de navegador de bajo coste: los requisitos estimados de 8 GB de VRAM en bfloat16 permiten desplegar el servidor de streaming en una GPU de gama alta de consumo para investigación, sin depender de modelos de decenas de miles de millones de parámetros.
- Investigación en interacción multimodal end-to-end: sirve como banco de pruebas para estudiar cómo se integra audio, vídeo y referencia visual en un único bucle de decisión, con el protocolo TCP de streaming documentado en el repositorio.
- Evaluación de streaming continuo frente a inferencia por turnos: el mecanismo `wait()` permite comparar el comportamiento del modelo en el 58 % de éxito obtenido en tareas de "abrir el N-ésimo elemento" con una sola llamada por paso frente al modo streaming.
- Aplicaciones de accesibilidad: un usuario puede operar una interfaz web con la voz y que el modelo determine la acción siguiente sobre la página visible, siempre que se restringa el dominio a las páginas cubiertas por la validación.
- Señalamiento de controles descritos de forma indirecta (posición relativa, orden, color, icono): útil en flujos donde el texto de la orden no nombra literalmente el elemento y el usuario lo describe por contexto visual.

## Benchmarks y rendimiento

Resultados publicados por el autor para este checkpoint. "Held-out" significa repositorios o sitios web no presentes en el entrenamiento. Las pruebas habladas usaron voces sintéticas excluidas del entrenamiento.

| Prueba | Condiciones | Resultado |
|---|---|---|
| Tareas de múltiples pasos, streaming, orden escrita | 120 tareas en 20 repositorios held-out en github.com en vivo, navegador sin sesión; una tarea de navegación se supera solo si termina en `done()` sobre la página correcta | 115 de 120 |
| Tareas de múltiples pasos, streaming, orden hablada | Mismas 120 tareas con la orden pronunciada | 101 de 120 |
| Tiempo hasta la primera acción | Prueba hablada anterior, de fin de la voz a primera acción, motor y navegador en la misma máquina con una GPU y sin red | Mediana de unos 0,7 s |
| Tareas de "abrir el N-ésimo elemento" | 158 tareas como "open the third issue" en repositorios held-out de github.com, una llamada al modelo por paso (no streaming) | 107 de 158 |
| Clics sobre elementos nombrados | 150 comandos de un paso que nombran un control visible, sobre capturas de páginas held-out de GitHub, con el prompt del motor de streaming | 145 de 150 con orden escrita, 116 de 150 con orden hablada |
| Objetivos descritos | 307 comandos de un paso sobre capturas de 25 sitios web (167 en github.com, en 6 repositorios held-out; 140 en otros 24 sitios) que describen el control de forma indirecta | No disponible (la tabla se corta en la model card proporcionada) |

## Requisitos de hardware

- VRAM estimada: alrededor de 8 GB en bfloat16 según la model card, solo para el servidor de streaming.
- GPU recomendadas: no se especifica una lista. El caso de uso documentado es un servidor GPU remoto único al que el cliente de macOS se conecta por túnel SSH.
- Compatibilidad con GPU de consumo: probablemente sí en GPUs de 12 GB o más en bfloat16, pero no está confirmado por el autor; no se publican datos para cuantizaciones como GGUF o 4 bits.
- Opciones de despliegue documentadas: servidor de streaming en Python incluido en el repositorio (`python -m gitclick.server.stream_server "$PWD/model" --port 8132`) y llamada directa desde Python con la clase `Model`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el código requiere `trust_remote_code=True`.
- Latencia: mediana de aproximadamente 0,7 s desde el fin del habla hasta la primera acción en la configuración de prueba; no se publican cifras de throughput ni de tiempos por llamada fuera del streaming.
- Cliente: macOS con navegador Chromium y micrófono; el README del arnés lista los permisos necesarios.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gitclick (hsam007) | 3,28 mil millones | No disponible | Agente de navegador multimodal (audio, vídeo, imagen) | Apache 2.0 | Hugging Face, pesos completos, 49 descargas |
| tencent/WeMM-Video-2B (base) | No disponible en la información (nombre sugiere 2 B) | No disponible | Modelo multimodal de vídeo generalista | No disponible | Hugging Face |
| OS-Atlas | No disponible | No disponible | Señalamiento de elementos GUI para agentes | No disponible | Usado como fuente de datos de señalamiento |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos的公 publicados sobre modelos comparables de agente de navegador con entrada de voz integrada para establecer una comparación cuantitativa. Los datos anteriores proceden solo de la información de la model card; los campos marcados como no disponibles no aparecen en ella.

## Limitaciones y advertencias

- Ámbito de dominio muy restringido: el modelo fue entrenado y probado exclusivamente en github.com. El comportamiento en otros sitios no está validado y el conjunto "descrito" incluye 140 comandos sobre otras 24 webs sin resultado final publicado en la información disponible.
- Solo inglés: la model card y los metadatos declaran únicamente inglés, y todos los comandos sintéticos se generaron presuntamente en inglés.
- Degradación con entrada hablada: las mismas 120 tareas pasan de 115/120 con orden escrita a 101/120 con orden hablada; en elementos nombrados, de 145/150 a 116/150. La tasa de fallo de reconocimiento intencional de voz es sustancial y mayor en comandos cortos que nombran un control.
- La voz de entrenamiento y prueba es sintética (voces Kokoro con simulación de micrófono). El rendimiento con micrófonos reales configuraciones acústicas distintas y acentos no está medido.
- Riesgo de alucinación: el modelo puede emitir `answer("text")` con contenido leído de la página que no corresponda a lo visible; no se documentan métricas de fidelidad de la respuesta.
- Riesgo de acción equivocada: es un modelo de control de navegador con efecto real sobre el entorno; no se documentan mecanismos de confirmación, límites de seguridad ni políticas de parada más allá de la comprobación de `done()`.
- Estado de "vista previa de investigación": 49 descargas, 0 valoraciones, sin pruebas de producción, sin modelo de seguridad publicada ni evaluación estándar (MMLU, HumanEval, GSM8K no se informe).
- Licencia Apache 2.0 permite uso comercial, pero el modelo base (tencent/WeMM-Video-2B) o los datos derivados (OS-Atlas) podrían imponer condiciones adicionales no indicadas; conviene verificar antes de un uso en producción.
- Requiere código personalizado con `trust_remote_code=True`, lo que implica ejecutar código del repositorio y revisión de seguridad previa.
- No se dispone de información sobre sesgos demográficos, contenido malicioso o robustez frente a páginas adversarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hsam007/Gitclick
- Modelo base: https://huggingface.co/tencent/WeMM-Video-2B
- Repositorio del arnés de Gitclick: https://github.com/hsamrat007/Gitclick
- Fichero de servidor de streaming citado: `gitclick/server/stream_server.py` (dentro del repositorio anterior)
- Cliente de macOS citado: `mac/stream_client.py` (dentro del repositorio anterior)
- No se dispone de enlaces a papers, blogs ni demostraciones en la información proporcionada
