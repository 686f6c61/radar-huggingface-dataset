# ceylonailabs/whisper-small-sinhala-ggml

## Resumen

Whisper small · Sinhala · whisper.cpp es una conversión al formato ggml del modelo de reconocimiento automático del habla (ASR) `SinhaSpeech/whisper-small-sinhala-run12-best`, un Whisper small ajustado para sinhala por Yohan Jayasinghe. Ceylon AI Labs se ha encargado únicamente de la conversión a ggml y de la cuantización a 8 bits (`q8_0`); no se ha reentrenado nada, por lo que las capacidades lingüísticas son idénticas a las del modelo original.

El interés de esta versión es práctico: empaqueta un modelo ASR de sinhala en un único fichero binario de 264 MB que puede ejecutarse con whisper.cpp en CPU, sin necesidad de stack de PyTorch ni de GPU. La cuantización a 8 bits mantiene la precisión del original (5,0 % CER frente a 4,9 % en una prueba de 50 grabaciones) y resulta un 14 % más rápida en CPU que una cuantización de 5 bits.

Se trata de un modelo pequeño y especializado, pensado para transcripción de frases cortas en sinhala en entornos con recursos limitados. No es un modelo multilingüe: solo procesa sinhala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | 244 M (Whisper small) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s por inferencia (Whisper) |
| Tipos de cuantizacion | `q8_0` (8 bits) en formato ggml; el original en 16 bits |
| Idiomas soportados | sinhala (si) |
| Licencia | Apache 2.0 |
| Formato de pesos | ggml binario (`ggml-small-sinhala-q8_0.bin`, 264.464.624 bytes) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper small de OpenAI: un transformer encoder-decoder con entrada de espectrograma log-Mel y salida de tokens de texto, diseñado para ventanas de audio de 30 segundos. El modelo original fue ajustado por Yohan Jayasinghe (SinhaSpeech) sobre Whisper small para transcripción de sinhala; no se dispone en la información proporcionada de detalles sobre el dataset de ajuste, el número de tokens ni si se emplearon técnicas de RLHF o DPO.

La conversión realizada por Ceylon AI Labs partió de la revisión `96eac6280bc937432db4b58c5ec2641826732552` del modelo original, se convirtió a ggml de 16 bits con `convert-h5-to-ggml.py` de whisper.cpp (commit `5eaee0cc9024eb9e9a99469199920c8b7f5cb9ec`) y se cuantizó a `q8_0` con `whisper-quantize`. No hay innovaciones arquitectónicas adicionales: es una cuantización de pesos sin cambios estructurales.

## Capacidades

- Transcripción de voz a texto en sinhala (ASR).
- Procesamiento de audio en ventanas de 30 segundos, con salida de aproximadamente una frase por ventana.
- Funcionamiento en CPU sin GPU, mediante whisper.cpp.
- Salida de texto sin timestamps recomendada (`-nt`), ya que con timestamps activados el modelo tiende a generar un token inicial espurio.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta visión, audio más allá de la transcripción ni otros idiomas distintos del sinhala.

## Casos de uso

- Transcripción de notas de voz cortas en sinhala: el modelo está ajustado a frases de una sola oración y funciona bien con clips de hasta ~8 segundos, ideal para mensajes de voz de aplicaciones de mensajería.
- Subtitulado de entrevistas o declaraciones: dividiendo el audio con un detector de actividad de voz (por ejemplo Silero VAD) en fragmentos de 8 segundos, se puede transcribir contenido largo por partes y reconstruir el texto.
- Digitalización de archivos orales en sinhala: con el pipeline de segmentación adecuado, permite convertir grabaciones de campo o archivos históricos en texto para su indexación.
- Asistentes de voz locales sin conexión: al ejecutarse en CPU con whisper.cpp, encaja en dispositivos sin GPU o en entornos con requisitos de privacidad que impiden enviar audio a la nube.
- Prototipado rápido de aplicaciones ASR en sinhala: el fichero ggml único simplifica el despliegue y permite validar la calidad de transcripción antes de invertir en infraestructura mayor.
- Investigación lingüística sobre sinhala: permite obtener transcripciones automáticas de corpus orales para análisis posteriores, siempre que se trocee el audio en segmentos cortos.

