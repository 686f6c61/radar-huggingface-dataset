# arjunbroepic/neutts-mini-1-say48

## Resumen
Este repositorio empaqueta una versión cuantizada en GGUF del modelo de síntesis de voz NeuTTS Mini 1 (desarrollado originalmente por Neuphonic) junto con los pesos de superresolución SpeechSR-48k derivados de HierSpeech++, en un bundle autocontenido pensado para el runtime `say48`. El modelo resuelve la generación de voz en local en CPU con arquitectura orientada a la inferencia on-device; parte de un backbone con 37.043.409 parámetros según los metadatos del Hub, y opera con entradas de voz a 16 kHz escaladas a 48 kHz mediante la etapa de superresolución.

Es relevante porque permite TTS con clonación de voz íntegramente en CPU y sin dependencias pesadas: el motor en C reporta RTF 0.18 offline (0.24 en streaming) y unos 24 MB de RSS pico en la etapa de superresolución, frente a 1,6 GB del equivalente en PyTorch. El bundle está orientado a desarrolladores que necesitan integrar voz sintética multilingüe (en, fr, de, es, pt, it, ko, zh, ja) en aplicaciones de escritorio o servidores sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal (backbone y decoder) con encoder de clonación de voz y etapa de superresolución SpeechSR-48k |
| Parametros totales | 37.043.409 (pesos completos según metadatos del Hub) |
| Parametros activos | No es MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF q8_0 para backbone, decoder y voice encoder; SpeechSR en fp32 |
| Idiomas soportados | en, fr, de, es, pt, it, ko, zh, ja |
| Licencia | NeuTTS Open License 1.1 (pesos NeuTTS); términos propios de HierSpeech++ (SpeechSR); código say48 bajo MIT |
| Formato de pesos | GGUF (q8_0) y binario fp32 para el motor C (`sr/speechsr_f32.bin`) |

## Arquitectura y entrenamiento
El componente principal es NeuTTS Mini 1, un modelo de texto a voz con backbone y decoder separados, ambos exportados a GGUF cuantizado q8_0, más un encoder de clonación de voz (también q8_0) que solo se necesita para crear voces nuevas a partir de audio de referencia. Sobre la salida del TTS, que se genera a 24 kHz, se aplica una etapa de superresolución SpeechSR-48k derivada de HierSpeech++ (`G_100000.pth`), exportada a fp32 para el motor nativo en C, que convierte audio de 16 kHz a 48 kHz.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO. Tampoco se han publicado detalles en esta información sobre innovaciones como decodificación especulativa o atención linear.

## Capacidades
- Generación de voz (text-to-speech) a partir de texto, con salida a 24 kHz antes de la superresolución.
- Superresolución de audio de 16 kHz a 48 kHz mediante el motor SpeechSR-48k.
- Clonación de voz con `say48.clone_voice()` usando el encoder cuantizado incluido en el bundle.
- Voces incorporadas de fábrica (por ejemplo `amelia`, `oscar`).
- Soporte multilingüe en nueve idiomas: inglés, francés, alemán, español, portugués, italiano, coreano, chino y japonés.
- Ejecución on-device en CPU con instrucciones AVX2 y verificación de integridad mediante hashes SHA-256 (`manifest.json`, `SHA256SUMS`, `ttsrx.py verify --check-refs`).
- Bundle portable autocontenido (`.ttsrx`, formato zip) que agrupa backbone, decoder, encoder de clonación y pesos de superresolución.

No se documentan capacidades de tool calling, uso de agentes, visión, audio bidireccional ni etiquetas think.

