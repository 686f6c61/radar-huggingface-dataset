# FireH2O/MrJMThaiTTS_CT_EM-7M

## Resumen

MrJMThaiTTS_CT_EM-7M es un modelo de síntesis de voz (text-to-speech) en tailandés desarrollado por el usuario FireH2O de Hugging Face, especializado en la generación de habla con cinco emociones: neutral, enfadado, frustrado, feliz y triste. Se trata de un ajuste fino del modelo MrJMThaiTTS_CT-7M, construido a su vez sobre la arquitectura open source Kyutai Pocket TTS, orientada a inferencia en dispositivo (on-device) sin necesidad de GPU.

El modelo destaca por su tamaño extremadamente reducido: 6,6 millones de parámetros que se almacenan en un archivo de 6,8 MB comprimido a 8 bits. El autor lo presenta como el modelo open de TTS tailandés más pequeño encontrado en un análisis de Hugging Face realizado el 23 de diciembre de 2026, por delante de MakHamTTS de PyThaiNLP. Su relevancia radica en que permite síntesis de voz emocional en CPU y en entornos con recursos muy limitados, un espacio donde la mayoría de los modelos emocionales de TTS (típicamente de 0,5B de parámetros o más) son inviables.

El repositorio incluye además una variante "light" (publicada el 24 de diciembre de 2026) que promedia un 75 % de este modelo con un 25 % del modelo base sin emociones, ofreciendo menor error de lectura y mejor similitud de voz a cambio de emociones más tenues. El acceso requiere aceptar un acuerdo de uso que prohíbe la clonación de voz sin consentimiento explícito.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Kyutai Pocket TTS (modelo de síntesis de voz de texto a mel-espectrograma/audio; detalles internos no disponibles) |
| Parámetros totales | 6,6 M (16.388.818 números según los metadatos del Hub, que pueden incluir el discriminador o pesos auxiliares; no disponible la distinción) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Pesos en 8 bits (archivo de 6,8 MB); también disponible en formato completo de ~13,3 MB sin cuantizar mediante `unpack_q8.py` |
| Idiomas soportados | Tailandés (th) |
| Licencia | CC BY-SA 4.0 para los pesos del modelo; el código de ejecución (CODE_LICENSE) reserva todos los derechos |
| Formato de pesos | Safetensors (`voice_som.safetensors`, `.safetensors`); muestras de audio en WAV |

## Arquitectura y entrenamiento

El modelo se basa en Kyutai Pocket TTS, una arquitectura de TTS diseñada para ejecutarse íntegramente en CPU con un consumo de memoria del orden de megabytes. El modelo es un ajuste fino (fine-tune) de MrJMThaiTTS_CT-7M, que a su vez parte del modelo base de Kyutai. No se dispone de detalles arquitectónicos internos (número de capas, dimensión del modelo, tipo de codificador de audio o vocoder) en la información proporcionada.

Los datos de entrenamiento incluyen los conjuntos `pythainlp/som_tts_dataset` y `CMKL/Porjai-Thai-voice-dataset-central`. El proceso de entrenamiento introdujo cinco etiquetas emocionales (neutral, angry, frustrated, happy, sad) controlables en inferencia. El modelo admite dos modos de voz: una voz guardada en fichero (0,8 MB, la voz sintética "Som") o la clonación a partir de un clip `.wav` de referencia, con la advertencia de que el modelo puede "derivar" hacia la voz Som cuando se clona. La variante light se obtuvo como interpolación de pesos (75 % de este modelo + 25 % del modelo base). No se detalla uso de RLHF, DPO ni datos de razonamiento; el entrenamiento es de tipo supervisado sobre pares texto-audio.

## Capacidades

- Generación de voz en tailandés a partir de texto plano.
- Síntesis con control emocional: cinco emociones seleccionables mediante el parámetro `--emotion` (neutral, angry, frustrated, happy, sad).
- Inferencia en CPU sin GPU, con huella de 6,8 MB en disco y memoria muy reducida.
- Clonación de voz a partir de un clip de referencia en `.wav` (con las restricciones del acuerdo de uso).
- Uso de una voz guardada preentrenada (`voice_som.safetensors`, 0,8 MB).
- No dispone de capacidades de generación de texto, razonamiento, visión, cálculo, tool calling ni agentes; es exclusivamente un modelo de texto a voz.

