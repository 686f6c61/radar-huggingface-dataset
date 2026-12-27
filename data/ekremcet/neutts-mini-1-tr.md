# ekremcet/neutts-mini-1-tr

## Resumen

`ekremcet/neutts-mini-1-tr` es un ajuste fino en turco de `neuphonic/neutts-mini-1`, un modelo de síntesis de voz (text-to-speech) de tipo flow-matching con backbone de latentes continuos, pensado para streaming en tiempo real sobre CPU. Lo publica Ekrem Çetinkaya (`ekremcet`) el 24 de diciembre de 2026 y hereda la licencia NeuTTS Open License v1.1.

El modelo resuelve la síntesis de voz en turco con clonación zero-shot a partir de una referencia corta (en los ejemplos de la model card, clips de 4,6-4,8 s), marcas de tiempo a nivel de palabra con resolución de 20 ms y salida a 24 kHz. El interés inmediato está en que el turco es un idioma con morfología aglutinante intensiva (sufijos, geminación, acentos circunflejos) y el ajuste fino se ha verificado específicamente en casos de normalización numérica, abreviaturas y diacríticos turcos.

Los pesos ocupan 37.043.921 parámetros según los metadatos del Hub (la model card da ~47 M totales si se incluye el decodificador `minidec` de ~10 M), el repositorio pesa 0,5 GB y se distribuye en formato GGUF dentro del ecosistema `minitts`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow-matching de latentes continuos (backbone `minitts`) con decodificador causal SEANet (`minidec`) y VoiceEncoder `voiceenc` como codificador de referencia |
| Parametros totales | 37.043.921 (metadatos del Hub); ~47 M en la model card (~37 M backbone + ~10 M decodificador) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (el modelo consume una referencia de voz corta, en los ejemplos 4,6-4,8 s, y texto a sintetizar) |
| Tipos de cuantizacion | GGUF (no se detallan variantes concretas de cuantizacion en la informacion disponible) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | NeuTTS Open License 1.1 (`neutts-open-license-1.1`) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una adaptación del diseño NeuTTS Mini: un backbone `minitts` de latentes continuos con objetivo flow-matching (~37 M de parámetros) acoplado a un decodificador causal SEANet `minidec` (~10 M) que convierte latentes en audio de 24 kHz, más un VoiceEncoder `voiceenc` de 12,5 Hz bajo licencia Apache 2.0 que extrae el embedding de hablante para la clonación zero-shot. Las funciones de pérdida perceptual del decodificador son MultiResSTFT/Mel, según la model card.

El ajuste fino se realizó en varias rondas sobre 96.934 enunciados verificados por hablante, procedentes de 1.300 hablantes distintos, combinando corpus públicos de turco (`atasoglu/turkish-emotional-speech-100h`, `fsicoli/common_voice_22_0`, `cloud0day3/antalia-voice-corpus`) con voz sintética de dominio de pesos abiertos. El entrenamiento se hizo en BF16 con EMA y se integró el normalizador `TurkishNormaliser` v2; los ajustes de inferencia recomendados son `steps=6`, `temp=0.2` y `voice=0.3`. No se menciona entrenamiento por refuerzo (RLHF/DPO).

## Capacidades

- Síntesis de voz en turco a 24 kHz, formato WAV mono.
- Clonación zero-shot de voz a partir de un clip de referencia de pocos segundos (acepta archivos `.mtv` de voz).
- Streaming TTS con factor de tiempo real (RTF) aproximado de 0,04 en CPU, más de 20 veces más rápido que tiempo real según la model card.
- Marcas de tiempo a nivel de palabra con resolución de 20 ms.
- Texto normalizado para turco: números, abreviaturas, expresiones de hora y diacríticos (circunflejo, geminación) mediante `TurkishNormaliser` v2.
- Ajuste opcional de hablante: la model card describe un ajuste adaptativo con 25-30 clips cortos y regularización por replay que alcanza similitud de hablante media de 0,7711 (hasta 0,8788) y WER canónico del 1,37 % en 16 frases retenidas.
- No dispone de capacidades de visión ni de audio-in a texto; es exclusivamente texto a voz.

## Casos de uso

