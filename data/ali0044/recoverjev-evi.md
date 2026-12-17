# Ali0044/RecoverJEV-EVI

## Resumen

RecoverJEV-EVI es un modelo probabilistico de decision para agentes de IA que usan herramientas, desarrollado por Ali Khalid Ali Khalid (usuario Ali0044 en Hugging Face) y publicado bajo licencia Apache 2.0. Su proposito es estimar si merece la pena lanzar otra peticion cuando falla una lectura primaria de un feed de pedidos: puede reintentar la lectura principal, verificar contra una referencia, devolver las filas o escalar la decision a un humano. No es una red neuronal: se apoya en tablas de transiciones aprendidas y planificacion recursiva con utilidad esperada, y no requiere runtime neural ni GPU.

La version 1.0.0 incluye dos variantes: FactorialEVI (por defecto) y LinkedEVI (modelo de comparacion). Ambas comparten interfaz y se distribuyen como wheel de Python para 3.10 o superior, con pesos en JSON. El modelo esta pensado para reproducir el estudio RecoverJEV, comparar politicas de recuperacion bajo una tarifa simulada o prototipar un agente supervisado de solo lectura con el esquema de pedidos estudiado. El propio autor advierte de que la fiabilidad en produccion no esta establecida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Planificador probabilistico basado en tablas de transiciones aprendidas y planificacion recursiva (no es un transformer ni una red neuronal) |
| Parametros totales | No disponible (los pesos son tablas JSON; no se declara un recuento de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el estado se resume en un historial inmutable de observaciones y acciones) |
| Tipos de cuantizacion | No aplica (no hay pesos numericos de red que cuantizar) |
| Idiomas soportados | No disponible (las entradas son campos estructurados y codigos de estado) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tablas JSON empaquetadas en wheel Python (`recoverjev_evi-1.0.0-py3-none-any.whl`) |

## Arquitectura y entrenamiento

El modelo recibe una `Observation` que describe una lectura de pedidos: estado (`ok`, `timeout`, `more` o `rate_limit`), recuentos esperados y recibidos, filas con ID entero, cantidad, precio unitario, total, moneda y version, evidencia de verificacion (`Evidence` con resultado, referencia, version y digest), estado de paginacion (cursor y rutas visitadas), presupuesto (`verification_latency_ms`, `remaining_steps`, `retries_left`, `checks_left`) e historial inmutable (`RecoveryHistory`). Ademas se evaluan 14 indicadores de integridad, como IDs contiguos y ordenados, aritmetica de filas, moneda EGP, versiones, estado del cursor, acuerdo de digest y origen declarado de la referencia. La clave de busqueda se forma con estados publicos previos y acciones de adquisicion; una clave desconocida devuelve `ESCALATE`, activa la bandera de fallback y no produce estimacion de correccion.

El calculo combina correccion suavizada y transiciones empiricas: \(p_h = (N_{\mathrm{correct}}(h)+1)/(N(h)+2)\) y \(P(h'\mid h,a) = N(h,a,h') / \sum_x N(h,a,x)\). El planificador recursivo evalua \(Q(h,a) = \sum_{h'} P(h'\mid h,a)[\max_b Q(h',b) - C(h,a,h')]\) y elige \(\pi(h) = \arg\max_a Q(h,a)\). El handoff puntua -0,20 y una liberacion elegible puntua \(2p_h - 1\); solo se libera una respuesta validada. Se excluyen adquisiciones con cargo en peor caso de 1,20 o mas. VERIFY presupuesta dos peticiones, con cargos reales de una o dos. La ultima decision se reserva para detener. En empates el orden de preferencia es ESCALATE, CONTINUE, RETRY, VERIFY.

En entrenamiento, cada brazo agrupo 3.840 inicios emparejados en cinco corpus generados. LinkedEVI vinculo la disponibilidad de la referencia a la disponibilidad de la primaria, mientras que FactorialEVI observo las cuatro combinaciones. Cada variante aprendio de ramas factibles de la misma tarea de tres decisiones. La release copia sin cambios las tablas JSON originales ajustadas. La evaluacion comparo siete politicas sobre 5.760 casos ordinarios generados en 60 bloques completos, cruzando disponibilidad de servicio, calidad potencial de la referencia, probabilidad de reintento y seis bandas de precio simuladas; las comparaciones pareadas de utilidad remuestrearon los bloques 10.000 veces. Un bloque se ejecuto ademas sobre HTTP local con calificacion en SQLite.

## Capacidades

