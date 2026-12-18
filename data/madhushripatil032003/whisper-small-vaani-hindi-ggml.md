# madhushripatil032003/whisper-small-vaani-hindi-ggml

## Resumen

`whisper-small-vaani-hindi-ggml` es una conversión a GGML del modelo de reconocimiento automático del habla (ASR) `ARTPARK-IISc/whisper-small-vaani-hindi`, especializado en hindi. El modelo original procede de ARTPARK-IISc y está basado en la arquitectura Whisper Small de OpenAI. Esta versión, publicada por el usuario `madhushripatil032003`, no ha sido entrenada ni ajustada por el autor de la conversión: se trata únicamente de un checkpoint convertido a GGML F16 y cuantizado a `q8_0` para su uso con `whisper.cpp`.

El resultado es un único fichero binario de 252,21 MiB (`ggml-vaani-small-hindi-q8_0.bin`) que permite inferencia offline de transcripción de audio en hindi sin dependencias de Python ni de GPU, lo que lo hace adecuado para dispositivos con recursos limitados. Su relevancia radica en que facilita el despliegue local de ASR en hindi, un idioma con menor cobertura de herramientas ligeras que el inglés, manteniendo el formato estándar de `whisper.cpp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) de OpenAI, variante Small |
| Parametros totales | no disponible (arquitectura Whisper Small; el tamaño del fichero cuantizado es de 252,21 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper Small procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | `q8_0` (GGML); el autor indica que la conversión previa fue a GGML F16 |
| Idiomas soportados | hindi (`hi`) |
| Licencia | Apache-2.0 (modelo upstream); arquitectura Whisper bajo MIT de OpenAI |
| Formato de pesos | GGML (`ggml-vaani-small-hindi-q8_0.bin`) |
| Libreria | whisper.cpp |
| Tamano del repositorio | 0,3 GB |
| Revision upstream | `180a5e6` |
| SHA-256 | `4e253918f42673ad704294eeded54dcfdb9961d63c36fe21732c4510036276bd` |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper Small de OpenAI, un transformer encoder-decoder diseñado para ASR multilingüe que procesa audio en ventanas de 30 segundos. Esta publicación no incluye detalles sobre el entrenamiento del modelo base `ARTPARK-IISc/whisper-small-vaani-hindi`: no se especifican el número de tokens de audio, la composición del dataset ni si hubo etapas de ajuste supervisado o preferencias. El autor de la conversión declara explícitamente que no ha entrenado ni ajustado el modelo, limitándose a convertir el checkpoint upstream a GGML F16 y cuantizarlo a `q8_0`.

La innovación técnica de esta ficha es operativa más que algorítmica: la cuantización `q8_0` reduce el peso del modelo a aproximadamente 252 MiB manteniendo una precisión cercana a la del checkpoint original, y el formato GGML permite ejecución en CPU con `whisper.cpp`. No se documentan técnicas adicionales como decodificación especulativa ni atención lineal.

## Capacidades

- Reconocimiento automático del habla (ASR) en hindi, con salida de transcripción de texto.
- Inferencia offline mediante `whisper.cpp`, sin necesidad de servicios externos.
- Ejecución en CPU y en dispositivos con recursos limitados gracias a la cuantización `q8_0`.
- Soporte de la opción `--no-timestamps` (`-nt`) para mitigar bucles y alucinaciones en la decodificación.
- No se documentan capacidades de traducción, tool calling, agentes, visión ni audio más allá de la transcripción ASR.
- Capacidad multilingüe limitada al hindi según la model card.

## Casos de uso

- Transcripción offline en dispositivos sin GPU: el fichero GGML de 252 MiB puede ejecutarse en CPU con `whisper.cpp`, lo que permite transcribir audio en hindi en portátiles, Raspberry Pi o entornos sin acceso a internet.
- Subtitulado y actas de reuniones en hindi: el modelo puede procesar grabaciones de audio de 16 kHz y generar texto para actas o subtítulos, usando `-nt` si se detectan bucles en la salida.
- Integración en aplicaciones de escritorio: al ser un binario único, puede embeberse en aplicaciones nativas que necesiten transcripción local sin depender de APIs en la nube.
- Procesamiento por lotes de archivos de audio en servidores: mediante `whisper-cli` se pueden automatizar transcripciones de carpetas completas de audio en hindi en pipelines de datos.
- Prototipado de asistentes de voz en hindi: sirve como componente ASR en prototipos de asistentes conversacionales, con la ventaja de no requerir conexión ni claves de API.
- Evaluación y comparación de cuantizaciones: al ser una conversión `q8_0` de un modelo conocido, resulta útil para medir el impacto de la cuantización en la precisión de transcripción frente al checkpoint original.
- Investigación en ASR de bajos recursos: permite a investigadores reproducir inferencia en hindi en entornos aislados y sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en ejecución CPU; el fichero cuantizado ocupa 252,21 MiB en disco y una cantidad similar de memoria RAM durante la inferencia.
- GPU recomendadas: no disponible; `whisper.cpp` permite ejecución en CPU y también soporta aceleración opcional por GPU, pero la model card no especifica requisitos ni configuraciones recomendadas.
- Cabe en GPU de consumo: sí, por tamaño (252 MiB), aunque no se documenta el rendimiento en GPU concretas.
- Opciones de despliegue: `whisper.cpp` mediante `whisper-cli`, con el comando documentado `whisper-cli -m ggml-vaani-small-hindi-q8_0.bin -l hi -nt -f audio_16k.wav`. No se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| `whisper-small-vaani-hindi-ggml` (q8_0) | no disponible (Whisper Small) | no disponible | hindi | Apache-2.0 | GGML |
| `ARTPARK-IISc/whisper-small-vaani-hindi` | no disponible (Whisper Small) | no disponible | hindi | Apache-2.0 | safetensors (checkpoint upstream) |
| Whisper Small de OpenAI | 244 M (arquitectura Small) | ventanas de 30 s | multilingüe | MIT | múltiples (incluye GGML) |

La comparativa se limita a estos tres modelos porque la información disponible no incluye otros modelos comparables con datos verificables. El modelo de esta ficha es una versión cuantizada del checkpoint de ARTPARK-IISc, por lo que su rendimiento de transcripción debería ser cercano al del upstream, con la ventaja de un formato más ligero para despliegue local.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo ajustado para hindi, su cobertura fuera de ese idioma es limitada.
- Riesgo de alucinación: la model card advierte de posibles bucles y alucinaciones en la decodificación, y recomienda usar `-nt` (`--no-timestamps`) si aparecen.
- Limitaciones de contexto o idioma: el modelo está orientado exclusivamente al hindi (`hi`); no se documenta soporte para otros idiomas.
- Restricciones de licencia: el modelo upstream es Apache-2.0 y la arquitectura Whisper es MIT de OpenAI; se deben respetar ambas licencias en uso comercial.
- Caveat para producción: el autor no ha entrenado ni validado el modelo; la cuantización `q8_0` puede introducir pequeñas degradaciones de precisión frente al checkpoint original, y no se han publicado métricas de evaluación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/madhushripatil032003/whisper-small-vaani-hindi-ggml
- Modelo base: https://huggingface.co/ARTPARK-IISc/whisper-small-vaani-hindi
- Fichero GGML: https://huggingface.co/madhushripatil032003/whisper-small-vaani-hindi-ggml/resolve/main/ggml-vaani-small-hindi-q8_0.bin
- Repositorio whisper.cpp: https://github.com/ggml-org/whisper.cpp
