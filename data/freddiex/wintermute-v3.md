# Freddiex/wintermute-v3

## Resumen

Wintermute v3 es un repositorio de investigación publicado por el usuario Freddiex en Hugging Face que, según su propia model card, constituye un "research placeholder": registra experimentos propuestos y no incluye implementación ni pesos publicados. El proyecto explora hasta qué punto el comportamiento cotidiano de un agente puede ser controlado por un controlador neuronal independiente del modelo de lenguaje, en lugar de delegar todas las decisiones en un LLM.

La hipótesis central es que un controlador neuronal especializado puede reconocer eventos rutinarios (errores repetidos de herramientas, tareas programadas sin trabajo, plazos vencidos), responder de forma adecuada y decidir cuándo escalar al usuario o invocar a un worker LLM. El repositorio no contiene arquitectura, parámetros, tokenizador ni ficheros de pesos: el tamaño del repo es de 0,0 GB.

Su relevancia actual es metodológica más que práctica: documenta una hoja de ruta de experimentos (frontera del controlador, CLI neuronal, persistencia y scheduling, memoria y adaptación con RLVR) y sirve como referencia para quienes investigan arquitecturas de agentes con separación entre política neuronal y ejecución determinista del host.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de investigación sin implementación publicada) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (según metadatos del repo) |
| Licencia | No disponible |
| Formato de pesos | No disponible (repo de 0,0 GB, sin ficheros de pesos) |

## Arquitectura y entrenamiento

No hay arquitectura publicada. La model card describe un diseño conceptual en el que un "controlador neuronal" gestiona decisiones de agente (selección de herramientas, construcción de observaciones, memoria, scheduling y recuperación) mientras el host mantiene de forma independiente el I/O físico, la gestión de credenciales, el cumplimiento de recursos y los permisos. El punto de partida previsto es el candidato neuronal Wintermute v2.9.1, con la referencia v2.5.0 conservada para comparaciones controladas.

En cuanto a entrenamiento, la hoja de ruta menciona el uso de aprendizaje por refuerzo con recompensas verificables (RLVR) para decisiones acotadas de recuperación, memoria y scheduling, pero no se especifican volúmenes de datos, composición del dataset, número de tokens ni si se ha ejecutado algún entrenamiento. Tampoco se detallan innovaciones técnicas implementadas: las menciones a comparaciones de cuatro bytes, transferencias enmascaradas, ramas acotadas, kernels opcionales y decodificación especulativa aparecen como objetivos de experimentos futuros, no como características existentes.

## Capacidades

- El repositorio no publica un modelo ejecutable, por lo que no hay capacidades verificables de generación de texto, razonamiento, código o matemáticas.
- Capacidad propuesta: detección de fallos repetidos de herramientas y decisión de detener bucles de reintento, retener evidencia útil y solicitar aclaración.
- Capacidad propuesta: gestión de tareas programadas sin trabajo pendiente, con espera sin generar tokens.
- Capacidad propuesta: scheduling con modo daemon opcional, trabajos únicos y recurrentes, suspensión, reanudación y apagado.
- Capacidad propuesta: persistencia de estado de sesión y recibos de efectos, con comportamiento seguro ante resultados inciertos.
- Capacidad propuesta: políticas de retención y recuperación de memoria (denominadas Spotlight) frente a recencia y búsqueda convencional.
- Capacidad propuesta: preferencias explícitas por usuario (verbosidad, interrupción, presentación) con inspección, corrección y reinicio.
- Capacidad propuesta: operación solo-controlador con el worker LLM no disponible, con confirmación explícita para acciones ambiguas o consecuentes.
- Soporte de tool calling, agentes multi-paso, multimodalidad, voz o audio: no disponible en el estado actual del repositorio.

## Casos de uso

- Investigación sobre separación de responsabilidades en agentes: el repositorio sirve como especificación para comparar un controlador neuronal frente a reglas fijas de reintento en escenarios de fallo repetido de herramientas, midiendo intentos redundantes, escalaciones perdidas y tiempo hasta pedir ayuda al usuario.
- Diseño de agentes con presupuesto de reintentos acotado: la propuesta de mantener permisos y presupuesto idénticos entre controlador y regla fija permite aislar el efecto de la política neuronal en experimentos reproducibles.
- Sistemas de scheduling persistente: la hoja de ruta contempla un daemon con trabajos únicos y recurrentes, alarmas del sistema operativo, zonas horarias, cambios de horario de verano y reglas de recuperación tras saltos de reloj, útil para integrar agentes en tareas periódicas.
- Recuperación segura ante fallos: el diseño de recibos de efectos y pruebas de caídas antes, durante y después de una escritura aborda el problema de no repetir silenciosamente una operación cuyo resultado es incierto.
- Evaluación de políticas de memoria: el plan compara políticas de retención y recuperación frente a recencia y búsqueda convencional bajo presupuestos iguales de almacenamiento y contexto, aplicable a asistentes con memoria de usuario a largo plazo.
- Personalización por usuario: el repositorio propone preferencias explícitas de verbosidad e interrupción con mecanismos de inspección y reinicio, relevante para asistentes que deben adaptarse sin efectos colaterales no deseados.
- Referencia para proyectos de integración: Neuromancer se describe como proyecto separado para acoplar el controlador a un worker, mientras Wintermute debe seguir siendo testeable con respuestas guionizadas, lo que facilita pruebas de integración sin dependencia de un LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos ni arquitectura publicados).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; el repositorio no contiene artefactos desplegables.
- Latencia y throughput: no disponible. La hoja de ruta menciona métricas previstas (latencia de cola, memoria pico, tamaño del binario, consumo en reposo, latencia de despertar), pero no hay mediciones publicadas.

## Comparativa con modelos similares

No disponible. El repositorio no publica un modelo con parámetros, contexto o rendimiento comparables. Las únicas referencias dentro del mismo proyecto son Wintermute v1, v2 (con las versiones 2.5.0 y 2.9.1) y Neuromancer, enlazadas desde la model card, pero no se proporcionan datos comparativos de parámetros, contexto, licencia ni benchmarks.

## Limitaciones y advertencias

- El repositorio es un placeholder de investigación: no hay implementación, pesos ni release, por lo que no puede utilizarse en producción.
- La licencia no está especificada, lo que impide determinar si se permite uso comercial.
- El único idioma declarado en los metadatos es inglés; no hay información sobre multilingüismo.
- No existen datos de sesgos, alucinación o robustez porque no hay modelo entrenado ni evaluado.
- Las capacidades descritas son objetivos de experimentos futuros, no funcionalidades verificadas; tratarlas como tales en cualquier evaluación.
- La model card advierte explícitamente de que nunca deben inferirse permisos a partir de preferencias y de que las acciones ambiguas o consecuentes requieren confirmación explícita; cualquier implementación derivada debe respetar esa separación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopción externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Freddiex/wintermute-v3
- Hub de investigación: https://huggingface.co/Freddiex/wintermute
- Wintermute v1: https://huggingface.co/Freddiex/wintermute-v1
- Wintermute v2: https://huggingface.co/Freddiex/wintermute-v2
- Candidato neuronal v2.9.1: https://huggingface.co/Freddiex/wintermute-v2/blob/main/releases/2.9.1/README.md
- Neuromancer: https://huggingface.co/Freddiex/neuromancer
- Diagrama del bucle de control (PNG): assets/control-loop.png
- Fuente TikZ del diagrama: assets/control-loop.tex
- Diagrama en PDF vectorial: assets/control-loop.pdf
- Diagrama en SVG: assets/control-loop.svg
