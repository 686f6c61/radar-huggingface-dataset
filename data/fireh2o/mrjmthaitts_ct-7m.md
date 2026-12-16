# FireH2O/MrJMThaiTTS_CT-7M

## Resumen

MrJMThaiTTS_CT-7M es un modelo de síntesis de voz (text-to-speech) en tailandés desarrollado por FireH2O, derivado mediante ajuste fino (fine-tuning) del modelo base kyutai/pocket-tts de Kyutai. Se trata de la versión reducida del modelo MrJMThaiTTS_CT y está diseñado específicamente para ejecutarse en dispositivo (on-device), incluyendo navegadores web mediante WebAssembly, sin necesidad de servidor ni GPU.

El modelo no procesa directamente texto tailandés, sino fonemas en IPA con tonos. El autor incluye en el repositorio el front-end de texto tailandés necesario (carpeta `frontend/`) y un script `ct.py` que ejecuta la cadena completa. Con 6,6 millones de parámetros y un fichero de 13,3 MB a 16 bits, el autor lo presenta como el modelo TTS tailandés abierto más pequeño que han encontrado, con capacidad de clonación de voz a partir de un clip de referencia.

Su relevancia radica en la combinación de tamaño mínimo, capacidad de clonación de voz y ejecución en navegador: en Chromium sobre una Raspberry Pi 4 habla 1,35 veces más rápido que tiempo real en un solo hilo, y en un PC alcanza 7,9 veces tiempo real. Además, en el examen Common Voice Thai del autor obtiene el menor error de lectura entre los siete modelos comparados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de kyutai/pocket-tts (arquitectura exacta no disponible en la información proporcionada) |
| Parametros totales | 6,6 M (fichero de 13,3 MB a 16 bits) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor menciona ejecución a precisión completa y que el modelo principal usa int8 por defecto) |
| Idiomas soportados | Tailandés (th) |
| Licencia | CC BY-SA 4.0 (ficheros del modelo); código de ejecución con todos los derechos reservados (CODE_LICENSE) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye a partir de kyutai/pocket-tts mediante el recetario de Kyutai para modelos Pocket TTS pequeños, usando el mismo "profesor" tailandés que el modelo principal MrJMThaiTTS_CT. El modelo opera sobre fonemas IPA con tonos en lugar de sobre escritura tailandesa; el front-end que genera esos fonemas se distribuye aparte en la carpeta `frontend/` del repositorio.

Los conjuntos de datos declarados en la model card son pythainlp/som_tts_dataset, CMKL/Porjai-Thai-voice-dataset-central y airesearch/thai-ser. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo soporta clonación de voz a partir de un clip de referencia corto, y el autor indica que la similitud de voz mejora con clips más largos y limpios (0,94 en una prueba de 64 líneas frente a 0,38 en clips cortos de 3,4 s de media).

## Capacidades

- Síntesis de voz en tailandés a partir de texto (mediante el front-end de fonemas incluido).
- Clonación de voz: reproduce la voz de un clip de referencia corto.
- Ejecución en dispositivo (on-device), incluyendo navegador web vía WebAssembly (13,3 MB de modelo + 4,4 MB de motor WASM).
- Ejecución sin GPU ni servidor; funciona en CPU ARM (Raspberry Pi 4) y en PC.
- No se menciona soporte de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.
- Capacidad multilingüe limitada al tailandés.

## Casos de uso

