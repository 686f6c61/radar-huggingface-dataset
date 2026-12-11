# ExclusiveMoviesOfficial/KasbahTTS-V0

## Resumen

KasbahTTS-V0 es un modelo de síntesis de voz (text-to-speech) con clonación de voz zero-shot, orientado específicamente al árabe argelino coloquial (dardja). Lo desarrolla el autor original Voice213 y esta ficha corresponde a una republicación de sus pesos por parte de ExclusiveMoviesOfficial (EXCLUSIVE MOVIES LTD.), que declara no haber entrenado, ajustado ni evaluado el modelo. Se construye sobre la arquitectura F5-TTS (flow matching basado en DiT) y parte del modelo base Habibi-TTS.

El problema que aborda es concreto: la mayoría de sistemas TTS en árabe solo cubren árabe estándar moderno, una variedad que no se usa en la conversación cotidiana. KasbahTTS se entrena sobre habla conversacional argelina real para sintetizar dardja con una voz de referencia de pocos segundos. El repositorio ocupa 1,4 GB y se distribuye con licencia declarada MIT en el frontmatter de la model card original.

La relevancia es doble: por un lado cubre una variedad lingüística poco atendida en código abierto; por otro, presenta una advertencia de licencia relevante, ya que el modelo base Habibi-TTS declara cc-by-nc-sa-4.0, lo que puede condicionar el uso comercial pese a la etiqueta MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | F5-TTS, flow matching basado en DiT (Diffusion Transformer) |
| Parámetros totales | no disponible (configuración DiT: dim=1024, depth=22, heads=16, ff_mult=2, text_dim=512, conv_layers=4) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | árabe (ar), específicamente dardja argelina |
| Licencia | MIT declarada en frontmatter; modelo base Habibi-TTS con cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors (ALGERIA.safetensors) y vocab.txt |
| Tarea | text-to-speech con clonación de voz zero-shot |
| Vocoder | Vocos (~40 MB, descarga automática en el primer uso) |
| Tamaño del repositorio | 1,4 GB |
| Librería | f5-tts / habibi-tts |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura F5-TTS, un esquema de flow matching sobre un Diffusion Transformer (DiT) que genera mel-espectrogramas a partir de texto y audio de referencia, y un vocoder Vocos que convierte esos espectrogramas en forma de onda. La configuración DiT indicada en el código de inferencia es dim=1024, depth=22, heads=16, ff_mult=2, text_dim=512 y conv_layers=4. La clonación de voz es zero-shot: se aporta un audio de referencia corto junto con su transcripción y el modelo sintetiza texto nuevo con esa voz.

El modelo se presenta como un ajuste fino de Habibi-TTS sobre habla conversacional argelina real. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO; tampoco se detallan innovaciones adicionales más allá del propio backbone F5-TTS. La model card republicada incluye un enlace a un identificador arXiv (2601.13802) en las etiquetas, pero no se aporta contenido del paper.

## Capacidades

- Síntesis de voz en árabe argelino coloquial (dardja) a partir de texto.
- Clonación de voz zero-shot: reproduce una voz concreta a partir de unos pocos segundos de audio de referencia y su transcripción.
- Generación de audio de alta fidelidad mediante vocoder Vocos.
- Control de velocidad de habla en la inferencia (parámetro speed).
- Ejecución totalmente offline tras la primera descarga del vocoder.
- Interfaz de línea de comandos (habibi-tts_infer-cli) y API de Python.
- No soporta cambio de código árabe-francés (code-switching), limitación explícita de esta versión.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Doblaje y localización de contenido audiovisual al dardja argelino: se aporta una muestra de la voz del actor original y el modelo sintetiza el guion traducido manteniendo el timbre, útil para series, cortos y vídeos divulgativos dirigidos al público argelino.
- Audiolibros y narración en árabe argelino: permite convertir textos en audio con una voz consistente a lo largo de capítulos largos, clonando una única referencia de narrador.
- Asistentes de voz y atención al cliente telefónica para el mercado argelino: el modelo puede generar respuestas habladas en la variedad que el usuario realmente emplea, mejorando la comprensión frente a TTS de árabe estándar.
- Accesibilidad para personas con discapacidad visual: lectura de interfaces, noticias o documentos en dardja, con la posibilidad de personalizar la voz clonando la de un familiar o locutor de confianza.
- Generación de voces para videojuegos y animación con personajes argelinos: la clonación zero-shot permite crear varias voces de personaje a partir de muestras cortas sin reentrenamiento.
- Creación de contenido para redes sociales y pódcast: producción rápida de locuciones en dardja para canales que se dirigen a audiencias de Argelia, con control de velocidad para ajustar la duración.
- Investigación lingüística y preservación del patrimonio oral: generación de corpus sintéticos controlados en dardja para estudios fonéticos o para aumentar datos de entrenamiento de otros sistemas de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio de pesos ocupa 1,4 GB y el vocoder añade ~40 MB, por lo que el modelo completo en precisión de entrenamiento requiere varios GB de VRAM. No se documenta el uso exacto.
- GPU recomendadas: no disponible. Por el tamaño del checkpoint y la naturaleza DiT de 22 capas, es razonable esperar que funcione en GPU de consumo modernas, pero la información proporcionada no confirma modelos concretos.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible.
- Opciones de despliegue: paquete habibi-tts vía pip, con API de Python (f5_tts.infer) y CLI (habibi-tts_infer-cli). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo TTS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Clonación zero-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KasbahTTS-V0 | F5-TTS (DiT + flow matching) | Dardja argelina | Sí | MIT declarada (base cc-by-nc-sa-4.0) | Hugging Face |
| Habibi-TTS (modelo base) | F5-TTS | Árabe (variedades) | Sí | cc-by-nc-sa-4.0 | Hugging Face |
| F5-TTS (original) | F5-TTS | Multilingüe (inglés, chino, etc.) | Sí | MIT (según repositorio original) | Hugging Face / GitHub |

No se dispone de datos de benchmarks para comparar rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo procesa texto en árabe dardja; no soporta cambio de código árabe-francés, pese a que es habitual en la conversación argelina real.
- Ambigüedad de licencia: el frontmatter declara MIT, pero el modelo base Habibi-TTS declara cc-by-nc-sa-4.0 (no comercial, compartir igual). Conviene verificar la licencia aplicable antes de un uso comercial.
- El archivo LICENSE al que apunta el badge de la model card original no está presente en el repositorio de origen.
- Esta copia concreta no ha sido entrenada, evaluada ni modificada por el publicador; las afirmaciones de calidad son del autor original.
- Riesgo de alucinación y artefactos de audio propios de los modelos TTS: pronunciación incorrecta, prosodia irregular o inestabilidad en textos largos.
- Posibles sesgos en la voz generada derivados de la distribución del dataset de entrenamiento (no documentada).
- Sin datos publicados de evaluación objetiva (MOS, WER, similitud de hablante) en la información disponible.
- El uso de clonación de voz plantea riesgos éticos y legales (suplantación, deepfakes); requiere consentimiento de la voz de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/KasbahTTS-V0
- Repositorio original: https://huggingface.co/Voice213/KasbahTTS-V0
- Modelo base Habibi-TTS: https://huggingface.co/SWivid/Habibi-TTS
- Repositorio F5-TTS: https://github.com/SWivid/F5-TTS
- Referencia arXiv indicada en las etiquetas: arxiv:2601.13802 (sin contenido disponible en la información proporcionada)
- Procedencia archivo por archivo: https://huggingface.co/ExclusiveMoviesOfficial/KasbahTTS-V0/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
