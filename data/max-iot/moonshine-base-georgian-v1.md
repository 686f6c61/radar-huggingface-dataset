# max-iot/moonshine-base-georgian-v1

## Resumen

Moonshine Base Georgian v1 es un modelo de reconocimiento automático del habla (ASR) para georgiano (ქართული) desarrollado por max-iot. Se trata de un ajuste fino del modelo Moonshine Base de Useful Sensors, una arquitectura encoder-decoder diseñada específicamente para transcripción en vivo y comandos de voz, que prescinde del padding fijo a 30 segundos típico de Whisper y procesa el audio en función de su duración real. El ajuste sustituye el vocabulario inglés original por un vocabulario SentencePiece georgiano de 8.192 piezas.

El modelo cuenta con 51.290.304 parámetros (aproximadamente 51 millones, aunque la model card cita 61 M para el modelo base) y está pensado para ejecutarse offline en CPU, lo que lo hace adecuado para dispositivos con recursos limitados. Se entrenó sobre unas 390 horas de audio georgiano, combinando corpus públicos (Common Voice 27, FLEURS, YODAS2) con aproximadamente 120 horas de voz sintética generada mediante TTS.

Su relevancia radica en cubrir un idioma de bajos recursos como el georgiano con un modelo compacto, licencia MIT y exportación ONNX lista para producción, algo poco habitual en el ecosistema ASR. La información publicada no incluye todavía resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Moonshine) |
| Parametros totales | 51.290.304 (safetensors); la model card cita 61 M para el base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio recomendado en fragmentos de hasta ~8 s) |
| Tipos de cuantizacion | fp32 (export ONNX); no se documentan otras |
| Idiomas soportados | georgiano (ka) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (encoder.onnx, decoder.onnx) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Moonshine de Useful Sensors: un encoder-decoder transformer orientado a ASR que ajusta la longitud de procesamiento a la duración real del audio en lugar de rellenar siempre a 30 segundos, lo que reduce el coste computacional en clips cortos y mejora la latencia en transcripción en vivo. El ajuste fino reemplazó el vocabulario inglés por un tokenizador SentencePiece georgiano de 8.192 piezas (`ka_tokenizer.model`), con ids de token iguales a los ids de pieza, bos en 1 y eos en 2.

El entrenamiento utilizó aproximadamente 390 horas de audio georgiano: Mozilla Common Voice 27 (incluida la parte de habla espontánea), Google FLEURS, YODAS2 y unas 120 horas de voz sintética generada con TTS. Se realizaron 8 épocas con learning rate 3e-4 y batch de 16. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación, ni el número total de tokens de audio procesados.

## Capacidades

- Reconocimiento automático del habla en georgiano, con salida de texto transcrito.
- Procesamiento de audio mono a 16 kHz.
- Ejecución offline en CPU gracias a su tamaño reducido y a la exportación ONNX en fp32.
- Transcripción en vivo y para comandos de voz, propósito original de la arquitectura Moonshine.
- Manejo de habla leída y, según el corpus de entrenamiento, parte de habla espontánea (Common Voice).
- No se documenta soporte de tool calling, agentes, visión, audio de entrada más allá del ASR ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y notas de voz en georgiano: el modelo convierte audio mono a 16 kHz en texto, adecuado para fragmentos cortos (se recomienda dividir audio de más de ~8 segundos).
- Subtitulado offline en dispositivos sin conexión: al ejecutarse en CPU y en formato ONNX, puede integrarse en aplicaciones de escritorio o móviles que transcriban localmente sin enviar audio a la nube.
- Comandos de voz en georgiano: la arquitectura Moonshine está pensada para voz interactiva, lo que permite construir interfaces por voz de baja latencia.
- Digitalización de archivos orales: transcripción por lotes de grabaciones de habla leída procedentes de corpus como Common Voice o FLEURS.
- Investigación en ASR de bajos recursos: punto de partida para experimentos con georgiano, con licencia MIT y pesos abiertos.
- Preprocesado de datos para pipelines de NLP en georgiano: generación de transcripciones que alimenten índices de búsqueda o sistemas de análisis textual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que los resultados de evaluación se añadirán más adelante.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el tamaño de ~51 M de parámetros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU moderna (RTX 3060 o superior, A100, H100) acelera la inferencia pero no es necesaria.
- Cabe en GPU consumer: sí, en todas las gamas actuales e incluso en sistemas integrados.
- Opciones de despliegue: Transformers (PyTorch), ONNX Runtime con los ficheros `onnx/encoder.onnx` y `onnx/decoder.onnx`, y despliegue offline mediante el tokenizador `onnx/tokenizer.json`.
- Latencia y throughput: no disponibles; la model card solo indica que es "suficientemente pequeño y rápido para ejecutarse offline en CPU".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moonshine Base Georgian v1 | ~51 M | fragmentos de ~8 s recomendados | georgiano | MIT | Hugging Face |
| Moonshine Base (original) | ~61 M | audio variable, sin padding a 30 s | inglés | MIT | Hugging Face |
| Whisper small | ~244 M | 30 s fijos | multilingüe (incluye georgiano) | MIT | Hugging Face |
| Whisper tiny | ~39 M | 30 s fijos | multilingüe | MIT | Hugging Face |

La comparativa se limita a datos de arquitectura y licencia; no hay resultados de benchmarks publicados para este ajuste que permitan comparar calidad de transcripción frente a Whisper u otras alternativas.

## Limitaciones y advertencias

- Predominantemente entrenado con habla leída; el habla con ruido, espontánea o de campo lejano tendrá menor precisión.
- Como otros modelos secuencia a secuencia, puede repetir o inventar palabras, especialmente en clips muy cortos o cortados.
- Audio de más de ~8 segundos conviene dividirlo en fragmentos más cortos.
- No debe usarse para transcribir a personas sin su consentimiento.
- Solo soporta georgiano; no es multilingüe.
- No hay resultados de evaluación publicados, por lo que el rendimiento real en producción es incierto.
- Parte del entrenamiento usa voz sintética (TTS), lo que puede introducir sesgos hacia características acústicas artificiales.
- Licencia MIT: permite uso comercial, pero se recomienda mantener la atribución a Moonshine y a los corpus de entrenamiento (Common Voice CC0, FLEURS CC BY 4.0, YODAS2 CC BY 3.0).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/max-iot/moonshine-base-georgian-v1
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-base
- Paper de Moonshine: https://arxiv.org/abs/2410.15608
- Dataset Common Voice: https://commonvoice.mozilla.org/
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset YODAS2: https://huggingface.co/datasets/espnet/yodas2
