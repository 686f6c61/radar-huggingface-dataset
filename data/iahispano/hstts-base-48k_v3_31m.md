# IAHispano/HSTTS-Base-48k_v3_31M

## Resumen

HSTTS-Base-48k_v3_31M es un modelo de síntesis de voz (text-to-speech) desarrollado por IAHispano dentro del proyecto HSVC (Harmonic-Spectral Voice Conversion). Sintetiza audio a 48 kHz y funciona de forma emparejada con el decodificador HSVC V3 de 21M de parámetros, utilizando sus voces integradas o algún fine-tune compatible de HSVC V3. Está pensado para generar voz en nueve idiomas (árabe, inglés, español, hindi, portugués, ruso, tamil, turco y vietnamita) desde un único checkpoint de 31M de parámetros y 61,4 MB en FP16.

El modelo emplea una arquitectura de flow matching y se entrenó durante 60.000 pasos sobre 286.950 clips del corpus de preentrenamiento de HSVC V3, utilizando transcripciones originales cuando estaban disponibles y transcripciones de Whisper para el resto, con una calibración específica de duración para español. Su relevancia radica en que ofrece TTS multilingüe de alta fidelidad (48 kHz) con un tamaño muy reducido, adecuado para despliegue en local y entornos con recursos limitados.

Conviene señalar que el propio autor indica que existe una versión más reciente, HSTTS-Base-48k V5, entrenada durante 120.000 pasos en el espacio nativo SpIn v2 y con soporte de TTS one-shot, recomendada para proyectos nuevos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching (modelo TTS emparejado con decodificador HSVC V3) |
| Parametros totales | 31M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint distribuido en FP16 de 61,4 MB) |
| Idiomas soportados | Ar, en, es, hi, pt, ru, ta, tr, vi |
| Licencia | MIT |
| Formato de pesos | Checkpoint .pth (61,4 MB en FP16, con verificación SHA-256) |

## Arquitectura y entrenamiento

El modelo se basa en flow matching, una familia de modelos generativos que aprenden un campo vectorial que transporta ruido hacia la distribución de datos, en este caso representaciones de audio a 48 kHz. HSTTS actúa como la parte de síntesis de texto y se apoya en el decodificador HSVC V3 (21M de parámetros) para convertir las representaciones generadas en audio. La integración se ofrece a través del paquete `hsvc` en PyPI y de la herramienta Applio.

El entrenamiento abarcó 60.000 pasos sobre 286.950 clips del corpus de preentrenamiento HSVC V3. Las transcripciones originales se usaron cuando existían y, en el resto de los casos, se emplearon transcripciones generadas con Whisper; además se aplicó una calibración específica de duración para el español. No se indica en la información disponible el número total de tokens de texto, la composición detallada del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Síntesis de voz multilingüe a 48 kHz en nueve idiomas: árabe, inglés, español, hindi, portugués, ruso, tamil, turco y vietnamita.
- Selección de voz mediante voces integradas en el decodificador HSVC V3 o mediante fine-tunes compatibles de HSVC V3.
- Generación de audio desde texto por línea de comandos con `hsvc tts --lang <idioma> --text "<texto>" --output speech.wav`.
- Listado de voces disponibles con `hsvc tts --list-speakers`.
- Integración con Applio (aplicación y Space de Hugging Face) en la sección TTS con el flujo Native HSVC.
- Soporte de calibración de duración para español, orientada a ajustar la velocidad de la síntesis.
- No se mencionan capacidades de tool calling, agentes, visión ni razonamiento multietapa, dado que se trata de un modelo exclusivamente de texto a voz.

## Casos de uso

