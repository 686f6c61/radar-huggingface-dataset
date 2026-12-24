# musa/incidentlens-rca-localizer

## Resumen

IncidentLens four-service localizer (Sprint 056, fit-17) es un artefacto de investigación publicado por el autor musa en Hugging Face. No es un modelo de lenguaje ni una red neuronal profunda: es un clasificador de regresión logística de 1.291 bytes serializado en JSON que, dados los indicadores de métricas de un incidente preparado previamente, ordena cuatro servicios candidatos (edge, orders, payments, catalog) de una aplicación de comercio electrónico instrumentada o se abstiene cuando las métricas disponibles no permiten un ranking.

Su relevancia es metodológica, no operativa: sirve para estudiar el comportamiento de un ranker cuando falta telemetría (métricas, logs o trazas) y para ilustrar un protocolo reproducible de publicación de artefactos (hashes SHA-256, snapshot congelado, inferencia en CPU sin GPU ni claves de API). El autor advierte explícitamente de que el modelo ordena un servicio incluso cuando la aplicación está sana, por lo que solo debe usarse con un incidente identificado de forma independiente.

El propio autor lo describe como un artefacto sin caso de uso en producción ni en sistemas críticos de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión logística con normalización por incidente (no es un transformer ni una red neuronal profunda) |
| Parametros totales | No disponible como recuento; el artefacto completo `model.json` ocupa 1.291 bytes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; la entrada es un registro JSON con exactamente 4 candidatos |
| Tipos de cuantizacion | No aplica; pesos en coma flotante dentro de un JSON de 1.291 bytes |
| Idiomas soportados | Inglés (`en` en la model card); sin capacidades lingüísticas, la entrada es estructurada |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON (`model.json`), acompañado de `requirements.txt`, `infer.py` y esquemas JSON (`model-input.schema.json`, `result.schema.json`) |

## Arquitectura y entrenamiento

La arquitectura es una regresión logística entrenada con normalización por incidente: dentro de cada incidente se asigna el mismo peso total a la clase positiva y a la negativa. Se aplicó regularización L2 con C=1, un máximo de 1.000 iteraciones y una tolerancia de gradiente de 0,0001. Los ajustes completos de 17, 29 y 43 iteraciones produjeron artefactos idénticos de 1.291 bytes; fit-17 es el checkpoint revisado y los dos ajustes más cortos solo midieron viabilidad de entrenamiento. El entrenamiento auditado registra 0,314 s de ejecución (0,099 s de preparación) y un RSS máximo de 38.641.664 bytes.

Los datos provienen de nueve grupos controlados de una única aplicación: seis grupos de entrenamiento (posiciones 1, 2, 4, 7, 8 y 9) aportaron 24 filas candidatas y las posiciones 3, 5 y 6 se reservaron para validación de desarrollo. Orders, payments y catalog aportaron dos grupos positivos de entrenamiento cada uno; edge no aportó ninguno. El autor califica las muestras de pequeñas y dependientes, sin conjunto de test bloqueado ni generalización demostrada.

Las entradas numéricas faltantes se rellenan con medianas calculadas solo con datos de entrenamiento, antes de centrar por la media y escalar por la desviación estándar poblacional (con 1 como valor de respaldo). El modelo añade tres indicadores de valor ausente y tres indicadores de disponibilidad. Los logs y las trazas solo contribuyen con su indicador de disponibilidad; las métricas aportan los desplazamientos máximo y mediano (0-100) y la cobertura de pares de métricas (0-1). Los candidatos se ordenan por logit descendente y, en empate, por ID de servicio; las puntuaciones sigmoideas no están calibradas, no suman uno y no estiman responsabilidad causal. Un máximo empatado o la ausencia de métricas utilizables produce una abstención explícita.

## Capacidades

- Ordenación de cuatro servicios candidatos en una aplicación de comercio electrónica instrumentada, a partir de un registro de incidente en formato `m1-first-party-logistic-v1` JSON.
- Abstención explícita (`no_usable_metrics`) cuando las métricas disponibles no permiten construir un ranking.
- Manejo de valores ausentes, inválidos o enmascarados mediante indicadores de ausencia y mediana de entrenamiento.
- Inferencia totalmente en CPU y en local, sin LLM, sin herramientas externas, sin GPU, sin clave de API y sin logs en bruto.
- Verificación de integridad del artefacto: hashes SHA-256 de `model.json`, modelo canónico, configuración y matriz de preprocesado aprendida.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Demostración docente de localización de causas raíz: sirve para ilustrar cómo un ranker supervisado mínimum ordena servicios sospechosos y cuándo debe abstenerse, ejecutándose en CPU en menos de un segundo.
- Estudio de telemetría ausente: el escenario de validación principal, en el que se retiran métricas, logs o trazas para medir la tasa de abstención y el riesgo selectivo del modelo.
- Auditoría metodológica de artefactos de ML: el snapshot publica `SHA256SUMS`, hashes de configuración y requisitos exactos (CPython 3.12.16) que permiten reproducir el procedimiento de publicación íntegramente.
- Línea base (baseline) en proyectos de RCA: el `logit` ordenado de cuatro servicios puede usarse como referencia de comparación frente a heurísticas o modelos más complejos en un mismo conjunto de datos controlado.
- Pruebas de contrato de entrada: los esquemas `model-input.schema.json` y `result.schema.json` permiten validar tuberías de datos antes de integrar cualquier sistema real de diagnóstico.
- Revisión de seguridad de la cadena de suministro de modelos: el autor obliga a verificar la revisión exacta de Hub (commit de 40 caracteres) y el SHA-256 de `SHA256SUMS` antes de ejecutar `infer.py`, lo que sirve como ejercicio de buenas prácticas.