- Lectura de texto en aplicaciones web sin servidor: el modelo y su motor WebAssembly (17,7 MB en total) permiten convertir texto tailandés en voz directamente en el navegador, sin backend ni GPU, útil para accesibilidad o lectura de contenidos en dispositivos de bajos recursos.
- Asistentes de voz embebidos en dispositivos IoT o placas ARM: en una Raspberry Pi 4 habla 1,35 veces más rápido que tiempo real en un solo hilo, lo que permite integrarlo en dispositivos con CPU de gama baja.
- Clonación de voz para doblaje o audiolibros en tailandés: a partir de un clip de referencia limpio y largo, el modelo reproduce la voz del hablante (similitud 0,94 en la prueba de 64 líneas del autor), adecuado para generar narraciones con una voz consistente.
- Prototipado rápido de interfaces de voz en tailandés: al ser un fichero de 13,3 MB con script de ejecución incluido (`ct.py`), permite iterar localmente sin infraestructura de GPU.
- Evaluación e investigación en TTS de bajo coste: sirve como línea base mínima (6,6 M de parámetros) para comparar calidad de lectura y similitud de voz frente a modelos de 36–100 M.
- Generación de avisos o locuciones dinámicas en aplicaciones móviles o de escritorio: el tamaño reducido facilita empaquetarlo dentro de la aplicación sin depender de servicios en la nube (el autor indica que aún no se ha medido en teléfono).

## Benchmarks y rendimiento

El autor publica resultados del examen Common Voice Thai: 1.000 clips del split de test de Common Voice Scripted Speech 27.0 Thai, de 1 a 15 s, con DNSMOS Pro superior a 3,9 y 478 hablantes. El error de lectura es el CER de `typhoon-ai/typhoon-whisper-large-v3` sobre la salida; la similitud de voz es la similitud coseno de embeddings de hablante WavLM-Large.

| Modelo | Tamano | Error de lectura | Capped | Similitud de voz |
|---|---|---|---|---|
| Grabaciones humanas | - | 2,8 % | - | 0,64 |
| MrJMThaiTTS_CT-7M (este modelo, 2 ejecuciones) | 6,6 M | 4,0 % / 4,4 % | 3,9 % / 4,4 % | 0,38 / 0,38 |
| MrJMThaiTTS_CT-7M, `15m/` | 15,1 M | 6,7 % | 5,3 % | 0,39 |
| MrJMThaiTTS_CT (modelo principal) | ~100 M | 4,9 % | 4,9 % | 0,37 |
| Wayu-Paxa-TTS-Edge | 82 M | 4,9 % | 4,7 % | voces fijas |
| ThonburianTTS (32 pasos, GPU) | basado en F5-TTS | 6,1 % | 6,0 % | 0,53 |
| MrJMThaiTTS | ~82 M | 12,1 % | 5,5 % | voz fija |
| Meta MMS-TTS Thai | 36,3 M | 12,5 % | 12,2 % | voz fija |

Notas del autor: "Capped" cuenta cada clip como máximo al 100 % para evitar que clips muy cortos inflen la media; el 7M se ejecutó dos veces y el resto una; el 7M y el 15M a precisión completa y el modelo principal a int8; Wayu usó una voz fija (`f_young_clear`, semilla 0). Agregado por caracteres ("pooled"), el 7M obtiene 4,0 % y 4,3 %, el modelo principal 4,6 % y Wayu-Paxa-TTS-Edge 4,3 %. El autor advierte que la ventaja sobre los modelos de 82–100 M es inferior a un punto, por lo que debe leerse como "lee al menos con la misma precisión que modelos 12 a 15 veces mayores"; la ventaja sobre MMS-TTS Thai es amplia.

Rendimiento en navegador: en Chromium sobre Raspberry Pi 4, 1,35 veces más rápido que tiempo real en un solo hilo; en PC, 7,9 veces, con la misma calidad que fuera del navegador. No medido en teléfono.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el fichero del modelo ocupa 13,3 MB a 16 bits y el motor WebAssembly 4,4 MB.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU (on-device).
- Cabe en cualquier dispositivo con CPU: probado en Raspberry Pi 4 (núcleos ARM de 2015) y en PC.
- Opciones de despliegue: navegador web vía WebAssembly (demo en Hugging Face Spaces del autor), script `ct.py` con la librería `pocket-tts`, y el front-end de fonemas incluido en `frontend/`.
- Latencia y throughput: 1,35× tiempo real en Raspberry Pi 4 (un hilo) y 7,9× en PC; no se han publicado cifras de latencia absoluta ni de teléfono móvil.

