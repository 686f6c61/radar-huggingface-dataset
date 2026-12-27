# grandhigh/neutts-mini-1-id

## Resumen
NeuTTS Mini 1 Indonesia (neutts-mini-1-id) es un modelo de síntesis de voz (text-to-speech) en indonesio obtenido mediante fine-tuning de NeuTTS Mini 1, desarrollado originalmente por Neuphonic, sobre el que grandhigh ha publicado una adaptación en formato GGUF. Su propósito es generar audio inteligible en indonesio a partir de texto fonemizado, ejecutándose íntegramente en CPU sin necesidad de GPU.

El backbone cuenta con aproximadamente 37 millones de parámetros y genera audio mono de 24 kHz, con un máximo de 30 segundos por llamada. El repositorio completo ocupa 0,1 GB y desglosa sus pesos GGUF Q8 en backbone (54 MB), decoder (24 MB) y voice encoder (49 MB).

Su relevancia reside en la combinación de tamaño reducido, soporte de streaming y funcionamiento en CPU: el autor reporta un tiempo hasta el primer audio con mediana de 0,55 segundos y un real-time factor mediano de 0,65 sobre dos núcleos Intel Xeon a 2,2 GHz. Incluye dos voces femeninas predefinidas (nina y aliya) y requiere alimentar el texto mediante fonemas producidos por g2p-id.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (backbone de TTS de Neuphonic; solo se indica el número de parámetros) |
| Parametros totales | 37.043.921 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8 (backbone, decoder y voice encoder) |
| Idiomas soportados | Indonesio (id) |
| Licencia | neutts-open-license-1.1 |
| Formato de pesos | GGUF; voces en WAV y transcripciones en TXT |

## Arquitectura y entrenamiento
No se detalla la arquitectura interna en la información disponible. El modelo se compone de tres piezas diferenciadas (backbone, decoder y voice encoder); únicamente el backbone fue entrenado durante esta adaptación, mientras que el decoder y el voice encoder se mantienen idénticos a los del modelo original NeuTTS Mini 1 de Neuphonic. El backbone ronda los 37 millones de parámetros.

El fine-tuning empleó 4.811 clips de audio sintético (de 4.931, con 120 reservados para validación), a los que se añadieron 804 clips con abundancia de palabras que contienen la letra "c". Las voces de referencia (nina y aliya) provienen de Libra-TTS y las frases de artículos de prensa en indonesio más 402 frases escritas por el autor. El entrenamiento se dividió en dos fases: 1.500 pasos desde el modelo base con batch de 44 y learning rate 5e-5, seguidos de 800 pasos adicionales con batch de 44 y learning rate 3e-5, todo sobre una única GPU Tesla T4. El autor indica que la guía oficial de fine-tuning de Neuphonic solo cubre NeuTTS-Air y NeuTTS-Nano, por lo que esta adaptación utilizó una implementación propia en PyTorch.

## Capacidades
- Síntesis de voz en indonesio a partir de texto fonemizado mediante g2p-id.
- Generación de audio mono a 24 kHz con un máximo de 30 segundos por llamada.
- Streaming de audio mediante la función `infer_stream`, que devuelve fragmentos de audio de forma incremental.
- Conversión de voz (voice cloning) mediante voces de referencia añadidas con `add_voice`; el repositorio incluye dos voces femeninas, nina y aliya.
- Ejecución en CPU sin GPU.
- Control de semilla para reproducibilidad (`seed=1`).
- Sin soporte de tool calling, razonamiento ni modos de pensamiento (no es un modelo de lenguaje conversacional).

## Casos de uso
- Conversión de noticias a audio: el modelo puede leer artículos en indonesio (su conjunto de entrenamiento se basó en textos de prensa) para consumir información en modo escucha, con un RTF mediano de 0,65 que permite generar audio más rápido que su duración en CPU.
- Atención al cliente automatizada en voz: la voz nina está entrenada con frases de servicio (por ejemplo, confirmaciones de preparación de pedidos), y el streaming reduce el tiempo hasta el primer audio a una mediana de 0,55 segundos, adecuado para respuestas conversacionales.
- Sistemas de anuncios y megafonía en comercios o transporte: los fragmentos de hasta 30 segundos cubren avisos breves en indonesio y se pueden encadenar varias llamadas para mensajes más largos.
- Integración en dispositivos embebidos sin GPU: el paquete GGUF Q8 ocupa 128 MB en total (54 MB backbone, 24 MB decoder y 49 MB voice encoder), viable en equipos con CPU x86_64 y recursos modestos.
- Generación de audiolibros y narración de contenidos: el streaming y el control de semilla permiten producir voz consistente para textos largos fragmentados en tramos de hasta 30 segundos.
- Pruebas de accesibilidad y prototipado en investigación: el notebook de Colab y las licencias abiertas permiten validar la calidad del TTS indonesio sin infraestructura GPU.
- Cambio de voz y personalización de locutores: el uso de `add_voice` con clips de referencia permite crear voces adicionales para proyectos narrativos o de doblaje.

