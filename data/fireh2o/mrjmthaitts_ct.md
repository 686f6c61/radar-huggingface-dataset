# FireH2O/MrJMThaiTTS_CT

## Resumen

MrJMThaiTTS_CT es un modelo de síntesis de voz (text-to-speech) en tailandés desarrollado por FireH2O, publicado en Hugging Face bajo el identificador `FireH2O/MrJMThaiTTS_CT`. Se trata de un ajuste fino en tailandés de Kyutai Pocket TTS, un modelo de 6 capas destilado durante 200.000 pasos a partir de un profesor tailandés de 24 capas. El modelo lee fonemas en IPA con tonos, no escritura tailandesa directamente, y el front-end que convierte texto tailandés en fonemas se incluye en el repositorio (`frontend/`).

Su principal propuesta de valor es la clonación de voz en tiempo real sobre CPU, sin necesidad de tarjeta gráfica: con unos 2,1 GB de RAM pico y un factor de tiempo real (RTF) de aproximadamente 0,29, puede generar 4 segundos de habla en unos 1,2 segundos. El repositorio ocupa 0,6 GB y el archivo de pesos `model.safetensors` pesa 424 MB, con 105.930.434 parámetros totales según los metadatos del Hub.

Es relevante ahora porque demuestra que la clonación de voz de calidad aceptable en tailandés puede ejecutarse en hardware modesto (incluso en móviles con la versión reducida de 6,6 M de parámetros), y porque publica una evaluación comparativa frente a alternativas como ThonburianTTS, Meta MMS-TTS Thai y Wayu-Paxa-TTS-Edge con métricas concretas de error de lectura y similitud de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de 6 capas destilado de un profesor tailandés de 24 capas (familia Kyutai Pocket TTS); no se detalla el tipo exacto de bloque en la información disponible |
| Parametros totales | 105.930.434 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Carga en 8 bits durante la inferencia (según el código de ejemplo); no se enumeran otros formatos |
| Idiomas soportados | Tailandés (th) |
| Licencia | CC BY-SA 4.0 para los archivos del modelo; el código de ejecución tiene todos los derechos reservados (`CODE_LICENSE`) |
| Formato de pesos | safetensors (`model.safetensors`, 424 MB) |

## Arquitectura y entrenamiento

MrJMThaiTTS_CT es un ajuste fino tailandés de Kyutai Pocket TTS. El modelo base es una arquitectura de 6 capas que fue destilada durante 200.000 pasos a partir de un profesor tailandés de 24 capas. El modelo no procesa directamente la escritura tailandesa: opera sobre fonemas en IPA con tonos, y el front-end incluido en `frontend/` se encarga de la normalización y conversión del texto tailandés a esa representación fonética.

Los datos de entrenamiento citados en la model card incluyen los conjuntos `pythainlp/som_tts_dataset`, `CMKL/Porjai-Thai-voice-dataset-central` y `airesearch/thai-ser`. No se especifica el número total de tokens ni la composición detallada del dataset, ni si se emplearon técnicas de RLHF o DPO. La innovación destacable es la eficiencia: el modelo está diseñado para clonar una voz a partir de un clip de referencia de 5 a 10 segundos y sintetizar en tiempo real sobre CPU, con un pico de 2,1 GB de RAM y un RTF de 0,29 medido en un Ryzen 5 3600.

## Capacidades

- Síntesis de voz en tailandés a partir de texto, con conversión de texto a fonemas IPA con tonos mediante el front-end incluido.
- Clonación de voz a partir de un clip de referencia de 5 a 10 segundos de un solo hablante.
- Ejecución en tiempo real sobre CPU sin tarjeta gráfica (RTF 0,29 con voz cargada).
- Guardado de voces clonadas en formato `.safetensors` mediante `voices/voicepack.py` para carga rápida.
- Procesamiento por lotes de múltiples líneas en una misma sesión de Python, cargando el modelo una sola vez.
- División automática de texto en frases (máximo 160 caracteres) en `ct.py` para mitigar cortes prematuros en líneas largas.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso; es un modelo exclusivamente de texto a voz.

