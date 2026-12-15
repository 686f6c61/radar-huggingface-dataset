# Freddiex/wintermute-v3

## Resumen

Wintermute v3 es un repositorio de investigación publicado por el usuario Freddiex en Hugging Face que, según su propia model card, constituye un "research placeholder": no existe implementación ni release asociada. El proyecto explora una idea concreta: hasta qué punto el comportamiento cotidiano de un agente puede ser gestionado por un controlador neural independiente de un modelo de lenguaje, en lugar de delegar todas las decisiones en el LLM.

La propuesta se centra en lo que el autor denomina "agent harness" y "neural control": un controlador que detecte eventos rutinarios (por ejemplo, un bucle de reintentos ante un error repetido de una herramienta), responda de forma adecuada y decida cuándo escalar al usuario o invocar al modelo de lenguaje. El repositorio incluye una hoja de ruta de experimentos priorizados, principios de diseño y referencias a versiones anteriores del proyecto (v1, v2, v2.9.1 y el proyecto Neuromancer).

No hay pesos, arquitectura definida, tamaño de parámetros ni datos de entrenamiento publicados. El tamaño del repositorio es de 0.0 GB y las descargas y likes registrados son cero. Su relevancia es exclusivamente como documento de diseño de investigación, no como modelo utilizable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (propuesta conceptual de controlador neural; sin implementación) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (según metadatos) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no contiene pesos; tamaño 0.0 GB) |

## Arquitectura y entrenamiento

No se ha publicado ninguna arquitectura implementada. La model card describe únicamente un marco conceptual: un controlador neural que gestiona decisiones locales del agente (selección de herramientas, construcción de observaciones, memoria, planificación y recuperación) mientras el host mantiene el control de E/S física, credenciales, permisos y límites de recursos. El documento menciona explícitamente la posibilidad de usar aprendizaje por refuerzo con recompensas verificables (RLVR) para decisiones acotadas de recuperación, memoria y planificación, y aprendizaje continuo a partir de correcciones consentidas del usuario, pero todo ello aparece como experimento futuro, no como entrenamiento realizado.

El punto de partida propuesto es el "Wintermute v2.9.1 neural candidate", disponible según el autor con código fuente y pesos automáticos en el repositorio de Wintermute v2, junto con la referencia publicada v2.5.0 para comparaciones controladas. No se proporcionan cifras de tokens de entrenamiento, composición del dataset ni detalles de ajuste (RLHF, DPO u otros).

## Capacidades

- No hay un modelo desplegable con capacidades verificadas; el repositorio es un marcador de investigación sin implementación.
- Capacidades propuestas en la hoja de ruta: detección de fallos repetidos de herramientas, distinción entre resultados parciales y éxito, respuesta a plazos (deadlines), solicitud de entrada faltante y decisión de cuándo despertar al LLM.
- Gestión de memoria con políticas de retención y recuperación (menciona "Spotlight retention") comparadas frente a recencia y búsqueda convencional.
- Planificación con modo daemon opcional: trabajos puntuales y recurrentes, esperas largas, cancelación, pausa, reanudación y apagado.
- Preferencias explícitas por usuario (verbosidad, interrupción, presentación) con inspección, corrección y reinicio.
- Soporte de entrada multimodal, voz y nuevas herramientas, listado como prioridad 3 de la hoja de ruta.
- Edición recursiva y múltiples agentes, listado como prioridad 4.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento en un modelo concreto.

## Casos de uso

- Control de bucles de reintentos en agentes: según la model card, el controlador podría detener un bucle cuando una herramienta devuelve el mismo error repetidamente, conservar la evidencia útil y pedir aclaración al usuario. Sería adecuado porque el objetivo declarado es reducir intentos redundantes y escalaciones perdidas frente a una regla fija de reintentos.
- Tareas programadas sin trabajo pendiente: el documento propone que el controlador pueda esperar sin generar tokens, lo que resultaría útil en agentes daemon que sondean colas o calendarios y necesitan minimizar consumo cuando no hay nada que hacer.
- Recuperación tras fallo de proceso: la hoja de ruta incluye persistir estado de sesión y recibos de efectos, con pruebas de caídas antes, durante y después de efectos, para evitar repetir escrituras cuyo resultado es incierto.
- Gestión de memoria de agente a largo plazo: comparar políticas de retención y recuperación bajo presupuestos iguales de almacenamiento y contexto, aplicable a asistentes que deben recordar evidencia relevante y olvidar la irrelevante.
- Personalización por usuario: preferencias explícitas de verbosidad e interrupción con mecanismos de inspección y reinicio, aplicable a asistentes conversacionales con múltiples usuarios.
- Orquestación de múltiples agentes: la prioridad 4 de la hoja de ruta plantea edición recursiva y varios agentes, midiendo si las ganancias persisten en tareas no vistas tras contabilizar costes de coordinación y verificación.
- Integración con un worker LLM: el proyecto Neuromancer se describe como integración separada para acoplar el controlador a un worker, manteniendo Wintermute testeable con respuestas guionizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de ningún otro conjunto de evaluación, y el repositorio no contiene pesos con los que medir rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no existir pesos publicados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; el repositorio no contiene artefactos desplegables.
- Latencia y throughput estimados: no disponible. La hoja de ruta menciona que se medirán latencia de cola, memoria pico, tamaño del binario y consumo en reposo en experimentos futuros, pero no hay cifras.

## Comparativa con modelos similares

No disponible. No se identifican modelos comparables en la información proporcionada, ya que Wintermute v3 no es un modelo de lenguaje con pesos publicados sino un documento de propuesta de investigación. Las únicas referencias del propio autor son versiones anteriores del mismo proyecto (Wintermute v1, v2, v2.5.0, v2.9.1 y Neuromancer), sin datos de rendimiento comparables.

## Limitaciones y advertencias

- El repositorio es explícitamente un "research placeholder": no hay implementación ni release, por lo que no puede usarse en producción ni evaluarse empíricamente.
- Tamaño del repositorio de 0.0 GB: no contiene pesos ni código ejecutable.
- Licencia no disponible: no se especifican condiciones de uso comercial ni de redistribución.
- Idioma declarado únicamente inglés; no hay información sobre capacidades multilingües.
- Las afirmaciones sobre aprendizaje por refuerzo con recompensas verificables, aprendizaje continuo y controlador neural son propuestas, no resultados; existe riesgo de que los experimentos no se materialicen o no reproduzcan las hipótesis.
- La model card advierte de que las acciones ambiguas o consecuentes requieren confirmación explícita y que los permisos nunca deben inferirse de las preferencias del usuario; cualquier implementación futura deberá respetar esa separación.
- Sin datos de sesgo, alucinación ni robustez, al no existir modelo entrenado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Freddiex/wintermute-v3
- Hub de investigación: https://huggingface.co/Freddiex/wintermute
- Wintermute v1: https://huggingface.co/Freddiex/wintermute-v1
- Wintermute v2: https://huggingface.co/Freddiex/wintermute-v2
- Candidato neural v2.9.1: https://huggingface.co/Freddiex/wintermute-v2/blob/main/releases/2.9.1/README.md
- Neuromancer: https://huggingface.co/Freddiex/neuromancer
- Imagen de la hoja de ruta (ruta relativa en el repositorio): assets/control-loop.png