## Benchmarks y rendimiento

Los datos disponibles son una prueba de conversión, no un benchmark formal. Se midió el character error rate (CER) tras eliminar puntuación sobre 50 grabaciones de OpenSLR SLR30 (12 hablantes). El autor advierte que SLR30 puede solaparse con los datos de entrenamiento del modelo base, por lo que los números deben leerse como verificación de la cuantización.

| Condición | Original (16 bits) | Este fichero (8 bits) |
|---|---|---|
| Una frase por grabación | 4,9 % CER | 5,0 % CER |
| 50 grabaciones unidas (5,6 min) en piezas de ≤ 8 s | 5,7 % CER | 5,4 % CER |

En CPU (Ryzen 5 5600, 4 hilos), los 5,6 minutos de audio tardaron 260 s en transcribirse; el fichero de 8 bits fue aproximadamente un 14 % más rápido que uno de 5 bits.

## Requisitos de hardware

- VRAM: no requiere GPU; el fichero de 264 MB cabe en memoria RAM de cualquier equipo moderno.
- GPU recomendadas: no aplica; el modelo está pensado para CPU. Cualquier GPU compatible con whisper.cpp puede usarse, pero no es necesario.
- Cabe en cualquier CPU de consumo; el ejemplo medido usa un Ryzen 5 5600 con 4 hilos.
- Despliegue: whisper.cpp (`whisper-cli`), con el comando `whisper-cli -m ggml-small-sinhala-q8_0.bin -l si -nt -f speech.wav`.
- Latencia y throughput: 5,6 minutos de audio en 260 s en el hardware citado (aproximadamente 1,3× tiempo real en CPU), con la advertencia de que el audio debe trocearse previamente en piezas de ≤ 8 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (whisper-small-sinhala-ggml) | 244 M | 30 s de audio | sinhala | Apache 2.0 | ggml q8_0 |
| SinhaSpeech/whisper-small-sinhala-run12-best | 244 M | 30 s de audio | sinhala | Apache 2.0 | safetensors (16 bits) |
| openai/whisper-small | 244 M | 30 s de audio | multilingüe | MIT | safetensors / ggml |

No se dispone en la información proporcionada de otros modelos ASR específicos de sinhala con los que comparar rendimiento.

## Limitaciones y advertencias

- El modelo está ajustado a frases de una sola oración y produce aproximadamente una frase por ventana de 30 s; con audio largo sin trocear se pierde la mayor parte del habla. Es obligatorio segmentar en piezas de ≤ 8 s (por ejemplo con Silero VAD).
- Con timestamps activados genera con frecuencia un token inicial espurio; se recomienda usar `-nt`.
- Solo soporta sinhala; no es multilingüe.
- Los datos de CER proceden de un conjunto (SLR30) que puede solaparse con el entrenamiento del modelo base, por lo que no constituyen una evaluación independiente.
- Riesgo de alucinación en segmentos con ruido, silencio o habla no clara, habitual en modelos Whisper.
- Sesgos: no se documentan sesgos específicos en la información disponible; al ser un ajuste sobre datos limitados (12 hablantes en la prueba), puede generalizar peor a otras variedades o acentos del sinhala.
- Licencia Apache 2.0, que permite uso comercial; se debe conservar el aviso de licencia y citar el trabajo original de Yohan Jayasinghe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ceylonailabs/whisper-small-sinhala-ggml
- Modelo base: https://huggingface.co/SinhaSpeech/whisper-small-sinhala-run12-best
- Whisper small original de OpenAI: https://huggingface.co/openai/whisper-small
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- OpenSLR SLR30: https://www.openslr.org/30/
