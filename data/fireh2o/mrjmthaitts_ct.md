# FireH2O/MrJMThaiTTS_CT

## Resumen

MrJMThaiTTS_CT es un modelo de síntesis de voz (text-to-speech) para tailandés desarrollado por FireH2O, un fine-tune del modelo Kyutai Pocket TTS. Su particularidad es que está diseñado para ejecutarse en tiempo real sobre CPU, sin necesidad de tarjeta gráfica, manteniendo capacidad de clonación de voz a partir de un clip de referencia corto. El modelo lee fonemas en IPA con tonos, no escritura tailandesa directamente; el front-end que convierte el texto a fonemas se incluye en el repositorio bajo `frontend/`.

Técnicamente es un modelo compacto: 105.930.434 parámetros totales, un checkpoint de 424 MB en `model.safetensors`, destilado durante 200.000 pasos desde un modelo profesor tailandés de 24 capas hasta una arquitectura de 6 capas. El repositorio completo ocupa 0,6 GB e incluye el código de inferencia (`ct.py`), el front-end de normalización de texto y un motor de síntesis (`engine/`).

Su relevancia radica en la combinación de tasas de error de lectura bajas (4,9 % sobre 1.000 clips de Common Voice Thai, según la model card) con un coste computacional muy reducido: 2,1 GB de RAM en pico, alrededor de 1,2 s para generar 4 s de audio (RTF 0,29) y carga del modelo en 6,5 s. Está pensado para despliegues en dispositivos sin GPU, incluidos móviles mediante su variante reducida de 6,6M parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer destilado de 6 capas (base: Kyutai Pocket TTS) |
| Parametros totales | 105.930.434 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit durante la carga (comportamiento por defecto de `ct.py`); 16-bit en la variante de 7M |
| Idiomas soportados | tailandés (th) |
| Licencia | CC BY-SA 4.0 (pesos); código de ejecución con todos los derechos reservados (`CODE_LICENSE`) |
| Formato de pesos | safetensors |
| Entrada | fonemas IPA con tonos (no texto tailandés directo) |
| Frecuencia de muestreo | no disponible |
| Tamano del checkpoint | 424 MB (`model.safetensors`) |
| Tamano del repositorio | 0,6 GB |
| Modelo base | kyutai/pocket-tts |
| Libreria | pocket-tts |
| Acceso | repositorio con gate (aceptación de reglas de uso) |

## Arquitectura y entrenamiento

El modelo es un fine-tune tailandés de Kyutai Pocket TTS, una arquitectura transformer compacta de 6 capas. Según la model card, se destiló durante 200.000 pasos desde un modelo profesor tailandés de 24 capas, lo que explica la reducción de tamaño manteniendo una precisión de lectura competitiva. El checkpoint final tiene el mismo tamaño y forma que el medido en el paso 147.500.

Los datos de entrenamiento provienen de tres conjuntos indicados en las etiquetas del repositorio: `pythainlp/som_tts_dataset`, `CMKL/Porjai-Thai-voice-dataset-central` y `airesearch/thai-ser`. No se detalla en la información disponible el número total de horas de audio, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. La innovación principal es la destilación agresiva (24 a 6 capas) orientada a inferencia en CPU en tiempo real, junto con un front-end de normalización de texto tailandés que genera fonemas IPA con marcas de tono.

## Capacidades

- Síntesis de voz en tailandés a partir de texto, con conversión interna de texto a fonemas IPA con tonos.
- Clonación de voz zero-shot a partir de un clip de referencia de 5 a 10 segundos de habla limpia de un solo hablante.
- Ejecución en tiempo real sobre CPU sin GPU (RTF 0,29 con voz precargada).
- Guardado de voces clonadas como voicepacks (`.safetensors`) para carga rápida posterior.
- Procesamiento por lotes de múltiples líneas con una sola carga del modelo en memoria.
- División automática de texto en frases de hasta 160 caracteres para mitigar cortes prematuros.
- Pronunciación de palabras en inglés dentro de texto tailandés con acento tailandés.
- No soporta tool calling, function calling, razonamiento multi-paso ni visión; es exclusivamente un modelo TTS.

## Casos de uso

- Lectura de contenidos en aplicaciones móviles: la variante de 7M (13,3 MB a 16 bits) y el modelo completo permiten síntesis local en dispositivos sin conexión, útil para lectores de noticias o accesibilidad.
- Asistentes de voz embebidos: con 2,1 GB de RAM en pico y 2 hilos de CPU suficientes, se puede integrar en sistemas de atención telefónica o kioscos sin infraestructura GPU.
- Generación de audiolibros y pódcast en tailandés: la clonación de voz permite mantener una voz consistente a lo largo de capítulos largos dividiendo el texto en frases.
- Doblaje y localización de contenido: a partir de un clip de referencia del hablante original se puede generar una pista de voz sintética en tailandés para vídeos o cursos.
- Pruebas de accesibilidad y prototipado de interfaces de voz: el bajo coste de carga (6,5 s) y la inferencia rápida facilitan iterar sobre guiones y voces en entornos de desarrollo sin GPU.
- Investigación en TTS de bajos recursos: sirve como línea base reproducible para comparar técnicas de destilación o front-ends fonéticos en tailandés.
- Generación de avisos y mensajes dinámicos: precios, nombres y cifras se normalizan en el front-end (`ราคา 1,250 บาท` como ejemplo de la model card), adecuado para sistemas de megafonía o notificaciones automatizadas.

## Benchmarks y rendimiento

Datos publicados en la model card (16 de noviembre de 2026), medidos como error de lectura sobre 1.000 clips de Common Voice Thai:

