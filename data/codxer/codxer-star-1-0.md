# codxer/CodXER-Star-1.0

## Resumen

CodXER-Star-1.0 es un modelo de generacion de texto publicado por codxer en Hugging Face el 28 de diciembre de 2026, orientado a ingles y rumano. Segun la model card, combina un transformer denominado "E8" con un componente llamado QAP1PT, donde "1PT" designa un espacio de direcciones procedimental. El generador nativo tiene 28.058.112 parametros aprendidos.

El modelo no se distribuye como pesos abiertos: el repositorio contiene unicamente documentacion, material grafico y mediciones, mientras que la implementacion y los pesos permanecen privados y solo son accesibles a traves del servicio alojado CodXER Chat, con identificador `codxer-star-1.0`. El unico resultado publicado es un experimento de actualizacion de un adaptador sobre copias aisladas del modelo.

Su relevancia actual es limitada y fundamentalmente documental: sirve como referencia de un experimento de ingenieria sobre adaptadores y como caso de estudio de un modelo propietario con repo publico vacio (0,0 GB). No esta pensado para evaluacion de capacidades generales, y la propia model card advierte de que no demuestra razonamiento general, capacidad de programacion ni mejora en conversacion abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denominado "E8" con componente QAP1PT |
| Parametros totales | 28.058.112 parametros aprendidos (generador nativo) |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y rumano (ro) |
| Licencia | No disponible |
| Formato de pesos | No disponible (pesos privados; el repo no los incluye) |

## Arquitectura y entrenamiento

La model card describe una arquitectura de transformer "E8" acoplada a un componente denominado QAP1PT, que incorpora un espacio de direcciones procedimental ("1PT"). No se detallan el numero de capas, dimensiones de atencion, mecanismo de atencion ni datos de entrenamiento (tokens, composicion del dataset, fases de preentrenamiento o ajuste por RLHF/DPO). No hay informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

El unico detalle de entrenamiento publicado corresponde a un experimento con un adaptador de 655.360 parametros entrenables, aplicado sobre una copia aislada del modelo el 28 de diciembre de 2026. Se uso un conjunto sintetico de preguntas sobre capitales nacionales en ingles y rumano (6 ejemplos de entrenamiento, 2 de validacion y 6 de comprobacion de estabilidad). El objetivo era comprobar si una unica actualizacion del adaptador aumentaba la probabilidad asignada a respuestas de referencia manteniendo fijo el transformer. Se verifico que recargar el adaptador reproducia las mismas predicciones y que revertirlo restauraba las originales. El modelo desplegado no recibio esta actualizacion.

## Capacidades

- Generacion de texto en ingles y rumano mediante el servicio alojado CodXER Chat (`codxer-star-1.0`).
- Respuesta a preguntas cortas de tipo factual (por ejemplo, capitales nacionales), segun el conjunto sintetico usado en la evaluacion del adaptador.
- Tareas breves de lenguaje segun las "stability checks" descritas (sin detalle de las tareas).
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la model card indica explicitamente que el experimento no establece razonamiento general.
- Capacidades multilingues limitadas a ingles y rumano.
- Modo "thinking", vision, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Prototipado de integracion con API alojada: usar el identificador `codxer-star-1.0` en CodXER Chat para pruebas de generacion de texto en ingles y rumano, evaluando latencia y formato de salida antes de comprometerse con el servicio.
- Generacion de texto bilingue ingles-rumano en entornos controlados: el modelo esta etiquetado para ambos idiomas, por lo que puede emplearse en tareas de redaccion breve o completado en esos dos idiomas, con revision humana obligatoria.
- Experimentos de actualizacion de adaptadores: el repo documenta un procedimiento de ajuste con adaptador de 655.360 parametros y verificacion de rollback, replicable como metodologia para investigar actualizaciones controladas de modelos alojados.
- Preguntas y respuestas factuales sencillas: el conjunto de evaluacion sobre capitales nacionales muestra el tipo de tarea que el modelo ha sido comprobado a manejar, adecuado para consultas cerradas con respuesta verificable.
- Banco de pruebas de evaluacion de modelos propietarios: al publicar mediciones pero no pesos, sirve como ejemplo de documentacion de evaluacion reproducible (loss media por token antes y despues) para auditorias de proveedores.
- Generacion de texto en un servicio gestionado sin infraestructura propia: al ofrecerse solo como servicio alojado, evita el despliegue de GPU y el mantenimiento de pesos, lo que puede encajar en equipos sin capacidad de inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medicion es el experimento de adaptador de la model card, que no constituye un benchmark comparable:

