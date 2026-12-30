# merkost/parkawhile-sign-reader

## Resumen

Parkawhile sign reader es un modelo de visión artificial especializado en la lectura de señales de estacionamiento en fotografías de la vía pública. Lo desarrolla merkost para su aplicación Parkawhile (parkawhile.app) y esta versión, `signs-2026.12.30`, es la que está en producción en ese servicio. El modelo no se limita a transcribir texto: descompone cada placa en reglas estructuradas (tipo de restricción, límite de tiempo, horario, días, excepciones, fecha de eventos especiales y dirección de la flecha) y asigna una confianza a cada campo.

Técnicamente es un conjunto de redes pequeñas, de unos 12 millones de pesos por conjunto, exportadas a ONNX y pensadas para ejecutarse en un único núcleo de CPU. El repositorio ocupa 0,1 GB y la licencia es Apache 2.0. Está entrenado sobre un dataset propio (`merkost/parkawhile-sign-data`) y cubre principalmente señales de Nueva Gales del Sur (Australia), con soporte opcional para Victoria, Queensland, Australia Occidental, Australia Meridional y el Territorio de la Capital Australiana.

Su relevancia radica en el enfoque de "incertidumbre explícita": en lugar de devolver una lectura cerrada, devuelve un campo `check` con los elementos dudosos y no decide si se puede aparcar. Esa separación entre lectura y decisión, junto con un coste de inferencia mínimo, lo hace útil como componente de un sistema mayor en lugar de como oráculo autónomo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Redes neuronales pequeñas (del orden de 12 millones de pesos por conjunto), exportadas a ONNX |
| Parámetros totales | Aproximadamente 12 millones por conjunto de pesos (dato del autor) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen a texto estructurado, sin ventana de texto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (señales de estados australianos) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ejecutado con onnxruntime) |

## Arquitectura y entrenamiento

El modelo es un conjunto de redes ligeras de visión, de unos 12 millones de pesos, orientadas a detección de placas y extracción de campos estructurados. Se distribuye en formato ONNX y se ejecuta con `onnxruntime` sobre un solo núcleo de procesador, lo que elimina la dependencia de GPU en inferencia. La salida tiene una estructura fija por regla detectada: `box`, `kind`, `limit`, `pay`, `hours`, `publicHolidays`, `atOtherTimes`, `end`, `except`, `arrow`, `confidence`, `check` y `pole`.

El entrenamiento se realizó sobre el dataset `merkost/parkawhile-sign-data`. El autor documenta un conjunto de prueba congelado de 207 fotografías reales tomadas en Chatswood (Sídney) en mayo y junio de 2024, con 367 reglas etiquetadas manualmente a partir de las propias fotografías (no verificadas de forma independiente). Las posiciones de las etiquetas se anotaron de forma aproximada, en décimas de la foto. El autor advierte explícitamente de que el conjunto de prueba no es ciego: las fotografías nunca se usaron en el entrenamiento, pero los errores observados se emplearon para adaptar los datos de práctica y para aceptar o retener versiones. No se proporcionan datos sobre el número de tokens, la composición del dataset de entrenamiento ni sobre uso de RLHF o DPO, que en este dominio de visión aplicada no son aplicables al formato habitual.

## Capacidades

- Detección de todas las placas de estacionamiento presentes en una fotografía y lectura individual de cada una.
- Clasificación del tipo de regla: prohibido parar, prohibido aparcar, aparcar, clearway, zona de carga, zona de autobuses y taxis, entre otras.
- Extracción de límite de tiempo, indicación de parquímetro o ticket, días y horas de aplicación, fechas de señales de eventos especiales y personas exceptuadas.
- Interpretación de la dirección de la flecha (`arrow`).
- Salida con confianza por campo (`kind`, `limit`, `pay`, `hours`, `arrow`, `except`) y campo `check` con los elementos que el modelo no da por seguros.
- Modo multestado mediante la opción `--state` (VIC, QLD, WA, SA, ACT); por defecto trabaja con las señales de Nueva Gales del Sur.
- Inferencia en un solo núcleo de CPU, sin GPU.
- Despliegue como línea de comandos (`read.py`) o como servicio HTTP con Uvicorn (`ml.serve.app:app`), con `POST` sobre `http://localhost:8080/read?v=2` y `&state=` para otros estados.
- Salida JSON estructurada con coordenadas normalizadas (`box` en fracciones de la foto).

