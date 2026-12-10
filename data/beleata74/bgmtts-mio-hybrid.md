# beleata74/BGMTTS-Mio-Hybrid

## Resumen

BGMTTS-Mio-Hybrid es un pipeline de síntesis de voz en búlgaro con conversión de voz (voice conversion) integrada, publicado por el usuario beleata74 en Hugging Face. Combina dos componentes: BGMTTS, un sistema de síntesis de texto a voz en búlgaro desarrollado originalmente por Mony Dochev, y MioCodec-25Hz-44.1kHz, un códec neuronal de audio de Aratako que extrae 25 tokens por segundo y reconstruye la señal a 44,1 kHz. El resultado es un sistema híbrido que pronuncia texto búlgaro con una voz base (femenina o masculina) y luego transfiere el timbre de un audio de referencia sobre esa locución.

El modelo resuelve un problema concreto: obtener voces personalizadas en búlgaro sin entrenar un modelo TTS desde cero. En lugar de clonar la voz directamente, el sistema genera primero una lectura base con BGMTTS y después aplica la conversión de timbre mediante MioCodec, de modo que el tempo y la entonación provienen principalmente de la lectura base, mientras que el timbre proviene de la referencia. Es relevante para desarrolladores que necesiten TTS en una lengua de bajos recursos como el búlgaro con control sobre la identidad vocal.

