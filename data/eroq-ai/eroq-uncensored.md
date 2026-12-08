# eroq-ai/eroq-uncensored

## Resumen

Eroq Uncensored es un motor de generación de imágenes fotorrealistas desarrollado por eroq-ai y distribuido exclusivamente como servicio a través de su plataforma (studio y API). No se publican pesos: el repositorio de Hugging Face actúa únicamente como model card que documenta el acceso al modelo, que se ejecuta en la infraestructura del proveedor. Su propuesta se centra en renderizar escenas intensas, temas oscuros y realismo crudo dentro de una política de uso aceptable, evitando los rechazos típicos de motores moderados.

El modelo permite mantener rostros mediante hasta cuatro imágenes de referencia, ofrece cinco relaciones de aspecto (1:1, 3:4, 4:3, 9:16 y 16:9), modo de edición in situ y generación de hasta cuatro tomas por ejecución con un tiempo aproximado de 15 segundos por toma. El control de adherencia al prompt se realiza mediante CFG en un rango de 0 a 3, y no dispone de prompt negativo.

La relevancia del modelo radica en su enfoque de privacidad: eroq ejecuta sus propios motores y no entrena con los prompts ni con las imágenes generadas, y el modo privado no conserva archivo ni entrada en biblioteca. Está orientado a ficción para personas adultas y su licencia es propietaria (eroq-terms). No hay información disponible sobre arquitectura interna, número de parámetros ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (modelo servido como API, sin pesos publicados) |
| Idiomas soportados | no disponible |
| Licencia | eroq-terms (propietaria, enlace: https://eroq.ai/legal/terms) |
| Formato de pesos | no disponible (no se publican pesos) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo (transformer, difusión, híbrida u otra), el número de parámetros, el volumen de datos de entrenamiento ni la composición del dataset. Tampoco se detallan procesos de ajuste como RLHF, DPO o fine-tuning específico. La model card únicamente describe el comportamiento del servicio: generación de imágenes fotorrealistas, soporte de hasta cuatro referencias visuales para mantener rostros, modo de edición in situ y control mediante CFG (0 a 3) sin prompt negativo.

La innovación destacable, según la documentación disponible, es de producto más que de arquitectura: ejecución en infraestructura propia del proveedor, política de uso escrita en lugar de filtro automático, generación asíncrona mediante jobs (respuesta 202 con un job por toma), modo privado que no retiene datos y disponibilidad a través de un servidor MCP remoto para agentes como Claude o Cursor. No se especifican detalles técnicos del pipeline de generación ni del entrenamiento.

## Capacidades

- Generación de imágenes fotorrealistas a partir de descripciones textuales tipo brief fotográfico (sujeto, vestuario, escenario, luz, lente y película).
- Mantenimiento de rostros mediante hasta cuatro imágenes de referencia o mediante personajes y elementos guardados (@mention).
- Modo de edición in situ: modificación de una imagen existente con una escena y un sujeto.
- Cinco relaciones de aspecto: 1:1, 3:4, 4:3, 9:16 y 16:9.
- Generación de entre una y cuatro tomas por ejecución, con un tiempo aproximado de 15 segundos por toma.
- Control de adherencia al prompt mediante CFG en rango de 0 a 3.
- Etiquetas de estilo sugeridas (tipos de cámara, estilos fotográficos, iluminación, tipos de película) aplicables con un clic.
- Contenido sin moderación automática dentro de la política de uso aceptable (ficción, temas oscuros, realismo crudo).
- Privacidad por diseño: no se entrena con prompts ni renders; modo privado sin retención de datos.
- Acceso mediante API asíncrona con jobs y polling, y mediante servidor MCP remoto para agentes.
- No dispone de prompt negativo.

## Casos de uso

- Ilustración de ficción oscura y narrativa noir: el modelo renderiza escenas intensas (interrogatorios, ambientes sórdidos, violencia ficcional) que motores moderados rechazarían, lo que lo hace adecuado para proyectos editoriales o audiovisuales de género.
- Producción de arte conceptual fotorrealista: equipos de dirección de arte pueden generar referencias visuales con briefs detallados (luz, lente, película) y hasta cuatro tomas por ejecución para explorar variantes rápidamente.
- Mantenimiento de personajes consistentes en series: el uso de hasta cuatro imágenes de referencia o de personajes guardados permite conservar el rostro de un personaje a lo largo de múltiples escenas y formatos.
- Edición de imágenes existentes: el modo de edición in situ permite modificar una escena con un sujeto concreto, útil para retoques de composición en flujos de postproducción.
- Generación integrada en agentes y asistentes: mediante el servidor MCP remoto, agentes como Claude o Cursor pueden solicitar imágenes dentro de flujos multi-paso, por ejemplo para completar un documento o una presentación.
- Automatización vía API en pipelines de contenido: la API asíncrona con jobs permite encolar generaciones por lotes (hasta cuatro tomas por llamada) en sistemas de publicación o CMS.
- Proyectos con requisitos de privacidad: el modo privado, sin archivo ni entrada en biblioteca, encaja en encargos sensibles donde no debe quedar rastro de los prompts o renders.
- Generación de retratos y fotografía de moda ficticia: las etiquetas de estilo (cámaras, películas como Kodak Portra) y el control de CFG permiten ajustar la estética fotográfica con precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el modelo no se distribuye; se ejecuta en la infraestructura de eroq).
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no aplicable, al no publicarse pesos.
- Opciones de despliegue: exclusivamente a través del studio de eroq (https://eroq.ai/studio) o de su API (https://eroq.ai/v1/images/generations), con autenticación mediante API key. También disponible como servidor MCP remoto.
- Latencia y throughput: aproximadamente 15 segundos por toma según la model card; la generación es asíncrona con polling de jobs (el polling es gratuito). No se especifican cifras de throughput agregado.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de arquitectura, parámetros ni benchmarks que permitan una comparación rigurosa con otros motores de generación de imágenes. Como referencia cualitativa, se diferencia de alternativas de código abierto (por ejemplo, familias Stable Diffusion o Flux) en que no publica pesos y solo se ofrece como servicio, y de otros servicios comerciales en su política de contenido sin moderación automática dentro de una política de uso escrita.

## Limitaciones y advertencias

- No se publican pesos ni arquitectura: imposible auditar el modelo, ejecutarlo localmente o integrarlo fuera de la plataforma de eroq.
- Licencia propietaria (eroq-terms): es necesario revisar las condiciones en https://eroq.ai/legal/terms antes de cualquier uso comercial.
- Contenido restringido a ficción y a personas adultas: prohibido cualquier material con menores, personas reales identificables sin consentimiento o contenido ilegal; las solicitudes que vulneran la política se rechazan antes de facturar.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir anatomías, textos o detalles inconsistentes con el prompt.
- Sin prompt negativo: el control de la generación depende exclusivamente de la descripción positiva y del CFG (0 a 3), lo que limita la supresión de elementos no deseados.
- Idiomas soportados no especificados: se desconoce el rendimiento con prompts en castellano u otras lenguas distintas del inglés.
- Dependencia de servicio: disponibilidad, latencia y coste dependen de la plataforma eroq; no hay opción de despliegue propio.
- Sin datos de benchmarks ni de sesgos conocidos: no es posible evaluar de forma cuantitativa su calidad frente a alternativas.
- El repositorio de Hugging Face no contiene artefactos ejecutables, solo la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eroq-ai/eroq-uncensored
- Studio: https://eroq.ai/studio
- Página del modelo: https://eroq.ai/models/eroq-uncensored
- Documentación de la API: https://eroq.ai/docs
- API de imágenes: https://eroq.ai/docs/images
- Servidor MCP remoto: https://eroq.ai/mcp
- Panel de desarrolladores (API key): https://eroq.ai/dashboard/developers
- Términos de licencia: https://eroq.ai/legal/terms
- Política de uso aceptable: https://eroq.ai/legal/aup
