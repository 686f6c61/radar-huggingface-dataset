# manueldona/aria-tts

## Resumen

Aria es un modelo de síntesis de voz (text-to-speech) en italiano desarrollado por el usuario manueldona, diseñado para funcionar en dispositivos con recursos muy limitados. Con solo 6,1 millones de parámetros y un tamaño de 25 MB, genera audio a 24 kHz aproximadamente 80 veces más rápido que el tiempo real en un único hilo de CPU (probado en un Apple M1). Su enfoque técnico prescinde de vocoder neuronal: usa un sintetizador fuente-filtro diferenciable sin parámetros, lo que explica su reducido tamaño.

El modelo destaca por incorporar soporte emocional (alegría, ira, tristeza, miedo) modulando el modelo acústico mediante capas FiLM, así como un lector de emociones de 80 KB basado en regresión logística que infiere la emoción a partir del texto. Todo el pipeline —fonemizador italiano con reglas de acentuación, normalizador de texto, modelo acústico y sintetizador— está construido desde cero y publicado con licencia MIT.

Su relevancia actual radica en demostrar que es posible obtener TTS de calidad aceptable en italiano con un modelo extremadamente pequeño, apto para despliegue on-device, integración en aplicaciones móviles o sistemas embebidos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer no autorregresivo estilo FastSpeech-2 con duraciones explícitas y cabeza de pausa; sintetizador fuente-filtro diferenciable sin parámetros |
| Parametros totales | 6,1 millones (25 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo no autorregresivo basado en fonemas; no se especifica límite de tokens de entrada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Italiano (it) |
| Licencia | MIT |
| Formato de pesos | safetensors (aria.safetensors) + configuración JSON (aria.json) |

## Arquitectura y entrenamiento

El pipeline completo consta de cuatro etapas: normalización de texto (números, fechas, precios, acrónimos y palabras extranjeras), fonemizador italiano basado en reglas con colocación de acento (diccionarios de excepciones, pronombres enclíticos, palabras compuestas y formas verbales proparoxítonas), modelo acústico transformer no autorregresivo de 6,1 millones de parámetros que predice tono, sonoridad, energía y envolventes espectrales cada 10 ms, y un sintetizador fuente-filtro diferenciable sin parámetros (peine armónico más ruido filtrado, conformado por 60 coeficientes cepstrales en fase mínima y una forma de clic glotal aprendida). No emplea vocoder neuronal. Las emociones se inyectan mediante capas FiLM con cuatro números que son exactamente neutros en cero; un módulo de flow-matching ("painter") permite generar melodías alternativas. Durante el entrenamiento un BERT italiano actuó como profesor lingüístico, aunque no es necesario en inferencia.

El entrenamiento se realizó sobre aproximadamente 20,9 horas (17.248 clips) de frases italianas leídas por una voz sintética ("voice 7") generada con Qwen3-TTS VoiceDesign y clonada con el modelo Base (Apache 2.0). Las frases provienen de Mozilla Common Voice (CC0), novelas de dominio público del dataset M-AILABS (incluyendo 1.200 pasajes largos de 25-45 palabras) y plantillas con números, fechas, precios y palabras extranjeras. Las emociones se entrenaron en una segunda fase con el codificador de texto congelado, usando unas 1.100 clips emocionales cortos generados con ChatterboxVC (MIT) y filtrados con emotion2vec+ large. El entrenamiento total fue de 50.000 pasos, seguidos de 30.000 pasos con GAN (críticos de periodo y resolución), y 6.000 + 8.000 pasos para las emociones, aproximadamente 5 horas en una RTX 4090. El lector de emociones (80 KB) es una regresión logística sobre palabras y piezas de palabras con hashing, entrenada con 5.466 frases etiquetadas más 2.171 frases cotidianas etiquetadas por Qwen3-8B como profesor, con una precisión del 92% en frases no vistas.

## Capacidades

- Generación de voz en italiano con voz femenina sintética, en modo neutro o con emoción (alegría, ira, tristeza, miedo).
- Inferencia de la emoción a partir del texto mediante el lector de emociones incluido (80 KB), sin necesidad de etiquetado manual.
- Control de parámetros de síntesis: velocidad (`speed`), tono (`pitch`), intensidad emocional (`intensity`), melodía alternativa (`melody="painter"` con `temperature`) y semilla (`seed`).
- Fonemización italiana con reglas de acentuación, incluyendo excepciones, pronombres enclíticos, palabras compuestas y formas verbales proparoxítonas.
- Normalización de texto: números, fechas, precios, acrónimos y palabras extranjeras.
- Generación de audio a 24 kHz.
- Ejecución en CPU (un solo hilo) con rendimiento aproximado de 80x tiempo real en Apple M1.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso (es un modelo TTS puro).

## Casos de uso

- Asistentes de voz on-device en aplicaciones móviles: el modelo cabe en 25 MB y se ejecuta en CPU, por lo que puede integrarse en apps iOS/Android para leer notificaciones, mensajes o respuestas de un chatbot sin conexión a la nube.
- Lectura de textos largos en italiano: con 20,9 horas de entrenamiento que incluyen pasajes de 25-45 palabras y normalización de números y fechas, es adecuado para convertir artículos, correos o documentos en audio para accesibilidad.
- Sistemas embebidos y dispositivos IoT: su reducido tamaño y la ausencia de vocoder neuronal permiten desplegarlo en Raspberry Pi u otros dispositivos con CPU limitada para avisos hablados o interfaces de voz.
- Generación de audiolibros o contenido narrado con matiz emocional: el control de emoción (alegría, ira, tristeza, miedo) y la melodía alternativa permiten producir narraciones más expresivas que un TTS neutro.
- Integración en pipelines de accesibilidad web: convertir contenido dinámico (precios, fechas, acrónimos) en voz italiana mediante el normalizador y fonemizador incluidos, sin depender de servicios externos.
- Prototipado rápido de interfaces conversacionales en italiano: la API de Python (`model.speak(model_phonemes(...))`) y la CLI (`python -m aria.speak`) permiten generar audio en segundos para pruebas de UX o demos.
- Aplicaciones de lectura de notificaciones o alertas con carga emocional: el lector de emociones infiere automáticamente la emoción del texto (92% de precisión en frases no vistas), útil para que un asistente adapte el tono según el contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona únicamente métricas internas: 92% de precisión del lector de emociones en frases no vistas y una velocidad de generación de aproximadamente 80x tiempo real en un hilo de CPU en Apple M1. No se proporcionan valores de MOS, WER ni comparaciones con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el modelo de 25 MB cabe holgadamente en cualquier GPU con al menos 1 GB de VRAM.
- GPU recomendadas: no se especifican; el modelo está diseñado para CPU. Cualquier GPU consumer (RTX 3060, RTX 4090, etc.) puede ejecutarlo sin problemas.
- Cabe en GPU consumer: sí, en cualquier GPU consumer, e incluso en CPU sin GPU.
- Opciones de despliegue: el repositorio GitHub (`manuel-ds/aria-tts`) usa `uv` para gestionar dependencias y ejecuta con `uv run python -m aria.speak`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS de este tipo). También hay una demo en Hugging Face Spaces que ejecuta el modelo localmente (7 MB).
- Latencia y throughput estimados: aproximadamente 80x tiempo real en un hilo de CPU en Apple M1; no se proporcionan cifras para otras plataformas.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia cualitativa, los sistemas TTS neuronales típicos (por ejemplo, modelos basados en VITS o FastSpeech-2 con vocoder neuronal) suelen tener entre 20 y 100 millones de parámetros y requieren GPU para inferencia en tiempo real, mientras que Aria reduce el tamaño a 6,1 millones y prescinde del vocoder neuronal. No obstante, no se dispone de comparativas cuantitativas publicadas (MOS, WER, latencia) frente a alternativas concretas.

