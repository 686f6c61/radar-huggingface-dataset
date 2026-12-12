# aion-analytics-india/aion-sentinel

## Resumen

AION Sentinel es un sistema propietario de análisis corporativo alojado (hosted), desarrollado por aion-analytics-india, orientado a la preparación de estados financieros, el análisis de relaciones corporativas y la revisión basada en evidencias de empresas cotizadas en la India. No se distribuye como modelo de pesos abiertos: la model card describe una capacidad de producto y una API pública, no un repositorio de pesos ejecutables ni de código Sentinel.

El sistema combina registros financieros anuales, reconstrucción de flujos de caja, medidas de calidad del beneficio (accruals, comparación beneficio/caja, capital circulante), cribados forenses de liquidez y análisis de propiedad y gobernanza (participaciones de promotores, cambios, evidencia de pignoraciones). Genera salidas de revisión empresarial fechadas y rankings relativos que ayudan al analista a decidir qué examinar, sin constituir conclusiones sobre irregularidades.

La relevancia actual reside en su enfoque de due diligence asistida sobre el universo de empresas cotizadas en la India (NSE), con una proyección diaria de búsqueda y un feed proactivo de hasta 200 registros clasificados. La información disponible no especifica arquitectura de red neuronal, número de parámetros ni longitud de contexto; se trata de documentación de capacidades de producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (sistema de análisis alojado; no se documenta arquitectura de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | en |
| Licencia | aion-proprietary (license: other, license_name: aion-proprietary) |
| Formato de pesos | no disponible (producto hosted; no hay pesos publicados) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo subyacente (transformer, MoE, SSM u otra), el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La model card describe la capa analítica del producto, no la topología del modelo.

Lo que sí se documenta es la lógica de procesamiento por capas: registros financieros (cuentas anuales, endeudamiento e intereses, impuestos, capital circulante, flujo de caja, base de reporte y contexto de fuente), reconstrucción de caja a partir de estados financieros, medidas de calidad del beneficio, cribados forenses de liquidez y evaluación de propiedad y gobernanza. El modelo puntúa una instantánea de entrada versionada de forma independiente, cuya fecha difiere de la fecha de salida diaria y del período de cada presentación; los percentiles dependen de la población de entrada y no son comparables entre versiones sin contexto poblacional.

## Capacidades

- Preparación de registros financieros anuales: retención de cuentas anuales, campos de endeudamiento e intereses, impuestos, capital circulante, información de flujo de caja, base de reporte y contexto de fuente.
- Reconstrucción de movimientos de caja anuales a partir de la información disponible en los estados financieros y comparación con los saldos declarados (análisis basado en estados, no en un libro de transacciones bancarias).
- Cálculo de medidas de devengo (accruals), comparaciones beneficio/caja, medidas de capital circulante e indicadores seleccionados de calidad del beneficio.
- Cribados forenses de liquidez: tensión de liquidez a corto plazo, alargamiento de pagos a proveedores cuando el capital circulante se vuelve negativo y capex no acompañado por ingresos. No aplicable a bancos, NBFC ni aseguradoras.
- Evaluación de propiedad y gobernanza: participaciones de promotores y sus cambios, evidencia de pignoraciones y contexto de gobernanza asociado.
- Búsqueda bajo demanda por ticker, nombre o CIN mediante API con clave (`X-API-Key`), sin límite de resultados sobre la proyección diaria de identidades.
- Feed proactivo de monitorización con hasta 200 registros clasificados por ranking diario.
- Generación de salidas de revisión empresarial fechadas y rankings relativos.
- No se documenta soporte de tool calling, razonamiento multi-paso genérico, visión, audio ni modo thinking.

## Casos de uso

- Due diligence previa a inversión en renta variable india: el analista consulta la ficha de una empresa cotizada en la proyección diaria de búsqueda y examina la historia de resultados y balance, con los huecos de datos visibles, para decidir si profundiza en la revisión.
- Detección de señales de calidad del beneficio: comparación entre beneficio declarado y caja reconstruida a partir de los estados, junto con medidas de devengo y capital circulante, para identificar preguntas sobre sostenibilidad de resultados, cobros e inventario.
- Cribado forense de liquidez en el espacio institucional: aplicación de pantallas de tensión de liquidez a corto plazo y de alargamiento de pagos a proveedores sobre el ejercicio fiscal más reciente con todas las entradas requeridas, como disparador de revisión (no como conclusión).
- Monitorización proactiva de cartera: suscripción al feed diario de hasta 200 registros clasificados para priorizar qué empresas examinar a continuación dentro de una cartera de seguimiento.
- Análisis de gobernanza y control: revisión de cambios en participaciones de promotores, evidencia de pignoraciones y contexto de financiación que requiera explicación, útil en procesos de compliance y relación con inversores.
- Integración en flujos de trabajo de análisis mediante API: los endpoints `GET /api/v1/sentinel/search/universe` y `GET /api/v1/sentinel/company/{identifier}` permiten incorporar la búsqueda de identidades y los detalles de empresa en herramientas internas de research.
- Verificación de cobertura y estado de publicación: consulta de registros que devuelven solo identidad o estado de publicación, para distinguir entre empresa no puntuada y empresa clasificada, evitando tratar la ausencia de datos como resultado limpio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplicable en el sentido habitual: AION Sentinel es un sistema alojado; no se distribuyen pesos ni se documentan requisitos de VRAM.
- El acceso se realiza mediante gateway HTTP con clave de API (`X-API-Key`), no mediante despliegue local de modelos.
- No se documentan GPU recomendadas, opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) ni estimaciones de latencia o throughput.
- La disponibilidad depende del plan de suscripción: búsqueda bajo demanda sin tope de resultados, feed proactivo de hasta 200 registros y límites de peticiones de detalle de empresa según el plan.

