# aion-analytics-india/aion-sentinel

## Resumen

AION Sentinel es un sistema propietario de análisis corporativo alojado (no un modelo de pesos abiertos) desarrollado por aion-analytics-india. Se orienta al análisis de relaciones corporativas, la preparación de estados financieros y la revisión basada en evidencia de empresas indias cotizadas, mediante comprobaciones contables y de gobierno corporativo y la generación de informes de revisión empresarial fechados.

El sistema no emite conclusiones de fraude ni probabilidades de impago, ni asesoramiento de inversión, ni ratings de crédito: produce rankings relativos y alertas ("flags") que sirven como punto de partida para revisión humana cualificada. El repositorio de Hugging Face asociado (aion-analytics-india/aion-sentinel) tiene un tamaño de 0,0 GB y la model card indica explícitamente que no contiene código ejecutable ni pesos del modelo, sino documentación pública de capacidades.

Su relevancia actual radica en la cobertura diaria de identidades de empresas cotizadas en la India (NSE), con una proyección de búsqueda diaria sin límite de resultados para suscriptores institucionales y un feed proactivo de hasta 200 registros rankeados. No se dispone de información sobre arquitectura, parámetros o longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (sistema propietario alojado; no se publican detalles del modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se distribuyen pesos) |
| Idiomas soportados | Ingles (segun la model card; los subtitulos del video demo incluyen ingles, hindi, telugu, tamil y bengali) |
| Licencia | aion-proprietary (licencia "other" con license_name: aion-proprietary) |
| Formato de pesos | No disponible (el repositorio no contiene pesos ni codigo ejecutable) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo subyacente, el número de parámetros, los datos de entrenamiento ni el proceso de ajuste (RLHF, DPO u otros). La model card describe el producto como un "sistema propietario alojado de análisis corporativo" y delimita el repositorio de Hugging Face como documentación pública de capacidades, no como un artefacto con pesos o código ejecutable.

