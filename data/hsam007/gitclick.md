# hsam007/Gitclick

## Resumen

Gitclick es un modelo de investigación ("research preview") desarrollado por el usuario hsam007, consistente en un fine-tune de tencent/WeMM-Video-2B. Su propósito es controlar un navegador web a partir de una orden hablada o escrita: el modelo recibe la orden como audio (sin paso separado de reconocimiento de voz), ve la página como un clip de vídeo más una captura de pantalla, y responde con una única acción por paso (clic, escritura, teclado, scroll, navegación, respuesta o espera).

El modelo integra arquitectura multimodal de vídeo, audio e imagen con un pipeline image-text-to-text y etiquetas propias de agentes GUI (computer-use, gui-grounding, streaming). Su relevancia actual reside en el enfoque de streaming: el motor consulta al modelo unas cuatro veces por segundo y este devuelve `wait()` hasta que la orden está completa y la página lista, eliminando el esquema clásico de turnos. Fue entrenado y probado exclusivamente sobre github.com, por lo que es una prueba de concepto acotada más que un agente generalista.

El checkpoint completo ocupa 6,6 GB en el repositorio y declara 3.283.624.264 parámetros según los metadatos del Hub. La licencia es Apache 2.0 y el código de servicio, cliente Mac y entrenamiento se distribuye aparte en un repositorio de GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal (vídeo, audio, imagen y texto) basada en tencent/WeMM-Video-2B; etiqueta de arquitectura `qwen3_5` en el Hub |
| Parametros totales | 3.283.624.264 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor solo menciona inferencia en bfloat16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de tencent/WeMM-Video-2B, un modelo multimodal de vídeo, y añade entrada de audio para la orden hablada. En cada paso la entrada sigue un orden fijo: un clip de vídeo de lo ocurrido desde la acción anterior (8 fotogramas por segundo), una captura de pantalla actual de 1280 x 800, la orden (audio de 16 kHz o texto) y un bloque de texto con el historial de acciones previas. La salida es exactamente una acción con coordenadas en una rejilla de 0 a 1000 sobre la captura.

El entrenamiento combina tres fuentes: tareas grabadas sobre páginas públicas de GitHub mediante un grabador scriptado que conduce un navegador real a 1280 x 800 (incluyendo episodios con un paso erróneo deliberado y su recuperación), datos de señalamiento de un solo clic procedentes de OS-Atlas en las fases tempranas, y filas de streaming obtenidas al trocear las tareas grabadas en momentos, incluidas aquellas en las que la respuesta correcta es `wait()`. Todos los comandos hablados son sintéticos, generados con voces Kokoro y, en la mayoría de los clips, pasados por una simulación de micrófono de portátil (ganancia, silencios, reverberación, limitación de banda y ruido de fondo). No se usaron grabaciones de usuarios reales y las voces de prueba quedaron fuera del entrenamiento. No se detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de una acción discreta por paso: `click(x, y)`, `type("text")`, `key("enter")`, `scroll(x, y, "down"/"up", n)`, `back()`, `answer("text")`, `done()` y `wait()`.
- Comprensión de órdenes habladas directamente desde audio a 16 kHz, sin transcripción intermedia.
- Comprensión de vídeo (8 fps) y de capturas de pantalla de 1280 x 800 para localizar controles y seguir cambios de estado.
- Localización de objetivos descritos por nombre o por posición relativa ("abre el tercer issue").
- Modo streaming: consultas a 4 Hz con respuesta `wait()` mientras la orden no ha terminado o la página no está estable.
- Respuesta a preguntas leyendo el contenido de la página mediante `answer("text")`.
- Recuperación tras pasos erróneos, aprendida de episodios de entrenamiento con errores deliberados.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Automatización de tareas repetitivas en GitHub: abrir pestañas, localizar issues o pull requests y navegar entre ellos mediante órdenes habladas, aprovechando que el modelo fue entrenado sobre la estructura real de esas páginas.
- Asistente de accesibilidad por voz: un usuario dicta una orden y el cliente Mac ejecuta la acción en el navegador, con una latencia mediana de unos 0,7 s desde el fin del habla hasta la primera acción.
- Navegación por streaming en tiempo real: el motor consulta al modelo cuatro veces por segundo, de modo que la acción se dispara justo al terminar la orden, sin esquema de turnos.
- Extracción de información de una página: el modelo devuelve `answer("text")` con la respuesta leída directamente del contenido visible cuando la orden es una pregunta.
- Recuperación de errores en flujos de varios pasos: ante un clic fallido o una página inesperada, el historial de acciones previas permite al modelo corregir el rumbo, capacidad reforzada con episodios de entrenamiento que incluyen fallos deliberados.
- Evaluación de agentes GUI en investigación: el harness incluye grabadores de datos y herramientas de prueba, útil para reproducir los experimentos sobre repositorios retenidos.
- Prototipado de agentes de navegador con entrada de voz: el servidor TCP en 127.0.0.1:8132 y el cliente Mac sirven como base para integrar control por voz en un flujo de trabajo local.

