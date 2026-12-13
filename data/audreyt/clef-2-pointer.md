# audreyt/clef-2-pointer

## Resumen

Clef-2 pointer heads es un conjunto de dos cabezas de extracción de información (pointer heads) publicadas por la desarrolladora audreyt sobre el modelo base Cloudflare/clef-2. No se trata de un modelo generativo completo, sino de dos artefactos ligeros (81.956 y 162.196 parámetros) que se acoplan a los pesos BF16 originales de Clef-2 para localizar spans literales de texto, números, fechas y horas dentro de un documento, devolviendo un span o una abstención explícita. Es un experimento orientado a Apple Silicon que añade un endpoint `POST /v1/clairic` al servidor nativo Metal de Splash.

El interés técnico reside en su planteamiento como extractor literal con abstención calibrada: frente a un modelo generativo que puede alucinar valores, estas cabezas puntúan presencia, inicio y fin de span, y pueden declarar ausencia. La versión v2 se destila a partir de respuestas del modelo abierto Clairic 27B, mientras que v1 es una línea base supervisada. El repositorio no contiene pesos del backbone ni conversión a YASAKANI, por lo que el checkpoint original de Clef-2 sigue siendo imprescindible.

El proyecto es claramente preliminar: cero descargas, cero likes, publicado en diciembre de 2026, con resultados medidos sobre datos sintéticos y advertencias explícitas sobre la calibración de la confianza. Es relevante para quienes investigan extracción de información estructurada con abstención sobre hardware Apple, no como solución de producción lista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas pointer sobre backbone Clef-2 (transformer); puntuación separada de inicio, fin y presencia en v1; puntuación conjunta de span completo y ausencia en v2 |
| Parametros totales | v1: 81.956; v2-distilled: 162.196 (solo cabezas; backbone Clef-2 aparte, no incluido) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens en total; 32.768 tokens de fuente multiplicado por número de campos |
| Tipos de cuantizacion | BF16 (pesos originales de Clef-2); las cabezas se distribuyen en formato NPZ |
| Idiomas soportados | en, zh (inglés y mandarín) |
| Licencia | apache-2.0 |
| Formato de pesos | `.npz` (cabezas); el backbone Clef-2 se descarga por separado en BF16 |

## Arquitectura y entrenamiento

Las cabezas son módulos pointer que operan sobre las representaciones internas de Clef-2. La v1 (línea base) usa puntuaciones independientes de inicio, fin y presencia, con 81.956 parámetros. La v2-distilled (162.196 parámetros) puntúa spans completos y ausencia de forma conjunta, y se entrenó con respuestas del modelo abierto Clairic 27B como profesor, mezclando anotaciones sintéticas con respuestas ponderadas por confianza y probabilidades de nulo. Cuando una respuesta aparecía varias veces sin offset del profesor, el entrenamiento repartía su probabilidad entre las ocurrencias coincidentes.

El conjunto de entrenamiento consta de 272 notas sintéticas, separadas de 48 de validación y 80 de test. Las notas de entrenamiento de v2 tenían entre 40 y 107 unidades, 5 a 7 campos y fechas en formato ISO. Las unidades son palabras latinas, secuencias de dígitos o grafemas individuales; la cabeza v2 considera hasta 32 unidades por span. La integración con Splash añade captura de atención nativa y un loader que comparte un único worker de Clef-2 con el endpoint de decisión existente (`POST /v1/systemone`). No se documenta uso de RLHF ni DPO.

## Capacidades

- Extracción literal de texto, números, fechas y horas a partir de un documento y una definición de campos.
- Abstención explícita: devuelve `null` cuando la cabeza considera que el campo no está presente, en lugar de inventar un valor.
- Puntuación de confianza por respuesta, calibrada únicamente sobre datos sintéticos de validación.
- Soporte de hasta 32 campos por petición y 16.384 tokens en total.
- Offsets de texto en puntos de código Unicode con fin exclusivo.
- Multilingüe limitado a inglés y mandarín.
- Integración con servidor Metal nativo en Apple Silicon mediante el endpoint `POST /v1/clairic`.
- No soporta tool calling, agentes, visión, audio, cálculo, resolución de fechas relativas, listas ni pronósticos.

## Casos de uso

- Extracción de campos estructurados en documentos administrativos: definir campos como título, responsable o fecha y obtener el span literal con abstención cuando el dato no aparece, útil para pipelines de digitalización con revisión humana.
- Procesamiento de notas de reunión en inglés y mandarín: extraer nombres de asistentes, fechas y temas con offsets verificables que permiten resaltar el texto original en una interfaz.
- Enriquecimiento de bases documentales con control de alucinación: al devolver `null` en campos ausentes, reduce falsos positivos frente a un generador libre, a costa de una cobertura menor.
- Prototipado en Apple Silicon: desarrolladores con Mac pueden levantar el servidor Splash con Metal y probar extracción sobre el checkpoint Clef-2 sin GPU dedicada, usando `--expert-memory 16G`.
- Anotación asistida con offsets: los offsets Unicode permiten construir herramientas de etiquetado que señalan la mención exacta, aunque conviene validar la ocurrencia concreta cuando el valor se repite.
- Evaluación comparativa de destilación: investigadores pueden reproducir la comparación entre v1, v2 supervisada y v2 destilada sobre el conjunto sintético publicado para estudiar el efecto del profesor Clairic 27B.
- Filtrado previo en pipelines de extracción: usar la abstención como señal para derivar documentos dudosos a un modelo mayor o a revisión manual.

