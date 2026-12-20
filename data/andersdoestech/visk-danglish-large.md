# AndersdoesTech/visk-danglish-large

## Resumen

Visk Danglish Large es un modelo de reconocimiento automatico del habla (ASR) basado en Whisper large-v3 de OpenAI (1.550 millones de parametros), afinado por AndersdoesTech para transcribir danes y "danglish", es decir, discurso en danes con terminos, nombres de producto y frases completas en ingles intercaladas. El modelo resuelve un problema muy concreto: los sistemas ASR genericos tienden a castellanizar o "danificar" los prestamos del ingles cuando aparecen en mitad de una frase en danes, degradando la transcripcion de podcasts, reuniones tecnicas y contenido de negocios.

La relevancia actual reside en que el code-switching danes-ingles es ubicuo en el ecosistema tech y empresarial danes, y los modelos multilingues generalistas no lo manejan bien. Visk Danglish Large ofrece una mejora sustancial frente a Whisper large-v3 en ese escenario: en un conjunto de 461 clips de podcasts daneses reales, acierta el 65,4% de terminos y nombres frente al 54,7% de Whisper large-v3, y reduce la tasa de error de palabra (WER) del 5,08% al 2,80%.

El modelo se distribuye en formato transformers (safetensors, fp16) y en dos cuantizaciones GGML para whisper.cpp (q8_0 de 1,66 GB y q5_0 de 1,08 GB), con licencia Apache-2.0. Existe un hermano menor, Visk Danglish Turbo, aproximadamente tres veces mas rapido y con mejor puntuacion en el benchmark principal del autor, por lo que este Large esta pensado para clips conversacionales de podcast donde prima la precision sobre la velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | 1.609.879.040 (~1,61 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | fp16 (safetensors), GGML q8_0, GGML q5_0 |
| Idiomas soportados | Danes (da), ingles (en) y mezcla de ambos en la misma frase |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGML (.bin para whisper.cpp) |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v3, un transformer encoder-decoder con 1.550 millones de parametros disenado para transcripcion y traduccion de audio. El afinado se realizo con LoRA sobre el modelo base, se fusiono en los pesos y despues se promedió con el modelo original mediante WiSE-FT con un coeficiente de 0,85, una tecnica que combina los pesos del modelo afinado y del base para preservar capacidades generales y reducir el olvido catastrofico. Ademas, se fusiono encima un LoRA en "whisper-mode" entrenado con habla susurrada.

El entrenamiento utilizo 60 horas de datos. La parte en danes proviene de CoRal (conversacion y lectura en voz alta), VoxPopuli y Nota; la parte en ingles, de Common Voice, VoxPopuli y Earnings-22. Se anadieron podcasts daneses etiquetados por un ensemble de Whisper large-v3, Hviske y Edda, asi como datos de danglish cosidos y sinteticos generados con Chatterbox y Edge TTS. Los podcasts del benchmark y los splits de test de Common Voice y FLEURS se mantuvieron fuera del entrenamiento.

## Capacidades

- Transcripcion de voz a texto en danes, ingles y mezcla de ambos en la misma frase (code-switching).
- Reconocimiento de terminos tecnicos, nombres de producto y frases completas en ingles dentro de discurso danes.
- Funcionamiento en modo dictado (un hablante, cerca del microfono) y en audio de podcast o lectura.
- Compatibilidad con la pipeline `automatic-speech-recognition` de transformers y con whisper.cpp mediante ficheros GGML.
- Soporte de habla susurrada gracias al LoRA especifico fusionado.
- No soporta tool calling, agentes ni generacion de texto libre; es exclusivamente un modelo ASR.
- Capacidades multilingues limitadas a danes e ingles; no se documenta soporte para otros idiomas.

## Casos de uso

- Transcripcion de podcasts tecnicos y de negocios en danes: el modelo esta afinado especificamente con clips de podcasts daneses y maneja las mezclas de terminos ingleses que aparecen en entrevistas con fundadores y desarrolladores, reduciendo la WER a 2,80% frente al 5,08% de Whisper large-v3.
- Actas de reuniones de equipos daneses con jerga tecnica en ingles: en reuniones de producto o ingenieria donde se intercalan nombres de herramientas y conceptos en ingles, el modelo mantiene los terminos en su idioma original en lugar de "danificarlos".
- Subtitulado de contenido audiovisual para audiencias danesas: la combinacion de precision en nombres propios y WER bajo lo hace adecuado para generar subtitulos de videos corporativos y formativos.
- Dictado profesional en danes: el modelo esta disenado para dictado de un solo hablante cerca del microfono, por lo que sirve para transcribir notas de voz, correos dictados o documentacion hablada.
- Transcripcion de audio susurrado: el LoRA de whisper-mode permite transcribir grabaciones en voz baja, util en entornos donde no se puede hablar en voz alta.
- Analisis de entrevistas de usuario y research cualitativo en Dinamarca: transcripcion precisa de conversaciones donde los participantes mezclan danes e ingles, facilitando el etiquetado y analisis posterior.
- Integracion en pipelines de accesibilidad: generacion de transcripciones en tiempo real o diferido para contenido en danes usando whisper.cpp en dispositivos locales.

## Benchmarks y rendimiento

Resultados en 461 clips de podcasts daneses reales (cuatro podcasts de tecnologia y negocios, fuera de entrenamiento, beam 5, idioma fijado a danes):

| Modelo | Terminos y nombres correctos | WER |
|---|---:|---:|
| Visk Danglish Turbo | 70,1% | 2,51% |
| Visk Danglish Large | 65,4% | 2,80% |
| Whisper large-v3 | 54,7% | 5,08% |
| Hviske v6 | 51,0% | 4,83% |
| Edda v0.2 large | 36,5% | 7,02% |

Otros conjuntos (WER en %, menor es mejor):

| Conjunto | Visk Large | Visk Turbo | Whisper large-v3 |
|---|---:|---:|---:|
| Hard Danglish (140 clips) | 6,56 | 5,57 | 22,40 |
| Danglish podcast clips (120, referencias antiguas) | 9,63 | 11,24 | 10,75 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,2 GB para los pesos mas overhead de activaciones y audio; en torno a 4-6 GB en la practica con transformers.
- VRAM estimada con GGML q8_0 (1,66 GB) y q5_0 (1,08 GB): cabe comodamente en GPUs consumer de 4 GB o menos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090); A100 o H100 no son necesarias pero aceleran el procesamiento por lotes.
- Cabe en GPU consumer: si, en RTX 3060/4060/4090 y en Apple Silicon via whisper.cpp.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), whisper.cpp con los ficheros GGML q8_0 o q5_0.
- Latencia y throughput: el autor indica que en Apple Silicon con whisper.cpp es mas rapido que tiempo real, aunque mas lento que Visk Danglish Turbo (aproximadamente tres veces mas rapido). No se proporcionan cifras concretas de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | WER podcast danes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Visk Danglish Large | 1,61B | 30 s (Whisper) | 2,80% | Apache-2.0 | Hugging Face |
| Visk Danglish Turbo | No disponible | 30 s (Whisper) | 2,51% | Apache-2.0 | Hugging Face |
| Whisper large-v3 | 1,55B | 30 s (Whisper) | 5,08% | MIT (OpenAI) | Hugging Face, OpenAI |
| Hviske v6 | No disponible | No disponible | 4,83% | No disponible | No disponible |
| Edda v0.2 large | No disponible | No disponible | 7,02% | No disponible | No disponible |

