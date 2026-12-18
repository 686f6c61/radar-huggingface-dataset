# cudabenchmarktest/Phosphor

## Resumen

Phosphor es un asistente local multimodal orientado a interacción por voz en tiempo real, desarrollado por el usuario `cudabenchmarktest` (los pesos se publican bajo la licencia genérica `component-terms`). El paquete combina un modelo de lenguaje de aproximadamente 9B parámetros (8.953.803.264 pesos según los metadatos del Hub) con un proyector de audio y visión, pesos de síntesis de voz en streaming y una voz clonada por defecto. El pipeline declarado es `audio-to-audio`, con etiquetas que confirman soporte de tool calling estructurado, visión nativa y conversación hablada.

El problema que resuelve es la orquestación de un asistente de voz completamente local: descubrimiento y uso de herramientas, integración de resultados en llamadas de seguimiento y respuesta hablada en streaming tras un turno de voz confirmado. Su relevancia actual radica en que está empaquetado para ejecutarse en hardware de borde (Jetson AGX Orin) con una ventana de contexto de 32.768 tokens y un arnés de ejecución público (`phosphor-harness`) que automatiza la detección de GPU, la verificación de pesos y el arranque de un servicio dúplex.

La información disponible es escasa en cuanto a arquitectura interna, datos de entrenamiento y benchmarks académicos: la model card se centra en pruebas funcionales del arnés sobre Jetson, no en métricas comparativas estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con proyector de audio y visión; familia transformer no confirmada) |
| Parámetros totales | 8.953.803.264 (≈8,95B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (según el arnés de producción en Jetson AGX Orin) |
| Tipos de cuantización | GGUF cuantizado (el paquete incluye "the quantized 9B model"); se menciona `imatrix` en las etiquetas; no se detallan niveles concretos |
| Idiomas soportados | no disponible |
| Licencia | `other` / `component-terms` (enlace a LICENSE.md en el repo) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

No hay información publicada sobre la arquitectura interna del modelo base, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Lo que sí se documenta es la composición del paquete: un modelo de lenguaje cuantizado de 9B, un proyector de audio, un proyector de visión, pesos de voz en streaming y una voz clonada por defecto que se carga automáticamente.

El elemento técnico diferencial es el modo de razonamiento hablado: cuando está activado, el flujo de razonamiento en vivo del modelo se sintetiza con el mismo modelo de voz, a tempo normal pero 4,5 semitonos más grave y 12 dB más bajo, y las respuestas ordinarias cancelan ese flujo cuando están listas. El estado de activación persiste entre reinicios del servicio. El arnés también implementa aprendizaje de procedimientos de navegador: una habilidad se habilita tras dos resultados de herramienta distintos y verificados de forma independiente en turnos separados.

## Capacidades

- Generación de texto y razonamiento conversacional con ventana de 32.768 tokens.
- Entrada nativa de imagen mediante proyector visual: puede solicitar una captura a una cámara conectada y procesar los píxeles devueltos.
- Speech-to-speech en streaming con voz clonada y servicio dúplex.
- Tool calling estructurado con validación de argumentos y devolución de errores y resultados de ejecución al modelo para llamadas de seguimiento.
- Descubrimiento de herramientas y uso de sus resultados en llamadas posteriores.
- Catálogo de herramientas local: shell y terminal, ficheros del espacio de trabajo, documentos, controles de escritorio, navegador visible, fuentes web, MCP, memoria, delegación, Bluetooth, Wi-Fi e inventario de hardware.
- Geolocalización aproximada vía navegador (ciudad o región y zona horaria, excluyendo la IP pública), con opción de sobrescritura por parte del operador.
- Acceso a periféricos: descubrimiento de dispositivos serie con velocidad de baudios, lectura de muestras ADC y captura de cámara.
- Modo de razonamiento hablado con reproducción diferenciada (más grave y más silenciosa).
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de voz local en escritorio Linux: el arnés `phosphor-harness` detecta GPU y dispositivos de audio y levanta un servicio dúplex; el modelo gestiona turnos de voz con respuesta en streaming y objetivo de arranque de reproducción de 900 ms en respuestas normales.
- Automatización de escritorio y navegador: el modelo puede navegar a una página pública, leer la instantánea renderizada del DOM y capturar el viewport, lo que permite flujos de extracción de información verificables.
- Operación de periféricos y sensores en entornos de borde: descubrimiento de dispositivos serie, lectura de muestras ADC reales y restauración de la propiedad del dispositivo, útil en telemetría industrial o prototipado con Jetson.
- Asistente con memoria y delegación: lectura de un archivo del propietario y devolución de una frase exacta desde un modelo residente compartido mediante delegación, aplicable a asistentes personales con estado persistente.
- Integración de herramientas MCP en pipelines internos: el catálogo cubre MCP además de shell y ficheros, lo que permite exponer servicios internos como herramientas con validación de argumentos tipados.
- Control de dispositivos inalámbricos: escaneo Bluetooth en vivo que informa del nombre anunciado del dispositivo y devuelve resultado vacío en controles sin nombre, con recibos filtrados por nombre de 266 bytes frente a 3.564 bytes del escaneo en bruto.
- Asistente con razonamiento audible: útil en escenarios de accesibilidad o de supervisión, donde el flujo de razonamiento se reproduce a menor volumen y tono mientras se prepara la respuesta final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). La model card solo reporta evaluaciones funcionales del arnés sobre Jetson AGX Orin, que se resumen a continuación.

