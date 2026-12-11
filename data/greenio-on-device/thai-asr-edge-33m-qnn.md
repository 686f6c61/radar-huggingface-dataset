# GreenIO-On-Device/thai-asr-edge-33m-qnn

## Resumen

El modelo `thai-asr-edge-33m-qnn` es una versión cuantizada y empaquetada para ejecución en la NPU Hexagon (HTP) de Qualcomm del modelo base `iapp/OpenThai2.1-ASR-Edge-20261205`, un sistema de reconocimiento automático del habla (ASR) en tailandés. Lo publica la organización GreenIO-On-Device, orientada al despliegue en dispositivos de borde, y su propósito es permitir transcripción de voz en tailandés directamente en hardware móvil o embebido con aceleración NPU, sin depender de la nube.

El modelo deriva de la familia OpenThai, de la comunidad tailandesa, y emplea una arquitectura FastConformer con decodificación híbrida TDT (Token-and-Duration Transducer) y CTC, según las etiquetas de la model card. El nombre sugiere un tamaño de aproximadamente 33 millones de parámetros, lo que lo sitúa en la gama ultraligera, adecuada para dispositivos con recursos limitados. La información pública disponible es escasa: la model card no incluye detalles sobre datos de entrenamiento, contexto de audio, métricas de error ni procedimiento de cuantización.

Su relevancia actual radica en la combinación de tres factores: idioma de bajos recursos (tailandés), despliegue en NPU Qualcomm mediante el runtime QNN y licencia comunitaria específica. Esto lo convierte en una pieza interesante para quien necesite ASR local en dispositivos Android o embebidos con SoC Snapdragon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificación híbrida TDT y CTC (según etiquetas) |
| Parametros totales | aproximadamente 33 millones (inferido del nombre; no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | cuantizado para QNN/HTP; el esquema exacto (por ejemplo, int8, int16, mixto) no está especificado |
| Idiomas soportados | tailandés (th) |
| Licencia | openthai-community-license-1.0 |
| Formato de pesos | ONNX empaquetado para QNN (HTP); no se indica disponibilidad de safetensors o GGUF |

## Arquitectura y entrenamiento

La arquitectura es FastConformer, una variante de Conformer con submuestreo de secuencia agresivo que reduce el coste computacional en tareas de voz, combinada con una cabeza de decodificación híbrida TDT y CTC. La decodificación TDT (Token-and-Duration Transducer) predice simultáneamente tokens y duraciones, lo que suele traducirse en menor latencia y mejor alineación temporal que un transducer clásico. La presencia de CTC permite decodificación no autorregresiva, útil en escenarios de borde con restricciones de cómputo.

No se dispone de información sobre el número de horas de audio de entrenamiento, la composición del dataset, el uso de aumentación de datos ni si hubo ajuste fino con RLHF o técnicas similares. Tampoco se detalla el pipeline de cuantización aplicado para generar la versión QNN ni las posibles pérdidas de precisión respecto al modelo base en punto flotante.

## Capacidades

- Reconocimiento automático del habla en tailandés a partir de audio.
- Decodificación híbrida TDT y CTC, lo que permite distintos modos de inferencia según el equilibrio entre precisión y latencia.
- Ejecución acelerada en NPU Hexagon (HTP) de Qualcomm mediante el runtime QNN.
- Empaquetado en ONNX, lo que facilita su integración en pipelines de despliegue basados en ONNX Runtime o herramientas compatibles.
- Diseñado para dispositivos de borde, con huella de memoria reducida por su tamaño de aproximadamente 33 millones de parámetros.
- No se documentan capacidades de traducción, diarización de hablantes, detección de idioma ni puntuación automática.

## Casos de uso

- Transcripción de voz en aplicaciones móviles Android con SoC Snapdragon: el modelo se ejecuta en la NPU HTP, liberando la CPU y reduciendo el consumo energético en dictado y notas de voz.
- Asistentes de voz sin conexión para tailandés: al no requerir nube, permite dictado y comandos en escenarios con conectividad limitada o requisitos de privacidad.
- Subtitulado local de reuniones y grabaciones: la decodificación CTC permite procesar audio en streaming con baja latencia en dispositivos de gama media.
- Automatización de atención al cliente en kioscos o terminales de punto de venta: transcripción en el propio dispositivo de las interacciones habladas en tailandés antes de enviar solo texto a un backend.
- Wearables y dispositivos IoT con micrófono: el tamaño reducido (aproximadamente 33 millones de parámetros) hace viable su integración en hardware con memoria y cómputo limitados.
- Investigación en ASR de bajos recursos: sirve como referencia cuantizada para comparar el impacto de la cuantización QNN frente al modelo base en punto flotante en tailandés.
- Procesamiento por lotes en el borde para transcripción de archivos de audio en entornos industriales o de campo, donde no hay acceso a infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas como WER, CER, latencia ni throughput, ni comparaciones con otros modelos ASR en tailandés.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un modelo de aproximadamente 33 millones de parámetros cuantizado, la huella de memoria es muy reducida, pero no se especifica el consumo exacto en la NPU.
- GPU recomendadas: no aplica en su forma actual; está empaquetado para NPU Hexagon (HTP) de Qualcomm, no para GPU de escritorio.
- Cabe en GPU de consumo: no está pensado para GPU; para ejecución en CPU/GPU sería necesario reconvertir desde el modelo base en ONNX o punto flotante.
- Opciones de despliegue: runtime QNN de Qualcomm (HTP); ONNX Runtime con el execution provider correspondiente; el modelo base podría ejecutarse con herramientas estándar de ASR, pero esta versión cuantizada está atada al ecosistema Qualcomm.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| GreenIO-On-Device/thai-asr-edge-33m-qnn | aprox. 33 M | no disponible | th | openthai-community-license-1.0 | ONNX QNN |
| iapp/OpenThai2.1-ASR-Edge-20261205 (modelo base) | no disponible | no disponible | th | no disponible | no disponible |
| Otros modelos ASR en tailandés | no disponible | no disponible | th | no disponible | no disponible |

No se dispone de información suficiente para comparar rendimiento (WER/CER) con alternativas de la misma categoría. La comparación más directa es con su propio modelo base, del que se diferencia por la cuantización y el empaquetado para NPU.

## Limitaciones y advertencias

- Solo soporta tailandés; no se documenta multilingüismo ni detección de idioma.
- La model card no aporta métricas de error, por lo que no se puede evaluar la calidad de transcripción ni la degradación introducida por la cuantización.
- Riesgo de alucinación y errores en audio con ruido, acentos regionales o solapamiento de hablantes, habitual en modelos ASR pequeños.
- Licencia openthai-community-license-1.0: es una licencia comunitaria con condiciones específicas; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial.
- El modelo está empaquetado para QNN/HTP de Qualcomm; su portabilidad a otras plataformas (CPU, GPU, otros aceleradores) no está garantizada y requeriría conversión.
- No se documentan sesgos demográficos ni de dominio; al ser un modelo comunitario de bajos recursos, la cobertura de vocabulario técnico o de registros formales puede ser limitada.
- No se especifican requisitos de audio (frecuencia de muestreo, formato, duración máxima), lo que puede provocar fallos de integración si no se consulta el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GreenIO-On-Device/thai-asr-edge-33m-qnn
- Modelo base: https://huggingface.co/iapp/OpenThai2.1-ASR-Edge-20261205
- Licencia (referenciada en la model card): archivo LICENSE del repositorio
- No se han encontrado en la información proporcionada papers, blogs, repositorios de código ni demos adicionales.