Visk Danglish Turbo es la alternativa mas directa: mismo proposito, aproximadamente tres veces mas rapido y mejor en el benchmark principal, aunque peor en el conjunto antiguo de clips conversacionales de podcast (11,24% frente a 9,63%). Whisper large-v3 es el modelo base y la referencia generica; Visk Danglish Large lo supera ampliamente en code-switching danes-ingles.

## Limitaciones y advertencias

- Disenado para dictado: un solo hablante y cerca del microfono. No se ha validado para hablantes multiples o audio lejano.
- Evaluado principalmente en podcast y lectura en voz alta; acentos, audio de campo lejano y ruido estan menos cubiertos.
- Mas lento que Visk Danglish Turbo; en produccion con requisitos de latencia estricta conviene evaluar Turbo primero.
- Solo soporta danes e ingles; no hay garantia de comportamiento en otros idiomas.
- Riesgo de alucinacion propio de Whisper en segmentos de silencio o audio de baja calidad, aunque no se documenta especificamente para este afinado.
- La licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento provienen de CoRal, Nota, VoxPopuli, Common Voice y Earnings-22, cuyas condiciones deben verificarse para usos concretos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente.
- No se han publicado resultados de benchmarks fuera de los conjuntos del autor.

## Enlaces

- Hugging Face: https://huggingface.co/AndersdoesTech/visk-danglish-large
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Modelo hermano Turbo: https://huggingface.co/AndersdoesTech/visk-danglish-turbo
- Codigo y evaluacion: https://github.com/TheAndersMadsen/visk
