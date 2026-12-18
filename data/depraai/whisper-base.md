# DepraAI/whisper-base

## Resumen

`DepraAI/whisper-base` es un espejo (mirror) sin modificaciones del archivo `ggml-base.bin` del modelo Whisper base de OpenAI, publicado en el repositorio `ggerganov/whisper.cpp`. El autor, DepraAI, lo aloja con el único propósito de que la aplicación BekAI pueda descargar el modelo; no se ha realizado ningún cambio en los pesos, y el SHA256 coincide con el original (`60ed5bc3dd14eea856493d334349b405782ddcaf0028d4b5df4088345fba2efe`).

Whisper es un modelo de reconocimiento automático de voz (ASR) y traducción de voz a texto basado en una arquitectura transformer encoder-decoder, entrenado por OpenAI sobre 680.000 horas de audio etiquetado. La variante `base` es la segunda más pequeña de la familia (por encima de `tiny`), con unos 74 millones de parámetros, y está pensada para transcripción en tiempo real o en entornos con recursos limitados.

Su relevancia práctica radica en que el formato GGML permite ejecutar el modelo con `whisper.cpp` en CPU, incluidas máquinas sin GPU, lo que lo hace adecuado para aplicaciones de escritorio, móviles y edge computing. El repositorio ocupa 0,1 GB y se distribuye bajo licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper de OpenAI) |
| Parámetros totales | ~74 millones (variante base) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (ventana estándar de Whisper) |
| Tipos de cuantización | GGML (el archivo publicado es `ggml-base.bin`, cuantización por defecto de whisper.cpp) |
| Idiomas soportados | no disponible en la model card (Whisper base original soporta multilingüe, pero no se detalla aquí) |
| Licencia | MIT |
| Formato de pesos | GGML (`ggml-base.bin`, 147.951.465 bytes) |

## Arquitectura y entrenamiento

El modelo es una copia exacta del Whisper base original de OpenAI en formato GGML, generado para `whisper.cpp`. La arquitectura es un transformer encoder-decoder con atención completa: el encoder procesa espectrogramas Mel de 80 canales extraídos de ventanas de 30 segundos de audio, y el decoder genera tokens de texto de forma autorregresiva.

No se dispone de información sobre el proceso de entrenamiento en la model card proporcionada. Según la documentación pública de Whisper, el modelo original se entrenó sobre 680.000 horas de audio débilmente supervisado multilingüe, con una mezcla de datos de transcripción y traducción. La model card de este espejo no incluye detalles sobre dataset, número de tokens ni técnicas de alineación (RLHF/DPO). No hay innovaciones técnicas adicionales respecto al Whisper base original.

## Capacidades

- Reconocimiento automático de voz (ASR): transcripción de audio a texto.
- Traducción de voz a texto (speech translation) en el modelo Whisper original, aunque no se detalla en esta model card.
- Procesamiento de audio en ventanas de 30 segundos.
- Ejecución en CPU mediante `whisper.cpp` (formato GGML).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión.
- Capacidades multilingües: no disponibles en la información proporcionada (el Whisper base original es multilingüe, pero este espejo no lo especifica).

## Casos de uso

- Transcripción de reuniones y notas de voz en aplicaciones de escritorio: el modelo puede ejecutarse en CPU con `whisper.cpp`, procesando audio en ventanas de 30 segundos sin necesidad de GPU, lo que lo hace adecuado para herramientas de productividad locales.
- Subtitulado automático de vídeos en pipelines de edición: al ser un modelo ligero (~74 M de parámetros), permite generar subtítulos en tiempo casi real en equipos de gama media.
- Asistentes de voz en dispositivos edge (Raspberry Pi, móviles): el formato GGML y el tamaño reducido (0,1 GB) permiten desplegar transcripción local sin conexión a la nube.
- Integración en la aplicación BekAI: el propósito declarado del repositorio es servir como fuente de descarga para dicha aplicación, que puede consumir el archivo `ggml-base.bin` directamente.
- Dictado por voz en entornos sin GPU: al no requerir aceleración hardware, es viable en servidores CPU o portátiles antiguos.
- Prototipado rápido de pipelines de audio: para desarrolladores que quieran validar un flujo ASR antes de escalar a modelos mayores (`small`, `medium`, `large`), el base ofrece un punto de partida con bajo coste de descarga y ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en formato GGML con `whisper.cpp` (ejecución en CPU); en GPU, el modelo base ocupa aproximadamente 0,15 GB de pesos, por lo que cabe en cualquier GPU con más de 1 GB de VRAM.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es suficiente.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna.
- Opciones de despliegue: `whisper.cpp` (formato GGML nativo), y potencialmente conversión a otros formatos; no se documentan vLLM, Ollama ni TGI para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DepraAI/whisper-base (este) | ~74 M | 30 s de audio | MIT | Hugging Face (espejo) |
| Whisper tiny | ~39 M | 30 s de audio | MIT | OpenAI / whisper.cpp |
| Whisper small | ~244 M | 30 s de audio | MIT | OpenAI / whisper.cpp |
| Whisper medium | ~769 M | 30 s de audio | MIT | OpenAI / whisper.cpp |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es un espejo sin modificaciones: cualquier limitación del Whisper base original aplica igualmente aquí (sesgos de transcripción, errores en acentos y ruido de fondo).
- Riesgo de alucinación en audio con silencios prolongados o ruido: Whisper puede generar texto inventado en segmentos sin habla.
- La model card no detalla idiomas soportados ni restricciones de uso específicas más allá de la licencia MIT.
- Licencia MIT: permite uso comercial, pero se recomienda consultar el texto original de la licencia en el repositorio de origen.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en 2026; no hay evidencia de mantenimiento ni de verificación independiente del SHA256 más allá de lo declarado por el autor.
- No se documentan procesos de cuantización adicionales ni versiones alternativas en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/DepraAI/whisper-base
- Origen del archivo: https://huggingface.co/ggerganov/whisper.cpp/blob/5359861c739e955e79d9a303bcbc70fb988958b1/ggml-base.bin
- Repositorio whisper.cpp: https://github.com/ggerganov/whisper.cpp
- Modelo original de OpenAI Whisper: https://github.com/openai/whisper
