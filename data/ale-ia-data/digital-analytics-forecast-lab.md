# Ale-IA-Data/digital-analytics-forecast-lab

## Resumen

Digital-analytics-forecast-lab es un repositorio de PyTorch publicado por Ale-IA-Data (Manuel Alejandro) que contiene dos redes neuronales tabulares pequeñas orientadas a la predicción de comportamiento de compra en comercio electrónico. No se trata de un modelo de lenguaje ni de un modelo generativo: son clasificadores/regresores multi-tarea entrenados desde pesos aleatorios para responder preguntas predictivas concretas sobre usuarios y pares usuario-SKU. El repositorio incluye arquitecturas, pesos, métricas y un informe técnico de 14 páginas con evidencia verificable.

La primera red, User360, se entrena sobre datos sintéticos generados por el propio autor y predice, para un usuario conocido al cierre de un día, si comprará en los próximos 28 días, en qué día, qué SKU, qué cantidades y cuántas órdenes. La segunda, Retailrocket, se entrena sobre el dataset público de Retailrocket y estima la probabilidad de que un par usuario-SKU registre una transacción en las próximas 24 horas. Ambas emplean un tronco compartido con cabezas específicas por tarea, lo que mantiene coherencia matemática entre salidas relacionadas.

El interés del artefacto es metodológico más que de rendimiento bruto: el autor documenta explícitamente que las referencias lineales ganan en varios criterios (AP y F1 de cambio en User360, log loss en Retailrocket), que los datos de User360 son sintéticos y que no se atribuyen efectos causales ni retorno publicitario. Es un ejemplo de portafolio con trazabilidad de datos, semillas, hashes y evaluación temporal, útil para quienes diseñan pipelines tabulares multi-tarea en ecommerce.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal tabular multi-tarea con tronco compartido y cabezas por tarea (MLP); PyTorch |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular, no secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es (documentacion y metadatos) |
| Licencia | manuel-notification-1.0 (personalizada); fuente Retailrocket CC BY-NC-SA 4.0 |
| Formato de pesos | no disponible (repo de 0.0 GB; pesos no confirmados en la informacion) |

## Arquitectura y entrenamiento

User360 emplea un tronco compartido que aprende interacciones entre actividad e historia del usuario, con cinco cabezas que producen salidas mutuamente coherentes: probabilidad de compra (`any`), día de compra (`day`, 1-28 o 29 si no compra), indicador por SKU (`sku`, 6 dimensiones), unidades por SKU (`qty`, 6 dimensiones), número de órdenes (`orders`) y tendencia (`trend`, 4 clases: disminución, estable/sin consumo, aumento y una cuarta no especificada en el extracto). Retailrocket usa un MLP pequeño que contrasta interacciones no lineales frente a una probabilidad constante y una regresión logística.

Los datos de User360 son una simulación propia con semilla de enriquecimiento 202611143, cobertura de 730 días (2024-11-14 a 2026-11-13, zona America/Mexico_City), 800 identificadores artificiales, seis SKU y 29.600 filas usuario-corte tras purga. Las etiquetas usan las 28 fechas siguientes con cobertura completa y exigen conciliación exacta al centavo entre importe capturado, importe bruto y suma de líneas. Retailrocket parte de 2.756.101 eventos originales, retira 460 duplicados exactos y queda en 2.755.641 eventos limpios, 1.407.580 visitantes y 235.061 productos; el muestreo determinista de visitantes se fija antes de observar etiquetas y produce 210.985 pares elegibles con 1.603 positivos (0,7598%). No se documenta RLHF ni DPO; el entrenamiento es supervisado desde inicialización aleatoria.

## Capacidades

- Predicción binaria de compra futura a 28 días por usuario (User360).
- Predicción del día de primera compra dentro de la ventana de 28 días.
- Predicción multi-etiqueta de SKU con cantidad futura mayor que cero (6 SKU).
- Regresión de unidades futuras por SKU en órdenes conciliadas.
- Predicción del número de órdenes futuras conciliadas.
- Clasificación de tendencia de consumo en cuatro clases.
- Predicción de probabilidad de transacción a 24 horas por par usuario-SKU (Retailrocket).
- Salidas multi-tarea coherentes por construcción (tronco compartido).
- No soporta tool calling, agentes, visión, audio ni generación de texto.

## Casos de uso