- Narración de contenidos en español: el modelo sintetiza voz a 48 kHz, una frecuencia de muestreo adecuada para podcasts, audiolibros y material editorial, y la calibración de duración para español ayuda a mantener un ritmo natural.
- Generación de voces para vídeo y doblaje multilingüe: con soporte para nueve idiomas, se puede emplear un mismo pipeline para locutar contenidos en inglés, español, portugués, árabe o hindi sin cambiar de modelo base, siempre que se disponga de voces o fine-tunes HSVC V3 compatibles.
- Asistentes de voz en local: al tratarse de un modelo de 31M de parámetros y un decodificador de 21M, los pesos ocupan un tamaño pequeño (61,4 MB en FP16) y permiten inferencia en equipos sin GPU de gran capacidad, lo que facilita integrarlo en aplicaciones de escritorio o dispositivos embebidos.
- Accesibilidad: generación de audio para lectores de pantalla y sistemas de lectura de textos en múltiples idiomas, con integración directa mediante la CLI de hsvc.
- Investigación en TTS y conversión de voz: el proyecto público (código, paper y benchmarks reproducibles en el repositorio HSVC) permite usar el modelo como línea base para experimentos de flow matching aplicado a voz.
- Integración en flujos de creación con Applio: los usuarios de Applio pueden seleccionar el modo Native HSVC y escoger idioma y voz desde la interfaz, lo que reduce la barrera de entrada para creadores de contenido.
- Prototipado de productos de voz: la licencia MIT y la disponibilidad en PyPI permiten incorporar el modelo en prototipos comerciales sin fricción legal, a condición de validar la calidad del audio en el idioma objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor remite a benchmarks reproducibles en el repositorio de GitHub del proyecto HSVC, pero no se incluyen cifras concretas (MOS, WER u otras) en la model card ni en los metadatos consultados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Por el tamaño de los pesos (31M en el modelo TTS y 21M en el decodificador, 61,4 MB en FP16 el checkpoint del TTS), la huella de memoria debe ser reducida, pero no se detalla el consumo exacto.
- GPU recomendadas: no se especifican. Con modelos de decenas de millones de parámetros es razonable esperar que funcione en GPU de consumo (por ejemplo, RTX 4090 o inferiores) e incluso en CPU, aunque esto no está confirmado en la documentación.
- Cabe en GPU de consumo: muy probablemente sí, dado el tamaño de los pesos, pero no se aportan requisitos mínimos oficiales.
- Opciones de despliegue: paquete `hsvc` desde PyPI (`pip install "hsvc[tts]"`) con interfaz de línea de comandos, y Applio (aplicación de escritorio o Space de Hugging Face). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Frecuencia de muestreo | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| HSTTS-Base-48k_v3_31M | 31M (+ decodificador HSVC V3 de 21M) | 48 kHz | 9 | MIT | Versión V3; el autor recomienda V5 para proyectos nuevos |
| HSTTS-Base-48k_v5_31M | 31M | No disponible en la información | No disponible en la información | No disponible en la información | Versión más reciente, 120.000 pasos y TTS one-shot en espacio SpIn v2 |
| Otros sistemas TTS open source (p. ej. XTTS, Bark, Kokoro) | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de comparativas cuantitativas con modelos de la misma categoría en la información consultada; la única alternativa documentada es la propia versión V5 del autor.

## Limitaciones y advertencias

- El autor recomienda explícitamente usar la versión V5 (HSTTS-Base-48k V5 junto con HSVC-Base-48k V5) para proyectos nuevos, por lo que V3 debe considerarse una versión de mantenimiento.
- El modelo no funciona de forma aislada: requiere emparejarse con el decodificador HSVC V3 o un fine-tune compatible, lo que añade una dependencia adicional en producción.
- La cobertura y la calidad por idioma no están cuantificadas en la información disponible; el entrenamiento usa transcripciones de Whisper cuando no había transcripciones originales, lo que puede introducir errores en la señal de supervisión.
- Riesgo de alucinación y artefactos en la síntesis: no se documentan métricas de fidelidad ni evaluaciones de inteligibilidad (MOS, WER) en la información disponible.
- Sesgos conocidos: no se detallan sesgos de género, acento o idioma en la model card.
- Restricciones de licencia: la licencia MIT es permisiva y permite uso comercial, pero debe verificarse la licencia y las condiciones de los fine-tunes de HSVC V3 que se usen como voces.
- En producción conviene verificar la integridad del checkpoint mediante el fichero SHA-256 (`HSTTS-Base-48k_v3_31M.pth.sha256`) indicado por el autor.
- Algunos idiomas soportados (tamil, hindi, vietnamita, árabe) pueden tener menor representación en el corpus del que se informa; no hay datos de cobertura por idioma.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/IAHispano/HSTTS-Base-48k_v3_31M
- Versión recomendada V5: https://huggingface.co/IAHispano/HSTTS-Base-48k_v5_31M
- Decodificador HSVC V3: https://huggingface.co/IAHispano/HSVC-Base-48k_v3_21M
- Decodificador HSVC V5: https://huggingface.co/IAHispano/HSVC-Base-48k_v5_21M
- Dataset de transcripciones: https://huggingface.co/datasets/IAHispano/hsvc-48k-flac-756h-transcripts
- Paper (PDF): https://github.com/IAHispano/HSVC/blob/main/paper/HSVC_Paper.pdf
- Paper compacto (5 páginas): https://github.com/IAHispano/HSVC/blob/main/paper/HSVC_Paper_Compact_5p.pdf
- Código: https://github.com/IAHispano/HSVC
- Paquete PyPI: https://pypi.org/project/hsvc/
- Applio (repositorio): https://github.com/IAHispano/Applio
- Applio Space: https://huggingface.co/spaces/blaise-tk/Applio