## Casos de uso

- Atención al cliente automatizada en tailandés: el modelo puede generar respuestas habladas con una voz consistente clonada de un locutor autorizado, ejecutándose en servidores sin GPU y con un consumo de RAM de unos 2,1 GB, lo que reduce costes de infraestructura frente a soluciones que requieren GPU.
- Audiolibros y contenido educativo: con un clip de referencia de 5 a 10 segundos de un narrador con consentimiento, se puede sintetizar texto largo dividido en frases de hasta 160 caracteres, manteniendo la voz del narrador en todo el contenido.
- Sistemas de accesibilidad para personas con discapacidad visual: integración en lectores de pantalla en tailandés que funcionen en dispositivos de gama baja o móviles (usando la versión de 6,6 M de parámetros, 13,3 MB a 16 bits).
- Locuciones para vídeo y publicidad: generación rápida de voces en off en tailandés con una voz de marca clonada, aprovechando la velocidad de síntesis (1,2 s para 4 s de audio) para iterar guiones.
- Prototipado de asistentes de voz en tailandés: el modelo permite a desarrolladores probar pipelines de voz a texto y texto a voz en local sin GPU, con carga del modelo en 6,5 s y ejecución en 2 hilos de CPU.
- Generación de avisos y notificaciones habladas: integración en sistemas de megafonía o aplicaciones de mensajería que conviertan texto en audio en tiempo real, con la advertencia de revisar la salida cuando cada palabra sea crítica por el riesgo de corte prematuro en líneas largas.
- Investigación en TTS tailandés: sirve como línea base reproducible y ligera para comparar técnicas de destilación y clonación de voz, dado que el autor publica métricas de error de lectura y similitud de voz frente a otros sistemas.

## Benchmarks y rendimiento

Los resultados publicados en la model card (fecha de pruebas: 2026-11-16) se basan en 1.000 clips de Common Voice Thai para el error de lectura y en muestras de voz cortas (3,4 s de media) de hablantes no vistos para la similitud de voz.

| Modelo | Error de lectura (%) | Similitud de voz | Notas |
|---|---|---|---|
| MrJMThaiTTS_CT | 4,9 | 0,37 | Clonación en CPU en tiempo real |
| MrJMThaiTTS_CT-7M | 4,0 y 4,4 (dos ejecuciones) | No disponible | Versión reducida, 6,6 M de parámetros |
| ThonburianTTS | 6,1 | 0,53 | Ejecutado en GPU |
| MrJMThaiTTS (versión previa) | 12,1 | No disponible | No disponible |
| Meta MMS-TTS Thai | 12,5 | No disponible | No disponible |
| Wayu-Paxa-TTS-Edge | 4,9 | No disponible | Voces fijas |
| Grabaciones humanas (referencia) | 2,8 | 0,64 | Juez con el mismo criterio |