- Atención al cliente automatizada en turco: el modelo genera respuestas habladas en streaming con RTF ~0,04 en CPU, lo que permite integrarlo en centralitas o IVR sin GPU y mantener la latencia por debajo del tiempo real.
- Audiolibros y lecturas sintéticas: la salida a 24 kHz con normalización de números, abreviaturas y diacríticos turcos evita errores de pronunciación frecuentes en cifras, fechas y casos de circunflejo.
- Accesibilidad y lectura en voz alta: marcas de tiempo de 20 ms por palabra habilitan resaltado sincronizado del texto en lectores y aplicaciones educativas.
- Locución para vídeo y publicidad con voz propia: la clonación zero-shot desde un clip de referencia corto permite generar locuciones personalizadas sin un estudio.
- Doblaje y contenido multimedia: la velocidad superior a 20× tiempo real en CPU permite procesar guiones largos en un servidor modesto antes de mezclar en la línea de montaje.
- Sistemas embebidos y off-device: los pesos GGUF de 0,5 GB y el requisito de CPU sin GPU encajan en entornos de borde, IoT y servicios containerizados ligeros.
- Asistentes de voz offline para turco: al poder ejecutarse localmente, sirve en sectores con requisitos de privacidad (sanidad, banca, administración pública).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card sí aporta métricas de las muestras de demostración (WER Fold del 0,00 % en las muestras mostradas y la evaluación del ajuste adaptativo con similitud de hablante 0,7711, WER canónico 1,37 %, WER Fold 4,04 %, CER Fold 2,81 %, 0 cambios de género y F0 mediano de 97,3 Hz frente a 108,7 Hz de referencia), pero no son benchmark suites formales ni valores comparables con otros modelos.

## Requisitos de hardware

- Inferencia en CPU: la model card indica RTF ~0,04 en CPU, por lo que cabe en máquinas sin GPU.
- VRAM estimada: no disponible de forma explícita; los pesos GGUF del repositorio suman 0,5 GB, de modo que la huella de memoria es reducida y compatible con GPUs de gama baja y tarjetas consumer.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamaño de pesos no requiere A100/H100 ni RTX 4090, pero no hay tabla oficial de GPUs soportadas.
- Cabe en GPU consumer: sí, por tamaño de pesos (0,5 GB en GGUF); la model card no enumera modelos concretos.
- Opciones de despliegue: GGUF es el formato disponible; no se detallan en la informacion proporcionada integraciones concreta con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: RTF ~0,04 en CPU (más de 20× tiempo real) según la model card; no hay mediciones en GPU.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos turcos de TTS ni con el propio `neuphonic/neutts-mini-1` en cifras objetivas.

## Limitaciones y advertencias

- El modelo solo está entrenado y verificado en turco; no hay evidencia de calidad en otros idiomas.
- Licencia NeuTTS Open License 1.1 (campo `license: other` en el Hub): es una licencia propia del proyecto NeuTTS, no uso libre genérico; debe revisarse el archivo `LICENSE` antes de uso comercial. La model card incluye un aviso de modificación obligatorio por la licencia.
- La clonación de voz plantea requisitos legales y éticos en materia de consentimiento, identificación y suplantación; el propio autor mantiene en privado la referencia y los pesos adaptados por privacidad.
- Riesgo de alucinación en la prosodia y en la lectura de texto no normalizado: la model card incide en la incorporación de `TurkishNormaliser` v2 precisamente porque los números, abreviaturas y diacríticos son punto débil en turco.
- La evaluación reportada por el autor se limita a muestras de muestra y a 16 frases retenidas del ajuste adaptativo, no a un benchmark independiente.
- No hay documentación de cuantizaciones GGUF concretas ni de pérdida asociada a cada una.
- Los parámetros del Hub (37.043.921) y los de la model card (~47 M) difieren; no se aclara a qué componente se refiere cada cifra.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ekremcet/neutts-mini-1-tr
- Modelo base: https://huggingface.co/neuphonic/neutts-mini-1
- Corpus `atasoglu/turkish-emotional-speech-100h`: https://huggingface.co/datasets/atasoglu/turkish-emotional-speech-100h
- Corpus `fsicoli/common_voice_22_0`: https://huggingface.co/datasets/fsicoli/common_voice_22_0
- Corpus `cloud0day3/antalia-voice-corpus`: https://huggingface.co/datasets/cloud0day3/antalia-voice-corpus
- Muestras de audio: https://huggingface.co/ekremcet/neutts-mini-1-tr/tree/main/samples
- Licencia (archivo LICENSE del repositorio): https://huggingface.co/ekremcet/neutts-mini-1-tr/blob/main/LICENSE
