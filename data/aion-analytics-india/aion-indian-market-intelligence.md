# aion-analytics-india/aion-indian-market-intelligence

## Resumen

AION Indian Market Intelligence (IMI) es un servicio de análisis de impacto de eventos de mercado para el mercado indio, publicado por AION Analytics Private Limited (India) bajo la organización de Hugging Face `aion-analytics-india`. No se trata de un modelo de pesos abiertos: la model card describe explícitamente una API propietaria alojada, sin inferencia ni pesos descargables en Hugging Face. El repositorio (0,5 GB) actúa como tarjeta de documentación del producto, no como distribución del modelo.

El sistema recibe un titular (headline) de noticias financieras y, opcionalmente, un cuerpo de texto, y devuelve un vector JSON de 32 sectores con impactos numéricos, un valor de confianza numérica y vistas de stakeholders (grupos de interés). Los sectores con impacto cero permanecen en el JSON. La API admite formato de salida `json` (por defecto) o `text`, y se invoca mediante `POST https://api.aionanalytics.in/v1/analyze` con cabecera `X-API-Key`.

Su relevancia actual es acotada: el producto está en fase de acceso restringido (las claves de autoservicio están pausadas para nuevos registros), acumula 3 descargas y 1 like en Hugging Face, y no publica arquitectura, tamaño, contexto ni benchmarks. La información disponible permite caracterizar la interfaz y el modelo de licencia, pero no las capacidades internas del modelo subyacente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo propietario alojado; no se publica) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, hi |
| Licencia | AION Proprietary Licence (`aion-proprietary`, `license: other`) |
| Formato de pesos | no disponible (no se distribuyen pesos; solo API REST) |

## Arquitectura y entrenamiento

No se publica información sobre la arquitectura del modelo subyacente (transformer, MoE, SSM u otra), el número de parámetros, la longitud de contexto ni el volumen o composición del dataset de entrenamiento. La model card solo indica que se trata de un clasificador de eventos de mercado y que los titulares no clasificados o resueltos dinámicamente mediante fallback pueden retenerse para mejorar y entrenar el clasificador, vinculados a la clave de API mediante un hash unidireccional.

El único detalle técnico verificable es la política de retención de datos: el texto de consulta distinto de los titulares no se retiene según la política publicada, y la facturación usa hashes de consulta. No se documentan técnicas de RLHF, DPO, decodificación especulativa ni innovaciones de atención. La salida se estructura como un vector de 32 sectores con impactos numéricos, confianza y vistas de stakeholders; no se incluye actualmente un recibo de razonamiento (reasoning receipt) en la API pública.

## Capacidades

- Análisis de impacto de titulares financieros sobre 32 sectores del mercado indio, con vector JSON de impactos numéricos.
- Puntuación de confianza numérica por análisis.
- Vistas de stakeholders (grupos de interés) cuando están disponibles.
- Formato de salida dual: JSON (por defecto) y texto plano (`text/plain; charset=utf-8`).
- Entrada de titular más cuerpo opcional (`body`).
- Soporte de dos idiomas: inglés (en) e hindi (hi).
- Integración vía API REST con autenticación por `X-API-Key`.
- Envoltorio MCP (Model Context Protocol) disponible en repositorio separado, orientado a integración con agentes y asistentes.
- No se documenta soporte de tool calling nativo, visión, audio, modo thinking ni razonamiento multi-paso más allá del análisis de un evento por consulta.

## Casos de uso