## Comparativa con modelos similares

| Modelo | Parametros | Clonacion de voz | Error de lectura (CV Thai) | Similitud de voz | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MrJMThaiTTS_CT-7M | 6,6 M | Si | 4,0 % / 4,4 % | 0,38 | CC BY-SA 4.0 | Hugging Face (acceso con acuerdo de uso) |
| MrJMThaiTTS_CT | ~100 M | Si | 4,9 % | 0,37 | no disponible | Hugging Face |
| Wayu-Paxa-TTS-Edge | 82 M | No (voces fijas) | 4,9 % | no aplica | no disponible | Hugging Face |
| Meta MMS-TTS Thai | 36,3 M | No (voz fija) | 12,5 % | no aplica | no disponible | Hugging Face |
| ThonburianTTS | basado en F5-TTS | Si | 6,1 % | 0,53 | no disponible | no disponible |

El autor también menciona un modelo Tacotron2 (fichero de 106,5 MB más vocoder separado) como el siguiente más pequeño tras este modelo; ninguno de los modelos por debajo de 100 M que encontraron clona voz salvo este.

## Limitaciones y advertencias

- Similitud de voz baja con clips cortos: 0,38 en el examen (clips de 3,4 s de media con hablantes no vistos), muy por debajo de ThonburianTTS (0,53) y de grabaciones humanas (0,64); mejora con clips largos y limpios (0,94 en la prueba de 64 líneas).
- Solo tailandés: no soporta otros idiomas.
- Requiere front-end de fonemas: el modelo lee IPA con tonos, no escritura tailandesa; hay que usar el front-end incluido o uno equivalente.
- Licencia CC BY-SA 4.0 para los ficheros del modelo, con obligación de compartir bajo la misma licencia las obras derivadas; el código de ejecución tiene todos los derechos reservados (CODE_LICENSE), lo que puede restringir su uso comercial.
- Acceso condicionado: la descarga requiere aceptar las reglas de uso (no clonar voces sin consentimiento explícito y lícito, no usar la salida para engañar, no usar el modelo para fines ilegales, abusivos, de acoso o que invadan la privacidad).
- Riesgo de alucinación en la evaluación: el juez ASR puede generar frases largas inventadas en clips muy cortos, lo que infla la media de error (un clip del `15m/` contó 965 %).
- Resultados no verificados de forma independiente: los benchmarks son del propio autor, con dos ejecuciones solo para el 7M y una para el resto; las diferencias frente a modelos de 82–100 M son inferiores a un punto porcentual.
- No medido en teléfonos móviles; el rendimiento en navegador solo se ha probado en Chromium sobre Raspberry Pi 4 y PC.
- El recuento de parámetros de la ficha de Hugging Face está sin verificar; los datos de tamaño provienen de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FireH2O/MrJMThaiTTS_CT-7M
- Modelo principal MrJMThaiTTS_CT: https://huggingface.co/FireH2O/MrJMThaiTTS_CT
- Modelo base kyutai/pocket-tts: https://huggingface.co/kyutai/pocket-tts
- Demo web con test de velocidad: https://huggingface.co/spaces/FireH2O/MrJMThaiTTS_CT-7M-web
- Paper JaiTTS (arXiv 2604.27607): https://arxiv.org/abs/2604.27607
- Wayu-Paxa-TTS-Edge: https://huggingface.co/wayu-ai/wayu-paxa-tts-edge
- MrJMThaiTTS: https://huggingface.co/FireH2O/MrJMThaiTTS
- Meta MMS-TTS Thai: https://huggingface.co/facebook/mms-tts-tha
- Muestra de audio: samples/som.wav (en el repositorio del modelo)
- Clip de referencia: voices/som_ref.wav (en el repositorio del modelo)
- Encuesta de tamaños TTS tailandeses: exam/thai_tts_sizes.md (en el repositorio del modelo)
- Resumen del examen Common Voice: exam/cv_exam_summary.json (en el repositorio del modelo)