| Modelo | Error de lectura (%) | Similitud de voz | Notas |
|---|---|---|---|
| MrJMThaiTTS_CT | 4,9 | 0,37 | CPU en tiempo real |
| MrJMThaiTTS_CT-7M | 4,0 / 4,4 (dos ejecuciones) | no disponible | Versión reducida |
| Wayu-Paxa-TTS-Edge | 4,9 | no disponible | Voces fijas |
| ThonburianTTS | 6,1 | 0,53 | Ejecutado en GPU |
| MrJMThaiTTS (anterior) | 12,1 | no disponible | — |
| Meta MMS-TTS Thai | 12,5 | no disponible | — |
| Grabaciones humanas | 2,8 | 0,64 | Referencia con el mismo juez |

El paper de JaiTTS reporta errores de lectura de 1,9 % a 3,1 % sobre su propia selección de clips de Common Voice, con modelos de mayor tamaño que requieren GPU. JaiTTS, Qwen3-TTS y Kaitom Voice no fueron evaluados en esta prueba.

Rendimiento medido en un Ryzen 5 3600 sin GPU:

| Metrica | Valor |
|---|---|
| RTF (con voz cargada) | 0,29 (1,2 s para 4 s de audio) |
| RAM en pico | 2,1 GB |
| Hilos de CPU | 2 suficientes; 4 y 8 no mejoran |
| Tiempo de carga | 6,5 s |
| GPU | no necesaria |

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para CPU. En GPU no se han publicado mediciones.
- RAM: 2,1 GB en pico durante la síntesis.
- CPU: 2 hilos suficientes; medido en Ryzen 5 3600. No se probaron otras CPU.
- GPU recomendadas: ninguna necesaria. ThonburianTTS, el competidor con mejor similitud de voz, sí requiere GPU.
- Consumer GPU: irrelevante para este modelo; su ventaja es funcionar sin GPU.
- Despliegue: script `ct.py` incluido, motor `engine/` y front-end `frontend/`. Requiere Python 3.10 o superior y PyTorch en build CPU (`pip install torch --index-url https://download.pytorch.org/whl/cpu`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF 0,29 con voz precargada; carga inicial de 6,5 s. El espacio en disco estimado para el software circundante (PyTorch CPU y front-end) es de aproximadamente 1 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Error de lectura | Similitud de voz | Licencia | Hardware |
|---|---|---|---|---|---|---|
| MrJMThaiTTS_CT | 105,9M | no disponible | 4,9 % | 0,37 | CC BY-SA 4.0 | CPU |
| MrJMThaiTTS_CT-7M | 6,6M | no disponible | 4,0–4,4 % | no disponible | CC BY-SA 4.0 | CPU / movil |
| ThonburianTTS | no disponible | no disponible | 6,1 % | 0,53 | no disponible | GPU |
| Wayu-Paxa-TTS-Edge | no disponible | no disponible | 4,9 % | no disponible | no disponible | no disponible (voces fijas) |
| Meta MMS-TTS Thai | no disponible | no disponible | 12,5 % | no disponible | no disponible | no disponible |
| JaiTTS (paper) | mayor que CT | no disponible | 1,9–3,1 % | no disponible | no disponible | GPU |

## Limitaciones y advertencias

- A veces se detiene antes del final de una línea larga: en una de cada cinco ejecuciones de una línea de 70 caracteres faltó la última frase. `ct.py` divide el texto en frases de hasta 160 caracteres, pero conviene verificar la salida cuando cada palabra importe.
- La similitud de voz es notablemente inferior a la precisión de lectura (0,37 frente a 0,53 de ThonburianTTS y 0,64 de grabaciones humanas), sobre todo con clips de referencia de pocos segundos de hablantes no vistos en entrenamiento.
- La salida varía ligeramente entre ejecuciones porque el modelo muestrea.
- Solo tailandés; las palabras en inglés se pronuncian con acento tailandés.
- Licencia CC BY-SA 4.0 para los pesos: obliga a compartir bajo la misma licencia las obras derivadas y exige atribución. El código de ejecución tiene todos los derechos reservados, lo que puede limitar su uso comercial sin permiso del autor.
- El repositorio tiene un gate de acceso: es necesario aceptar reglas de uso que prohíben clonar voces sin consentimiento explícito, usar la salida para engañar o para fines ilegales, abusivos o que invadan la privacidad.
- Riesgo de alucinación acústica: no se documenta explícitamente, pero como modelo generativo muestreado puede producir pronunciaciones erróneas en texto no visto, especialmente con números, siglas o préstamos.
- Sesgos: no se han publicado análisis de sesgo por género, edad o dialecto. El rendimiento puede degradarse con acentos regionales o voces alejadas de los hablantes de entrenamiento.
- Solo se probó en una CPU (Ryzen 5 3600); el rendimiento en otros procesadores, especialmente móviles, no está medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FireH2O/MrJMThaiTTS_CT
- Versión reducida: https://huggingface.co/FireH2O/MrJMThaiTTS_CT-7M
- Modelo base Kyutai Pocket TTS: https://huggingface.co/kyutai/pocket-tts
- Dataset `pythainlp/som_tts_dataset`: https://huggingface.co/datasets/pythainlp/som_tts_dataset
- Dataset `CMKL/Porjai-Thai-voice-dataset-central`: https://huggingface.co/datasets/CMKL/Porjai-Thai-voice-dataset-central
- Dataset `airesearch/thai-ser`: https://huggingface.co/datasets/airesearch/thai-ser
- Paper referenciado (arXiv 2604.27607): https://arxiv.org/abs/2604.27607
- Git LFS: https://git-lfs.com
