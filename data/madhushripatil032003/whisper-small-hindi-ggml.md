# madhushripatil032003/whisper-small-hindi-ggml

## Resumen

`whisper-small-hindi-ggml` es una conversión a formato GGML cuantizado en `q8_0` del modelo de reconocimiento automático de voz `zindagi-technologies/whisper-small-hindi`, un ajuste fino de Whisper Small de OpenAI especializado en hindi. Lo publica el usuario `madhushripatil032003` con el objetivo de permitir inferencia offline mediante `whisper.cpp`, sin depender de PyTorch ni de infraestructura cloud.

El autor declara explícitamente que no ha entrenado ni ajustado los pesos: su aportación es la conversión del checkpoint original a GGML F16 y su posterior cuantización a `q8_0`, lo que reduce el tamaño del fichero a 252,21 MiB. El resultado es un único binario `ggml-zindagi-small-hindi-q8_0.bin` listo para ejecutarse con `whisper-cli` en CPU o GPU de gama baja.

Su relevancia práctica radica en que facilita desplegar transcripción en hindi en entornos con recursos limitados (dispositivos edge, servidores sin GPU, aplicaciones de escritorio) manteniendo la licencia Apache-2.0 del modelo base. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de una publicación reciente y sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (transformer encoder-decoder) convertido a GGML |
| Parametros totales | no disponible (Whisper Small de OpenAI tiene aproximadamente 244 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper trabaja con ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | q8_0 (unica disponible en este repositorio) |
| Idiomas soportados | hindi (`hi`) |
| Licencia | Apache-2.0 (arquitectura Whisper original bajo MIT) |
| Formato de pesos | GGML (`ggml-zindagi-small-hindi-q8_0.bin`, 252,21 MiB) |

## Arquitectura y entrenamiento

El modelo subyacente es un ajuste fino de Whisper Small, la arquitectura encoder-decoder de tipo transformer de OpenAI diseñada para reconocimiento automático de voz. El repositorio no contiene información sobre el proceso de entrenamiento del modelo base `zindagi-technologies/whisper-small-hindi`: no se especifican horas de audio, composición del dataset, ni si hubo técnicas de aumento de datos o ajuste con datos sintéticos.

La aportación de este repositorio es exclusivamente de formato: conversión del checkpoint upstream (revisión `292b4b1`) a GGML F16 y cuantización a `q8_0`. No se documentan innovaciones técnicas adicionales, ni datos sobre decodificación especulativa, atención lineal u otras optimizaciones. El binario resultante tiene un SHA-256 publicado (`fc463282518b9ff83ff0502f680009686abd308afd1e62b35f7261c81192f40c`) para verificación de integridad.

## Capacidades

- Reconocimiento automático de voz (ASR) en hindi, con pipeline `automatic-speech-recognition`.
- Inferencia offline mediante `whisper.cpp`, sin necesidad de conexión a red ni de framework PyTorch.
- Ejecución en CPU y en GPU compatibles con los backends de `whisper.cpp`.
- Soporte de marcas de tiempo, aunque la model card recomienda usar `-nt` (`--no-timestamps`) si aparecen bucles o alucinaciones.
- No se documentan capacidades de traducción, diarización de hablantes, detección de idioma multilingüe ni tool calling.

## Casos de uso

- Transcripción offline de reuniones y llamadas en hindi: el binario GGML permite procesar grabaciones en un portátil o servidor sin GPU, usando `whisper-cli -l hi` sobre audio WAV de 16 kHz.
- Subtitulado de vídeo en hindi en pipelines locales: la integración con `whisper.cpp` facilita generar transcripciones por lotes en un flujo de postproducción sin depender de APIs externas.
- Aplicaciones de escritorio de dictado en hindi: el tamaño de 252 MiB y la cuantización `q8_0` hacen viable empaquetar el modelo dentro de una app de escritorio o móvil con recursos limitados.
- Procesamiento en dispositivos edge o entornos air-gapped: al no requerir red ni framework pesado, encaja en escenarios con requisitos de privacidad o conectividad restringida.
- Investigación en ASR para lenguas índicas: sirve como referencia cuantizada para comparar latencia y calidad frente a otras conversiones GGML del mismo modelo base.
- Prototipado rápido de asistentes de voz en hindi: permite validar pipelines de captura de audio y transcripción antes de invertir en despliegues con GPU o modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero `q8_0` ocupa 252,21 MiB; la memoria total en ejecución será ligeramente superior por los buffers de inferencia, pero no se proporcionan cifras exactas.
- GPU recomendadas: no disponible; `whisper.cpp` soporta backends CUDA, Metal, Vulkan y otros, pero la model card no detalla GPU concretas.
- Cabe en GPU de consumo: sí, por tamaño (252 MiB) es compatible con cualquier GPU consumer moderna; no se especifican modelos concretos.
- Opciones de despliegue: `whisper.cpp` (`whisper-cli`), con el comando documentado `whisper-cli -m ggml-zindagi-small-hindi-q8_0.bin -l hi -nt -f audio_16k.wav`. No se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| `madhushripatil032003/whisper-small-hindi-ggml` (este) | no disponible (Whisper Small) | no disponible | hindi | Apache-2.0 | GGML q8_0 | Hugging Face, 0 descargas |
| `zindagi-technologies/whisper-small-hindi` (base) | no disponible (Whisper Small) | no disponible | hindi | Apache-2.0 | safetensors (formato original de Whisper) | Hugging Face |
| Whisper Small de OpenAI (original) | ~244 M (dato no confirmado en la informacion proporcionada) | ventanas de 30 s de audio | multilingue | MIT | PyTorch / safetensors | Hugging Face, OpenAI |

La comparativa se limita al modelo base y al Whisper Small original, ya que no se han proporcionado datos de otras conversiones GGML ni de modelos ASR alternativos para hindi. No hay cifras de rendimiento para comparar.

## Limitaciones y advertencias

- Riesgo de alucinación y bucles: la propia model card advierte de que pueden aparecer bucles o alucinaciones y recomienda usar `-nt` (`--no-timestamps`) para mitigarlos.
- Monolingüe: solo soporta hindi (`hi`); no se documenta detección de idioma ni transcripción de otras lenguas.
- Sin validación comunitaria: 0 descargas y 0 likes; no hay evidencia pública de calidad en producción.
- Cuantización `q8_0`: puede introducir una degradación menor de precisión frente al checkpoint original en F16 o FP32, aunque no se han publicado mediciones.
- Sin datos de entrenamiento del modelo base: se desconoce la composición del dataset, el dominio de audio cubierto y posibles sesgos dialectales o de género.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la arquitectura Whisper original está bajo MIT; conviene revisar ambos ficheros `LICENSE` y `LICENSE-WHISPER-MIT` del repositorio.
- No se documentan requisitos de muestreo de audio más allá del ejemplo con `audio_16k.wav` (16 kHz).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/madhushripatil032003/whisper-small-hindi-ggml
- Fichero GGML: https://huggingface.co/madhushripatil032003/whisper-small-hindi-ggml/resolve/main/ggml-zindagi-small-hindi-q8_0.bin
- Modelo base: https://huggingface.co/zindagi-technologies/whisper-small-hindi
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
