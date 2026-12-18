# aangelakis/STOMA_models

## Resumen

STOMA_models es un repositorio de artefactos de entrenamiento que agrupa seis voces de síntesis de voz (text-to-speech) en griego moderno, desarrolladas por el autor Alexandros Angelakis y entrenadas sobre el corpus STOMA. Los modelos siguen la arquitectura FastSpeech2 para el modelo acústico y HiFi-GAN como vocoder, y se distribuyen mediante la librería ESPnet. El repositorio contiene las carpetas originales de entrenamiento y actúa como punto de entrada a seis sub-repositorios independientes, uno por voz.

Las seis voces cubren dos géneros: tres femeninas (F, F1, F2) y tres masculinas (M, M1, M2). Las voces principales F y M se entrenaron desde cero con 4.674 clips y entre 7 y 9 horas de audio cada una; las voces F1, F2, M1 y M2 son ajustes finos (*fine-tuning*) de las principales con 1.301 clips adicionales. El repositorio ocupa 3,7 GB y se publica bajo licencia CC BY 4.0.

El interés de este modelo reside en que cubre un nicho poco poblado: TTS de calidad para griego moderno con múltiples hablantes y control de tono fundamental (F0). Es relevante para desarrolladores que necesiten síntesis de voz en griego dentro de aplicaciones de accesibilidad, doblaje o asistentes conversacionales, y que trabajen con el ecosistema ESPnet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastSpeech2 (modelo acústico) + HiFi-GAN (vocoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | griego moderno (código `el`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | artefactos ESPnet (checkpoints de entrenamiento); los modelos individuales se cargan con `Text2Speech.from_pretrained` |

## Arquitectura y entrenamiento

Cada voz combina un modelo acústico FastSpeech2, que convierte texto en representaciones mel-espectrograma de forma no autorregresiva, con un vocoder HiFi-GAN que transforma esos mel-espectrogramas en audio de forma de onda. Esta combinación es habitual en TTS neuronal por su velocidad de inferencia y su calidad perceptual razonable, y permite entrenar y ajustar el modelo acústico de forma independiente al vocoder.

El entrenamiento se realizó sobre el corpus STOMA, un corpus de voz en griego moderno con múltiples hablantes. Las voces F y M se entrenaron desde cero con 4.674 clips (7:46:21 y 8:53:37 de audio respectivamente), mientras que F1, F2, M1 y M2 se obtuvieron por ajuste fino de F y M con 1.301 clips adicionales cada una. Los valores de F0 medio documentados son 195,53 Hz (F), 118,73 Hz (M), 200,93 Hz (F1), 187,29 Hz (F2), 128,30 Hz (M1) y 109,33 Hz (M2). No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Síntesis de voz en griego moderno a partir de texto, con seis voces distintas (tres femeninas y tres masculinas).
- Control de la voz mediante la selección del sub-repositorio correspondiente (F, M, F1, F2, M1, M2).
- Generación de audio mediante vocoder HiFi-GAN integrado en el pipeline de ESPnet.
- Carga directa con `Text2Speech.from_pretrained` de la librería ESPnet.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento, al tratarse de un modelo TTS puro.

## Casos de uso

- Lectura de textos en griego para accesibilidad: el modelo puede convertir artículos, noticias o documentos en audio para usuarios con discapacidad visual, aprovechando las seis voces disponibles para personalizar la experiencia.
- Doblaje y locución automatizada: las voces F y M, entrenadas con más de 7 horas de audio cada una, son adecuadas para generar locuciones de vídeo o podcast en griego con una voz consistente.
- Asistentes de voz en griego: integrado en un pipeline de ESPnet, el modelo puede servir como capa de síntesis en asistentes conversacionales o sistemas de atención telefónica en griego moderno.
- Audiolibros y contenido educativo: la disponibilidad de voces femeninas y masculinas con rangos de F0 distintos (109–200 Hz) permite alternar narradores en materiales largos.
- Sistemas de navegación o avisos por voz: la inferencia no autorregresiva de FastSpeech2 ofrece latencia baja, adecuada para anuncios cortos y dinámicos en griego.
- Investigación en TTS multihablante: el repositorio incluye los artefactos originales de entrenamiento, lo que facilita reproducir experimentos, ajustar el vocoder o estudiar el efecto del fine-tuning entre voces.
- Generación de datos sintéticos para entrenar otros modelos de voz en griego: las seis voces permiten aumentar la diversidad de hablantes en corpus sintéticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio completo ocupa 3,7 GB, pero cada voz individual es un sub-repositorio independiente y su huella en memoria no se detalla.
- GPU recomendadas: no disponible. Al tratarse de modelos FastSpeech2 + HiFi-GAN, es esperable que funcionen en GPU de gama media, pero no se documenta en la información disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ESPnet (`Text2Speech.from_pretrained`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, existen otros sistemas TTS multihablante en ESPnet y en otros frameworks (por ejemplo, modelos VITS o XTTS), pero no se han aportado datos que permitan una comparación rigurosa de parámetros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STOMA_models (FastSpeech2 + HiFi-GAN) | no disponible | no aplica | no disponible | CC BY 4.0 | Hugging Face, ESPnet |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo soporta griego moderno (`el`); no se documentan otros idiomas.
- Al ser un modelo TTS, no tiene ventana de contexto ni capacidades de razonamiento, generación de texto o tool calling.
- No se documentan sesgos conocidos ni tasas de alucinación, aunque en TTS el riesgo se manifiesta como errores de pronunciación o prosodia en texto fuera del dominio de entrenamiento.
- La licencia CC BY 4.0 permite uso comercial con atribución; es obligatorio citar el artículo del corpus STOMA (Raptakis et al., 2026) y respetar los términos de atribución.
- El repositorio contiene artefactos de entrenamiento originales, no necesariamente empaquetados para producción; para desplegar cada voz conviene usar el sub-repositorio correspondiente.
- No se documentan requisitos de hardware, latencia ni calidad objetiva (MOS), por lo que la evaluación en producción debe realizarse por cuenta del integrador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validación comunitaria publicada.

## Enlaces

- Repositorio principal: https://huggingface.co/aangelakis/STOMA_models
- Dataset STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- Voz F: https://huggingface.co/aangelakis/stoma-fastspeech2-F
- Voz M: https://huggingface.co/aangelakis/stoma-fastspeech2-M
- Voz F1: https://huggingface.co/aangelakis/stoma-fastspeech2-F1
- Voz F2: https://huggingface.co/aangelakis/stoma-fastspeech2-F2
- Voz M1: https://huggingface.co/aangelakis/stoma-fastspeech2-M1
- Voz M2: https://huggingface.co/aangelakis/stoma-fastspeech2-M2
- Artículo del corpus STOMA: https://doi.org/10.1007/s10579-026-09973-1