## Limitaciones y advertencias

- Solo soporta italiano; no hay capacidades multilingües.
- La voz es sintética (generada con Qwen3-TTS VoiceDesign y clonada), por lo que no imita a ninguna persona real, pero tampoco se ofrecen opciones de voz alternativa.
- No se han publicado benchmarks objetivos (MOS, WER) que permitan evaluar la calidad percibida frente a otros sistemas TTS.
- El modelo no es autorregresivo y no procesa contexto conversacional; cada frase se sintetiza de forma independiente.
- La emoción se limita a cuatro categorías (alegría, ira, tristeza, miedo) más neutro; no hay control fino sobre prosodia más allá de los parámetros expuestos.
- La licencia MIT permite uso comercial sin restricciones, pero el autor no ofrece garantías sobre el rendimiento en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un proyecto reciente y poco validado por la comunidad.
- El tamaño del repo en Hugging Face es de 0.0 GB, lo que puede indicar que los pesos no están subidos o que el cálculo no se ha actualizado; conviene verificar la disponibilidad real de `aria.safetensors`.
- No se especifican requisitos de cuantización ni formatos alternativos (GGUF, ONNX), lo que limita su integración en frameworks de despliegue estándar.

## Enlaces

- Hugging Face: https://huggingface.co/manueldona/aria-tts
- Repositorio GitHub: https://github.com/manuel-ds/aria-tts
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/manueldona/aria-tts
- Paper de Qwen3-TTS (referenciado en la model card): https://arxiv.org/abs/2601.15621
- Muestras de audio: https://huggingface.co/manueldona/aria-tts/resolve/main/samples/aria.m4a (y variantes `emotion_joy.m4a`, `emotion_anger.m4a`, `emotion_sadness.m4a`, `emotion_fear.m4a`, `long.m4a`)
