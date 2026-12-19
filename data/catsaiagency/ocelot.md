# catsaiagency/Ocelot

## Resumen

Ocelot es un kit de síntesis de voz (text-to-speech) desarrollado por CatsAI Agency, destilado a partir del modelo de síntesis de voz Qwen3-TTS (Apache 2.0). El modelo convierte texto en audio WAV a 24 kHz en 20 idiomas distintos, ofreciendo cuatro voces diferenciadas (`woman`, `man`, `deep` y `breathy`), todas capaces de hablar los 20 idiomas.

Su principal atractivo es la eficiencia: con tan solo 20,9 millones de parámetros por voz (84 MB) más 13,5 millones para el vocoder Vocos (54 MB), el sistema es lo suficientemente pequeño para ejecutarse en una CPU convencional sin GPU, con un factor de tiempo real de aproximadamente 0,05 usando 4 hilos (un segundo de audio se genera en unos 0,05 segundos). Esto lo posiciona como una alternativa práctica para despliegues en entornos con recursos limitados o para aplicaciones embebidas donde no se dispone de aceleración por hardware.

La arquitectura combina Matcha-TTS (texto a espectrograma mel mediante flow matching) con Vocos (espectrograma mel a forma de onda), un enfoque que prioriza la ligereza y la velocidad de inferencia frente a la calidad de un modelo de mayor tamaño. El repositorio incluye el código de inferencia, un servidor HTTP opcional y ejemplos de audio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (texto a mel-espectrograma, flow matching) + Vocos (mel-espectrograma a forma de onda) |
| Parámetros totales | 20,9 M por voz + 13,5 M para el vocoder compartido |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (sin límite fijo de texto; el texto se divide en frases y cada una se sintetiza por separado) |
| Tipos de cuantización | No cuantizado; float32 en PyTorch |
| Idiomas soportados | 20: croata (hr), japonés (ja), inglés (en), chino mandarín (zh), coreano (ko), alemán (de), francés (fr), español (es), italiano (it), portugués (pt), neerlandés (nl), polaco (pl), checo (cs), ruso (ru), sueco (sv), turco (tr), indonesio (id), vietnamita (vi), hindi (hi), húngaro (hu) |
| Licencia | CatsAI Model License (gratuita para probar; pago por máquina para uso productivo real) |
| Formato de pesos | Checkpoints PyTorch (.ckpt), float32 |

## Arquitectura y entrenamiento

Ocelot emplea una arquitectura en dos etapas típica de los sistemas TTS modernos basados en flow matching. La primera etapa es un modelo acústico Matcha-TTS (una versión recortada) que transforma texto en espectrogramas mel mediante flow matching condicional. La segunda etapa es un vocoder Vocos (también recortado) que convierte el espectrograma mel en forma de onda de audio a 24 kHz en mono. El front-end de texto convierte la entrada en fonemas: 17 idiomas usan espeak-ng (a través del paquete `espeakng-loader`, entrenado con espeak-ng 1.52), el japonés usa `pyopenjtalk` y el inglés usa `g2p_en`; el croata no requiere paquetes adicionales.

El modelo fue destilado a partir de Qwen3-TTS, un sistema de síntesis de voz de mayor tamaño publicado bajo licencia Apache 2.0. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal es la destilación agresiva que reduce el modelo a 20,9 M de parámetros por voz manteniendo una tasa de error de caracteres baja (0,8 % para la voz `woman` según transcripción con Whisper large-v3 sobre 20 frases de prueba).

## Capacidades

- Síntesis de voz (text-to-speech) en 20 idiomas con cuatro voces diferenciadas (`woman`, `man`, `deep`, `breathy`), cada una capaz de hablar todos los idiomas.
- Generación de audio WAV a 24 kHz en mono.
- Procesamiento de texto de longitud arbitraria: el texto se divide en frases y cada frase se sintetiza de forma independiente, sin límite fijo de longitud.
- Ejecución en CPU sin GPU, con un factor de tiempo real de aproximadamente 0,05 con 4 hilos (Core i7-11800H) y 0,09 con 1 hilo.
- Servidor HTTP opcional (`server.py`) que mantiene los modelos cargados para recibir texto y devolver WAV.
- Interfaz de línea de comandos (`ocelot.py`) y función `synthesize()` para integración programática.
- Soporte de front-end multilingüe: espeak-ng para 17 idiomas, `pyopenjtalk` para japonés y `g2p_en` para inglés.
- No dispone de capacidades de razonamiento, generación de código, visión, tool calling ni agentes; es exclusivamente un modelo de síntesis de voz.

## Casos de uso