## Benchmarks y rendimiento

| Prueba | Condiciones | Resultado |
|---|---|---|
| Tareas multi-paso, streaming, orden escrita | 120 tareas en 20 repositorios retenidos en github.com en vivo (navegador sin sesión); una tarea de navegación solo cuenta como éxito si termina con `done()` en la página correcta | 115 de 120 |
| Tareas multi-paso, streaming, orden hablada | Las mismas 120 tareas con la orden pronunciada | 101 de 120 |
| Tiempo hasta la primera acción | Prueba hablada anterior; motor y navegador en una misma máquina con una GPU y sin red intermedia | Mediana de unos 0,7 s |
| Tareas "abre el N-ésimo elemento" | 158 tareas en repositorios retenidos en github.com en vivo, una llamada al modelo por paso (sin streaming) | 107 de 158 |
| Clics con nombre | 150 comandos de un paso que nombran un control visible, en capturas de páginas retenidas de GitHub, con el prompt del motor de streaming | 145 de 150 escritos, 116 de 150 hablados |
| Objetivos descritos | 307 comandos de un paso en capturas de 25 sitios web (167 en github.com, en 6 repositorios retenidos; 140 en otros 24 sitios) que describen un control en lugar de nombrarlo | Dato no disponible (la información proporcionada se corta antes del resultado) |

## Requisitos de hardware

- El servidor de streaming consumió aproximadamente 8 GB de memoria de GPU en bfloat16 según el autor.
- GPU recomendadas: no se especifican modelos concretos; el autor solo indica "una GPU" para la medición de latencia.
- No se indica si cabe en GPU de consumo; con unos 8 GB en bfloat16, cabría en tarjetas con al menos ese margen, pero no es un dato confirmado por el autor.
- Opciones de despliegue: servidor de streaming propio (`wemm_stream.py`, TCP en 127.0.0.1:8132) y uso desde Python mediante el wrapper `gh_agent.Model`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: mediana de aproximadamente 0,7 s desde el final del habla hasta la primera acción, con motor y navegador en la misma máquina y sin red intermedia. No hay datos de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gitclick (hsam007) | 3.283.624.264 | No disponible | Vídeo, imagen, audio y texto | Apache 2.0 | Hugging Face y código en GitHub |
| tencent/WeMM-Video-2B (modelo base) | No disponible en la información proporcionada | No disponible | Vídeo, imagen y texto (audio no confirmado) | No disponible | Hugging Face |
| OS-Atlas (fuente de datos de señalamiento) | No disponible | No disponible | Imagen y texto | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Entrenado y probado exclusivamente en github.com; el propio autor advierte de leer los límites antes de usarlo. En los 307 comandos sobre 25 sitios web no se ofrece resultado en la información disponible.
- Es una vista previa de investigación, no un producto listo para producción.
- Solo soporta inglés.
- Los comandos hablados de entrenamiento y prueba son sintéticos (voces Kokoro con simulación de micrófono); el rendimiento con voz real de usuario no está medido.
- No se usaron grabaciones de usuarios reales en el entrenamiento, lo que limita la cobertura de variabilidad real de habla y entornos.
- La tasa de éxito en tareas de orden hablada (101 de 120) y en clics hablados (116 de 150) es sensiblemente inferior a la de orden escrita, lo que indica mayor fragilidad ante entrada de audio.
- Las tareas "abre el N-ésimo elemento" solo alcanzan 107 de 158, un punto débil claro en razonamiento sobre listas.
- Riesgo de alucinación en `answer("text")`: la respuesta se lee de la página y no hay verificación externa indicada.
- El código de servicio y el cliente requieren `trust_remote_code=True` y permisos específicos de macOS (micrófono, control del navegador), lo que añade superficie de riesgo operativo.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan sesgos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hsam007/Gitclick
- Modelo base: https://huggingface.co/tencent/WeMM-Video-2B
- Repositorio del harness (servidor, cliente Mac, entrenamiento y herramientas): https://github.com/hsamrat007/Gitclick
