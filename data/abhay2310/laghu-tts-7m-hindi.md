# Abhay2310/laghu-tts-7m-hindi

## Resumen

Laghu TTS 7M Hindi es un modelo de síntesis de voz (text-to-speech) en hindi con 6,86 millones de parámetros, desarrollado por Abhay2310 como fine-tuning de Kyutai Pocket TTS. Su propuesta principal es la síntesis en streaming sobre CPU convencional sin necesidad de GPU ni de PyTorch: el primer fragmento de audio se genera en 26 ms en dos núcleos de CPU, frente a los 454 ms del siguiente modelo open de hindi más rápido evaluado por el autor.

El modelo ocupa 8,8 MB con pesos int8 y 31 MB en precisión completa, e incorpora clonación de voz a partir de unos segundos de audio de referencia. Está entrenado sobre aproximadamente 114 horas de habla en hindi con un tokenizador específico para devanagari, y convierte a habla hindi expresiones como horas, fechas, precios y porcentajes.

Su relevancia radica en que permite desplegar TTS en hindi en dispositivos con recursos muy limitados (móviles, Raspberry Pi, navegadores mediante ONNX Runtime) con latencia de primer fragmento muy baja, algo poco habitual en modelos de síntesis de voz multilingües de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS en formato ONNX, fine-tuning de kyutai/pocket-tts) |
| Parametros totales | 6,86 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (8,8 MB) y precision completa (31 MB) |
| Idiomas soportados | hindi (hi) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (kyutai/pocket-tts) ni del fine-tuning; se sabe que el modelo se distribuye como artefacto ONNX y que la inferencia se ejecuta con ONNX Runtime, sin dependencia de PyTorch. El modelo cuenta con 6,86 millones de parámetros y genera audio en streaming a 24 kHz en formato float32.

El entrenamiento consistió en un fine-tuning sobre aproximadamente 114 horas de habla en hindi, utilizando los conjuntos de datos ai4bharat/Rasa y ai4bharat/indicvoices_r, junto con un tokenizador nuevo para escritura devanagari. La model card menciona que el modelo lee correctamente horas, fechas, precios y porcentajes convirtiéndolos a hindi hablado, lo que sugiere un tratamiento específico de normalización de texto durante el entrenamiento. No se dispone de información sobre el uso de RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Síntesis de voz en hindi a partir de texto en devanagari, con salida de audio a 24 kHz.
- Streaming de audio: genera fragmentos de audio de forma incremental, con un primer fragmento en 26 ms en dos núcleos de CPU.
- Clonación de voz a partir de unos segundos de audio de un solo hablante (WAV, FLAC, OGG o MP3), con selección del segmento mediante opciones de inicio y duración.
- Voces predefinidas femenina y masculina.
- Normalización de texto para leer horas, fechas, precios y porcentajes en hindi hablado.
- Control de reproducibilidad mediante semilla (seed) y ajuste de guidance (cfg) para intercambiar velocidad y precisión.
- Ejecución íntegra en CPU mediante ONNX Runtime, sin GPU ni PyTorch.
- No se ha documentado soporte de tool calling, agentes, visión ni otras modalidades.

## Casos de uso

- Asistentes de voz en dispositivos móviles o embebidos: el modelo cabe en 8,8 MB en int8 y funciona en CPU, por lo que puede integrarse en aplicaciones Android, Raspberry Pi o sistemas con recursos muy limitados para leer notificaciones o respuestas de un asistente en hindi con latencia de primer fragmento de 26 ms.
- Lectura de notificaciones y mensajes en tiempo real: gracias al streaming y a la baja latencia inicial, el modelo puede empezar a hablar antes de que el texto completo esté disponible, útil en sistemas de alertas o mensajería.
- Audiolibros y contenido largo en hindi: con una velocidad de 11,3 veces el tiempo real en dos núcleos de CPU, puede convertir textos extensos en audio de forma económica, incluyendo la lectura correcta de fechas y precios.
- Atención al cliente telefónica o por voz en hindi: la clonación de voz permite generar una voz de marca consistente a partir de unos segundos de grabación, y el modelo puede leer respuestas dinámicas con importes y horarios.
- Accesibilidad para personas con discapacidad visual: integrado en lectores de pantalla en hindi, el modelo puede leer contenido en devanagari en dispositivos sin GPU.
- Generación de contenido educativo y locuciones: permite crear locuciones en hindi para vídeos, cursos o podcasts con dos voces predefinidas o voces clonadas con permiso del hablante.
- Sistemas de navegación o anuncios públicos: la conversión de horas, precios y porcentajes a hindi hablado lo hace adecuado para anuncios de transporte, comercio o servicios públicos.

## Benchmarks y rendimiento

### Velocidad

Medido en dos núcleos de Intel Xeon a 2,00 GHz, una frase cada vez, tras calentamiento:

| Sistema | Parametros | Descarga | Primer fragmento (mediana) | Primera voz audible (mediana) | Velocidad global |
|---|---:|---:|---:|---:|---:|
| Laghu TTS 7M Hindi | 6,86 M | 31 MB | 26 ms | 200 ms | 11,3x tiempo real |
| Piper Hindi | 15,65 M | 64 MB por voz | 454 ms | 608 ms | 17,3x |
| indic-tiny-tts-hindi | 22,47 M | 90 MB | 503 ms | 656 ms | 19,8x |
| MMS-TTS Hindi | 29,05 M | 145 MB | 2.687 ms | 3.039 ms | 3,3x |

### Inteligibilidad

Tasas de error (CER / WER) medidas con tres reconocedores de voz en hindi sobre 100 frases de test de FLEURS. Menor es mejor.

| Sistema | IndicConformer CER / WER | IndicWav2Vec CER / WER | Vakyansh CER / WER | Comparacion con Laghu |
|---|---:|---:|---:|---|
| Laghu TTS 7M Hindi | 5,3 / 11,5 | 7,7 / 18,5 | 9,0 / 20,2 | |
| Grabaciones reales de FLEURS | 4,4 / 11,6 | 7,7 / 20,6 | 9,7 / 22,8 | sin diferencia clara |
| MMS-TTS Hindi | 4,6 / 12,4 | 6,9 / 18,5 | 7,9 / 20,9 | sin diferencia clara |
| Piper Hindi (3 voces) | 2,1 / 7,7 | 4,2 / 13,4 | 4,1 / 14,0 | mas inteligible |
| indic-tiny-tts-hindi | 1,7 / 6,8 | 3,8 / 13,5 | 3,9 / 14,0 | mas inteligible |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo se ejecuta en CPU mediante ONNX Runtime.
- Huella en disco: 8,8 MB en int8 y 31 MB en precisión completa (repositorio de 0,1 GB).
- GPU recomendadas: no aplica; el modelo está diseñado para CPU.
- Cabe en cualquier dispositivo con CPU moderna, incluidos móviles y placas embebidas; el benchmark se realizó en dos núcleos de Intel Xeon a 2,00 GHz.
- Opciones de despliegue: ONNX Runtime (librería `runtime_onnx` incluida en el repositorio) y scripts `speak.py` y `clone.py`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: 26 ms hasta el primer fragmento de audio y 200 ms hasta la primera voz audible en dos núcleos de CPU; velocidad global de 11,3 veces el tiempo real. La latencia inicial se mantiene aproximadamente constante independientemente de la longitud de la frase gracias al streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano de descarga | Primer fragmento | CER IndicConformer | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Laghu TTS 7M Hindi | 6,86 M | 31 MB | 26 ms | 5,3 | CC-BY-4.0 | ONNX, CPU |
| Piper Hindi | 15,65 M | 64 MB por voz | 454 ms | 2,1 | no disponible en la informacion | no disponible en la informacion |
| indic-tiny-tts-hindi | 22,47 M | 90 MB | 503 ms | 1,7 | no disponible en la informacion | no disponible en la informacion |
| MMS-TTS Hindi | 29,05 M | 145 MB | 2.687 ms | 4,6 | no disponible en la informacion | no disponible en la informacion |

Laghu es el modelo más pequeño y el de menor latencia inicial de los cuatro, aunque Piper Hindi e indic-tiny-tts-hindi obtienen mejores tasas de error de reconocimiento y mayor velocidad global una vez generado el clip completo.

## Limitaciones y advertencias

- Solo soporta hindi; el texto debe escribirse en devanagari, incluidos los nombres en inglés (por ejemplo, एप्पल en lugar de Apple).
- La inteligibilidad es inferior a la de Piper Hindi e indic-tiny-tts-hindi según las métricas CER/WER del autor; para aplicaciones donde la precisión de la pronunciación sea crítica conviene evaluar alternativas.
- La clonación de voz debe realizarse únicamente con permiso explícito del propietario de la voz; la model card incluye una sección de uso responsable al respecto.
- Riesgo de alucinación o artefactos de audio no documentado en la información disponible.
- Sesgos conocidos no documentados en la información disponible.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero exige cumplir sus condiciones de reconocimiento.
- El modelo se distribuye únicamente en ONNX; no hay pesos en safetensors ni GGUF, lo que limita su integración en ecosistemas basados en PyTorch.
- No se documentan limitaciones de longitud de contexto ni de duración máxima del texto de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abhay2310/laghu-tts-7m-hindi
- Repositorio de Pocket TTS (modelo base): https://github.com/kyutai-labs/pocket-tts
- Dataset ai4bharat/Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Dataset ai4bharat/indicvoices_r: https://huggingface.co/datasets/ai4bharat/indicvoices_r
- Articulos referenciados en los tags (arxiv:2509.06926, arxiv:2410.00037, arxiv:2409.05356, arxiv:2607.18662): https://arxiv.org/abs/2509.06926, https://arxiv.org/abs/2410.00037, https://arxiv.org/abs/2409.05356, https://arxiv.org/abs/2607.18662