La documentación describe las capas analíticas del sistema: preparación de evidencia financiera y de relaciones corporativas, ejecución de comprobaciones contables y de gobierno corporativo, y generación de salidas de revisión empresarial fechadas. También indica que las funcionalidades tienen distintos niveles de cobertura de entrada, cómputo, reporte y entrega al cliente, y que un resultado interno no debe asumirse presente en toda respuesta orientada al cliente. No hay innovaciones técnicas publicadas (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Preparación de estados financieros y de evidencia financiera de empresas cotizadas en la India.
- Análisis de relaciones corporativas entre entidades.
- Revisiones basadas en evidencia de empresas indias cotizadas, con alertas explicadas en lenguaje llano, año fiscal de la evidencia y estado de la fuente.
- Comprobaciones contables y de gobierno corporativo.
- Generación de salidas de revisión empresarial fechadas y rankings relativos.
- Búsqueda bajo demanda sobre todas las identidades de la proyección de búsqueda diaria actual, sin tope de resultados.
- Feed de monitorización proactivo diario con hasta 200 registros rankeados.
- API pública con rutas `GET /api/v1/sentinel/search/universe?q=...` (búsqueda por ticker, nombre o CIN) y `GET /api/v1/sentinel/company/{identifier}`, autenticación mediante `X-API-Key`.
- Espacio de trabajo institucional privado bajo acuerdo escrito y demo gratuito independiente con nombres enmascarados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio. Los subtítulos multilingües del vídeo demo no implican soporte multilingüe del modelo.

## Casos de uso

- Búsqueda de contrapartes por ticker, nombre o CIN: un analista institucional consulta la ruta pública de búsqueda del universo y obtiene la identidad y el estado de publicación de la empresa en la proyección diaria, sin límite de resultados.
- Triaje previo a due diligence: el feed proactivo diario de hasta 200 registros rankeados permite a un equipo de análisis priorizar qué empresas revisar primero; los rankings son relativos y no constituyen conclusiones sobre mala conducta.
- Revisión de alertas contables y de gobierno corporativo: el panel de evidencia muestra cada alerta en lenguaje llano con su año fiscal y estado de fuente, lo que permite al analista decidir si procede una revisión más profunda.
- Preparación de informes de revisión fechados: el sistema genera salidas de revisión empresarial con fecha, adecuadas para documentar el estado de una evaluación en un proceso interno de investigación.
- Monitorización de cambios entre instantáneas: el panel "Today's Changes" del monitor de universo muestra los cambios de clasificación respecto a la instantánea anterior, útil para seguimiento continuo de una cartera de empresas cubiertas.
- Integración en flujos institucionales vía API: las rutas HTTP con `X-API-Key` permiten incorporar la búsqueda de identidades y la ficha de empresa a herramientas internas de análisis y sistemas de alerta.
- Investigación cualificada con soporte de evidencia: el sistema está diseñado para apoyar a investigadores humanos cualificados con evidencia financiera y de relaciones preparada, no para sustituir la decisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El sistema es propietario y alojado; no se distribuyen pesos para ejecución local.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplicable al no existir inferencia local del modelo.
- Opciones de despliegue: acceso al espacio de trabajo institucional bajo acuerdo escrito, demo gratuito con nombres enmascarados y API pública con clave (`X-API-Key`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La documentación describe una actualización diaria de la salida; la fecha de salida no coincide necesariamente con la fecha de descarga de cada documento subyacente.

## Comparativa con modelos similares

No disponible. La documentación describe un sistema propietario alojado específico para análisis de empresas cotizadas indias; no se identifican en la información proporcionada modelos comparables de la misma categoría, tamaño o tarea. Los resultados de búsqueda web obtenidos corresponden a productos homónimos sin relación (videojuego AION de Gameforge/NCSoft y vehículo GAC AION).

## Limitaciones y advertencias

- Licencia propietaria (`aion-proprietary`): el uso está sujeto a un acuerdo escrito; el repositorio no contiene código ejecutable ni pesos, por lo que no es posible inspeccionar ni ejecutar el modelo.
- El sistema no establece fraude, no predice probabilidades de impago, no ofrece asesoramiento de inversión, no emite ratings de crédito y no toma decisiones de préstamo o inversión.
- Los rankings relativos y las alertas son indicios para revisión, no conclusiones de mala conducta.
- El tamaño del universo cubierto no es fijo: se recalcula en cada instantánea publicada y puede variar por altas y bajas de cotización, resolución de identidades, cobertura de fuentes y elegibilidad de publicación. No debe leerse como el número permanente de empresas del NSE.
- La cobertura no equivale a todas las cotizaciones del NSE: la documentación advierte explícitamente de que no es una afirmación de cubrir todo el listado.
- Una empresa fuera del feed Top 200 no está clasificada como ROUTINE ni descartada por ese motivo.
- Algunas identidades cubiertas, principalmente listados SME, carecen de registros financieros de todos los años; un registro sin detalle de puntuación actual es "unscored" o solo de estado, nunca ROUTINE por ausencia.
- Los percentiles dependen de la población de entrada y de la versión de la instantánea de entrada; valores de versiones distintas no son comparables sin contexto de población.
- La fecha de salida diaria no es la fecha de descarga de cada presentación subyacente; un resultado trimestral aún no vencido no es una señal adversa por no haberse presentado.
- Los idiomas publicados se limitan al inglés; no se documentan sesgos específicos ni tasas de alucinación, que serían no disponibles.
- El repositorio en Hugging Face registra 0 descargas y 0 likes; la fecha del último commit consultado en la búsqueda es anterior al de creación, según los metadatos disponibles, lo que no aporta evidencia sobre madurez operativa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aion-analytics-india/aion-sentinel
- Página del modelo: https://aionanalytics.in/models/sentinel
- Demo gratuito: https://aionanalytics.in/demo/sentinel
- Vídeo demo (YouTube, 1:46): https://www.youtube.com/watch?v=osef-TNEsCc
- Contrato de API pública (referencia en la model card): docs/SENTINEL_UNIVERSE_SEARCH.md