## Casos de uso

- Lectura de señales en una aplicación ciudadana de estacionamiento: la web parkawhile.app toma la salida del modelo, aplica sus propias reglas y muestra al usuario qué se ha leído y qué es dudoso. El modelo aporta el tramo de visión, no la decisión final.
- Asistente móvil de "¿puedo aparcar aquí?": se integra la llamada al servicio HTTP tras reducir la foto a un JPEG baseline de 1,5 MB como máximo y 2.560 píxeles en el lado largo, y se presentan al usuario las preguntas del campo `check` antes de cualquier respuesta afirmativa.
- Auditoría de inventario de señalización: procesar por lotes fotografías tomadas por un vehículo o por personal de campo para generar un listado de reglas, límites horarios y flechas por ubicación, con etiquetas de confianza para priorizar la revisión humana.
- Verificación de cambios en la regulación: repetir el mismo recorrido en dos fechas y comparar la salida estructurada (tipo, horario, límite, excepciones) para detectar placas nuevas o modificadas. El campo `pole` agrupa las reglas de un mismo poste.
- Alimentación de mapas de aparcamiento con revisión humana obligatoria: las reglas con confianza baja quedarían en cola de validación y solo se publicarían las confirmadas, dado que el modelo no está pensado para modificar mapas sin supervisión.
- Análisis de accesibilidad para eventos: lectura de placas con fechas de eventos especiales y de horas concretas (por ejemplo, franjas de lunes a viernes de 19:30 a 21:00) para planificar restricciones temporales en actos puntuales.
- Integración en el flujo de backoffice de un operador: usar la salida `kind: null` para identificar fotografías en las que se ha detectado una placa pero no se ha podido leer, y reclasificarlas como incidencias de calidad de imagen.
- Despliegue en dispositivos con recursos limitados: al ejecutarse en un núcleo de CPU con modelos de 0,1 GB en total, es viable en un servidor modesto o en un entorno de borde sin acelerador.

## Benchmarks y rendimiento

Los datos corresponden al conjunto de prueba congelado de 207 fotografías reales de Chatswood con 367 reglas etiquetadas. El autor publica dos recuentos: el "oficial" (una lectura pertenece a una señal si los centros están a menos de un cuarto de la foto de distancia) y un segundo recuento con un radio de media foto, propuesto a posteriori para explicar las diferencias y que, según el autor, nunca debe usarse de forma aislada.

| Métrica | Recuento oficial | Segundo recuento |
|---|---|---|
| Reglas encontradas | 352 de 367 (95,9 %) | 364 de 367 (99,2 %) |
| Errores peligrosos sin marcar | 15 | 3 |
| Tipo correcto, de las indicadas | 341 de 342 | 353 de 353 |
| Flecha correcta, de las indicadas | 338 de 339 | 350 de 350 |
| Días y horas exactos, de las indicadas | 105 de 106 | 108 de 109 |
| Reglas con pregunta (`check`) | 36 (10 %) | 39 (11 %) |
| Fotos sin ningún error ni pregunta | 164 de 207 | 169 de 207 |
| Lecturas que no coinciden con ninguna etiqueta (mostradas como hecho) | 19 (11) | 7 (0) |

