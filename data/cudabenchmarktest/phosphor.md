# cudabenchmarktest/Phosphor

## Resumen

Phosphor es un asistente local multimodal desarrollado por el usuario `cudabenchmarktest` y distribuido a través de Hugging Face. Combina un modelo de lenguaje cuantizado de 9B parámetros con proyectores de audio y visión, pesos de síntesis de voz en streaming y una voz clonada por defecto, todo empaquetado para ejecutarse en local sobre Linux con aceleración GPU, con especial orientación a dispositivos Jetson AGX Orin. El pipeline declarado es `audio-to-audio`, lo que refleja su enfoque en conversación por voz de extremo a extremo.

El modelo está diseñado para funcionar como un asistente de escritorio con razonamiento hablado en streaming, entrada nativa de imagen y llamadas estructuradas a herramientas. Puede descubrir herramientas, encadenar sus resultados en llamadas de seguimiento y emitir una respuesta hablada tras un turno de voz confirmado. El catálogo de herramientas cubre shell local, ficheros del espacio de trabajo, documentos, control de escritorio, navegador visible, fuentes web, MCP, memoria, delegación, Bluetooth, Wi-Fi e inventario de hardware.

Su relevancia radica en que integra en un único paquete pesos cuantizados (safetensors y GGUF), proyectores multimodales y síntesis de voz, con un arnés de ejecución (`phosphor-harness`) que automatiza la detección de GPU y dispositivos de audio, la verificación de pesos y el arranque de un servicio dúplex. El repositorio ocupa 12,7 GB y acumula 464 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal con proyectores de audio y visión; arquitectura base no especificada) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens en el arnés de producción sobre Jetson AGX Orin |
| Tipos de cuantizacion | Cuantizado (se menciona modelo cuantizado de 9B e `imatrix` en los tags; no se detallan los formatos exactos) |
| Idiomas soportados | No disponible |
| Licencia | `other` / `component-terms` (enlace a LICENSE.md en el repo) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (no se especifica si es transformer denso, MoE o híbrido), ni el número de tokens de entrenamiento, la composición del dataset o si se aplicaron técnicas de RLHF o DPO. Lo que sí se documenta es que el paquete integra un modelo de lenguaje cuantizado de 9B parámetros junto con un proyector de audio, un proyector de visión, pesos de síntesis de voz en streaming y una voz clonada por defecto que se carga automáticamente.

La innovación técnica destacable es la integración de razonamiento hablado en streaming: cuando está activado, el flujo de razonamiento en vivo del modelo local se reproduce con el mismo modelo de voz a tempo normal, 4,5 semitonos más grave y 12 dB más silencioso, y las respuestas ordinarias cancelan ese flujo cuando están listas. El estado habilitado persiste entre reinicios del servicio. Además, el modelo valida argumentos estructurados y devuelve errores y resultados de ejecución al modelo para llamadas de seguimiento, lo que habilita cadenas de tool calling con recuperación de fallos.

## Capacidades

- Generación de texto y razonamiento conversacional con modo de razonamiento nativo activable y desactivable.
- Entrada nativa de imagen mediante proyector visual (captura de stills desde cámara conectada).
- Speech-to-speech en streaming con voz clonada y reproducción de razonamiento en paralelo.
- Tool calling estructurado con validación de argumentos y devolución de errores al modelo.
- Descubrimiento de herramientas y uso de resultados en llamadas de seguimiento (multi-step reasoning).
- Catálogo de herramientas: shell y terminal local, ficheros del espacio de trabajo, documentos, control de escritorio, navegador visible, fuentes web, MCP, memoria, delegación, Bluetooth, Wi-Fi e inventario de hardware.
- Herramienta de localización basada en navegador que estima ciudad o región aproximada y zona horaria excluyendo la IP pública, con override opcional proporcionado por el operador.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de escritorio por voz: el modelo gestiona turnos de voz con respuesta hablada en streaming y un objetivo de latencia de arranque de 900 ms para respuestas normales (1.120 ms medidos en un arranque) y 1.200 ms para razonamiento (1.440 ms de mediana), lo que lo hace adecuado para interacción conversacional de baja latencia en local.
- Automatización de navegador: con Chromium instalado, el modelo puede inspeccionar la página actual, hacer clic en enlaces y reportar el título de destino, verificado contra el servidor de pruebas en el caso controlado documentado.
- Control de dispositivos y periféricos: descubre dispositivos serie por nombre y baud rate, gestiona el estado ocupado, lee muestras ADC reales y restaura la propiedad del dispositivo, útil en entornos de laboratorio o hardware embebido.
- Captura y análisis de cámara: solicita un still a una cámara conectada y procesa los píxeles devueltos con el proyector visual, aplicable a inspección visual o vigilancia local.
- Gestión de ficheros y documentos con terminal: ejecuta comandos de shell, compila expresiones regulares tipadas, opera sobre ficheros del espacio de trabajo y documentos, y recibe recibos de fallo para reintentar.
- Memoria y delegación entre agentes: lee el archivo del propietario y devuelve frases exactas de fixtures delegados mediante un modelo residente compartido, útil para arquitecturas multi-agente locales.
- Escaneo de conectividad: realiza escaneos Bluetooth en vivo reportando nombres anunciados y controles de resultado vacío, con recibos filtrados por nombre de 266 bytes frente a 3.564 bytes del escaneo bruto.
- Aprendizaje de habilidades de navegador: el arnés 0.4.11 habilita un procedimiento de navegador tras dos resultados de herramienta distintos y verificados de forma independiente en turnos separados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card documenta evaluaciones funcionales del arnés de producción sobre Jetson AGX Orin a 32.768 tokens de contexto:

| Prueba directa de producción | Resultado observado |
|---|---|
| Chrome visible y escritorio | Navegó a una página pública de ejemplo, leyó el snapshot renderizado y capturó el viewport |
| Localización | JSON basado en navegador devolvió ciudad o región aproximada y zona horaria sin IP pública |
| Herramientas, reintentos y ficheros | Ejercitó el catálogo, recibo de fallo de shell, compilación de regex tipada, ficheros, documentos, terminal y MCP |
| Memoria y delegación | Leyó el archivo del propietario; el modelo residente compartido devolvió la frase exacta del fixture delegado |
| Sensor y cámara | Encontró dispositivo serie del lector de voltaje y baud rate, verificó manejo de ocupado, leyó muestras ADC reales y restauró propiedad; la cámara capturó un still en vivo |

| Fixture hablado en runtime desplegado | Resultado |
|---|---|
| Respuesta ordinaria sin llamada de ajustes | Superado |
| Calculadora y respuesta hablada exacta | Superado |
| Navegación en Chrome visible y título renderizado | Superado |
| Ajuste de razonamiento nativo desactivado | Superado |
| Petición de cámara y respuesta hablada | Superado |
| Descubrimiento de dispositivo serie | No superado (llamadas exitosas incluyeron `peripheral_inventory`; el turno excedió el plazo) |
| Ajuste de razonamiento nativo activado | Superado |
| Fecha local mediante ruta de reloj | Superado |
| Clima actual con localización y fuente web | Superado |
| Ganancia de razonamiento 0.4.9 y respuesta exacta de calculadora | Superado |
| Inventario USB serie breve 0.4.9 | No superado (llamadas exitosas incluyeron `peripheral_inventory`) |

El arnés 0.4.8 superó una comprobación directa acotada de las 53 entradas del catálogo, y una suite hablada separada superó 8 de 9 casos. En el arnés 0.4.10, dos casos hablados de URL fallaron porque el puente acústico transcribió mal el hostname.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el paquete completo ocupa 12,7 GB en disco e incluye modelo cuantizado de 9B, proyectores y pesos de voz.
- GPU recomendadas: Jetson AGX Orin es la plataforma de referencia documentada en las evaluaciones de producción. No se especifican otras GPU.
- Cabe en consumer GPU: no disponible; el arnés detecta la GPU automáticamente y el README remite a la documentación del arnés para requisitos de Linux y GPU.
- Opciones de despliegue: `phosphor-harness` (instalador `npx --yes phosphor-harness`) que arranca un servicio dúplex; descarga manual de pesos con `hf download cudabenchmarktest/Phosphor --revision v0.3.3 --local-dir runtime/weights` y verificación con `sha256sum -c SHA256SUMS`. Los tags incluyen `gguf` e `imatrix`, lo que sugiere compatibilidad con flujos GGUF.
- Latencia y throughput: objetivo de respuesta normal de 900 ms (1.120 ms medidos en arranque); razonamiento con objetivo de 1.200 ms y mediana de 1.440 ms de cola de arranque; se registraron 3 recargas de razonamiento. Estas cifras miden el encolado de PCM en el servicio en vivo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (asistentes locales multimodales audio-a-audio con tool calling) ni datos de rendimiento de terceros para establecer una comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: documentado en el caso controlado de enlace ausente, donde el modelo reportó correctamente la ausencia del enlace solicitado pero además describió un enlace que la página no contenía.
- Robustez acústica: dos casos hablados de URL fallaron porque el puente acústico transcribió mal el hostname, lo que indica fragilidad en la entrada de voz para cadenas alfanuméricas.
- Plazos en tiempo real: el descubrimiento de dispositivo serie excedió el plazo de respuesta hablada en dos versiones del arnés (0.4.8 y 0.4.9), pese a que las llamadas a `peripheral_inventory` tuvieron éxito.
- Limitaciones de contexto o idioma: el contexto documentado es de 32.768 tokens en el arnés de producción; los idiomas soportados no están disponibles.
- Restricciones de licencia: licencia `other` con nombre `component-terms`; es necesario revisar LICENSE.md en el repositorio antes de cualquier uso comercial, ya que los términos de componentes pueden imponer condiciones adicionales.
- Dependencia de plataforma: el quickstart requiere una sesión de escritorio Linux compatible y el arnés detecta GPU y dispositivos de audio; no se documenta soporte para otros sistemas operativos.
- Privacidad: la herramienta de localización excluye la IP pública del resultado, pero el servicio puede usar un override de localización proporcionado por el operador, lo que conviene auditar en despliegues sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/cudabenchmarktest/Phosphor
- Licencia: https://huggingface.co/cudabenchmarktest/Phosphor/blob/main/LICENSE.md
- Arnés Phosphor: https://github.com/robit-man/phosphor-harness
- Arnés (revisión de evaluación 0.4.8): https://github.com/robit-man/phosphor-harness/tree/d345f688cc2b5f03d43bccdbacd82fdfc0f17fa3
- Arnés (revisión de evaluación 0.4.10): https://github.com/robit-man/phosphor-harness/tree/69bbc198137aa042c222d4967b08e10a940048d8