## Benchmarks y rendimiento

Resultados sobre 80 notas sintéticas (mitad inglés, mitad mandarín), 5 campos por nota con uno deliberadamente ausente; 400 valores en total, 224 campos de texto presentes.

| Variante | Valores correctos /400 | EN /200 | Mandarín /200 | Rellenos erróneos /80 ausentes | Correctos/aceptados a 0,8 | Offsets exactos /224 |
|---|---:|---:|---:|---:|---:|---:|
| Clef v1 (línea base) | 306 | 163 | 143 | 10 | 169/202 | 135 |
| v2 supervisada (control preseleccionado) | 337 | 172 | 165 | 15 | 241/276 | 142 |
| Clairic 27B abierto (profesor, referencia) | 385 | 194 | 191 | 12 | 301/306 | 122 |
| v2 destilada (publicada; secundaria) | 356 | 182 | 174 | 5 | 231/247 | 149 |
| v2 destilada + features transferidas (abación; secundaria) | 345 | 170 | 175 | 10 | 218/243 | 149 |

Las tres cabezas v2 devolvieron 309/313 valores correctos en validación. En 99 respuestas repetidas, la cabeza destilada devolvió 91 valores correctos y 49 ocurrencias correctas, frente a Clairic con 99 valores correctos y ningún offset de ocurrencia. La cabeza destilada devolvió un valor de alta confianza para un campo ausente. La ventaja de la destilada requiere un conjunto de test nuevo para confirmarse.

## Requisitos de hardware

- El backbone Clef-2 en BF16 requiere al menos 107 GiB de espacio en disco para la descarga y el build.
- macOS 26.4 o superior con Xcode, toolchain de Metal, Python 3.12–3.14 y CLI de Hugging Face.
- Servidor Splash con `--device metal` y `--expert-memory 16G` como referencia de la model card.
- Las cabezas en sí son minúsculas (menos de 1 MB en NPZ); el coste está en el backbone.
- No se documenta soporte para GPU NVIDIA, vLLM, llama.cpp, Ollama ni TGI; el despliegue descrito es exclusivamente Metal nativo vía Splash.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-2 pointer heads (este) | 81.956 / 162.196 (cabezas) | 16.384 tokens | Extracción literal con abstención | apache-2.0 | HF, requiere Clef-2 |
| Cloudflare/clef-2 | no disponible | no disponible | Modelo base subyacente | no disponible en la información | HF |
| Cloudflare/clairic (27B) | 27B | no disponible | Generación/extensión con respuestas abiertas | no disponible en la información | HF |
| Clef v1 (línea base interna) | 81.956 | 16.384 tokens | Pointer supervisado | apache-2.0 | Incluido en el repo |

No se dispone de datos de otros extractores comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un extractor literal, no la API completa de Clairic: no calcula, no resuelve fechas relativas, no devuelve listas, no pronostica ni lee imágenes.
- Límites duros: 32 campos, 16.384 tokens totales y 32.768 tokens de fuente por campo; máximo 32 unidades por span en v2.
- Las fechas requieren año explícito; las horas retenidas pueden perderse (se documentan dos casos, uno en un documento de 2.182 tokens).
- La confianza solo está calibrada sobre datos sintéticos de validación; no debe interpretarse como probabilidad fiable en producción.
- Un valor correcto puede apuntar a la mención equivocada cuando el texto se repite; los offsets deben validarse.
- Riesgo de relleno erróneo en campos ausentes: 5/80 en la destilada y 15/80 en la control supervisada.
- Idiomas limitados a inglés y mandarín; no hay evidencia de rendimiento en castellano.
- El repositorio no incluye pesos del backbone ni conversión a YASAKANI; Splash PR #1190 y YASAKANI #96 no cargan las cabezas por sí solos.
- Proyecto experimental con cero descargas y resultados preliminares; no apto para producción sin evaluación propia.
- La licencia apache-2.0 cubre las cabezas, pero el uso del backbone Clef-2 depende de su propia licencia, no detallada aquí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/audreyt/clef-2-pointer
- Modelo base Clef-2: https://huggingface.co/Cloudflare/clef-2/tree/0fe0dd34811ce7402715d7f37ea48ae3147394df
- Modelo profesor Clairic: https://huggingface.co/Cloudflare/clairic/tree/2c161be5cc71bacd6605b99a8c07547e58cfa434
- Repositorio Splash: https://github.com/incoai/splash
- Pull request Splash #1190: https://github.com/incoai/splash/pull/1190
- Pull request YASAKANI #96: https://github.com/yasakani-dev/yasakani/pull/96