- Análisis de titulares macroeconómicos: enviar un titular como "RBI announces a change in the policy repo rate" y obtener el vector de impacto sectorial para evaluar qué sectores se ven afectados por un cambio de política monetaria.
- Monitorización de política regulatoria: procesar comunicados de organismos reguladores indios y traducirlos a impactos por sector, útil para equipos de cumplimiento y análisis de riesgo.
- Investigación de eventos de mercado: alimentar titulares históricos para construir series de impacto sectorial y estudiar la reacción del mercado ante eventos similares.
- Integración en asistentes financieros vía MCP: conectar el servidor MCP a un agente conversacional para que consulte impactos sectoriales bajo demanda durante una conversación.
- Filtrado y priorización de noticias: clasificar un flujo de titulares por magnitud de impacto y confianza para que analistas humanos revisen primero los eventos de mayor relevancia.
- Generación de informes en texto plano: usar `output_format: text` para producir resúmenes legibles del impacto de un titular, con confianza e impactos no nulos, integrables en boletines internos.
- Evaluación de exposición de cartera: mapear los sectores con impacto no nulo a posiciones de una cartera para estimar exposición a eventos concretos (requiere lógica de mapeo propia, no incluida en la API).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión, recall, F1, latencia ni throughput, ni comparaciones con otros modelos.

## Requisitos de hardware

- No aplica hardware local: el modelo se consume exclusivamente como API alojada; no se distribuyen pesos ni artefactos de inferencia.
- No es posible desplegarlo con vLLM, llama.cpp, Ollama ni TGI, ya que no hay pesos disponibles.
- El cliente solo necesita conectividad HTTPS y una clave de API válida (`X-API-Key`).
- Latencia y throughput: no disponibles; dependen del servicio alojado y del plan de cuota contratado.
- El repositorio de Hugging Face (0,5 GB) contiene documentación y artefactos auxiliares, no pesos ejecutables.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de análisis de impacto de eventos para el mercado indio, ni datos de rendimiento que permitan una comparación rigurosa. Los resultados de búsqueda web obtenidos corresponden al videojuego AION y a la enciclopedia Aiôn, sin relación con este producto.

## Limitaciones y advertencias

- No es un modelo de pesos abiertos: no se puede descargar, inspeccionar, auditar ni ejecutar localmente; la metodología no se publica.
- Licencia propietaria (AION Proprietary Licence): solo se permite leer, enlazar y citar pasajes cortos con atribución; cualquier otro uso requiere licencia comercial (contact@aionanalytics.in).
- El uso de la API se rige por los términos del sitio web y el plan contratado, no por la licencia del repositorio.
- Acceso restringido: las claves de autoservicio están pausadas para nuevos registros; solo las claves existentes siguen operativas bajo sus términos.
- La API no incluye actualmente un recibo de razonamiento; no se puede verificar cómo se llega a un impacto sectorial concreto.
- Riesgo de alucinación y de clasificación errónea no cuantificado: no se publican métricas de precisión ni tasas de error.
- Privacidad: los titulares no clasificados o resueltos por fallback pueden retenerse para entrenamiento, vinculados a la clave de API por hash unidireccional; conviene revisar la política de privacidad antes de enviar datos sensibles.
- La API analiza únicamente el texto que el cliente proporciona; no incluye ingesta continua de noticias licenciadas (servicio institucional separado) ni derechos sobre datos de origen.
- No otorga derechos de ejecución bursátil ni constituye asesoramiento de inversión; es información de investigación y no garantiza resultados de mercado.
- Cobertura limitada a dos idiomas (en, hi) y al mercado indio; no se documenta comportamiento fuera de ese ámbito.
- Volumen de adopción muy bajo (3 descargas, 1 like) y sin pipeline declarado, lo que dificulta validar su madurez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/aion-analytics-india/aion-indian-market-intelligence
- Organización en Hugging Face: https://huggingface.co/aion-analytics-india
- GitHub canónico: https://github.com/AION-Analytics-India/aion-indian-market-intelligence
- Página del producto IMI: https://aionanalytics.in/models/indian-market-intelligence
- Referencia de la API: https://aionanalytics.in/docs/api-reference.txt
- Envoltorio MCP: https://github.com/AION-Analytics-India/aion-mcp-server
- Demo con salida guardada: https://aionanalytics.in/demo/imi
- Demo con titular propio: https://aionanalytics.in/demo/key?product=imi
- Catálogo de APIs y planes: https://aionanalytics.in/apis
- Servicio institucional: https://aionanalytics.in/infrastructure
- Política de privacidad: https://aionanalytics.in/legal/privacy
- Contacto para licencia comercial: contact@aionanalytics.in
