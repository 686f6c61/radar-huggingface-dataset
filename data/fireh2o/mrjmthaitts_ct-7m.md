# FireH2O/MrJMThaiTTS_CT-7M

## Resumen

MrJMThaiTTS_CT-7M es un modelo de texto a voz (TTS) en tailandés desarrollado por FireH2O, derivado de kyutai/pocket-tts mediante ajuste fino sobre corpus tailandeses. Con 6,6 millones de parámetros y un fichero de pesos de 13,3 MB en 16 bits, es uno de los modelos TTS abiertos en tailandés de menor tamaño: el autor lo sitúa como el segundo más pequeño encontrado, por detrás de MakHamTTS de PyThaiNLP (7,9 M).

El modelo no lee escritura tailandesa directamente: consume fonemas en IPA con tonos que genera un front-end incluido en el repositorio (`frontend/`), y sintetiza voz imitando un clip de referencia corto (voice cloning). Su principal atractivo es la eficiencia: el repositorio ocupa 0,2 GB y el modelo puede ejecutarse íntegramente en navegador con WebAssembly, sin servidor ni GPU, con una velocidad 1,35× tiempo real en un Raspberry Pi 4 (un núcleo) y 7,9× en un PC.

La relevancia actual reside en que demuestra que un TTS tailandés de calidad competitiva en tasa de error de lectura (4,0 %-4,4 % CER en Common Voice Thai) cabe en dispositivos de consumo y en la web, a costa de una similitud de voz baja (0,38) cuando la referencia es corta (3,4 s de media).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en kyutai/pocket-tts (arquitectura de texto a voz de Kyutai; detalles internos no disponibles) |
| Parametros totales | 6,6 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; no se documenta ventana de contexto) |
| Tipos de cuantizacion | No disponible (se distribuye en 16 bits; el autor menciona comparación con un fichero de 8 bits de MakHamTTS) |
| Idiomas soportados | Tailandes (th) |
| Licencia | CC BY-SA 4.0 para pesos del modelo; código de ejecución con todos los derechos reservados (CODE_LICENSE) |
| Formato de pesos | safetensors (biblioteca `pocket-tts`) |
| Tamano del repo | 0,2 GB |
| Entrada | Fonemas IPA con tonos (generados por front-end tailandés incluido) |
| Variante adicional | `15m/` con 15,1 M parametros |

## Arquitectura y entrenamiento

MrJMThaiTTS_CT-7M es un ajuste fino de kyutai/pocket-tts. El autor indica que está fabricado con la misma receta de Kyutai para modelos Pocket TTS pequeños, destilado a partir del modelo principal MrJMThaiTTS_CT (alrededor de 100 M de parámetros). No se especifican en la model card el número de tokens de entrenamiento, la arquitectura interna (tipo de decodificador, representaciones latentes o códecs) ni si hubo etapas de RLHF o DPO.

Los conjuntos de datos declarados en los metadatos son `pythainlp/som_tts_dataset`, `CMKL/Porjai-Thai-voice-dataset-central` y `airesearch/thai-ser`. El modelo requiere un clip de referencia para fijar la voz de salida, y el repositorio incluye `voices/som_ref.wav` y `samples/som.wav` como muestra. Existe un front-end que convierte texto tailandés en fonemas IPA con tonos y el script `ct.py` que encadena todo el proceso.

## Capacidades

- Generación de audio de voz en tailandés a partir de texto (mediante fonemas IPA con tonos).
- Clonación de voz a partir de un clip de referencia corto (voice cloning).
- Ejecución en dispositivo (on-device) y en navegador mediante WebAssembly (4,4 MB de motor WASM).
- Procesamiento de texto tailandés mediante el front-end incluido en `frontend/`.
- Síntesis rápida: 1,35× tiempo real en Raspberry Pi 4 (un hilo) y 7,9× en un PC.
- Etiquetas de la model card: `pocket-tts-thai`, `kyutai-pocket-tts`, `thai`, `voice-cloning`, `on-device`, `text-to-speech`, `th`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada de interlocutor: es exclusivamente un modelo TTS.
- No se documenta modo de "thinking" ni capacidades multilingües fuera del tailandés.