## Comparativa con modelos similares

| Sistema | Tipo | Cobertura | Licencia | Distribución |
|---|---|---|---|---|
| AION Sentinel | Análisis corporativo alojado para empresas cotizadas en la India | Proyección diaria de búsqueda; feed proactivo de hasta 200 registros | aion-proprietary | Hosted, API con clave |
| Alternativas de análisis financiero / screening | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos o sistemas comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El producto no establece fraude, no predice probabilidades de impago, no proporciona asesoramiento de inversión, no emite ratings de crédito y no toma decisiones de préstamo o inversión.
- Los rankings relativos son ayudas para decidir qué examinar; no son conclusiones sobre irregularidades.
- Cobertura incompleta: algunas identidades cubiertas, principalmente listados SME, no tienen registros financieros para todos los ejercicios; un registro sin detalle de puntuación es no puntuado o solo de estado, nunca ROUTINE por ausencia.
- Estar fuera del Top 200 no implica clasificación ROUTINE ni aprobación.
- La fecha de salida diaria no es la fecha de obtención de cada presentación subyacente; los períodos de presentación y las fechas de obtención varían por empresa y campo. Un resultado trimestral aún no exigible no es una señal adversa por el mero hecho de no haberse presentado.
- Los percentiles del modelo dependen de la población de entrada versionada y no son directamente comparables entre versiones sin contexto poblacional.
- Los cribados forenses usan el ejercicio fiscal más reciente con todas las entradas requeridas; no aplican a bancos, NBFC ni aseguradoras. Un cribado sin sus entradas se lee como Not Evaluated, que no es un resultado limpio. Los umbrales no se publican.
- La reconstrucción de caja se basa en estados financieros, no en un libro de transacciones bancarias, y la cobertura de historia acumulada es incompleta.
- Los ratios pueden no estar disponibles, estar desactualizados o verse afectados por definiciones de reporte.
- Idioma soportado: únicamente inglés.
- Licencia propietaria (aion-proprietary): el uso comercial está restringido a los términos del plan contratado; no hay pesos ni código reutilizables.
- No se documenta el comportamiento del modelo ante sesgos, ni tasas de alucinación, ni límites de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/aion-analytics-india/aion-sentinel
- Página del modelo: https://aionanalytics.in/models/sentinel
- Contrato de API pública: docs/SENTINEL_UNIVERSE_SEARCH.md (referenciado en la model card)
- Resultados de búsqueda web: no se han encontrado enlaces relevantes al modelo; los resultados obtenidos corresponden al videojuego AION (Gameforge, NCSoft) y a la entrada «Aiôn» de Wikipedia, sin relación con este sistema.