## Casos de uso
- Atención al cliente automatizada: el modelo permite generar respuestas habladas en múltiples idiomas (nueve soportados) y clonar la voz de un agente humano a partir de un audio de referencia, integrándose en sistemas telefónicos o de chat por voz que ejecutan inferencia en CPU.
- Narración de contenido en local: adecuado para generar audiolibros o contenido accesible sin GPU, con RTF ≈0.08 (≈12x tiempo real) en un i5-12450H, lo que permite procesar largos volumes en poco tiempo.
- Generación de voz para aplicaciones de escritorio: el bundle `say48.ttsrx` y el motor en C con ~24 MB de RSS pico permiten empaquetar TTS en software cliente sin depender de servicios en la nube.
- Mejora de calidad de audio en pipelines existentes: la etapa SpeechSR-48k puede usarse de forma independiente (`SpeechSR().forward(x16)`) para reescalar grabaciones de 16 kHz a 48 kHz antes de su publicación o transmisión.
- Agentes de voz embebidos en dispositivos sin GPU: el soporte AVX2 y la cuantización q8_0 hacen viable la inferencia en portátiles y equipos de escritorio de consumo.
- Prototipado de investigación sobre clonación de voz: la licencia abierta y la disponibilidad del encoder permiten experimentar con voces personalizadas y comparar la calidad de superresolución frente a la referencia en PyTorch (paridad ≥116 dB SNR por etapa).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Sí se documentan métricas de rendimiento del propio bundle:

| Metrica | Valor |
|---|---|
| SpeechSR (motor C, i5-12450H, 8 hilos) | RTF 0.18 offline / 0.24 streaming |
| SpeechSR (PyTorch referencia) | RTF 0.49, ~1.6 GB RSS |
| Memoria pico del motor C (SpeechSR) | ~24 MB |
| Paridad vs PyTorch | ≥116 dB SNR por etapa |
| NeuTTS Mini 1 (i5-12450H) | RTF ≈ 0.08 (≈12x tiempo real) |

## Requisitos de hardware
- VRAM estimada: no aplica en la configuración documentada, ya que el caso de uso validado es inferencia en CPU; el bundle pesa 0,4 GB en disco, lo que orienta el presupuesto de memoria.
- GPU recomendadas: no se especifican; el rendimiento publicado corresponde a CPU (i5-12450H, 8 hilos).
- Cabida en GPU de consumo: no disponible; el bundle está diseñado para el runtime `say48` y no para runners GGUF genéricos.
- Opciones de despliegue: `say48` (paquete Python y aplicaciones en `apps/`), con motor nativo en C; no se indica soporte de vLLM, llama.cpp, Ollama o TGI, y la model card advierte explícitamente de que no debe usarse con un runner GGUF genérico.
- Latencia y throughput: RTF ≈ 0.08 para NeuTTS Mini 1; RTF 0.18 offline y 0.24 streaming para SpeechSR en el hardware citado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arjunbroepic/neutts-mini-1-say48 | 37.043.409 | no disponible | RTF ≈ 0.08 TTS, 0.18 SR (CPU) | NeuTTS Open License 1.1 + términos HierSpeech++ | Hugging Face (0 descargas) |
| neuphonic/neutts-mini-1 | no disponible en esta información | no disponible | no disponible | NeuTTS Open License 1.1 | Hugging Face |
| HierSpeech++ (pesos SpeechSR) | no disponible en esta información | no disponible | no disponible | términos propios de HierSpeech++ | repositorio upstream |

No se dispone de datos de otros modelos comparables (por ejemplo, otros TTS cuantizados GGUF) en la información proporcionada.

## Limitaciones y advertencias
- El bundle está pensado exclusivamente para el runtime `say48`; no funciona en runners GGUF genéricos como llama.cpp u Ollama.
- La salida del TTS es a 24 kHz y requiere la etapa de superresolución (16 kHz → 48 kHz) para alcanzar 48 kHz, lo que añade una dependencia y un paso adicional en el pipeline.
- No se incluyen voces clonadas en el paquete; solo las voces de fábrica o las que se generen con `say48.clone_voice()`.
- Licencia NeuTTS Open License 1.1 con términos específicos ("other"), más los términos de HierSpeech++ para los pesos de superresolución; es necesario revisar ambas antes de uso comercial.
- El número de descargas y likes es 0 y el modelo se creó el 2026-12-24, por lo que no hay evidencia pública de uso en producción ni validación comunitaria.
- No se dispone de información sobre sesgos, calidad por idioma, riesgo de alucinación o latencias fuera del hardware documentado.
- La integridad de los archivos puede verificarse con `sha256sum -c SHA256SUMS`, pero la procedencia de los pesos de SpeechSR está documentada solo mediante el checkpoint original `G_100000.pth` y su `config.json`.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/arjunbroepic/neutts-mini-1-say48
- Modelo base: https://huggingface.co/neuphonic/neutts-mini-1
- Repositorio de código say48: https://github.com/arjunindia/say48
