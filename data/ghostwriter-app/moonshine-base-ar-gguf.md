# ghostwriter-app/moonshine-base-ar-gguf

## Resumen

moonshine-base-ar-gguf es la conversión a formato GGUF del modelo de reconocimiento automático del habla (ASR) UsefulSensors/moonshine-base-ar, publicada por el usuario ghostwriter-app para su uso con el runtime transcribe.cpp. Se trata de un modelo encoder-decoder de tipo transformer con 61.513.920 parámetros (aproximadamente 62M), especializado exclusivamente en transcripción de audio en árabe. Deriva de la familia Moonshine de Moonshine AI, conocida por sustituir el preprocesamiento clásico basado en STFT y banco de filtros mel por una entrada directa de PCM crudo a 16 kHz procesada mediante un stem convolucional de tres capas Conv1d.

La relevancia de esta ficha es doble. Por un lado, demuestra el interés creciente por llevar modelos ASR pequeños y eficientes a runtimes en C++ sin dependencias de Python, lo que facilita el despliegue en dispositivos de borde y en aplicaciones de escritorio. Por otro, evidencia las limitaciones de las conversiones comunitarias: el modelo base tiene una model card prácticamente vacía, no publica cifras de WER por idioma y arrastra una licencia comunitaria restrictiva para uso comercial.

El repositorio ocupa 0,5 GB e incluye tres cuantizaciones (F32, F16 y Q8_0) con tamaños de 248 MB, 132 MB y 77 MB respectivamente. El modelo es monolingüe (árabe), no soporta traducción, detección de idioma ni marcas de tiempo, y no ofrece streaming. Su WER medido sobre el split completo de FLEURS en árabe (428 enunciados) ronda el 24,5%, una cifra que conviene interpretar con cautela por la falta de referencias comparativas publicadas por el autor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con stem Conv1d de tres capas sobre PCM crudo a 16 kHz (sin STFT ni banco mel) |
| Parametros totales | 61.513.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la generación usa max_length=192 tokens) |
| Tipos de cuantizacion | F32, F16, Q8_0 |
| Idiomas soportados | Árabe (ar) únicamente |
| Licencia | Moonshine AI Community License (uso no comercial libre; comercial con registro y límite de 1M USD de ingresos anuales) |
| Formato de pesos | GGUF (para transcribe.cpp); el modelo base original en formato transformers/safetensors |
| Tamano del repositorio | 0,5 GB |
| Frecuencia de muestreo de entrada | 16 kHz mono PCM |
| Capacidades auxiliares | Sin streaming, sin traducción, sin detección de idioma, sin marcas de tiempo |
| Libreria | transcribe.cpp |
| Modelo base | UsefulSensors/moonshine-base-ar (commit 264cc18, fijado el 2026-05-12) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño Moonshine original: un encoder-decoder transformer de aproximadamente 62M de parámetros que consume directamente PCM crudo a 16 kHz. La innovación principal frente a Whisper y otros modelos ASR clásicos es la eliminación del frontend de audio tradicional (STFT y banco de filtros mel), sustituido por un stem convolucional de tres capas Conv1d que aprende las representaciones directamente desde la forma de onda. Esto reduce el coste computacional del preprocesamiento y permite manejar audios de duración variable sin el padding fijo a 30 segundos que impone Whisper.

El modelo base fue ajustado por UsefulSensors sobre moonshine-base para árabe. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card original de UsefulSensors está generada automáticamente y no aporta detalles. La decodificación en transcribe.cpp usa los valores por defecto del generation_config original: greedy, num_beams=1 y max_length=192.

## Capacidades

- Transcripción de voz a texto en árabe sobre audio mono a 16 kHz.
- Entrada directa de PCM crudo mediante stem Conv1d, sin necesidad de calcular características mel.
- Manejo de audios de duración variable sin padding fijo a 30 segundos.
- Salida únicamente de transcripción: no genera traducciones ni etiquetas de idioma.
- Sin soporte de streaming: requiere el audio completo antes de transcribir.
- Sin marcas de tiempo a nivel de palabra ni de segmento.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo puramente ASR).
- Sin capacidades multimodales más allá del audio de entrada.

## Casos de uso

- Subtitulado offline de contenido audiovisual en árabe: el modelo transcribe un archivo WAV completo y devuelve el texto, adecuado para pipelines batch donde no se requiere streaming ni timestamps.
- Transcripción de reuniones y notas de voz en árabe: al ser un modelo de 62M parámetros y 77 MB en Q8_0, puede ejecutarse en local dentro de una aplicación de escritorio sin enviar audio a la nube.
- Indexación y búsqueda de archivos de audio en árabe: transcribir una biblioteca de grabaciones para generar índices de texto searchable, aprovechando el bajo coste de inferencia del modelo.
- Asistentes de voz embebidos en dispositivos de borde: el modelo cabe en memoria de sistemas con recursos limitados y el runtime transcribe.cpp no requiere Python, lo que simplifica el despliegue en ARM y x86.
- Preprocesamiento para pipelines de NLP en árabe: convertir audio a texto como paso previo a análisis de sentimiento, resumen o clasificación, usando el modelo como componente ASR desacoplado.
- Herramientas de accesibilidad para hablantes de árabe: generación de transcripciones en tiempo no real (el modelo no soporta streaming) para personas con discapacidad auditiva en contextos donde el audio puede procesarse por lotes.
- Prototipado e investigación en ASR de bajo coste: el modelo sirve como baseline ligero para experimentos de ajuste fino o comparación de arquitecturas sin frontend mel.

## Benchmarks y rendimiento

Los únicos datos disponibles son los publicados en la model card del repositorio GGUF, medidos sobre el split completo de FLEURS en árabe (428 enunciados):