## Casos de uso

- Lectura automatizada de noticias o artículos en tailandés: el front-end convierte el texto a fonemas y el modelo sintetiza voz con una tasa de error de lectura del 4,0 %-4,4 % CER, suficiente para aplicaciones de accesibilidad.
- Aplicaciones web offline de accesibilidad para personas con discapacidad visual: el modelo (13,3 MB) más el motor WASM (4,4 MB) pueden cargarse en el navegador sin servidor ni GPU, lo que permite lectores de pantalla en tailandés sin conexión.
- Asistentes de voz embebidos en dispositivos ARM (por ejemplo, Raspberry Pi 4): con 1,35× tiempo real en un núcleo, puede generar respuestas habladas en dispositivos con recursos limitados.
- Prototipado rápido de interfaces conversacionales: al ejecutarse en el cliente, se reduce la latencia de red y no se envía texto a servidores externos, útil en pruebas de UX.
- Clonación de voz autorizada para locuciones personalizadas: con un clip de referencia limpio y largo (el autor reporta similitud 0,94 en una prueba de 64 líneas), puede generar grabaciones con una voz concreta siempre que exista consentimiento explícito y lícito.
- Integración en pipelines de generación de contenido en tailandés (subtítulos, audiolibros, avisos) en entornos con poca capacidad de cómputo, aprovechando su pequeño tamaño de pesos.

## Benchmarks y rendimiento

Evaluación sobre 1.000 clips del split de test de Common Voice Scripted Speech 27.0 Thai (1-15 s, DNSMOS Pro > 3,9, 478 hablantes). El error de lectura es el CER de `typhoon-ai/typhoon-whisper-large-v3` sobre la salida; la similitud de voz es la similitud coseno de embeddings WavLM-Large entre la salida y el clip de referencia.

| Modelo | Tamano | Error de lectura | Capped | Similitud de voz |
|---|---|---|---|---|
| Grabaciones humanas | - | 2,8 % | - | 0,64 |
| MrJMThaiTTS_CT-7M (este modelo, 2 ejecuciones) | 6,6 M | 4,0 % / 4,4 % | 3,9 % / 4,4 % | 0,38 / 0,38 |
| MakHamTTS (Paradee, 8 bits) | 7,9 M | 3,7 % | 3,4 % | voz fija |
| MrJMThaiTTS_CT-7M, `15m/` | 15,1 M | 6,7 % | 5,3 % | 0,39 |
| MrJMThaiTTS_CT (modelo principal) | ~100 M | 4,9 % | 4,9 % | 0,37 |
| Wayu-Paxa-TTS-Edge | 82 M | 4,9 % | 4,7 % | voces fijas |
| ThonburianTTS (32 pasos, GPU) | basado en F5-TTS | 6,1 % | 6,0 % | 0,53 |
| MrJMThaiTTS | ~82 M | 12,1 % | 5,5 % | voz fija |
| Meta MMS-TTS Thai | 36,3 M | 12,5 % | 12,2 % | voz fija |

Notas del autor: el error de lectura es la media por clip; "capped" limita cada clip a un máximo de 100 % porque en clips muy cortos el evaluador genera frases inventadas. El modelo de 7 M tiene dos ejecuciones (difieren 0,4 puntos); el resto, una. En métrica "pooled" (caracteres totales), el 7 M obtiene 4,0 % y 4,3 %.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 6,6 M de parámetros y 13,3 MB en 16 bits, el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU. Ejecutable en CPU; el autor lo probó en Raspberry Pi 4 (ARM, núcleos de 2015) con 1,35× tiempo real en un hilo y en PC con 7,9×.
- Cabe en GPU consumer: sí, en cualquier GPU (incluso integradas), dado su tamaño mínimo.
- Opciones de despliegue: biblioteca `pocket-tts`, ejecución en navegador vía WebAssembly (4,4 MB de motor), script `ct.py` para la cadena completa; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 1,35× tiempo real en Raspberry Pi 4 (un hilo) y 7,9× en PC; no medido en teléfono móvil.