- Atención al cliente automatizada: el modelo puede generar respuestas de voz en tiempo real en 20 idiomas, ejecutándose en servidores sin GPU, lo que reduce costes de infraestructura para sistemas de IVR o asistentes telefónicos.
- Lectura de contenidos en aplicaciones móviles o embebidas: con 700 MB de RAM y ejecución en CPU, Ocelot puede integrarse en dispositivos con recursos limitados para leer noticias, correos o notificaciones en voz alta.
- Generación de audiolibros y pódcast: la capacidad de procesar texto de longitud arbitraria dividiendo en frases permite sintetizar documentos largos con las cuatro voces disponibles, seleccionando el timbre adecuado por sección.
- Accesibilidad y lectores de pantalla: el bajo consumo de recursos y la velocidad (0,05 RTF) lo hacen adecuado para lectores de pantalla en tiempo real en sistemas operativos o aplicaciones de escritorio.
- Localización de contenido multimedia: con 20 idiomas soportados y cuatro voces, se pueden generar pistas de audio localizadas para vídeos, tutoriales o material formativo sin necesidad de estudios de grabación.
- Prototipado rápido de interfaces de voz: el servidor HTTP opcional y la función `synthesize()` permiten integrar TTS en prototipos de asistentes o chatbots en cuestión de minutos, sin depender de APIs externas de pago.
- Sistemas de anuncios y megafonía: para entornos como transporte público, aeropuertos o comercios, el modelo puede generar anuncios pregrabados en múltiples idiomas con una huella de memoria mínima.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Tasa de error de caracteres (Whisper large-v3, 20 frases, una por idioma) — voz `woman` | 0,8 % (14 de 20 idiomas sin errores) |
| Tasa de error de caracteres — voz `man` | 1,4 % (12 de 20 idiomas sin errores) |
| Tasa de error de caracteres — voz `deep` | 1,7 % (12 de 20 idiomas sin errores) |
| Tasa de error de caracteres — voz `breathy` | 1,7 % (10 de 20 idiomas sin errores) |
| Factor de tiempo real (CPU Core i7-11800H, 4 hilos) | ~0,05 |
| Factor de tiempo real (CPU Core i7-11800H, 1 hilo) | ~0,09 |
| Memoria RAM (una voz cargada) | ~700 MB |

No se han publicado resultados de benchmarks adicionales (como MOS, MCD u otras métricas estándar de TTS) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU. En caso de usar GPU, el consumo sería mínimo (menos de 1 GB), pero no se proporcionan datos específicos.
- GPU recomendadas: no se especifican; el modelo no requiere GPU.
- Cabe en CPU convencional: sí, con aproximadamente 700 MB de RAM con una voz cargada. Medido en un Core i7-11800H.
- Opciones de despliegue: ejecución directa con Python (`ocelot.py`), servidor HTTP incluido (`server.py`), integración programática mediante `synthesize()`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS de este tipo).
- Latencia y throughput: factor de tiempo real de ~0,05 con 4 hilos (1 segundo de audio en ~0,05 s); ~0,09 con 1 hilo. Los tiempos de carga del modelo están incluidos en las mediciones de ejemplo (por ejemplo, 2,3 s de audio en 0,4 s incluyendo carga para japonés; 5,6 s de audio en 2,5 s incluyendo carga para inglés).

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Ejecución en CPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ocelot (CatsAI) | 20,9 M por voz + 13,5 M vocoder | 20 | Sí (~0,05 RTF) | CatsAI Model License (pago por máquina para uso productivo) | Hugging Face |
| Qwen3-TTS (modelo base) | No disponible | No disponible | No disponible | Apache 2.0 | GitHub |
| Matcha-TTS (original) | No disponible | No disponible | No disponible | No disponible | No disponible |
| Vocos (original) | No disponible | No aplica (vocoder) | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría (TTS ligero multilingüe). El único modelo comparable mencionado es Qwen3-TTS, del cual Ocelot es una destilación, pero no se proporcionan sus especificaciones detalladas.

## Limitaciones y advertencias

- Licencia restrictiva: la CatsAI Model License permite probar el modelo gratuitamente, pero exige pago por máquina para uso productivo real. Es necesario revisar los términos exactos en `MODEL-LICENSE.md` antes de desplegarlo comercialmente.
- Calidad variable según la voz: las tasas de error de caracteres oscilan entre 0,8 % (`woman`) y 1,7 % (`deep` y `breathy`), lo que indica diferencias de calidad entre voces.
- Evaluación limitada: los datos de calidad provienen de una única frase de prueba por idioma (20 frases en total) transcritas con Whisper large-v3, lo que no constituye una evaluación exhaustiva.
- Dependencias del front-end: el japonés requiere `pyopenjtalk` (compilación con CMake y compilador C/C++), y el inglés requiere `g2p_en` con descarga de diccionario en la primera llamada. Diferencias en la versión de espeak-ng (1.50 frente a 1.52) pueden producir fonemas ligeramente distintos en algunos idiomas (observado en zh, es y ru).
- Sin cuantización: los pesos están en float32 y no se ofrecen versiones cuantizadas, lo que limita la reducción adicional de memoria.
- Sin límite de contexto fijo, pero la síntesis se realiza frase a frase, lo que puede introducir discontinuidades prosódicas entre frases en textos largos.
- No se especifican sesgos conocidos, riesgos de alucinación (no aplica en el mismo sentido que en modelos de lenguaje) ni limitaciones de idioma más allá de las dependencias del front-end.
- El modelo es exclusivamente TTS; no debe esperarse ninguna capacidad de comprensión, razonamiento o generación de texto.

## Enlaces

- Hugging Face: https://huggingface.co/catsaiagency/Ocelot
- Sitio web del autor: https://catsai.agency/en/ocelot
- Licencia del modelo: https://huggingface.co/catsaiagency/Ocelot/blob/main/MODEL-LICENSE.md
- Repositorio Qwen3-TTS (modelo base): https://github.com/QwenLM/Qwen3-TTS
