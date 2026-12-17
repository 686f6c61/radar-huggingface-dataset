# aion-analytics-india/aion-edge-engine

## Resumen

AION Edge Engine es un servicio de API alojado por AION Analytics Private Limited (India) que emite lecturas sobre la presencia de ventaja estadística ("edge") en opciones sobre índices indios (NIFTY, BANK NIFTY y SENSEX), evaluando además si esa ventaja sobrevive a los costes estimados de negociación. No se distribuyen pesos, datos de entrenamiento ni detalles internos del modelo: el repositorio de Hugging Face actúa únicamente como ficha pública y punto de enlace a la documentación del producto.

El sistema está orientado a la integración programática en procesos de análisis y monitorización de mercados, no a la ejecución automática de órdenes ni a la predicción direccional de precios. Su propuesta diferencial es separar de forma consistente la señal bruta de la señal neta de costes, con campos homogéneos para cada contrato y lectura temporal explícita.

Aunque la ficha se publica bajo el identificador `aion-analytics-india/aion-edge-engine`, no se trata de un modelo de pesos abiertos: es un producto propietario accesible mediante API con planes y cuotas gestionadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (los detalles internos del modelo no se publican) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | AION Proprietary Licence (licencia comercial requerida para usos distintos de lectura, enlace y cita breve) |
| Formato de pesos | No se distribuyen pesos; acceso exclusivamente vía API HTTP |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo, el volumen o composición de los datos de entrenamiento, ni sobre técnicas de ajuste como RLHF o DPO. La model card indica explícitamente que "no model weights, training data or proprietary model internals are distributed through this repository, and how the readings are produced is not published".

El único dato operativo relevante es el contrato de salida de la API, que se documenta de forma autoritativa en la página del producto (`https://aionanalytics.in/models/edge-engine`) y que incluye, por contrato y momento: presencia de edge, supervivencia tras costes estimados, una puntuación y una cota inferior reportadas por separado, y la marca temporal de la lectura. Las lecturas se emiten de forma independiente para NIFTY, BANK NIFTY y SENSEX.

## Capacidades

- Evaluación de presencia de ventaja estadística en contratos de opciones sobre índices indios (NIFTY, BANK NIFTY, SENSEX).
- Evaluación separada de si la ventaja sobrevive a los costes estimados de negociación.
- Emisión de una puntuación y una cota inferior como campos distintos.
- Lecturas diferenciadas por subyacente, tratando cada índice como un mercado distinto.
- Marca temporal explícita de cada lectura para trazabilidad y auditoría.
- Consumo vía API HTTP con autenticación por clave y control de cuotas.
- Endpoint público de estado (`GET https://aionanalytics.in/api/v1/edge/underlyings`) sin necesidad de clave.
- No incluye: generación de texto, razonamiento general, código, visión, tool calling, capacidades de agente ni soporte multilingüe declarado.

## Casos de uso

- Contexto para procesos propios de análisis: el integrador consulta la lectura de Edge Engine junto a su propio análisis y su sistema decide qué hacer, usando la puntuación y la cota inferior como información complementaria.
- Monitorización de régimen de mercado: seguimiento de la frecuencia con la que se reporta edge a lo largo del tiempo y su variación según condiciones de mercado, útil para calibrar expectativas del propio proceso.
- Auditoría y backtesting de decisiones: almacenamiento de respuestas fechadas y comparación posterior con resultados observados, para evaluar si las lecturas aportaron valor predictivo.
- Filtrado previo en pipelines de investigación cuantitativa: descartar contratos donde el sistema reporta ausencia de edge antes de ejecutar análisis más costosos.
- Alertas operativas internas: integración de la lectura en sistemas de alerta que notifiquen cambios en la presencia de edge para un subyacente concreto.
- Documentación de cumplimiento interno: registro sistemático de lecturas y marcas temporales para trazabilidad en procesos de revisión interna.
- Análisis comparativo entre índices: contraste de lecturas simultáneas entre NIFTY, BANK NIFTY y SENSEX para estudiar diferencias de microestructura y costes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No aplica inferencia local: el sistema es API-first y no se distribuyen pesos.
- No se requiere VRAM ni GPU por parte del usuario; todo el cómputo ocurre en la infraestructura gestionada por AION Analytics.
- No hay opciones de despliegue con vLLM, llama.cpp, Ollama o TGI, ya que no existen artefactos de modelo descargables.
- La latencia y el throughput dependen del plan contratado y de las cuotas de la API; no se publican cifras concretas en la información disponible.
- El endpoint de estado (`/api/v1/edge/underlyings`) permite comprobar disponibilidad sin clave.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos o servicios comparables de la misma categoría (lectura de edge tras costes en opciones sobre índices indios) con los que establecer una comparación técnica rigurosa.

## Limitaciones y advertencias

- No predice dirección ni magnitud del movimiento: solo informa de si hay evidencia de edge tras costes.
- Las rupturas estructurales repentinas pueden no reflejarse hasta que se observe el nuevo estado de mercado.
- Las relaciones históricas pueden debilitarse en cambios de régimen, modificaciones regulatorias o shocks de liquidez.
- Uso fuera de alcance: señal de trading autónoma, disparador de ejecución automática, predicción exacta de precios, decisiones de cumplimiento o idoneidad, mercados fuera del ámbito indio y ejecución de latencia ultrabaja.
- La licencia AION Proprietary Licence restringe el uso comercial: solo se permite leer, enlazar y citar pasajes breves con atribución; cualquier otro uso requiere licencia comercial (contacto: contact@aionanalytics.in).
- El servicio alojado, sus modelos, pesos y metodología no se licencian ni distribuyen en el repositorio; el acceso se rige por los términos del sitio web y el plan de API.
- El nivel gratuito de Indian Market Intelligence no implica acceso gratuito a Edge Engine; las peticiones se miden y las que exceden la cuota se rechazan.
- AION Analytics no es un analista de investigación ni asesor de inversión registrado en SEBI; la información no constituye asesoramiento de inversión.
- No existe demo interactiva pública ni repositorio de código fuente publicado en la organización oficial de GitHub.
- AION Analytics Private Limited (India) no está afiliada a Aion Analytics LLC (Estados Unidos) ni a AION Labs (Israel).

## Enlaces

- Hugging Face: https://huggingface.co/aion-analytics-india/aion-edge-engine
- Página del producto y documentación de la API: https://aionanalytics.in/models/edge-engine
- Catálogo de API y planes de acceso: https://aionanalytics.in/apis
- Endpoint público de estado: https://aionanalytics.in/api/v1/edge/underlyings
- Organización en GitHub: https://github.com/AION-Analytics-India
- Página de LinkedIn: https://www.linkedin.com/company/aion-analytics-india/
- Organización en Hugging Face: https://huggingface.co/aion-analytics-india