- Decision probabilistica entre reintentar la lectura primaria, verificar contra una referencia, devolver las filas o escalar.
- Estimacion de correccion por historial publico y planificacion recursiva con utilidad esperada y costes.
- Gestion explicita de presupuestos: pasos restantes, reintentos, comprobaciones y latencia de verificacion.
- Control de integridad mediante 14 indicadores (IDs contiguos, aritmetica de filas, moneda EGP, versiones, cursor, digest, origen de la referencia).
- Bloqueo de liberacion ante evidencia ausente, cursor abierto o repetido, o respuesta no validada.
- Fallback explicito (`ESCALATE` con bandera) ante estados o claves de historial desconocidos.
- No dispone de generacion de texto, razonamiento general, codigo, matematicas, vision, tool calling generativo ni capacidades multilingues; el llamador ejecuta las herramientas y aporta las respuestas reales.

## Casos de uso

- Reproduccion del estudio RecoverJEV: instalar el wheel y ejecutar las variantes FactorialEVI y LinkedEVI sobre los mismos casos para replicar las comparaciones de utilidad del paper.
- Comparacion de politicas de recuperacion bajo tarifa simulada: variar los costes en milisegundos y observar cuando el planificador prefiere VERIFY, RETRY o ESCALATE.
- Prototipo de agente supervisado de solo lectura: integrar el modelo como capa de decision ante timeouts o rate limits en un servicio de consulta de pedidos con el esquema estudiado (ID, cantidad, precio, total, moneda, version).
- Auditoria de integridad de respuestas: usar los 14 indicadores para bloquear liberaciones con IDs no contiguos, aritmetica inconsistente, cursores abiertos o digests que no coinciden.
- Gestion de presupuestos en pipelines de recuperacion: limitar pasos, reintentos y comprobaciones, y reservar la ultima decision para detener, evitando bucles de peticiones.
- Simulacion de entornos con fallos independientes: evaluar si un fallo primario debe desanimar una comprobacion de referencia cuando los servicios pueden fallar de forma independiente, usando FactorialEVI frente a LinkedEVI.
- Validacion en entorno local: ejecutar un bloque sobre HTTP local con calificacion en SQLite para comprobar el comportamiento antes de integrarlo en un sistema mayor.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa de politicas con columnas "Policy", "Mean utility", "Correct", "Wrong" y "Coverage", pero los valores numericos no estan disponibles en la informacion proporcionada. Si se indica que la evaluacion cubrio 5.760 casos generados en 60 bloques, con 10.000 remuestreos pareados y un bloque ejecutado sobre HTTP local con SQLite.

## Requisitos de hardware

- Inferencia en CPU: el modelo no requiere GPU ni runtime neural; el wheel es `py3-none-any`.
- Python 3.10 o superior en un entorno limpio.
- VRAM estimada: no aplica (0 GB); los pesos son tablas JSON de tamano reducido (el repositorio ocupa aproximadamente 0,0 GB).
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer, incluidos portatiles sin GPU.
- Opciones de despliegue: instalacion del wheel con `pip`; ejecucion local sin red ni framework; carga opcional desde Hugging Face Hub con `huggingface_hub>=1.0,<3`, con descarga fijada a la revision `v1.0.0`, cache local y carga offline.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RecoverJEV-EVI (FactorialEVI) | Planificador probabilistico con tablas de transiciones | No disponible | No disponible | Apache 2.0 | Wheel Python en Hugging Face |
| RecoverJEV-EVI (LinkedEVI) | Variante de comparacion con referencia ligada a la primaria | No disponible | No disponible | Apache 2.0 | Incluida en el mismo wheel |
| Modelos LLM de decision con tool calling | Transformer generativo | No disponible | No disponible | Variable | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables externos en la informacion proporcionada.

## Limitaciones y advertencias

- La fiabilidad en produccion no esta establecida; las tablas estan especializadas en el entorno de observacion, evidencia y costes estudiado.
- Quedan fuera de la evaluacion la operacion autonoma sobre APIs arbitrarias, las operaciones de escritura, las decisiones financieras y la liberacion no supervisada de registros no confiables.
- Un nombre de fuente declarado no prueba independencia; las aplicaciones deben establecer la confianza por separado.
- La estimacion de correccion es una frecuencia para un historial publico y no certifica filas individuales.
- Los estados no representados y las claves de historial desconocidas provocan `ESCALATE` con bandera de fallback y sin estimacion.
- La evidencia ausente, un cursor abierto o repetido, o una respuesta no validada bloquean la liberacion.
- El benchmark no mide prevalencia en despliegue real.
- Sesgos conocidos y riesgo de alucinacion: no disponibles (el modelo no genera texto libre).
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y avisos correspondientes.

## Enlaces

- Hugging Face: https://huggingface.co/Ali0044/RecoverJEV-EVI
- Estudio RecoverJEV: https://github.com/Alouakhalid/RecoverJEV
- Wheel de la release v1.0.0: https://huggingface.co/Ali0044/RecoverJEV-EVI/resolve/v1.0.0/dist/recoverjev_evi-1.0.0-py3-none-any.whl
- Figura de arquitectura: https://huggingface.co/Ali0044/RecoverJEV-EVI/resolve/main/figures/architecture.png