Según el autor, con el recuento oficial el modelo **suspende** el criterio definido antes de la primera prueba sobre errores peligrosos (máximo 2, y ninguno para una aplicación pública). En el resto de criterios aprueba, salvo que el 95,9 % de reglas encontradas queda por debajo del 97 % pretendido para una aplicación pública. De los 15 errores peligrosos contabilizados oficialmente, 12 corresponden a lecturas correctas cuya etiqueta estaba a más de un cuarto de foto; los otros 3 son una señal de "Prohibido aparcar" no detectada y dos carteles amarillos de retirada por grúa confundidos con carteles informativos. La versión inicial `signs-2026.12.1` también suspendió, con 13 errores peligrosos y 354 de 367 reglas encontradas.

No se han publicado resultados de benchmarks en la información disponible para este modelo.

## Requisitos de hardware

- Inferencia en CPU: el autor indica que las redes (unos 12 millones de pesos por conjunto) se ejecutan en un único núcleo de procesador; no se publican cifras de latencia ni de rendimiento por segundo.
- VRAM estimada: no aplica en el modo documentado, que usa `onnxruntime` sobre CPU sin GPU.
- GPU recomendadas: no disponibles; el modelo no está diseñado para inferencia en GPU según la información facilitada.
- Encaje en GPU de consumo: no procede, ya que el despliegue documentado es en CPU.
- Opciones de despliegue: línea de comandos con Python 3.12 (`python read.py photo.jpg`), servicio HTTP con `uvicorn ml.serve.app:app --port 8080` y consulta `POST` a `http://localhost:8080/read?v=2`, con el parámetro `state` para otros estados.
- Entrada admitida por el servicio: JPEG baseline (no progresivo) de hasta 1,5 MB y 2.560 píxeles en el lado largo. Las fotos directas de móvil suelen superar esos límites; `read.py` reduce la imagen automáticamente.
- Huella en disco: el repositorio ocupa 0,1 GB.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación facilitada. El modelo es un lector especializado de señales de estacionamiento australianas con salida estructurada y confianza por campo, por lo que no hay una referencia directa descrita en el material disponible.

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parkawhile sign reader (`signs-2026.12.30`) | ~12 M por conjunto | No aplica | Lectura estructurada de señales de estacionamiento (Australia) | Apache 2.0 | ONNX, Hugging Face, CLI y servicio HTTP |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo no decide si se puede aparcar; únicamente lee placas. Una lectura puede omitir o malinterpretar una restricción, por lo que no es una fuente válida por sí sola para esa decisión.
- "Nada encontrado" significa literalmente que no se ha encontrado nada, no que no exista una restricción.
- No debe emplearse para multas, tareas de aplicación de la normativa ni para modificar mapas sin confirmación humana.
- No lee señales manuscritas o electrónicas, señales de tráfico generales ni carteles de aparcamientos.
- En Tasmania y el Territorio del Norte, todas las palabras se devuelven como pregunta, porque se pudieron verificar menos de 15 señales de cada uno.
- Cobertura geográfica limitada: el entrenamiento se centra en Nueva Gales del Sur y la prueba congelada abarca un único barrio (Chatswood).
- El conjunto de prueba no es ciego: sus errores se usaron para ajustar los datos de práctica y para aceptar o retener versiones.
- Con el recuento oficial, el modelo suspende el criterio de errores peligrosos (15 frente a un máximo de 2) y no alcanza el 97 % de reglas encontradas que el autor fija para una aplicación pública.
- Las etiquetas de prueba se anotaron de forma aproximada (décimas de foto) y no están verificadas de forma independiente.
- El servicio conserva la foto en memoria solo durante la lectura y la línea de registro no contiene datos de la imagen (solo tamaño, tiempo, veredicto de calidad y número de reglas encontradas y preguntadas).
- La licencia Apache 2.0 permite uso comercial, pero las advertencias del autor sobre el uso para aplicación de la normativa o multas siguen aplicando por motivos de fiabilidad, no de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/merkost/parkawhile-sign-reader
- Dataset de señales: https://huggingface.co/datasets/merkost/parkawhile-sign-data
- Aplicación: https://parkawhile.app
- Repositorio con scripts de descarga y etiquetas (`fetch.py`, `evaluate.py`, `labels/test.txt`, `photos`): incluido en el dataset anterior.
