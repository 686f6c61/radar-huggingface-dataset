# ampixa/sanoTTS

## Resumen

sanoTTS es una familia de voces neuronales de síntesis de voz (text-to-speech) orientadas a la eficiencia extrema, desarrolladas por ampixa. Su propuesta diferencial es encajar un sintetizador neuronal completo —frontal de fonemas más decodificador DSP— en entre 8.979 parámetros (una única voz en inglés comprimida dentro de un código QR de 2.795 bytes) y aproximadamente 102.000-110.000 parámetros por voz en los modelos «studio», cubriendo hasta 124 idiomas.

El modelo resuelve el problema de ejecutar TTS de calidad en dispositivos sin GPU, NPU ni conexión a la nube: el núcleo funciona en NumPy puro sobre CPU, en WebAssembly/JavaScript en el navegador y en C99 sobre microcontroladores como ESP32-S3, RP2040 o Arduino. La arquitectura se basa en un frontal neuronal que mapea fonemas a controles de síntesis harmonic-plus-noise, seguido de un decodificador DSP específico por voz.

Es relevante ahora porque la versión `sanotts 0.11.0` (voces `voices-v7`) agrupa 124 idiomas en Python, Home Assistant y Hugging Face (69 voces «clean studio» y 55 de cola larga MMS), con 158 voces registradas en total, y 107 idiomas funcionando en cliente en el navegador. La licencia del repositorio es GPL-3.0, aunque el núcleo Python se distribuye como MIT y algunas voces tienen licencias propias (CC-BY-4.0, CC-BY-NC-4.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Frontal neuronal fonema a controles harmonic-plus-noise + decodificador DSP (vocoder HPN); cuantización int8/f16 según tier |
| Parametros totales | 294.279 (metadatos del Hub, repo completo); por voz desde 8.979 (`9k` en 1 QR) hasta 888.097 (`heart`); `heart-nano`: 104.215 de voz + 96.511 de G2P OOV = 200.726; tiers studio 102k-110k por voz |
| Parametros activos | No es MoE |
| Longitud de contexto | No disponible (modelo de TTS, no de texto) |
| Tipos de cuantizacion | int8 (frontal), f16 (decodificador DSP), q8; pesos en GGUF y empaquetado propio `sanotts` |
| Idiomas soportados | 124 en total (69 studio + 55 MMS long-tail); 107 en navegador; etiquetas del Hub: en, ne, hi, vi, id, zh |
| Licencia | GPL-3.0 (repo); núcleo Python MIT; voces Piper GPL-3.0; Rasa AI4Bharat CC-BY-4.0; vocoder MMS CC-BY-NC-4.0 |
| Formato de pesos | GGUF (tag del repo), tier `en-hfc-26k` en f16, `heart-nano` en q8/f16, más releases JSON/binarios propios de `sanotts` |

## Arquitectura y entrenamiento

Cada voz combina un frontal neuronal de tamaño muy reducido que convierte fonemas en parámetros de control y un decodificador DSP de tipo harmonic-plus-noise (HPN) que sintetiza la forma de onda a 24 kHz (48 kHz en las voces Rasa AI4Bharat). El tier `heart-nano` usa un frontal int8 en streaming y un decodificador f16, con un módulo G2P de 96.511 parámetros para palabras fuera de vocabulario (OOV). Los tiers de cola larga MMS emplean un frontal basado en caracteres puro (54 de 55 lenguas en NumPy sin WASM) y comparten un vocoder `universal-mms-s128`.

La model card indica que el entrenamiento usa **distilación** (tag `distillation`) desde modelos de referencia tipo ACE/Piper para producir voces de ~100k parámetros; no se documentan el número de tokens ni la composición exacta del corpus, ni si hubo RLHF o DPO. El formato de salida es streaming por tramos, con 2,1 ms de tiempo hasta el primer audio (p50) y RTFx 173 en `heart-nano` sobre CPU.

## Capacidades

- Síntesis de voz en streaming por fragmentos (chunk-by-chunk), con un tiempo hasta el primer audio de 2,1 ms (p50) y RTFx 173 en `heart-nano`.
- 124 idiomas en Python/Home Assistant/Hub y 107 en navegador (cliente puro, sin llamadas al servidor).
- Modos de calidad diferenciados: `9k` en un QR, `en-hfc-26k` (53 KB), `heart-nano` (187 KB), Clean Studio Nano (169-204 KB por voz) y `heart` (3,44 MB).
- G2P para palabras fuera de vocabulario en inglés (96.511 parámetros en `heart-nano`).
- Despliegue en microcontroladores (ESP32-S3, RP2040, Arduino) en C99, en navegador vía WebAssembly/JavaScript y en CPU sin GPU.
- Integración con Home Assistant (versión 0.11.0).
- No se documentan capacidades de visión, audio de entrada (ASR) ni tool calling: es exclusivamente texto a voz.

## Casos de uso

- **Asistentes de voz en domótica (Home Assistant)**: el modelo se integra en la versión 0.11.0 del componente, sintetizando respuestas locales en CPU sin enviar texto a la nube; su ventana de streaming permite bajar el tiempo de reacción percibido.
- **IoT y dispositivos embebidos con ESP32-S3 o RP2040**: con 2.795 bytes para el tier `9k` o ~200 KB para `heart-nano`, cabe en la flash del microcontrolador y sintetiza avisos y menús sin conexión.
- **Aplicaciones web offline en el navegador**: `sanotts-web 0.8.0` carga 107 idiomas en el cliente vía WebAssembly con cero llamadas al servidor, adecuado para PWA, kioscos o herramientas accesibles sin red.
- **Lectura de contenido en lenguas de baja representación**: la cobertura de 124 idiomas (incluidas lenguas de la India, africanas y asiáticas) permite vocalizar texto en idiomas sin TTS comercial, usando los tiers MMS de cola larga.
- **Avisos y locuciones en tiempo real**: la latencia de 2,1 ms hasta el primer audio y el streaming por tramos lo hacen apto para notificaciones habladas, paneles de control o sistemas de alarma que requieren inicio inmediato.
- **Prototipado lingüístico e investigación**: para evaluar calidad y WER por idioma con una dependencia Python mínima (`pip install sanotts`, solo NumPy), sin necesidad de PyTorch ni ONNX Runtime.
- **Pruebas de accesibilidad en aplicaciones móviles/embebidas**: al ser desplegable en C99 y WASM, permite incluir síntesis de voz en apps ligeras sin sumar dependencias pesadas.

## Benchmarks y rendimiento

| Modelo / tier | Params | WER | UTMOS | Latencia / Throughput |
|---|---|---|---|---|
| `9k` (1 QR, EN) | 8.979 | 11,04 % | 2,46 | No disponible |
| `en-hfc-26k` (EN) | 26.435 | 4,23 % | 3,69 | No disponible |
| `heart-nano` (EN) | 104.215 (+96.511 G2P) | 0,92 % | 3,88 | 2,1 ms TTFA p50, RTFx 173 |
| `heart` (EN) | 888.097 | 2,83 % | 4,05 | No disponible |

No se han publicado resultados de benchmarks de comparación con otros modelos (MMLU, HumanEval, etc.) en la información disponible; los únicos datos son WER y UTMOS por tier. No se ha verificado el tamaño del conjunto de evaluación WER.

## Requisitos de hardware

- **VRAM**: 0 GB; inferencia en CPU. El tamaño de descarga oscila entre 2.795 bytes (`9k`) y 3,44 MB (`heart`); las voces studio ocupan 169-204 KB y las MMS ~180 KB más 761 KB de vocoder compartido.
- **GPU**: no se requiere; el modelo no emplea GPU ni NPU.
- **Microcontroladores**: ESP32-S3, RP2040 y Arduino con C99; encaja en flash de MCUs con el tier `9k` o voces de ~200 KB.
- **Navegador**: WebAssembly/JavaScript (`sanotts-web`), 107 idiomas en el cliente.
- **Despliegue**: Python puro con `pip install sanotts` (solo NumPy), extras `[piper]`, `[uroman]`, `[ja]`, `[th]`; npm `sanotts-web`; Home Assistant 0.11.0. No se documentan vLLM, llama.cpp, Ollama ni TGI (no son aplicables: es un TTS, no un LLM).
- **Latencia/throughput**: 2,1 ms hasta el primer audio (p50) y RTFx 173 para `heart-nano` en CPU; el resto de tiers no documenta cifras.

## Comparativa con modelos similares

No se facilitan tablas comparativas en la información disponible. A partir de los datos de la model card, las alternativas citadas como origen de las voces son las voces Piper (~110k parámetros, GPL-3.0) y Rasa AI4Bharat (CC-BY-4.0). Comparativa parcial:

| Modelo | Params | Idiomas | Licencia | Estado en la información |
|---|---|---|---|---|
| sanoTTS `heart-nano` | 104.215 (+96.511 G2P) | 124 (familia) / 1 (voz EN) | GPL-3.0 repo; MIT núcleo | Disponible en Hub, 594.564 descargas |
| sanoTTS `heart` | 888.097 | 1 (EN) | GPL-3.0 repo; MIT núcleo | Disponible en Hub |
| Voces Piper | ~110.000 | 59 voces studio integradas | GPL-3.0 | Integradas vía extra `[piper]` |
| Rasa AI4Bharat | ~102k-110k | 9 lenguas indias + am | CC-BY-4.0 | Integradas vía extra `[uroman]` |
| MMS (vocoder compartido) | ~150k frontal | 55 lenguas long-tail | CC-BY-NC-4.0 | Integrado |

No se dispone de datos de contexto ni de benchmarks comparativos de terceros para equiparar en una tabla más amplia.

## Limitaciones y advertencias

- **Licencia**: el repositorio es GPL-3.0, lo que impone obligaciones de copyleft si se distribuye o modifica; el núcleo Python se publica como MIT, pero las voces Piper son GPL-3.0 y el vocoder MMS es **CC-BY-NC-4.0**, que restringe el uso comercial.
- **Calidad variable por tier**: el tier `9k` tiene WER 11,04 % y UTMOS 2,46, apto solo para avisos muy controlados; los modelos de mayor tamaño (`heart`, `heart-nano`) son sensiblemente mejores (WER 0,92-2,83 %).
- **Riesgo de pronunciación errónea**: la dependencia de G2P para palabras fuera de vocabulario implica errores con nombres propios, siglas y dominios técnicos; conviene validar vocabulario específico.
- **Idiomas**: aunque se anuncian 124 idiomas, solo 69 son «studio» y 55 dependen de MMS (con licencia no comercial); la calidad por idioma no está cuantificada en la información disponible.
- **No es un LLM**: no hay razonamiento, tool calling ni generación de texto; la ventana de contexto como concepto no aplica.
- **Evaluación**: no se especifican los conjuntos de test usados para los WER/UTMOS ni si son independientes del entrenamiento.
- **Metadatos del Hub**: la licencia declarada es GPL-3.0 y los idiomas del Hub solo listan 6 (en, ne, hi, vi, id, zh), en contradicción con los 124 anunciados en la model card; conviene verificar antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/ampixa/sanoTTS
- Playground en vivo (107 idiomas): https://ampixa.com/playground/#/sanotts
- Demo TTS de 1 QR (8.979 parámetros): https://ampixa.com/Q
- Repositorio GitHub: https://github.com/Ampixa/sanoTTS
- Releases de voces (voices-v1 a voices-v7): https://github.com/Ampixa/sanoTTS/releases
- PyPI: https://pypi.org/project/sanotts/
- npm: https://www.npmjs.com/package/sanotts-web
- Muestras de audio: https://huggingface.co/ampixa/sanoTTS/resolve/main/samples/english-heart-nano-201k-1.mp3 (y `-2.mp3`)
