# Luciano665/residual-scream-looped-lens

## Resumen

Residual Scream es el conjunto de pesos presentado por el equipo del mismo nombre al NDIF Looped Lens Challenge, un reto de interpretabilidad centrado en modelos con arquitectura en bucle (*looped*). No es un modelo de lenguaje completo, sino un artefacto de interpretabilidad: una colección de "mapas de reinicio" (*restart maps*) de bajo rango que se aplican al estado oculto de `thinkingmachines/Inkling-2-Mini` en visitas concretas de sus capas para forzar una lectura intermedia determinada.

Técnicamente, cada mapa modifica el estado `h` en la última posición del prompt mediante una actualización de rango k (32 o 64) sobre la dimensión 2304: `h' = rms(h) * (x + x X_v Y_v + z_v)`, donde `x = h / rms(h)`. El modelo base continúa su ejecución normal desde ese estado modificado. La entrada v13, la enviada al tablero público, obtuvo 0,9797 como mejor puntuación.

La relevancia del artefacto es doble: por un lado, documenta de forma inusualmente honesta las limitaciones de la técnica (los mapas no leen el estado de forma aislada, sino que dependen fuertemente del resto del prompt); por otro, incluye experimentos propios sobre cuánta perturbación es realmente necesaria y dónde almacena el bucle su trabajo entre pasadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapas de reinicio de bajo rango sobre el estado oculto de un transformer en bucle (modelo base: `thinkingmachines/Inkling-2-Mini`) |
| Parametros totales | No disponible (el repo ocupa 0,0 GB; los ficheros contienen matrices `X_v`, `Y_v`, `z_v` de rango k = 32 o 64 sobre dimensión 2304) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los mapas se almacenan en media precisión (*half precision*) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`restart-v13.safetensors` y variantes de investigación) |

## Arquitectura y entrenamiento

El método no es original del equipo: se basa en el "general restart map" descrito por el equipo mingly en `mlyang721/inkling2-gated-translator-lens`, consistente en un cambio de bajo rango al estado en una visita de capa, tras el cual el modelo ejecuta sus capas restantes. Las compuertas aritméticas y las lecturas posteriores al bucle provienen de otros equipos, y la familia de entrenamiento "stay still" de `self_raw` de Billy1900. Residual Scream escribió su propio código, construyó sus propios prompts de entrenamiento y entrenó sus propios pesos.

La entrada v13 aplica siete lecturas por pregunta: en las visitas 34, 36 y 40 (tercera pasada del bucle) usa mapas generales o mapas aritméticos según una compuerta de regresión logística sobre el estado normalizado que entra en la visita 34 (`gate_w`, `gate_b`, umbral `gate_t` = 0), aplicada con `torch.where` en NDIF sin ramificación sobre el texto del prompt; en las visitas 38 y 39 usa mapas entrenados adicionalmente con palabras largas mal escritas; y en las visitas 43 y 44 (después del bucle) usa mapas de rango 64 entrenados en el prompt posterior al bucle. El equipo midió que el cambio que introduce el mapa es de 3 a 4 veces el tamaño del estado y apunta en dirección casi idéntica para todos los prompts (coseno medio de 0,88 a 0,94 sobre 300 prompts).

En su propio experimento de "stay still", reentrenaron los mapas generales de 34, 36 y 40 añadiendo 3.800 filas de prefijos de WikiText-2 (30 % en formato chat) con pérdida de divergencia KL respecto al modelo sin editar. El resultado: la tasa de conservación del siguiente token original sube del 5,5 % / 3,5 % / 7,0 % (v13) al 62,5 % / 69,0 % / 74,5 % con rango 64 y 600 pasos, mientras la puntuación de la tarea se mantiene dentro de unos pocos puntos (1.261 frente a 1.263 preguntas acertadas de 1.468).

## Capacidades

- Generación de lecturas intermedias (*readouts*) del estado oculto de Inkling-2-Mini en visitas concretas de capa (34, 36, 38, 39, 40, 43, 44).
- Enrutado condicional mediante compuerta logística entre mapas generales y mapas aritméticos en las visitas 34, 36 y 40.
- Soporte de ejecución remota en NDIF con operaciones `torch.where` sin ramificación sobre el texto del prompt.
- Mapas especializados por tipo de tarea: palabras largas mal escritas (visitas 38 y 39), sumas de fracciones (`restart-r7mix`), preguntas de "favorito" etiquetadas por el modelo (`restart-r6mix`), pareados (`restart-r23`) y un conjunto equilibrado instrumento/deporte (`restart-b1`).
- No es un modelo generativo: no produce texto libre ni dispone de tool calling, capacidades de agente ni soporte multilingüe propio.

## Casos de uso