El repositorio ocupa 1,2 GB y se distribuye con pesos en safetensors y ONNX. Incluye un script `hybrid.py` para uso local en CPU o CUDA, y una demo pública en Spaces. La licencia del conjunto no está declarada de forma unificada; cada componente conserva sus propios términos (MioCodec es MIT, BGMTTS tiene sus condiciones en `models/bgmtts/LICENSE`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: TTS (BGMTTS) + códec neuronal (MioCodec) + extractor de características WavLM Base+ |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (referencia de audio recomendada de al menos 5 s; ventanas de 20 s para promediar vectores) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | búlgaro (bg) |
| Licencia | no disponible a nivel de repo; componentes con licencias propias (MioCodec MIT; BGMTTS según `models/bgmtts/LICENSE`) |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El sistema no es un modelo único entrenado de extremo a extremo, sino una composición de tres piezas. BGMTTS se encarga de la síntesis de texto a voz en búlgaro, incluyendo la colocación de acentos, y produce una locución base con voz femenina o masculina. MioCodec-25Hz-44.1kHz actúa como códec neuronal: extrae representaciones discretas a 25 tokens por segundo del audio de referencia y reconstruye la señal a 44,1 kHz con el timbre de esa referencia. WavLM Base+ de Microsoft, cargado vía torchaudio, se emplea para extraer características del audio de referencia.

El flujo de inferencia es secuencial: primero se sintetiza la lectura base, después se extraen los tokens de la referencia y finalmente se reconstruye la voz con el timbre transferido. El código usa el archivo de referencia completo; si supera los 20 segundos, promedia los vectores de ventanas consecutivas con ponderación por longitud y descarta las ventanas completamente silenciosas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Síntesis de texto a voz en búlgaro con voz base femenina o masculina.
- Conversión de timbre (voice conversion) a partir de un audio de referencia de un solo hablante.
- Reconstrucción de audio a 44,1 kHz mediante MioCodec.
- Extracción de tokens de audio a 25 tokens por segundo.
- Procesamiento de referencias largas mediante promediado por ventanas de 20 segundos con ponderación por longitud.
- Generación de un informe JSON con los artefactos producidos (original, tokens, síntesis e informe).
- Modo de control (`--control`) que guarda una reconstrucción con el timbre propio de BGMTTS.
- Soporte de múltiples archivos WAV de referencia en una misma ejecución.
- Ejecución en CPU y en CUDA.

## Casos de uso

- Doblaje y localización de contenido al búlgaro: se sintetiza el texto con BGMTTS y se aplica el timbre de un actor de referencia para mantener coherencia vocal entre fragmentos.
- Generación de audiolibros con voz personalizada: el pipeline permite narrar texto largo con una identidad vocal fija tomada de una muestra de referencia de pocos segundos.
- Prototipado de asistentes de voz en búlgaro: al ejecutarse en CPU con torch 2.8.0 y torchaudio 2.8.0, sirve para validar flujos de TTS sin infraestructura GPU.
- Investigación en conversión de voz: la separación entre lectura base y transferencia de timbre facilita experimentos controlados sobre prosodia e identidad vocal.
- Creación de demos interactivas: la existencia de un Space público permite probar la conversión con la propia voz del usuario antes de integrar el modelo.
- Evaluación de códecs neuronales: el uso de MioCodec a 25 Hz y 44,1 kHz permite medir la calidad de reconstrucción en un pipeline real de TTS.
- Generación de material accesible: producción de locuciones en búlgaro para lectores de pantalla o contenido educativo con voces consistentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1,2 GB, por lo que en cuantizaciones habituales cabría en GPUs de consumo, pero no se confirman cifras.
- GPU recomendadas: no disponible. El autor indica que para CUDA se instale una pareja compatible de torch y torchaudio para la tarjeta.
- CPU: soportada explícitamente con `torch==2.8.0` y `torchaudio==2.8.0` desde el índice de CPU de PyTorch.
- Cabe en GPU de consumo: probablemente sí por tamaño del repo, pero no hay confirmación del autor.
- Opciones de despliegue: script local `hybrid.py`; pesos en safetensors y ONNX; demo en Hugging Face Spaces. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Contexto de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BGMTTS-Mio-Hybrid | TTS + voice conversion | búlgaro | referencia recomendada ≥5 s, ventanas de 20 s | no disponible (componentes con licencias propias) | Hugging Face, 0 descargas |
| BGMTTS (monydochev/bgmtts) | TTS | búlgaro | no aplica | según `models/bgmtts/LICENSE` | Hugging Face |
| MioCodec-25Hz-44.1kHz (Aratako) | códec neuronal | multilingüe (audio) | 25 tokens/s, 44,1 kHz | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta búlgaro; no hay capacidades multilingües declaradas.
- El tempo y la entonación provienen principalmente de la lectura base de BGMTTS, no de la referencia, por lo que la prosodia no se clona.
- El ruido y la acústica de la referencia pueden transferirse al resultado; se recomienda una grabación limpia de un solo hablante.
- El código usa el archivo de referencia completo; referencias con múltiples hablantes o ruido degradan la calidad.
- Riesgo de alucinación y artefactos propio de los sistemas TTS y de conversión de voz; no se documentan métricas de fidelidad.
- La licencia del conjunto no está declarada de forma unificada; es necesario revisar `models/bgmtts/LICENSE` antes de un uso comercial.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo día; no hay evidencia de validación por la comunidad.
- No se publican benchmarks ni cifras de latencia o throughput.
- El modelo base `beleata74/bgmtts` está fijado a un commit concreto (`ddc9a086e2371453cb4f7f5cf94ecf6a68999d85`), lo que puede afectar a la reproducibilidad si se actualiza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beleata74/BGMTTS-Mio-Hybrid
- Demo en Spaces: https://huggingface.co/spaces/beleata74/BGMTTS-Mio-Hybrid-Demo
- BGMTTS original (Mony Dochev): https://huggingface.co/monydochev/bgmtts
- Versión de BGMTTS en la cuenta de beleata74: https://huggingface.co/beleata74/bgmtts/tree/ddc9a086e2371453cb4f7f5cf94ecf6a68999d85
- MioCodec-25Hz-44.1kHz (Aratako): https://huggingface.co/Aratako/MioCodec-25Hz-44.1kHz/tree/c42d82c6687213c09eb6634bbe1fca09abe66228
- WavLM (Microsoft): https://github.com/microsoft/unilm/tree/master/wavlm