- Planificación de escenarios de demanda por SKU: las cabezas `sku` y `qty` permiten estimar unidades futuras por producto a 28 días para priorizar reposición, con la cautela de que los datos de User360 son sintéticos.
- Priorización de casos para análisis manual: la probabilidad `any` ordena usuarios candidatos a revisión por parte de equipos de CRM antes de lanzar campañas.
- Ordenación de pares usuario-SKU para revisión de intención: el modelo Retailrocket clasifica pares con probabilidad de transacción a 24 horas observando los primeros 30 segundos, útil para colas de revisión o para evaluar una futura política de contacto.
- Evaluación de políticas de contacto: la salida probabilística sirve como señal previa a un experimento de impacto, no como sustituto del mismo, dado que el autor no atribuye efectos causales.
- Estudio metodológico de coherencia multi-tarea: el diseño de tronco compartido con cinco cabezas es un caso de referencia para quienes construyen modelos tabulares con restricciones de consistencia entre salidas.
- Reproducción y auditoría de pipelines: el repositorio incluye métricas, evaluación reproducida, verificación de código y hashes, lo que permite auditar el flujo completo de datos a predicción.
- Prototipado de features tabulares en ecommerce: sirve como plantilla para experimentar con ingeniería de variables de actividad e historia antes de invertir en datos propios.

## Benchmarks y rendimiento

El autor reporta resultados cualitativos en la model card, sin cifras numéricas en el extracto disponible: en User360 la red obtuvo menor log loss de compra que la referencia lineal, mientras que el lineal ganó en AP y F1 de cambio; en Retailrocket la referencia lineal ganó el criterio de selección original y el log loss. Los ficheros de métricas (`metricas/usuarios.json`, `metricas/transacciones.json`, `metricas/evaluacion_reproducida.json`) contienen los valores detallados, pero no se incluyen en la información proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repo (0.0 GB) y la naturaleza tabular, la huella esperada es muy reducida, pero no se confirma en la información.
- GPU recomendadas: no disponible; el tamaño del modelo sugiere que cualquier GPU consumer moderna sería suficiente, sin datos oficiales.
- Cabe en GPU consumer: presumiblemente sí, aunque no se especifica.
- Opciones de despliegue: PyTorch nativo; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos tabulares).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Digital-analytics-forecast-lab (User360) | no disponible | no aplica | Prediccion tabular multi-tarea de compra | manuel-notification-1.0 | Hugging Face |
| Digital-analytics-forecast-lab (Retailrocket) | no disponible | no aplica | Prediccion de transaccion usuario-SKU | manuel-notification-1.0 + CC BY-NC-SA 4.0 en fuente | Hugging Face |
| Referencia lineal del autor | no aplica | no aplica | Misma tarea | no disponible | Incluida en el repo |
| Modelos tabulares tipo gradient boosting (XGBoost, LightGBM) | no disponible | no aplica | Prediccion tabular | Licencias propias | Ampliamente disponibles |

No se dispone de comparaciones cuantitativas con alternativas en la información proporcionada; el propio autor usa referencias lineales internas como contraste.

## Limitaciones y advertencias

- Los datos de User360 son sintéticos; no representan cuentas reales ni observaciones de Google, y los precios son de referencia en MXN.
- La etiqueta de Retailrocket es una transacción registrada, no un pago bancario confirmado; carece de precio, moneda, captura de pago, devolución y costes publicitarios.
- La muestra pública de Retailrocket no representa todos los comercios ni visitantes nuevos futuros.
- La prueba en Retailrocket reutiliza una arquitectura en otra tarea y no valida externamente el checkpoint sintético ni sus objetivos financieros.
- No se atribuyen ventas, ahorro, ROAS ni efectos causales a los resultados; la probabilidad no revela la causa de abandono ni el presupuesto personal.
- Las referencias lineales superan a la red en varios criterios (AP y F1 de cambio en User360; log loss en Retailrocket), lo que cuestiona el uso de la red como opción por defecto.
- Antes de decisiones reales se requieren costes de intervención, restricciones de capacidad, validación temporal en la fuente de destino y un experimento de impacto.
- Licencia personalizada `manuel-notification-1.0` con términos no detallados en el extracto; la fuente Retailrocket es CC BY-NC-SA 4.0, lo que restringe el uso comercial de los artefactos derivados.
- No se redistribuyen eventos originales ni identificadores públicos de Retailrocket.
- No hay información sobre sesgos demográficos ni sobre rendimiento fuera de las poblaciones descritas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ale-IA-Data/digital-analytics-forecast-lab
- Dataset fuente Retailrocket en Kaggle: https://www.kaggle.com/datasets/retailrocket/ecommerce-dataset
- Informe técnico (referenciado en la model card): INFORME_REDES.pdf
- Métricas User360: metricas/usuarios.json
- Métricas Retailrocket: metricas/transacciones.json
- Evaluación reproducida: metricas/evaluacion_reproducida.json
- Verificación de código: metricas/verificacion_codigo.json
- Licencias de terceros: AVISOS_TERCEROS.md