## Comparativa con modelos similares

| Modelo | Parametros | Error de lectura (CV Thai) | Similitud de voz | Licencia / disponibilidad |
|---|---|---|---|---|
| MrJMThaiTTS_CT-7M | 6,6 M | 4,0 % / 4,4 % | 0,38 | CC BY-SA 4.0, HF con acceso condicionado |
| MakHamTTS (PyThaiNLP) | 7,9 M | 3,7 % | voz fija | no disponible en la información |
| Wayu-Paxa-TTS-Edge | 82 M | 4,9 % | voces fijas | no disponible en la información |
| Meta MMS-TTS Thai | 36,3 M | 12,5 % | voz fija | no disponible en la información |
| ThonburianTTS | basado en F5-TTS | 6,1 % | 0,53 | no disponible en la información |

El modelo de 7 M iguala o supera en precisión de lectura a modelos 12-15 veces mayores (Wayu-Paxa-TTS-Edge y el modelo principal de ~100 M) y supera ampliamente a MMS-TTS Thai, pero su similitud de voz con referencias cortas (0,38) queda por detrás de ThonburianTTS (0,53) y de las grabaciones humanas (0,64). MakHamTTS obtiene mejor error de lectura (3,7 %) y un fichero de 8 bits más pequeño (8,5 MB frente a 13,3 MB), pero ofrece una voz fija sin clonación.

## Limitaciones y advertencias

- Similitud de voz baja con referencias cortas (0,38 con clips de 3,4 s de media); mejora con clips largos y limpios (0,94 en la prueba de 64 líneas).
- Riesgo de alucinación en el evaluador en clips muy cortos (el autor menciona casos en que el juez genera frases inventadas), lo que puede inflar métricas; el modelo en sí no es un modelo de lenguaje.
- Solo soporta tailandés; no hay capacidades multilingües documentadas.
- Requiere un front-end específico para convertir texto tailandés en fonemas IPA con tonos; no consume escritura tailandesa directamente.
- Licencia CC BY-SA 4.0 para los pesos (obliga a compartir derivados con la misma licencia); el código de ejecución tiene todos los derechos reservados (CODE_LICENSE), lo que puede limitar su uso comercial en producción.
- Acceso condicionado en Hugging Face: el descargador debe aceptar reglas de uso que prohíben clonar voces sin consentimiento explícito y lícito, engañar o suplantar a personas, y cualquier uso ilegal o abusivo.
- No medido en teléfonos móviles; el rendimiento en navegador se validó en Chromium sobre Raspberry Pi 4 y PC.
- No se documentan sesgos específicos del modelo; al estar entrenado sobre corpus tailandeses, puede heredar sesgos de esos datasets.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FireH2O/MrJMThaiTTS_CT-7M
- Demo web (Space): https://huggingface.co/spaces/FireH2O/MrJMThaiTTS_CT-7M-web
- Modelo principal MrJMThaiTTS_CT: https://huggingface.co/FireH2O/MrJMThaiTTS_CT
- MakHamTTS (PyThaiNLP): https://huggingface.co/pythainlp/MakHamTTS
- Wayu-Paxa-TTS-Edge: https://huggingface.co/wayu-ai/wayu-paxa-tts-edge
- MrJMThaiTTS: https://huggingface.co/FireH2O/MrJMThaiTTS
- Meta MMS-TTS Thai: https://huggingface.co/facebook/mms-tts-tha
- Paper JaiTTS (arXiv 2604.27607): https://arxiv.org/abs/2604.27607
- Modelo base kyutai/pocket-tts: https://huggingface.co/kyutai/pocket-tts
