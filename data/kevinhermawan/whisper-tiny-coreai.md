# kevinhermawan/whisper-tiny-CoreAI

## Resumen

Whisper tiny para Core AI es una conversión del modelo de reconocimiento automático del habla (ASR) Whisper tiny de OpenAI al formato Core AI de Apple, pensada para ejecución en dispositivo (on-device) en el ecosistema de Apple. Lo publica Kevin Hermawan, que no mantiene afiliación con Apple ni con OpenAI, y reutiliza los pesos originales de Whisper tiny, distribuidos bajo licencia MIT. El modelo resuelve la transcripción de audio a texto en 99 idiomas con un tamaño muy reducido, lo que lo hace adecuado para aplicaciones ligeras donde la latencia y la privacidad importan más que la precisión bruta.

La conversión separa el pipeline en tres artefactos: un extractor de características log-mel (features.aimodel), un encoder (encoder.aimodel) y un decoder autorregresivo (decoder.aimodel). El encoder y el decoder se almacenan en float16, mientras que el cálculo de características se hace en float32. El autor verifica que, sobre la grabación de prueba jfk.flac de OpenAI, los tokens generados con decodificación greedy coinciden con los de `generate` de Transformers, lo que da garantías razonables de fidelidad respecto al original.

La relevancia actual es doble: por un lado, permite integrar ASR multilingüe en aplicaciones nativas de Apple sin depender de servicios en la nube; por otro, demuestra un flujo de conversión reproducible de un modelo de Hugging Face al formato propietario de Apple. El repositorio ocupa unos 0,1 GB y tiene un uso muy bajo en la comunidad (10 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper tiny original de OpenAI) |
| Parametros totales | 39 millones (Whisper tiny original; no se detalla en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 s a 16 kHz mono (ventana fija del modelo Whisper) |
| Tipos de cuantizacion | float16 en encoder y decoder; float32 en el cálculo de características |
| Idiomas soportados | 99 idiomas (af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fo, fr, gl, gu, haw, ha, he, hi, hr, ht, hu, hy, id, is, it, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, yi, yo, zh) |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | Core AI (.aimodel para features, encoder y decoder) más tokens.json y manifest.json |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper tiny, un transformer encoder-decoder con atención completa entrenado por OpenAI mediante supervisión débil a gran escala sobre 680 000 horas de audio multilingüe y multitarea, según el paper "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022). El encoder procesa espectrogramas log-mel de 80 canales calculados sobre ventanas de 30 s a 16 kHz, y el decoder genera tokens de texto de forma autorregresiva condicionada por los estados del encoder.

La conversión a Core AI no modifica los pesos, solo los reempaqueta y los separa en tres módulos. El módulo de features calcula las características log-mel en float32 y las entrega en float16. El encoder emite las claves y valores de atención cruzada de cada capa del decoder, lo que permite cachear estos tensores y evitar recomputarlos en cada paso de decodificación. El decoder recibe tokens y devuelve logits junto con las puntuaciones de atención cruzada de las cabezas de alineación, que son las que usa Whisper para la marca temporal (timestamping). El manifest.json contiene la versión del formato y las constantes de decodificación: tokens especiales, lista de idiomas y cabezas de alineación. No se documenta ningún proceso adicional de RLHF, DPO o ajuste fino en esta conversión.

## Capacidades

- Reconocimiento automático del habla (ASR) en 99 idiomas, con detección de idioma integrada a través de los tokens especiales del manifest.
- Transcripción con marcas temporales a nivel de palabra o segmento, gracias a las cabezas de alineación expuestas por el decoder.
- Traducción de voz a texto al inglés, capacidad nativa de Whisper (tarea "translate" del modelo original).
- Detección de actividad de voz y segmentación por silencios mediante los tokens especiales del decoder.
- Ejecución totalmente en dispositivo: no requiere red, lo que facilita el cumplimiento de privacidad y reduce la latencia de red.
- No soporta tool calling, function calling ni razonamiento multi-paso; es un modelo puramente de ASR.
- No tiene modo thinking ni capacidades de visión o audio más allá del propio ASR.

## Casos de uso

- Transcripción de notas de voz en aplicaciones iOS o macOS: el modelo procesa ventanas de 30 s de audio mono a 16 kHz y devuelve texto con marcas temporales, todo en el dispositivo, sin enviar audio a servidores externos.
- Subtitulado automático de vídeos cortos: con las cabezas de alineación se pueden generar subtítulos sincronizados a nivel de segmento para contenido de hasta 30 s por ventana, encadenando ventanas para vídeos más largos.
- Dictado por voz en editores de texto: la latencia baja y el tamaño reducido (0,1 GB de repositorio) permiten integrarlo como servicio de dictado continuo en apps de productividad.
- Búsqueda por voz en catálogos locales: transcribir consultas cortas en cualquiera de los 99 idiomas soportados y pasarlas a un motor de búsqueda local, sin depender de conectividad.
- Accesibilidad para personas con discapacidad auditiva: transcripción en tiempo real de conversaciones presenciales en el dispositivo, con la ventaja de que el audio no sale del terminal.
- Preprocesado de audio para pipelines de datos: usar el modelo como etiquetador barato de audio en bruto antes de pasarlo a un modelo mayor o a un sistema de análisis, aprovechando su bajo coste computacional.
- Prototipado de aplicaciones de voz en el ecosistema Apple: sirve como base para validar flujos de ASR on-device antes de invertir en modelos mayores como Whisper small o medium.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que, sobre jfk.flac, los tokens greedy coinciden con los de `generate` de Transformers, lo que es una prueba de equivalencia funcional, no una medida de precisión (WER) ni de latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño del repositorio (0,1 GB) y el uso de float16 en encoder y decoder, la huella en memoria es del orden de decenas o pocos cientos de MB, adecuada para dispositivos móviles.
- GPU recomendadas: el formato Core AI está pensado para el hardware de Apple (Apple Silicon y Neural Engine); no se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: sí, con amplio margen, aunque el formato .aimodel no es directamente ejecutable en CUDA; para GPU NVIDIA habría que usar el Whisper tiny original en PyTorch, GGUF o similar.
- Opciones de despliegue: Core AI en plataformas Apple; para otros entornos, el modelo base openai/whisper-tiny se puede servir con Transformers, faster-whisper, whisper.cpp, vLLM (con soporte ASR) o llama.cpp en su variante de audio, aunque estos no consumen los artefactos .aimodel.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kevinhermawan/whisper-tiny-CoreAI | 39 M (Whisper tiny) | 30 s de audio | 99 | MIT | Core AI (.aimodel) |
| openai/whisper-tiny | 39 M | 30 s de audio | 99 | MIT | safetensors / PyTorch |
| openai/whisper-base | 74 M | 30 s de audio | 99 | MIT | safetensors / PyTorch |
| openai/whisper-small | 244 M | 30 s de audio | 99 | MIT | safetensors / PyTorch |

La comparativa se limita a la familia Whisper porque no se dispone de datos de benchmarks de esta conversión frente a alternativas como Distil-Whisper o Wav2Vec2. La diferencia principal frente a openai/whisper-tiny es el formato: la versión Core AI está empaquetada para ejecución nativa en Apple, mientras que la original requiere un runtime de PyTorch o una conversión adicional.

## Limitaciones y advertencias

- El modelo hereda los sesgos de Whisper tiny: menor precisión en acentos no estándar, dialectos y audio con ruido o música de fondo.
- Riesgo de alucinación en pasajes silenciosos o con audio no vocal, fenómeno conocido en la familia Whisper; conviene aplicar detección de actividad de voz antes de transcribir.
- Ventana fija de 30 s: para audios más largos hay que segmentar y encadenar, lo que puede introducir errores en las fronteras.
- La precisión de Whisper tiny es la más baja de la familia Whisper; para producción con requisitos de calidad conviene evaluar whisper-base o whisper-small.
- El formato .aimodel es específico de Core AI y no es portable a otros runtimes; el modelo solo es utilizable en el ecosistema de Apple.
- La licencia MIT permite uso comercial, pero se debe conservar el aviso de copyright de OpenAI que acompaña al repositorio.
- El autor declara no tener afiliación con Apple ni con OpenAI; no hay garantías de mantenimiento ni soporte.
- La model card no documenta el proceso de conversión paso a paso ni publica scripts, lo que dificulta reproducir la conversión o auditarla.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kevinhermawan/whisper-tiny-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Repositorio oficial de Whisper en GitHub: https://github.com/openai/whisper