No se probaron JaiTTS, Qwen3-TTS ni Kaitom Voice en esta evaluación; el paper de JaiTTS reporta errores de lectura de 1,9 % a 3,1 % en su propia muestra de Common Voice, con modelos más grandes que requieren GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU sin tarjeta gráfica.
- RAM: 2,1 GB de pico durante la síntesis, medido en un Ryzen 5 3600.
- CPU: 2 hilos son suficientes; 4 y 8 hilos no fueron más rápidos en las pruebas del autor.
- GPU recomendadas: ninguna; no se reportan requisitos de GPU. El modelo base Kyutai Pocket TTS está orientado a CPU.
- Cabe en hardware de consumo: sí, en cualquier CPU moderna con al menos 2 GB de RAM libre; la versión de 6,6 M de parámetros (13,3 MB a 16 bits) está pensada para móviles y máquinas pequeñas.
- Opciones de despliegue: el repositorio incluye `ct.py` y el motor `engine/engine.py` con la librería `pocket-tts`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS de este tipo.
- Latencia y throughput: aproximadamente 1,2 s para 4 s de habla (RTF 0,29) con la voz ya cargada; carga del modelo en 6,5 s; archivo del modelo de 424 MB. Estas cifras se midieron en el paso de entrenamiento 147.500; el modelo final tiene el mismo tamaño y forma.
- Almacenamiento: el repositorio ocupa 0,6 GB; el software circundante (PyTorch para CPU y el front-end) se estima en unos 1 GB, aunque no se midió.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Error de lectura (%) | Similitud de voz | Licencia | Hardware |
|---|---|---|---|---|---|---|
| MrJMThaiTTS_CT | 105,9 M | No disponible | 4,9 | 0,37 | CC BY-SA 4.0 | CPU |
| MrJMThaiTTS_CT-7M | 6,6 M | No disponible | 4,0-4,4 | No disponible | No disponible en la información | CPU / móvil |
| ThonburianTTS | No disponible | No disponible | 6,1 | 0,53 | No disponible en la información | GPU |
| Meta MMS-TTS Thai | No disponible | No disponible | 12,5 | No disponible | No disponible en la información | No disponible |
| Wayu-Paxa-TTS-Edge | No disponible | No disponible | 4,9 | No disponible | No disponible en la información | Voces fijas |
| JaiTTS | No disponible (modelos más grandes) | No disponible | 1,9-3,1 (según su paper) | No disponible | No disponible en la información | GPU |
| Qwen3-TTS | No disponible | No disponible | No probado en esta evaluación | No disponible | No disponible en la información | No disponible |
| Kaitom Voice | No disponible | No disponible | No probado en esta evaluación | No disponible | No disponible en la información | No disponible |

## Limitaciones y advertencias

- A veces se detiene antes del final de una línea larga: en una de cada cinco ejecuciones de una línea de 70 caracteres faltó la última frase. `ct.py` divide el texto en frases de hasta 160 caracteres para mitigar el problema, pero conviene revisar la salida cuando cada palabra sea crítica.
- La similitud de voz es más débil que la precisión de lectura, especialmente con clips de referencia de pocos segundos y de hablantes distintos a los del entrenamiento (0,37 frente a 0,53 de ThonburianTTS y 0,64 de grabaciones humanas).
- La salida varía ligeramente entre ejecuciones porque el modelo muestrea.
- Solo tailandés: las palabras en inglés dentro de texto tailandés se leen con acento tailandés.
- Licencia CC BY-SA 4.0 para los archivos del modelo, con obligación de compartir bajo la misma licencia las obras derivadas; el código de ejecución tiene todos los derechos reservados, lo que puede restringir su uso en productos comerciales.
- Acceso restringido: la descarga requiere aceptar unas reglas de uso que prohíben clonar voces sin consentimiento explícito y legal del hablante, usar la salida para engañar y cualquier uso ilegal, abusivo, acosador o invasivo de la privacidad.
- Riesgo de alucinación en el sentido de errores de pronunciación o de omisión de frases; no es un modelo de razonamiento, por lo que no se aplican riesgos de generación de contenido factual incorrecto más allá de la fidelidad de la lectura.
- No se han publicado datos sobre sesgos del modelo, ni sobre el número de tokens de entrenamiento, ni sobre el contexto máximo de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FireH2O/MrJMThaiTTS_CT
- Versión reducida: https://huggingface.co/FireH2O/MrJMThaiTTS_CT-7M
- Modelo base Kyutai Pocket TTS: https://huggingface.co/kyutai/pocket-tts
- Dataset `pythainlp/som_tts_dataset`: https://huggingface.co/datasets/pythainlp/som_tts_dataset
- Dataset `CMKL/Porjai-Thai-voice-dataset-central`: https://huggingface.co/datasets/CMKL/Porjai-Thai-voice-dataset-central
- Dataset `airesearch/thai-ser`: https://huggingface.co/datasets/airesearch/thai-ser
- Paper referenciado (arXiv 2604.27607): https://arxiv.org/abs/2604.27607
- Git LFS: https://git-lfs.com
