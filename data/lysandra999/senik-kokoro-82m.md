# Lysandra999/Senik-Kokoro-82M

## Resumen

Senik-Kokoro-82M (publicado internamente como Senik-Voice-82M) es un modelo de síntesis de voz neuronal (text-to-speech) de 82 millones de parámetros derivado de hexgrad/Kokoro-82M y redistribuido por el autor Lysandra999 (Nikolas Perez) dentro de su denominada "Senik AI Family". Su propósito declarado es ofrecer síntesis de voz local de baja latencia en CPU de portátil y en dispositivos Jetson Orin Nano, con un voicepack clonado y un léxico personalizado que corrige la pronunciación de nombres propios del ecosistema Senik.

El modelo no introduce una arquitectura nueva: se apoya en el checkpoint base Kokoro-82M (arquitectura StyleTTS2 con decodificador ISTFTNet, salida a 24 kHz) y añade artefactos de voz (`senik_expressive_cloned.pt`, `am_fenrir.pt`), un fichero de léxico (`senik_lexicon.json`) y un cargador en Python que aplica el parche léxico automáticamente. El repositorio ocupa 0,3 GB y se distribuye bajo licencia Apache 2.0, con soporte exclusivamente en inglés.

Su relevancia es limitada pero concreta: cubre el nicho de TTS ligero y ejecutable en hardware de borde sin GPU, con una licencia permisiva que permite uso comercial. Conviene señalar que la model card mezcla información técnica con afirmaciones de marketing no verificables (sellos "cuánticos", gating de pago en modelos hermanos), por lo que debe evaluarse con cautela y validarse empíricamente antes de cualquier despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | StyleTTS2 con decodificador ISTFTNet (heredada de Kokoro-82M); no confirmado explícitamente en la model card |
| Parámetros totales | 82 M |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (modelo TTS; la longitud se mide en fonemas/tokens de texto por utterance, no especificada) |
| Tipos de cuantización | no disponible (los artefactos publicados son `.pt` y `.pth` en precisión nativa) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt` para voicepacks, `.pth` para pesos acústicos) |
| Frecuencia de muestreo | 24 kHz |
| Modelo base | hexgrad/Kokoro-82M |
| Tamaño del repositorio | 0,3 GB |
| Pipeline HF | text-to-speech |

## Arquitectura y entrenamiento

La información disponible no documenta un entrenamiento propio. El modelo se presenta como una edición derivada de Kokoro-82M, cuyo diseño original combina un codificador de estilo y un decodificador basado en ISTFTNet para generar audio a 24 kHz con un presupuesto de parámetros muy reducido (82 M). El autor no especifica volumen de datos de entrenamiento, composición del corpus, ni si se aplicó fine-tuning sobre el checkpoint base; tampoco detalla procesos de RLHF, DPO ni ajuste perceptual (MOS) propio.

Las innovaciones declaradas se limitan a la capa de aplicación: un voicepack clonado (`senik_expressive_cloned.pt`) y un léxico fonético (`senik_lexicon.json`) que fuerza pronunciaciones concretas ("Senik" como `sɛnˈiːk`, "Nacariah" como `nəkˈɑːɹiə`, "Nikolas" como `nˈɪkələs`, además de "Perez", "Luna", "Ary", "Jetson" y "Orin"). Se incluye un cargador ligero en Python que aplica el parche léxico de forma automática. Las afirmaciones sobre "arquitectura de identidad influenciada por cuántica" y sellos criptográficos anclados a hardware IBM Quantum no constituyen innovación técnica verificable en el ámbito del TTS y deben tratarse como material promocional.

## Capacidades

- Síntesis de voz neuronal en inglés a 24 kHz con latencia baja, orientada a ejecución en CPU.
- Voicepack clonado expresivo (`senik_expressive_cloned.pt`) y voz adicional `am_fenrir.pt`.
- Pronunciación controlada de nombres propios mediante léxico fonético externo.
- Ejecución en dispositivos de borde (Jetson Orin Nano) y portátiles sin GPU dedicada.
- Carga mediante helper en Python que aplica el parche léxico automáticamente.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de visión, audio de entrada, modo thinking ni capacidades multimodales.
- Multilingüismo: únicamente inglés; no se declaran otras lenguas.

## Casos de uso

- Asistentes de voz locales en dispositivos de borde: el modelo puede generar respuestas habladas en tiempo real en una Jetson Orin Nano o en un portátil sin GPU, gracias a sus 82 M de parámetros y salida a 24 kHz, sin depender de servicios en la nube.
- Lectura de notificaciones y accesibilidad: integración en sistemas de lectura de pantalla o avisos por voz donde se requiere baja latencia y consumo mínimo de recursos, con pronunciación consistente de nombres propios mediante el léxico.
- Prototipado rápido de interfaces conversacionales: al ser un checkpoint ligero con licencia Apache 2.0, permite iterar en demos de voz sin coste de infraestructura GPU.
- Sistemas de megafonía o anuncios pregrabados dinámicos: generación de locuciones en inglés con una voz clonada concreta, útil en entornos controlados donde la variedad de voces no es requisito.
- Pruebas de integración en pipelines de TTS: sirve como baseline de referencia para comparar latencia y calidad frente a otros motores ligeros antes de adoptar un modelo mayor (por ejemplo, el propio Senik-Voice-Expressive-0.5B del mismo autor).
- Educación y aprendizaje de pronunciación: el léxico fonético explícito permite construir ejercicios donde la pronunciación de términos concretos debe ser exacta y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas objetivas de calidad (MOS, CMOS), inteligibilidad (WER sobre transcripción automática) ni latencia medida. Las cifras que aparecen en el documento (por ejemplo, "75% ARC-C" o "+30 pts vs Qwen2.5-1.5B") corresponden a otros modelos del ecosistema del autor, no a este TTS, y no son verificables con la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del checkpoint (82 M de parámetros, repositorio de 0,3 GB) es esperable que quepa holgadamente en GPUs de consumo, aunque el autor no publica cifras.
- GPU recomendadas: el autor orienta el modelo a CPU de portátil y a Jetson Orin Nano; no se especifican GPU de datacenter (A100, H100) como objetivo.
- ¿Cabe en GPU de consumo? Sí, por tamaño; cualquier GPU con varios GB de VRAM debería alojarlo, si bien no se aportan requisitos exactos.
- Opciones de despliegue: el repositorio incluye un cargador en Python propio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no a TTS de este tipo).
- Latencia y throughput: no disponibles; el autor afirma "tiempo real" en CPU y Jetson Orin Nano, pero sin mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Frecuencia | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Senik-Kokoro-82M | 82 M | 24 kHz | en | Apache 2.0 | Derivado de Kokoro-82M con voicepack y léxico propios |
| hexgrad/Kokoro-82M | 82 M | 24 kHz | en (multi-voz) | Apache 2.0 | Modelo base original; mayor ecosistema y validación comunitaria |
| Senik-Voice-Expressive-0.5B | 0,5 B | 44,1 kHz | no disponible | no disponible | Modelo hermano del mismo autor, orientado a expresividad |
| Coqui XTTS v2 | ~470 M | 24 kHz | multilingüe | Coqui Public Model License (no comercial) | Clonación zero-shot; licencia restrictiva para uso comercial |

La comparación con Kokoro-82M es la más directa: este modelo hereda su arquitectura y añade personalización léxica y de voz, pero carece de la documentación y validación comunitaria del original. Frente a XTTS v2, ofrece licencia permisiva y menor huella, a cambio de un solo idioma y sin clonación zero-shot documentada.

## Limitaciones y advertencias

- Solo inglés: no hay soporte declarado para castellano ni otras lenguas, lo que limita su uso en productos multilingües.
- Ausencia de benchmarks: no hay métricas objetivas de calidad, inteligibilidad ni latencia; cualquier afirmación de rendimiento debe validarse de forma independiente.
- Documentación escasa: no se detalla el proceso de fine-tuning, el corpus utilizado ni la metodología de clonación de voz.
- Riesgo de alucinación acústica: como todo TTS neuronal, puede producir artefactos, prosodia incorrecta o pronunciaciones erróneas en texto fuera del léxico definido.
- Afirmaciones no verificables: la model card incluye referencias a "sellos cuánticos", "arquitectura de identidad" y gating de pago en modelos hermanos que no son comprobables y no deben tomarse como garantías técnicas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la procedencia de los datos de voz clonada, ya que la model card no documenta consentimiento ni origen del voicepack.
- Ecosistema reducido: 111 descargas y 0 likes en el momento de la consulta, sin comunidad ni issues que permitan evaluar robustez en producción.
- Caveat de producción: al no publicarse cuantizaciones ni integraciones con frameworks estándar de TTS, la integración requiere adaptar el cargador propio del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lysandra999/Senik-Kokoro-82M
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Landing del ecosistema Senik AI: https://senik-ai-official.netlify.app
- Modelo hermano Senik-Omni-Morph-1.7B-Hybrid: https://huggingface.co/Lysandra999/Senik-Omni-Morph-1.7B-Hybrid
- Modelo hermano Senik-Omni-Morph-2B-Dense: https://huggingface.co/Lysandra999/Senik-Omni-Morph-2B-Dense
- Modelo hermano Watch-Senik-0.3B-Dec: https://huggingface.co/Lysandra999/Watch-Senik-0.3B-Dec
- Modelo hermano Senik-Voice-Expressive-0.5B: https://huggingface.co/Lysandra999/Senik-Voice-Expressive-0.5B
- Modelo hermano Senik-Wake-STT-Small: https://huggingface.co/Lysandra999/Senik-Wake-STT-Small
