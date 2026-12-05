# muhammedekinci/ema-lightning-safe

## Resumen

EMA Lightning Safe es un fork endurecido del modelo de síntesis de voz (text-to-speech) en turco EMA Lightning, desarrollado originalmente por Canberk Aslan. El modelo base es un TTS ligero de tan solo 8,6 millones de parámetros que emplea flow matching para generar audio de alta calidad a 48 kHz. Este fork, publicado por el usuario muhammedekinci, no modifica ni los pesos ni el audio resultante: su aportación es exclusivamente de seguridad en la cadena de carga, sustituyendo los checkpoints en formato pickle de PyTorch por ficheros safetensors y eliminando cualquier dependencia de red durante la inferencia.

La relevancia de esta variante radica en su idoneidad para entornos de producción restringidos, donde no se permiten ficheros pickle ni descargas desde la red. El paquete verifica la integridad de los pesos mediante hashes SHA-256 fijados y exige PyTorch 2.10 o superior para cubrir las vulnerabilidades CVE-2025-32434 y CVE-2026-24747. Todos los tensores (105 acústicos y 232 del decodificador) son bit a bit idénticos a los del modelo original.

El modelo está especializado exclusivamente en turco y se distribuye bajo licencia Apache 2.0. Su reducido tamaño (repositorio de 0,1 GB) y su velocidad de inferencia lo hacen adecuado para despliegues en hardware de consumo, incluidos portátiles con GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS con flow matching (no se detalla la topología interna completa) |
| Parametros totales | 8,6 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de texto; los ejemplos alcanzan 747 caracteres por llamada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ema.safetensors, decoder.safetensors) |

## Arquitectura y entrenamiento

El modelo emplea flow matching para la síntesis de voz, una técnica generativa que modela la transformación entre una distribución de ruido y la señal de audio objetivo mediante un campo de velocidad aprendido. La arquitectura se compone de un módulo acústico y un decodificador, cuyos pesos suman 105 y 232 tensores respectivamente. La frecuencia de muestreo de salida es de 48 kHz.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus, ni sobre si se aplicaron técnicas de RLHF o DPO. El fork no altera el entrenamiento: reproduce exactamente los pesos del modelo base `canberkkkkkk/ema-lightning` versión 1.1.2, verificados tensor a tensor. La innovación de esta variante es de empaquetado y seguridad: carga exclusiva mediante safetensors, verificación de integridad con SHA-256 antes de cada carga, ausencia total de acceso a red y dependencia de PyTorch 2.10 o superior.

## Capacidades

- Síntesis de voz en turco a partir de texto, con salida a 48 kHz.
- Lectura de texto largo en una sola llamada: los ejemplos de formato largo alcanzan entre 650 y 750 caracteres por pasada.
- Manejo de puntuación tipográfica, listas, saltos de párrafo y comillas tipográficas en el texto de entrada.
- Pronunciación de cifras, fechas y cantidades monetarias en turco (por ejemplo, fechas completas y cantidades con separadores de miles).
- Generación rápida: 6,3 minutos de audio producidos en 2,3 segundos en una RTX 5070 Ti Laptop sin el modo `.lightning()`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales; es un modelo exclusivamente TTS.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Lectura de artículos y contenido editorial en turco: el modelo procesa pasajes de 650 a 750 caracteres en una sola llamada con pausas naturales de hasta 0,44 segundos, lo que permite generar audiolibros o versiones habladas de blogs de forma automatizada.
- Sistemas de anuncios y notificaciones financieras: los ejemplos demuestran la lectura correcta de fechas y cantidades monetarias (por ejemplo, "1.250.000 TL"), adecuado para banca telefónica o avisos de pago automatizados.
- Asistentes de voz para atención al cliente en turco: su reducido tamaño permite desplegarlo en infraestructura modesta y generar respuestas habladas con baja latencia dentro de un pipeline de diálogo.
- Accesibilidad para personas con discapacidad visual: conversión de documentos y páginas web en turco a audio, con la ventaja de que el fork no requiere acceso a red, lo que facilita su uso en entornos aislados.
- Integración en aplicaciones de escritorio o móviles con requisitos de seguridad estrictos: al no usar pickle ni descargas de red y verificar hashes SHA-256, encaja en entornos corporativos con políticas de cadena de suministro restrictivas.
- Generación de contenido para medios y pódcast: producción rápida de narraciones en turco (6,3 minutos de audio en 2,3 segundos) para prototipado o publicación de contenido en serie.
- Pruebas de voz en pipelines de CI/CD: su velocidad y su formato safetensors permiten incluirlo en tests automatizados de síntesis sin riesgo de ejecución de código arbitrario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de velocidad: 6,3 minutos de audio generados en 2,3 segundos en una RTX 5070 Ti Laptop sin `.lightning()`, una cadencia de aproximadamente 5,5 segundos de audio por cada 100 caracteres y una pausa máxima de 0,44 segundos en los ejemplos de formato largo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 8,6 millones de parámetros el modelo es muy ligero y cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: RTX 5070 Ti (usada en los ejemplos del autor); cualquier GPU con soporte para PyTorch 2.10 o superior debería ser suficiente.
- Cabe en GPU de consumo: sí, por el reducido número de parámetros.
- Opciones de despliegue: paquete Python `ema-lightning` (fork), con carga local desde directorio y sin acceso a red; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 6,3 minutos de audio en 2,3 segundos en RTX 5070 Ti Laptop; aproximadamente 5,5 segundos de audio por cada 100 caracteres.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato de pesos |
|---|---|---|---|---|---|
| EMA Lightning Safe (este fork) | 8,6 M | no disponible | turco | Apache 2.0 | safetensors |
| EMA Lightning (upstream 1.1.2) | 8,6 M | no disponible | turco | Apache 2.0 | PyTorch pickle (ema.pt, decoder.pt) |
| Alternativas TTS multilingües de gran tamano | no disponible | no disponible | varios | variable | no disponible |

No se dispone de información sobre otros modelos TTS comparables en la documentación proporcionada. La comparación más directa es con el modelo upstream, del que este fork se diferencia únicamente en el formato de pesos, la verificación de integridad y los requisitos de versión de PyTorch.

## Limitaciones y advertencias

- El modelo solo soporta turco; no genera voz en otros idiomas.
- No se han publicado evaluaciones de sesgos, calidad perceptual (MOS) ni robustez ante texto adversario.
- Riesgo de alucinación no aplicable en el sentido habitual de generación de texto, pero sí posible degradación de la pronunciación ante entradas fuera de distribución (siglas, palabras extranjeras, símbolos no contemplados).
- El fork exige PyTorch 2.10 o superior; entornos con versiones anteriores no podrán utilizarlo.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base upstream antes de un despliegue comercial.
- El paquete no realiza descargas de red: es necesario disponer localmente del directorio de pesos, lo que requiere gestionar la distribución de los ficheros por otros medios.
- No se documentan límites máximos de longitud de entrada más allá de los ejemplos de 747 caracteres; entradas mucho más largas podrían requerir segmentación manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muhammedekinci/ema-lightning-safe
- Modelo base upstream: https://huggingface.co/canberkkkkkk/ema-lightning
- Paper de referencia citado en los tags (arXiv:2405.14867): https://arxiv.org/abs/2405.14867
- Textos de los ejemplos de formato largo: https://huggingface.co/muhammedekinci/ema-lightning-safe/blob/main/samples/long-form/texts.json