| Split | Ejemplos | Tokens objetivo | Loss antes | Loss despues | Tokens siguientes correctos antes → despues |
|---|---:|---:|---:|---:|---:|
| Entrenamiento | 6 | 32 | 8.775775 | 8.766542 | 1 → 1 |
| Validacion (held out) | 2 | 12 | 8.097940 | 8.093866 | 0 → 0 |
| Comprobaciones de estabilidad | 6 | 31 | 7.813312 | 7.810536 | 1 → 1 |

La loss es la media del logaritmo negativo de la probabilidad de cada token de referencia, en unidades logaritmicas naturales (menor es mejor). El modelo veia los tokens de referencia precedentes en cada paso. La loss de validacion descendio ligeramente, pero el numero de predicciones correctas en el primer puesto no cambio en ningun split. La model card subraya que este resultado no establece capacidad de razonamiento, programacion ni mejora en chat abierto, y que las puntuaciones del piloto Star EVO no aplican a Star 1.0.

## Requisitos de hardware

- VRAM para inferencia: no disponible. Con 28.058.112 parametros, una estimacion orientativa en fp16 seria de unos 56 MB de pesos mas memoria de activaciones y KV cache, pero no se especifica el formato ni la arquitectura completa.
- GPU recomendadas: no disponibles; el modelo solo se ofrece como servicio alojado en CodXER Chat.
- GPU de consumo: no confirmado, aunque por tamano de parametros cabria en GPU de consumo; la falta de pesos publicos impide verificarlo.
- Opciones de despliegue: no se soportan vLLM, llama.cpp, Ollama ni TGI al no publicarse pesos. Unico acceso mediante el servicio alojado con identificador `codxer-star-1.0`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada modelos comparables de la misma familia o tamano con datos verificables; la unica referencia interna es el piloto Star EVO, que la model card indica que usa un motor distinto y cuyas puntuaciones no son aplicables a Star 1.0.

## Limitaciones y advertencias

- Pesos y codigo privados: el repositorio (0,0 GB) solo contiene documentacion e imagenes. No hay forma de auditar el modelo, cuantizarlo ni ejecutarlo localmente.
- Licencia no especificada: no se indica licencia, por lo que no puede confirmarse el derecho de uso comercial del servicio ni de las salidas.
- Riesgo de alucinacion: la model card recomienda revisar las respuestas generadas antes de confiar en ellas; no se documentan tasas de error.
- Capacidades no demostradas: el experimento publicado solo prueba un mecanismo de actualizacion de adaptador con ejemplos sinteticos; no hay evidencia de razonamiento general, programacion ni conversacion abierta de calidad.
- Contexto e idiomas: se desconoce la longitud de contexto; el soporte linguistico se limita a ingles y rumano, sin datos de calidad por idioma.
- Tamano de la evaluacion muy reducido: 8 ejemplos de entrenamiento y pruebas mas 6 de estabilidad; los resultados no son estadisticamente significativos (las predicciones correctas no cambiaron en ningun split).
- Cita a Star EVO: sus puntuaciones de benchmark no deben atribuirse a Star 1.0, segun el propio autor.
- Metadatos incompletos: a fecha de consulta el modelo registra 0 descargas y 0 likes, y las fechas de creacion y actualizacion son muy recientes, lo que reduce la base de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/codxer/CodXER-Star-1.0
- CodXER Chat: https://codxer.com/chat/
- Datos de evaluacion (benchmarks.csv): https://huggingface.co/codxer/CodXER-Star-1.0/blob/main/benchmarks.csv
- Star EVO: https://huggingface.co/codxer/CodXER-Star-EVO
- Sitio de CodXER: https://codxer.com/
- Privacidad: https://codxer.com/legal/privacy.html
- Imagen del modelo: https://huggingface.co/codxer/CodXER-Star-1.0/resolve/main/codxer-star.png