## Casos de uso

- **Asistentes de voz embebidos en dispositivos IoT y microcontroladores**: el modelo ocupa menos de 7 MB y se ejecuta sobre CPU, lo que lo hace viable en dispositivos con 16–32 MB de RAM sin aceleración gráfica.
- **Aplicaciones móviles de accesibilidad en tailandés**: lectura en voz alta de notificaciones, textos y mensajes de una interfaz móvil localmente, sin enviar datos a servidores.
- **Alertas y avisos con carga emocional**: sistemas de alarma o aviso que modulan la entonación según la gravedad (enfadado para errores, feliz para confirmaciones), aprovechando los cambios de tono medidos de +1,0 a +2,9 semitonos.
- **Videojuegos y personajes interactivos con diálogo tailandés**: NPCs con reacciones emocionales ligeras; la elección de la variante light sería recomendable para voces clonadas, ya que el modelo principal deriva hacia la voz Som (68 de 145 muestras más cercanas a Som que al hablante en la variante completa).
- **Pruebas de integración de TTS en aplicaciones de terceros**: el tamaño y la licencia CC BY-SA permiten ofrecer una línea base ligera para experimentos de TTS emocional en tailandés antes de pasar a modelos de mayor tamaño (como el MrJMThaiTTS_CT de 100M).
- **Pipelines de voice-commerce y notificaciones**: mensajes breves de confirmación, error o estado con entonación adecuada, en un bucle de producción en CPU con latencia y consumo mínimo.

## Benchmarks y rendimiento

El autor publica métricas propias (no benchmarks estándar como MMLU o HumanEval, que no aplican a un modelo de TTS) evaluadas sobre el conjunto Common Voice y sobre 64 frases en la voz de Som. Se separa la variante "primera" del modelo (EM) y la variante "light".

| Métrica | Primera (EM) | Light |
|---|---|---|
| Error de lectura en Common Voice (2 ejecuciones) | 4,4 % / 4,3 % | 3,6 % / 3,9 % |
| Error de lectura con archivo de 6,8 MB | 4,5 % | 3,7 % |
| Similitud de voz en Common Voice | 0,24 | 0,29 |
| Error de lectura en 64 frases voz Som (3 ejecuciones) | 0,045 / 0,045 / 0,042 | 0,034 / 0,036 / 0,034 |
| Naturalidad UTMOS en 64 frases (0-5) | 3,34 / 3,35 / 3,42 | 3,39 / 3,36 / 3,35 |

Emociones en voz Som (20 frases × 3 tomas, no usadas en entrenamiento):

| Emoción | Tono frente a neutral (primera) | Tono frente a neutral (Light) | UTMOS (primera) | UTMOS (Light) |
|---|---|---|---|---|
| neutral | — | — | 3,55 | 3,61 |
| angry | +2,9 semitonos | +1,7 | 3,02 | 3,22 |
| happy | +2,1 semitonos | +1,1 | 3,15 | 3,26 |
| sad | +1,2 semitonos | +0,4 | 3,25 | 3,37 |
| frustrated | +1,0 semitonos | +0,4 | 3,33 | 3,35 |

Tasa de error de lectura por emoción (primera): neutral 1,6 %, angry 3,7 %, happy 2,7 %, sad 2,3 %, frustrated 2,1 % (0-1 clips mal leídos de 60). El autor señala que angry y happy son las emociones más claras y que sad/frustrated son sutiles; en texto formal (precios, fechas) las emociones se atenúan. No hay benchmark público con jurado humano.

## Requisitos de hardware

- **VRAM**: no requiere GPU; está diseñado para CPU. El archivo de pesos es de 6,8 MB en 8 bits o ~13,3 MB sin cuantizar.
- **GPU recomendadas**: no aplica; funciona en cualquier CPU. No se ha documentado ganancia con GPU.
- **Consumer GPU**: innecesaria; el modelo cabe en dispositivos de bajo coste (incluidos móviles) sin GPU.
- **Opciones de despliegue**: script de referencia `ct.py` del autor; compatible con el ecosistema Kyutai Pocket TTS. No se documenta soporte explícito para vLLM, llama.cpp, Ollama ni TGI (modelos de TTS no aplican).
- **Latencia y throughput**: no disponibles de forma numérica en la información proporcionada; el autor afirma que se ejecuta en CPU sin gráfica.

