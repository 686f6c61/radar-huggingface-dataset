# aion-analytics-india/aion-veritas

## Resumen

AION Veritas es un producto de previsión probabilística publicado por AION Analytics India que emite bandas de probabilidad pre-apertura para los índices bursátiles indios NIFTY 50, BANK NIFTY y SENSEX. No se trata de un modelo de lenguaje ni de un modelo generativo al uso: el repositorio de Hugging Face actúa como escaparate del producto y de su registro público de validación, mientras que la metodología de previsión es propietaria y no se publica. La banda se refiere a la ventana de apertura de 09:15 a 09:30 IST, no al precio de cierre.

La model card describe el sistema como una herramienta informativa ("una luz que guía, no una mano que guía") y rechaza explícitamente que sea una señal de trading, una predicción de precio puntual o asesoramiento financiero. AION no es un asesor registrado ante SEBI (el regulador del mercado indio). El acceso a las bandas en vivo requiere una clave elegible: existe una prueba gratuita de 7 días para NIFTY 50 y planes de pago, mientras que el archivo de validación es de lectura libre.

La relevancia actual del proyecto reside en su propuesta de transparencia radical: publica recibos post-sesión, incluidos los fallos, y documenta correcciones y lagunas de publicación. Sin embargo, la propia model card reconoce que los contratos de puntuación han cambiado varias veces (octubre y noviembre de 2026), que las tasas de acierto históricas se retiraron por falta de cohortes y denominadores documentados, y que no se afirma ningún porcentaje de precisión medido. No hay información sobre arquitectura, tamaño ni contexto porque no es un modelo de aprendizaje automático convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (metodología propietaria no publicada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | aion-proprietary (license: other) |
| Formato de pesos | no disponible (no se distribuyen pesos) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del sistema. La model card indica de forma explícita que "la metodología de previsión es propietaria y no se publica; solo el registro de validación es público". No hay datos sobre el tipo de modelo (estadístico, aprendizaje automático, híbrido), el volumen o la composición de los datos de entrenamiento, ni sobre procesos de ajuste como RLHF o DPO.

Lo único documentado técnicamente es el esquema de evaluación: las bandas se puntúan por separado en rango y dirección después del cierre de la ventana de apertura. Los contratos de recibos históricos no son uniformes: una revisión del 13 de octubre de 2026 afectó al centro reportado y a la interpretación de la dirección, y otra del 14 de octubre cambió la puntuación de la primera ventana. La auditoría del 8 de noviembre de 2026 retiró los porcentajes de rendimiento anteriores por falta de cohortes, numeradores y denominadores documentados, y la reconciliación de esa misma fecha identificó 104 recibos históricos enlazados, incluido un archivo del 26 de junio previamente sin enlazar, además de 56 archivos faltantes (el texto disponible se corta en este punto).

## Capacidades

- Emisión de bandas de probabilidad pre-apertura (límite inferior y superior) para NIFTY 50, BANK NIFTY y SENSEX, publicadas antes de las 08:55 IST en días de trading.
- Evaluación direccional independiente (BULLISH/BEARISH) con una indicación de fiabilidad de la dirección.
- Indicación de confianza del rango.
- Publicación de recibos post-sesión con los resultados, incluidos los fallos y las lagunas de publicación.
- Registro público de validación con ventana móvil de las últimas 30 sesiones completadas, filtrable por índice.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales: no es un modelo generativo.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Análisis de volatilidad de apertura: un operador cuantitativo puede usar la banda como referencia para dimensionar la incertidumbre esperada en la ventana 09:15-09:30 IST y contrastarla con sus propios modelos de volatilidad intradía.
- Investigación académica sobre eficiencia de mercado: los recibos públicos y las correcciones documentadas permiten estudiar cómo evoluciona la calibración de un sistema de previsión probabilística a lo largo del tiempo, siempre que se respeten las cohortes metodológicas.
- Evaluación de proveedores de señales: el archivo de validación gratuito permite auditar el historial de aciertos y fallos antes de contratar un plan de pago, algo poco habitual en el sector de las señales financieras.
- Monitorización de riesgo operativo: un gestor puede comparar la amplitud de la banda publicada con la volatilidad realizada de la apertura para detectar regímenes de mercado anómalos.
- Docencia en finanzas cuantitativas: el producto sirve como caso de estudio sobre comunicación de incertidumbre, puntuación separada de rango y dirección, y gestión de revisiones metodológicas.
- Integración en paneles de seguimiento: un suscriptor con clave elegible puede incorporar las bandas diarias a un dashboard interno de seguimiento de índices indios, tratándolas como un input más y no como una señal de ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card retira explícitamente cualquier tasa de acierto agregada: la corrección del 8 de noviembre de 2026 eliminó los porcentajes de rendimiento anteriores porque su cohorte, numerador y denominador no estaban documentados, y declara que "no se afirma aquí ninguna tasa de precisión medida". El test de contención del rango completo aparece marcado como "Not measured" en los recibos móviles actuales.

## Requisitos de hardware

- No aplica en el sentido habitual: no se distribuyen pesos ni artefactos de inferencia.
- El acceso se realiza a través de la API y el panel del servicio en aionanalytics.in, previa obtención de una clave elegible.
- No requiere GPU, VRAM ni despliegue local.
- No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput no disponibles; la única restricción temporal documentada es la publicación antes de las 08:55 IST, que es un objetivo y no una garantía de puntualidad por sesión.

## Comparativa con modelos similares

| Producto | Tipo | Cobertura | Metodología pública | Licencia | Acceso |
|---|---|---|---|---|---|
| AION Veritas | Bandas probabilísticas pre-apertura | NIFTY 50, BANK NIFTY, SENSEX | No | Propietaria | Prueba de 7 días y suscripción |
| Señales de brókeres indios | Recomendaciones intradía | Variable | No | Propietaria | Cuenta de cliente |
| Modelos cuantitativos abiertos (p. ej. frameworks de series temporales) | Predicción de series | Configurable | Sí | Código abierto | Libre |

No se dispone de datos verificables de rendimiento de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- No es una señal de trading ni una predicción de precio puntual: proporciona un rango, no un punto, y no indica comprar o vender.
- No es asesoramiento financiero; AION no es un asesor de inversiones ni un analista registrado ante SEBI.
- La metodología es propietaria y no publicada, lo que impide una auditoría independiente del proceso de previsión.
- Los contratos de puntuación han cambiado en múltiples ocasiones (13 y 14 de octubre de 2026, corrección del 13 de noviembre de 2026), por lo que mezclar resultados de distintas cohortes produce tasas de acierto engañosas.
- El archivo histórico presenta lagunas de publicación y 56 archivos faltantes identificados en la reconciliación del 8 de noviembre de 2026.
- El test de contención del rango completo no se mide en los recibos móviles actuales; el estudio histórico de contención es una evaluación separada y fechada.
- El centro reportado no debe tratarse automáticamente como el punto medio aritmético de la banda.
- La licencia es propietaria y restringe el uso; el acceso a las bandas en vivo requiere una clave elegible.
- El idioma documentado es únicamente el inglés.
- Riesgo de alucinación y sesgos: no aplica en el sentido de un modelo generativo, pero existe riesgo de sobreinterpretación de las bandas por parte del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/aion-analytics-india/aion-veritas
- Panel de bandas en vivo: https://aionanalytics.in/veritas
- Registro de validación: https://aionanalytics.in/veritas/validation
- Especificación del modelo: https://aionanalytics.in/models/veritas
- Estudio histórico y correcciones: https://aionanalytics.in/veritas/historical.html
- Planes y precios de la API: https://aionanalytics.in/apis
- Investigación en SSRN: https://papers.ssrn.com/sol3/cf_dev/AbsByAuth.cfm?per_id=7415772
- GitHub oficial: https://github.com/AION-Analytics-India
- Documentación de validación: docs/validation.md (dentro del repositorio)