| Metrica | F32 | F16 | Q8_0 |
|---|---:|---:|---:|
| WER FLEURS ar | 24,45% | 24,45% | 24,62% |
| Tamano del archivo | 248 MB | 132 MB | 77 MB |

Referencia adicional: la implementación de Transformers en F32 sobre MPS obtiene un 24,51% de WER sobre el mismo manifiesto, por lo que las cifras de transcribe.cpp en F32/F16 quedan dentro del ruido del intervalo de confianza bootstrap. Q8_0 introduce una deriva adicional típicamente inferior a 0,1 puntos porcentuales respecto a F16.

Rendimiento medido (RTF, real-time factor):

| Plataforma | Backend | RTF |
|---|---|---:|
| Apple M4 Max | CPU | 49,23 |
| Apple M4 Max | Metal | 42,58 |
| AMD Ryzen 4750U | CPU | 11,0 |
| AMD Ryzen 4750U | Vulkan | 17,94 |

No se han publicado resultados de benchmarks comparativos con otros modelos ASR en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las cuantizaciones (77 MB en Q8_0, 132 MB en F16, 248 MB en F32), más el overhead del runtime y los buffers de activación.
- GPU recomendadas: cualquier GPU con soporte Metal (Apple Silicon) o Vulkan (AMD, Intel, NVIDIA) es suficiente; no se requiere VRAM de gama alta.
- Cabe holgadamente en GPU de consumo: RTX 4090, RTX 3060, e incluso iGPU y dispositivos Apple Silicon.
- Despliegue: transcribe.cpp (compilación con CMake), con backends CPU, Metal y Vulkan. No se mencionan otros runtimes compatibles (llama.cpp, vLLM, Ollama, TGI no aplican a este formato y modelo).
- Latencia y throughput: con RTF de 42,58 en Metal sobre M4 Max y 17,94 en Vulkan sobre Ryzen 4750U, el modelo procesa audio varias decenas de veces más rápido que tiempo real en hardware moderno. En CPU sobre M4 Max el RTF es de 49,23 y en CPU sobre Ryzen 4750U de 11,0.
- Conversión de audio requerida: entrada en WAV mono a 16 kHz; para otros formatos hay que convertir con ffmpeg antes de la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | WER FLEURS ar | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| moonshine-base-ar-gguf | 61,5M | PCM 16 kHz, max_length 192 | Solo ar | 24,45% (F32) | Moonshine Community (no comercial libre, comercial restringida) | GGUF en HF |
| Whisper base | 74M | Mel, ventana fija 30 s | Multilingüe (99 idiomas) | No disponible en la información | MIT | Múltiples formatos |
| Whisper small | 244M | Mel, ventana fija 30 s | Multilingüe (99 idiomas) | No disponible en la información | MIT | Múltiples formatos |
| moonshine-base (original) | 62M | PCM 16 kHz | Inglés | No disponible en la información | MIT | Safetensors, GGUF |

La comparación con Whisper es pertinente por tamaño (Whisper base tiene 74M parámetros), pero no se dispone de cifras de WER de Whisper sobre FLEURS ar en la información proporcionada, por lo que no se puede establecer una comparación numérica rigurosa. La ventaja principal de Moonshine frente a Whisper es la eliminación del padding fijo a 30 segundos y del frontend mel, lo que reduce el coste en audios cortos. La desventaja es la licencia restrictiva y el soporte monolingüe.

## Limitaciones y advertencias

- Licencia restrictiva: la Moonshine AI Community License permite uso libre para investigación y fines no comerciales, pero el uso comercial requiere registro con Moonshine AI y está limitado a organizaciones con ingresos anuales inferiores a 1M USD. Los modelos Moonshine en inglés y streaming se publican bajo MIT, pero estos fine-tunes legacy no.
- Calidad ASR moderada: un WER de aproximadamente 24,5% en FLEURS ar es alto para producción en la mayoría de aplicaciones; conviene evaluar sobre el dominio concreto antes de desplegar.
- Modelo monolingüe: solo transcribe árabe; no detecta idioma ni traduce.
- Sin streaming: requiere el audio completo antes de emitir la transcripción, lo que lo inutiliza para aplicaciones de voz en tiempo real.
- Sin marcas de tiempo: no genera timestamps a nivel de palabra ni de segmento, lo que limita su uso en subtitulado sincronizado.
- Riesgo de alucinación: como todo modelo generativo ASR, puede producir texto que no corresponde al audio, especialmente en segmentos con ruido o silencio.
- Sesgos no documentados: la model card original de UsefulSensors está vacía y no se han publicado análisis de sesgos por dialecto, género o edad.
- Model card upstream incompleta: no se dispone de información sobre datos de entrenamiento, composición del dataset ni proceso de ajuste, lo que dificulta la reproducibilidad.
- Repositorio comunitario con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por parte de terceros más allá de la comparación con la referencia de Transformers reportada por el autor de la conversión.
- Dependencia de transcribe.cpp: el formato GGUF está pensado para ese runtime concreto; no es directamente compatible con llama.cpp ni con otros motores GGUF genéricos.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/ghostwriter-app/moonshine-base-ar-gguf
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-base-ar
- Commit del modelo base usado: https://huggingface.co/UsefulSensors/moonshine-base-ar/commit/264cc18
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/90bf720
- Documentación de modelos Moonshine en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/moonshine.md
- Licencia Moonshine AI Community: https://github.com/moonshine-ai/moonshine/blob/main/LICENSE
- Repositorio Moonshine AI: https://github.com/moonshine-ai/moonshine
- Paper de referencia citado en los tags (arXiv:1910.09700): https://arxiv.org/abs/1910.09700