## Benchmarks y rendimiento

Los datos de validación del propio autor (Sprint 057 y Sprint 065) se resumen a continuación; no hay comparativa con modelos externos.

| Estudio | Condición | Observación | Resultado |
|---|---|---|---|
| Sprint 057 (3 grupos de validación) | Telemetría natural | Logística y heurística empatan | Top-1 2/3, MRR 5/6, cobertura 3/3; mismo fallo en la posición 2 |
| Sprint 057 | Métricas retiradas | Logística y heurística | Abstención 3/3 (el prior de frecuencia de entrenamiento siempre ordena: Top-1 1/3, MRR 11/18, con empate a tres) |
| Sprint 065 (3 fallos + 1 control sano) | Natural, logs retirados o trazas retiradas | Logística | Top-1 2/3, MRR 5/6, cobertura 3/3 y riesgo selectivo 1/3 en cada condición; localizó falsamente el mismo control sano en las tres condiciones |
| Sprint 065 | Métricas retiradas o todo retirado | Logística | Abstención en los cuatro grupos de cada condición |

El autor precisa que la muestra es pequeña y dependiente, que no hay test bloqueado y que no se demuestra generalización.

## Requisitos de hardware

- VRAM: 0 bytes; la inferencia es exclusivamente en CPU.
- Memoria: pico medido durante el entrenamiento auditado de 38.641.664 bytes de RSS; la inferencia es del mismo orden.
- GPU: no requerida ni soportada; el reparto del artefacto no incluye código de inferencia con GPU.
- Cabe en cualquier CPU con CPython 3.12.16 y las dependencias de `requirements.txt`.
- Despliegue: ejecución local con `python -I -B infer.py`; el autor indica que no hace falta ni un Space de Hugging Face. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplica).
- Latencia: 0,314 s de ejecución total para el entrenamiento auditado (0,099 s de preparación); no se publica una medición específica de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IncidentLens four-service localizer (fit-17) | Regresión logística sobre características tabulares | Artefacto JSON de 1.291 bytes | No aplica | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Prior de frecuencia de entrenamiento (mencionado en la model card) | Prior sin características | No disponible | No aplica | No disponible | No disponible como artefacto |
| Heurística de ordenación (mencionada en la model card) | No disponible | No disponible | No aplica | No disponible | No disponible como artefacto |

No se han identificado en la información disponible otros modelos comparables publicados; la heurística y el prior solo aparecen como líneas base internas del autor.

## Limitaciones y advertencias

- El modelo ordena un servicio incluso cuando la aplicación está sana: localizó falsamente el mismo control sano en las tres condiciones del Sprint 065. Debe usarse solo si un incidente se ha identificado de forma independiente.
- Las puntuaciones sigmoideas no están calibradas, no suman uno y no estiman responsabilidad causal.
- No detecta si existe un incidente, no identifica mecanismos, no diagnostica aplicaciones arbitrarias y no recomienda remediación.
- No utiliza logs en bruto ni LLM; los logs y las trazas solo aportan un indicador de disponibilidad.
- El entrenamiento procede de una única aplicación, con nueve grupos controlados y seis de entrenamiento; no hay test bloqueado ni generalización demostrada. El servicio `edge` no aportó ningún grupo positivo.
- Entrada restringida: exactamente cuatro candidatos con el prefijo `svc_`, como máximo 32 IDs de referencia acotados por servicio, sin datos de verdad ni de recuperación; las entradas inválidas o los artefactos modificados fallan de forma cerrada.
- El snapshot no incluye casos de entrenamiento ni punto de entrada de ajuste; para usar el modelo hay que verificar la revisión exacta de Hub (commit de 40 caracteres) y el SHA-256 de `SHA256SUMS` antes de ejecutar el código.
- No tiene caso de uso en producción ni en sistemas críticos de seguridad; el autor lo declara explícitamente.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia; el autor no implica aptitud para producción por publicar el artefacto bajo esa licencia.

## Enlaces

- Hugging Face: https://huggingface.co/musa/incidentlens-rca-localizer
- Model card y snapshot (misma URL, revisión concreta mediante `--revision`): https://huggingface.co/musa/incidentlens-rca-localizer/tree/main
- Documentación de la CLI de Hugging Face (`hf download`): https://huggingface.co/docs/huggingface_hub/guides/cli
- Los resultados de búsqueda web disponibles no devuelven enlaces sobre el modelo (las consultas devuelven resultados sobre el género botánico Musa, un restaurante en París, la reina Musa, el cultivo del bananero y una marca de uñas), por lo que no se incluyen como refs.
- No se han encontrado paper, blog, repositorio de código ni demo adicionales en la información proporcionada.