- Investigación en interpretabilidad de modelos en bucle: aplicar los mapas para obtener lecturas controladas del estado en visitas específicas y estudiar qué información transporta el bucle entre pasadas.
- Reproducción de resultados del NDIF Looped Lens Challenge: cargar `restart-v13.safetensors` fijado al commit `92fd7935f4e5572ea71a91252cd10c40372ec975` para replicar la puntuación de 0,9797 en el tablero público.
- Análisis de la dependencia del prompt en las lecturas: el propio equipo documenta pruebas de intercambio (*swap test*) donde el estado del prompt X se inserta en el prompt Y; útil para diseñar experimentos que separen la contribución del estado local frente a la del contexto.
- Estudio de perturbación mínima: usar `restart-v15.safetensors` (mapas "stay still" de rango 64, 600 pasos) como línea base de investigación para medir cuánta alteración del estado es necesaria para mantener la puntuación de la tarea.
- Comparación de familias de mapas por tipo de tarea: los ficheros `restart-r1`, `restart-r2`, `restart-r23`, `restart-r6mix` y `restart-r7mix` permiten analizar cómo cambia el comportamiento según el conjunto de entrenamiento (pareados, palabras mal escritas, sumas de fracciones, preguntas de favorito).
- Auditoría de metodología: el artefacto sirve como caso de estudio de buenas prácticas (créditos explícitos, divulgación de que los datos de test propios se usaron para elegir rondas de entrenamiento, y advertencia de que las cifras de los ficheros mixtos son optimistas).

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Tablero público NDIF Looped Lens Challenge (v13) | 0,9797 (mejor puntuación) |
| Entrada v11 (`restart-r6mix`) | 0,9667 |
| Entrada v14 (`restart-b1`) | 0,9700 (dataset B sube, dataset D baja ~3 preguntas) |
| Preguntas de test propias acertadas (v13) | 1.261 de 1.468 |
| Preguntas de test propias acertadas (v15, rango 64, 600 pasos) | 1.263 de 1.468 |
| Tipos de pregunta no vistos en entrenamiento | 322 de 347 (v13: 324) |
| Conservación del siguiente token en WikiText-2 (visitas 34 / 36 / 40) | 5,5 % / 3,5 % / 7,0 % (v13); 62,5 % / 69,0 % / 74,5 % (v15) |
| Prueba de intercambio, estado principal solo dentro de Y | 86 % nombra Y, 0 % nombra X |
| Prueba de intercambio, mensajes del bucle solo dentro de Y | 87 % nombra Y, 0 % nombra X |
| Prueba de intercambio, estado principal + snapshots + mensajes dentro de Y | 86 % nombra Y, 1 % nombra X |
| Prueba de intercambio en contexto "Answer:" (estado principal solo) | 1 % nombra Y, 7 % nombra X |
| Prueba de intercambio en contexto "Answer:" (los tres elementos) | 1 % nombra Y, 17 % nombra X |
| Prueba de intercambio en contexto "Answer:" sin mapa | 0 % nombra Y, 14 % nombra X |
| Mapas entrenados sin prompt alrededor del estado cambiado | 42 % de acierto en visitas 34-40 y 56 % en visitas 41-46, frente al 83 % de estos mapas |

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,0 GB y solo contiene los tensores de los mapas; el requisito real viene determinado por el modelo base `thinkingmachines/Inkling-2-Mini`, cuyas especificaciones no se detallan en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ejecución en NDIF (el equipo menciona explícitamente `torch.where` en NDIF); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Luciano665/residual-scream-looped-lens | Mapas de reinicio sobre Inkling-2-Mini | No disponible | No disponible | 0,9797 en tablero público (v13) | MIT | Hugging Face |
| mlyang721/inkling2-gated-translator-lens | Mapas de reinicio sobre Inkling-2-Mini (método original) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| thinkingmachines/Inkling-2-Mini | Modelo base en bucle | No disponible | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Los mapas no son una lectura del estado `h` por sí solo: el cambio que introducen es de 3 a 4 veces el tamaño del estado y apunta en dirección casi idéntica para todos los prompts (coseno medio 0,88-0,94).
- Aplicados a texto ordinario que no necesita corrección (200 frases de WikiText-2 reservadas), los mapas de v13 en las visitas 34, 36 y 40 conservan el siguiente token original solo el 5,5 %, 3,5 % y 7 % de las veces.
- En pruebas de intercambio, la lectura nombra el intermedio del prompt Y el 86-88 % de las veces y el del prompt X entre el 0 % y el 1 %: las capas posteriores obtienen gran parte de la respuesta del resto del prompt, no del estado modificado.
- Las cifras propias para los ficheros mixtos son optimistas, porque la ronda de entrenamiento asignada a cada visita se eligió sobre las preguntas de test propias del equipo.
- El equipo advierte de que la muestra de experimentos sobre dónde almacena el bucle su trabajo es pequeña y los números deben tratarse como aproximados.
- El artefacto no es un modelo utilizable para generación de texto, razonamiento, código ni atención al cliente: es material de investigación en interpretabilidad.
- La licencia MIT cubre los pesos del repositorio, pero el uso del modelo base puede estar sujeto a condiciones adicionales no detalladas en la información disponible.
- No se dispone de información sobre sesgos, riesgos de alucinación ni cobertura idiomática, al no ser un modelo de lenguaje desplegable.

## Enlaces

- Hugging Face: https://huggingface.co/Luciano665/residual-scream-looped-lens
- Método original (equipo mingly): https://huggingface.co/mlyang721/inkling2-gated-translator-lens
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