## Benchmarks y rendimiento
La evaluación reportada por el autor consistió en 42 salidas (7 frases × 3 semillas × 2 voces) transcritas con wav2vec2-large-xlsr-indonesian y comparadas contra el texto original:

| Voz | Similitud de frase media | Palabras con "c" reconocidas correctamente |
|---|---|---|
| nina | 99,0% | 68 de 78 (87%) |
| aliya | 98,3% | 65 de 78 (83%) |

Métricas de velocidad en streaming sobre Colab gratuito (Intel Xeon a 2,2 GHz, 2 núcleos, 16 mediciones):

| Métrica | Mediana | Rango |
|---|---|---|
| Tiempo hasta el primer audio | 0,55 s | 0,30–2,83 s |
| Real-time factor (RTF) | 0,65 | 0,31–1,51 |

En 3 de las 42 salidas el final de la frase no se pronunció correctamente; las tres corresponden a la frase "Coba cek dulu, apakah cuaca di kota itu cerah.". No se han publicado resultados de benchmarks estandarizados (como MOS) en la información disponible.

## Requisitos de hardware
- VRAM estimada: 0 (inferencia en CPU); el repositorio completo ocupa 0,1 GB y los pesos Q8 suman 128 MB.
- GPU: no se requiere ninguna; el autor entrenó el fine-tuning en una Tesla T4, pero la inferencia documentada funciona en CPU.
- Cabe en cualquier CPU x86_64; las mediciones se realizaron en un Intel Xeon a 2,2 GHz con 2 núcleos.
- Despliegue: paquete `neutts` 2.0.1 (wheel manylinux x86_64) más g2p-id, tal como indica el notebook de Colab; el autor señala que el paquete oficial de neutts no reconoce el código de idioma `id` y que se incluye un parche (`patches/neutts-id.patch`) para aplicarlo en otros sistemas operativos.
- Latencia y throughput: mediana de 0,55 segundos hasta el primer audio y RTF mediano de 0,65, con alta variabilidad (rango de RTF 0,31–1,51) porque la CPU de Colab se comparte.

## Comparativa con modelos similares
No se han proporcionado datos de modelos comparables en la información disponible. El modelo base NeuTTS Mini 1 (neuphonic/neutts-mini-1) es el único referente directo citado, del que esta versión es un fine-tuning al indonesio. No hay datos de parámetros, contexto, licencia ni rendimiento de otras alternativas TTS en la información suministrada.

## Limitaciones y advertencias
- Requiere texto fonemizado con g2p-id: el modelo fue entrenado con fonemas y la ortografía estándar se pronunciará incorrectamente.
- Compatibilidad de paquetes: es obligatorio usar el paquete `neutts` incluido en el repositorio; el oficial no reconoce el código `id`.
- Máximo de 30 segundos de audio por llamada: los textos largos deben fragmentarse.
- Solo cubre el idioma indonesio; no se ha documentado soporte multilingüe.
- Riesgo de errores de pronunciación: en la evaluación, el 13% (nina) y el 17% (aliya) de las palabras con "c" no se reconocieron correctamente, y el 7,1% de las salidas truncó el final de la frase.
- Datos de entrenamiento sintéticos: la mayoría de los clips provienen de Libra-TTS, lo que puede introducir artefactos propios de la voz sintética.
- Evaluación limitada: 42 salidas y transcripción automática con wav2vec2, sin métricas perceptivas (MOS) ni evaluación humana reportada.
- Sin métricas de throughput estables: la CPU compartida de Colab produce variaciones amplias en RTF (0,31–1,51).
- Licencia neutts-open-license-1.1: es necesario revisar sus términos antes de usar el modelo en producción comercial, ya que las condiciones concretas no se detallan en la información disponible.
- Rendimiento en entornos reales: las mediciones provienen de Colab gratuito; las cifras hardware concreto fuera de ese entorno no están corroboradas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/grandhigh/neutts-mini-1-id
- Modelo base: https://huggingface.co/neuphonic/neutts-mini-1
- Notebook de Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/grandhigh/neutts-mini-1-id/blob/main/neutts_mini_1_id_colab.ipynb
- Librería g2p-id: https://github.com/Wikidepia/g2p-id
- Conjunto de voces Libra-TTS: https://huggingface.co/Ekam/Libra-TTS
- Modelo de transcripción de evaluación: https://huggingface.co/indonesian-nlp/wav2vec2-large-xlsr-indonesian
- Parche de soporte de idioma `id`: https://huggingface.co/grandhigh/neutts-mini-1-id/blob/main/patches/neutts-id.patch
- Licencia: https://huggingface.co/grandhigh/neutts-mini-1-id/blob/main/LICENSE
