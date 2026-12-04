# drdanielbender/sherpa-onnx-nemo-parakeet-ultra-4bit

## Resumen

Parakeet Ultra 4-bit for sherpa-onnx es un paquete de reconocimiento automatico del habla (ASR) offline distribuido por el usuario drdanielbender, que empaqueta en un unico archivo los pesos cuantizados de Parakeet Ultra, un modelo derivado de NVIDIA Parakeet TDT 0.6B v3 y ajustado por Moondream. El paquete esta pensado para su uso directo con la herramienta `sherpa-onnx-offline` mediante el tipo de modelo `nemo_transducer`, e incluye un encoder cuantizado a 4 bits, un decoder y un joiner a 8 bits, junto con la lista de tokens.

El modelo resuelve el problema de la transcripcion de voz en dispositivos sin conexion, con un tamano de repositorio de 0,4 GB que lo hace viable en entornos con recursos limitados, como moviles o sistemas embebidos. La relevancia actual radica en que combina la arquitectura transducer de NVIDIA con una cuantizacion agresiva (int4 en el encoder) y un formato ONNX listo para produccion, eliminando la necesidad de conversion manual.

No se dispone de informacion sobre el numero de parametros exactos del modelo resultante ni sobre los idiomas soportados en la model card proporcionada; el modelo base Parakeet TDT 0.6B v3 tiene 0,6 mil millones de parametros, pero el paquete aqui descrito no detalla esa cifra de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo transducer (encoder, decoder y joiner) exportado a ONNX |
| Parametros totales | no disponible (el modelo base Parakeet TDT 0.6B v3 tiene 0,6 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Encoder int4, decoder int8, joiner int8 |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (encoder.int4.onnx, decoder.int8.onnx, joiner.int8.onnx) + tokens.txt |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transducer de NVIDIA NeMo, compuesta por un encoder, un decoder y un joiner, tal como se refleja en los tres archivos ONNX incluidos y en el tipo de modelo `nemo_transducer` que espera sherpa-onnx. El encoder procesa la senal acustica, el decoder modela la secuencia de tokens y el joiner combina ambas representaciones para producir la prediccion. La cuantizacion se aplica de forma asimetrica: el encoder, que concentra la mayor parte del coste computacional, se reduce a 4 bits, mientras que decoder y joiner se mantienen en 8 bits.

Los pesos incluidos son copias byte a byte de la exportacion ONNX de threebobss en la revision `668eec7`, que a su vez deriva de la exportacion de csukuangfj de Parakeet TDT 0.6B v3 y del ajuste de Moondream (Parakeet Ultra). No se proporcionan en la model card datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia cuantizacion y el empaquetado para sherpa-onnx.

## Capacidades

- Reconocimiento automatico del habla offline (transcripcion de audio a texto) mediante inferencia local sin conexion.
- Ejecucion con sherpa-onnx a traves del binario `sherpa-onnx-offline` con `--model-type=nemo_transducer`.
- Encoder cuantizado a 4 bits que reduce el uso de memoria y el tamano del paquete a 0,4 GB.
- Verificacion de integridad mediante checksums SHA-256 incluidos (`.tar.bz2.sha256` y `SHA256SUMS`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un modelo ASR, no un LLM generativo).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): unicamente audio de entrada y texto de salida.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: el paquete se ejecuta con `sherpa-onnx-offline` sobre archivos WAV, lo que permite transcribir grabaciones sin enviar audio a la nube y sin depender de conectividad.
- Subtitulado de video en tiempo casi real en equipos modestos: el encoder int4 reduce la huella de memoria y permite procesar pistas de audio en portatiles sin GPU dedicada.
- Asistentes de voz embebidos en Android: la model card indica que son los mismos archivos usados por la opcion de 4 bits de Ghosttyper Android, por lo que es adecuado para integraciones moviles ya probadas.
- Dictado por voz en aplicaciones de escritorio: el tamano de 0,4 GB y el formato ONNX facilitan el empaquetado dentro de instaladores de aplicaciones de productividad.
- Procesamiento por lotes de archivos de audio en pipelines de datos: el binario offline acepta rutas de audio y devuelve transcripciones, lo que permite automatizar la conversion de archivos historicos.
- Sistemas de transcripcion en entornos con privacidad estricta (sanidad, legal): al ser totalmente offline y con licencia CC BY 4.0, se puede desplegar en infraestructura propia sin dependencias externas.
- Verificacion de integridad en despliegues: los checksums SHA-256 incluidos permiten validar los artefactos antes de desplegarlos en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,4 GB, por lo que la huella en memoria es reducida gracias al encoder int4 y al decoder/joiner int8.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la model card; el diseno offline y la cuantizacion sugieren viabilidad en hardware modesto, pero no se aportan datos.
- Opciones de despliegue: `sherpa-onnx-offline` (CLI oficial), con soporte de los archivos `encoder.int4.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx` y `tokens.txt`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parakeet Ultra 4-bit for sherpa-onnx (este) | no disponible (base 0,6 B) | no disponible | ONNX int4/int8 | CC BY 4.0 | Hugging Face (0 descargas) |
| NVIDIA Parakeet TDT 0.6B v3 | 0,6 B | no disponible | NeMo / ONNX | no disponible en la informacion | Hugging Face (nvidia) |
| sherpa-onnx-nemo-parakeet-tdt-0.6b-v3 (csukuangfj) | 0,6 B | no disponible | ONNX | no disponible en la informacion | Hugging Face (csukuangfj) |
| parakeet-tdt-0.6b-v3-int4-sherpa (threebobss) | 0,6 B | no disponible | ONNX int4/int8 | no disponible en la informacion | Hugging Face (threebobss) |

## Limitaciones y advertencias

- Es un modelo exclusivamente ASR: no genera texto libre, no razona y no soporta tool calling ni agentes.
- No se documentan los idiomas soportados; no se debe asumir cobertura multilingue sin verificacion previa.
- Riesgo de alucinacion en la transcripcion: como todo modelo ASR, puede producir palabras o frases incorrectas en audio con ruido, acentos marcados o vocabulario especializado.
- La cuantizacion int4 del encoder puede degradar la precision frente al modelo original en flotante; no se aportan metricas comparativas.
- El paquete es una copia byte a byte de una exportacion de terceros (threebobss, revision `668eec7`); la trazabilidad depende de esa revision.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es necesario citar a los autores originales (NVIDIA, Moondream, csukuangfj, threebobss) segun indica la model card.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- No se especifican requisitos de hardware ni latencias, por lo que el rendimiento en produccion debe medirse empiricamente.

## Enlaces

- Hugging Face: https://huggingface.co/drdanielbender/sherpa-onnx-nemo-parakeet-ultra-4bit
- Modelo base: https://huggingface.co/moondream/parakeet-ultra
- NVIDIA Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Exportacion sherpa-onnx de csukuangfj: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3
- Exportacion ONNX de threebobss (revision 668eec7): https://huggingface.co/threebobss/parakeet-tdt-0.6b-v3-int4-sherpa/tree/668eec7e47652c8b90739ca901edb3c1b9ded718
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