## Comparativa con modelos similares

| Modelo | Tamaño (parámetros) | Almacenamiento con voz | Contexto | Licencia | Emociones | Fuente |
|---|---|---|---|---|---|---|
| MrJMThaiTTS_CT_EM-7M | 6,6 M | 6,8 MB + 0,8 MB voz | No disponible | CC BY-SA 4.0 | Sí (5) | Hugging Face |
| MrJMThaiTTS_CT-7M | 6,6 M | 13,3 MB + 0,8 MB voz | No disponible | No disponible en la información | No | Hugging Face |
| MakHamTTS (Paradee, PyThaiNLP) | 7,9 M | 8,5 MB, 1 voz integrada | No disponible | No disponible en la información | No | Hugging Face |
| MrJMThaiTTS_CT | ~100 M | 424 MB | No disponible | No disponible en la información | No | Hugging Face |
| Modelo tailandés con emociones (referencia genérica) | ~0,5B | ~1 GB | No disponible | No disponible en la información | Sí | Hugging Face (identidad no especificada) |

El autor indica que es el TTS tailandés open más pequeño encontrado, con 7,6 MB frente a 8,5 MB de MakHamTTS (diferencia pequeña) y frente a ~1 GB del otro modelo emocional tailandés. La ventaja principal frente a MakHamTTS es el soporte de emociones y clonación de voz.

## Limitaciones y advertencias

- **Emociones sutiles**: sad y frustrated producen desviaciones de tono pequeñas (+1,0/+1,2 semitonos) y la naturalidad cae frente a neutral (3,55 → 3,02–3,33 UTMOS).
- **Angry** es la emoción más "áspera" en calidad de audio, con mayor tasa de error de lectura (3,7 %).
- **Riesgo de deriva de voz con clonación**: en la variante principal, 68 de 145 resultados con voz clonada son más cercanos a la voz Som que al hablante de referencia; en la variante light solo 5 de 145.
- **Restricciones de uso**: el acceso requiere aceptar un gate que prohíbe clonar voces sin consentimiento legal explícito, usar el audio para engañar o suplantar a una persona real, y cualquier uso ilegal, abusivo o invasivo.
- **Licencia dual**: los pesos son CC BY-SA 4.0 (permite uso comercial con atribución y share-alike), pero el código de ejecución (`CODE_LICENSE`) tiene todos los derechos reservados. Verificar antes de producción.
- **Idioma**: solo tailandés. No hay soporte multilingüe ni mezcla de idiomas documentada.
- **Texto formal**: precios, fechas y textos formales se mantienen más planos y pierden carga emocional.
- **Entonación limitada a control manual**: la emoción debe especificarse por parámetro, no se infiere automáticamente del texto.
- **Falta de evaluación humana a escala**: el autor indica que solo un oyente ha evaluado emociones; no hay jurado formal.
- **Caveat de disponibilidad**: el número de descargas es muy bajo (49), el repositorio se actualizó en diciembre de 2026, y puede haber modelos similares no cubiertos en el análisis del autor.

## Enlaces

- Hugging Face: https://huggingface.co/FireH2O/MrJMThaiTTS_CT_EM-7M
- Modelo base: https://huggingface.co/FireH2O/MrJMThaiTTS_CT-7M
- Modelo principal (100 M): https://huggingface.co/FireH2O/MrJMThaiTTS_CT
- MakHamTTS (PyThaiNLP): https://huggingface.co/pythainlp/MakHamTTS
- Dataset Som TTS: https://huggingface.co/datasets/pythainlp/som_tts_dataset
- Dataset Porjai Thai: https://huggingface.co/datasets/CMKL/Porjai-Thai-voice-dataset-central
- Referencia arXiv en los tags (no disponible el detalle en la información proporcionada): `arxiv:2604.27607`
- Muestras de audio: `samples/neutral.wav`, `samples/angry.wav`, `samples/frustrated.wav`, `samples/happy.wav`, `samples/sad.wav`, y equivalentes en `light/samples/` (relativos al repositorio)
- Informe de tamaños de TTS tailandés: `exam/thai_tts_sizes.md` (relativo al repositorio)
- Script de descompresión Q8 y de inferencia: `unpack_q8.py` y `ct.py` (relativos al repositorio)