| Prueba directa en producción | Resultado observado |
|---|---|
| Chrome visible y escritorio | Navegación a página pública, lectura de instantánea renderizada y captura del viewport; recibos en vivo de los manejadores |
| Localización | JSON vía navegador con ciudad o región aproximada y zona horaria, excluyendo la IP pública |
| Herramientas, reintentos y ficheros | Catálogo, recibo de fallo de shell, compilación de regex tipada, ficheros, documentos, terminal y MCP sobre fixtures controlados |
| Memoria y delegación | Lectura del archivo del propietario; el modelo residente compartido devolvió la frase exacta delegada |
| Sensor y cámara | Descubrimiento de dispositivo serie y baudios, gestión de ocupado, lectura de muestras ADC reales y captura de cámara en vivo |

| Fixture hablado sobre el runtime desplegado | Resultado |
|---|---|
| Respuesta ordinaria sin llamada de ajustes | Superado |
| Calculadora y respuesta hablada exacta | Superado |
| Navegación en Chrome visible y título renderizado | Superado |
| Ajuste de razonamiento nativo desactivado | Superado |
| Petición de cámara y respuesta hablada | Superado |
| Descubrimiento de dispositivo serie | No superado (llamadas correctas a `peripheral_inventory`; turno fuera de plazo) |
| Ajuste de razonamiento nativo activado | Superado |
| Fecha local mediante la ruta de reloj | Superado |
| Clima actual con localización y fuente web | Superado |
| Ganancia de razonamiento 0.4.9 y respuesta exacta de calculadora | Superado |
| Inventario breve de serie USB 0.4.9 | No superado (llamadas correctas a `peripheral_inventory`) |

Métricas de latencia medidas en el servicio en vivo (encolado PCM): objetivo de 900 ms para respuesta normal, con un arranque medido de 1.120 ms antes de la reproducción; objetivo de 1.200 ms para razonamiento, con mediana de 1.440 ms de encolado y 3 recargas de razonamiento registradas. En la versión 0.4.8 se superaron 8 de 9 casos del conjunto hablado y los 53 registros del catálogo en comprobación directa acotada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 8,95B parámetros, una cuantización de 4 bits requiere del orden de 5-6 GB de pesos, más los proyectores de audio y visión y los pesos de voz; el tamaño del repo es de 15,9 GB, lo que sugiere que incluye múltiples artefactos y posiblemente varias precisiones.
- GPU de referencia documentada: Jetson AGX Orin, plataforma sobre la que se ejecutaron todas las pruebas del arnés.
- El arnés detecta la GPU automáticamente y permite sobrescrituras de dispositivo; no se enumeran modelos de GPU de escritorio compatibles.
- Cabe en GPU de consumo: no disponible (no se confirma ni se descarta).
- Opciones de despliegue: `phosphor-harness` mediante `npx --yes phosphor-harness` (servicio dúplex en escritorio Linux); descarga manual con `hf download cudabenchmarktest/Phosphor --revision v0.3.3 --local-dir runtime/weights` y verificación con `sha256sum -c SHA256SUMS`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: objetivos de 900 ms (respuesta normal) y 1.200 ms (razonamiento) de arranque de reproducción; valores medidos de 1.120 ms y 1.440 ms de mediana respectivamente.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos ni datos de benchmarks que permitan establecer una comparativa homogénea en parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: documentado en el caso de enlaces; en una prueba controlada de Chrome, el modelo informó correctamente de la ausencia del enlace solicitado pero además describió un enlace que la página no contenía.
- Robustez acústica: dos casos hablados con URL fallaron porque el puente acústico transcribió mal el nombre de host.
- Cumplimiento de plazos: el descubrimiento de dispositivo serie y el inventario breve de serie USB no cumplieron el plazo de respuesta hablada en dos ejecuciones (0.4.8 y 0.4.9), pese a emitir llamadas correctas a `peripheral_inventory`.
- Aprendizaje de habilidades de navegador: requiere dos resultados de herramienta distintos y verificados de forma independiente en turnos separados antes de habilitar un procedimiento, lo que limita la adaptación inmediata.
- Licencia: `other` con nombre `component-terms` y enlace a LICENSE.md; las condiciones de uso comercial no están detalladas en la información disponible y deben consultarse en el fichero de licencia antes de cualquier despliegue en producción.
- Idiomas soportados no disponibles, lo que impide garantizar cobertura multilingüe.
- Dependencia de plataforma: el arranque rápido está documentado únicamente para sesiones de escritorio Linux con requisitos de GPU y audio específicos.
- El paquete incluye una voz clonada por defecto que se carga automáticamente, lo que puede plantear consideraciones adicionales de licencia y privacidad según el caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cudabenchmarktest/Phosphor
- Licencia: https://huggingface.co/cudabenchmarktest/Phosphor/blob/main/LICENSE.md
- Arnés de ejecución: https://github.com/robit-man/phosphor-harness
- Arnés, revisión de evaluación 0.4.8: https://github.com/robit-man/phosphor-harness/tree/d345f688cc2b5f03d43bccdbacd82fdfc0f17fa3
- Arnés, revisión de evaluación 0.4.10: https://github.com/robit-man/phosphor-harness/tree/69bbc198137aa042c222d4967b08e10a940048d8
- Resultados por herramienta y de reproducción: `tool-evaluation.json` (referenciado en la model card)
