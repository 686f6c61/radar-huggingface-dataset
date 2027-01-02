# Ibadhanif/tinyasr-persian-8k

## Resumen

Tiny ASR Persian 8K es un modelo de reconocimiento automático del habla (ASR) para persa (farsi) desarrollado por Ibadhanif como ajuste fino del modelo persa de la familia TinyASR de TelegramMessenger. Con aproximadamente 64,4 millones de parámetros, está optimizado para transcribir audio de banda estrecha a 8 kHz, un escenario habitual en grabaciones telefónicas y mensajería de voz comprimida. Su principal atractivo es que puede ejecutarse en CPU convencional, lo que lo hace adecuado para despliegues ligeros y procesamiento local sin GPU.

El modelo parte de la arquitectura Zapformer (familia TinyASR) y se ha entrenado sobre el conjunto de datos PerSets/youtube-persian-asr. En las pruebas publicadas por el autor, reduce el error de palabra del modelo base de 12,3 % a 7,8 % en habla leída simulada a 8 kHz, y de 40,2 % a 33,7 % en vídeos de YouTube no vistos con audio simulado a 8 kHz.

Es relevante ahora porque demuestra que un modelo de menos de 100 millones de parámetros puede ofrecer ASR especializado en un idioma y una condición acústica concretos con requisitos de hardware mínimos, y porque se distribuye con licencia Apache 2.0, permitiendo uso comercial y ajuste adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (familia TinyASR) |
| Parametros totales | 64.430.548 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; entrada de audio a 16 kHz) |
| Tipos de cuantizacion | int8 (fichero .tzf de 70 MB); pesos completos en safetensors |
| Idiomas soportados | Persa (farsi, código `fa`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos completos, 258 MB), .int8.tzf (8 bits para la librería tinyasr) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Zapformer, la familia de modelos ASR de la librería tinyasr desarrollada por dkaraush y los autores de TelegramMessenger/TinyASR. Se trata de un ajuste fino del modelo persa de TinyASR, con alrededor de 64,4 millones de parámetros. El modelo espera audio de entrada a 16 kHz; la denominación "8K" indica que está ajustado para audio de banda estrecha a 8 kHz, por lo que las grabaciones a 8 kHz deben remuestrearse a 16 kHz antes de la inferencia (el script `transcribe.py` incluido realiza este paso automáticamente).

El ajuste fino se realizó sobre el conjunto de datos PerSets/youtube-persian-asr, publicado con licencia CC0. La model card no detalla el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Los ficheros de configuración, lista de tokens y tokenizer son los originales de TinyASR, sin cambios.

## Capacidades

- Transcripción de voz a texto en persa (farsi) para audio de banda estrecha (optimizado para 8 kHz).
- Reconocimiento de habla sobre grabaciones de audio en archivos WAV, con opción de salida JSON con marcas de inicio y fin de cada segmento (`--json`).
- Detección de actividad de voz integrada mediante Silero VAD (fichero `silero_vad.onnx` incluido en el repositorio de tinyasr).
- Inferencia en CPU sin necesidad de GPU.
- Ajuste adicional (finetuning) posible con los scripts de entrenamiento de tinyasr usando los pesos completos en `model.safetensors` y el tokenizer.
- No se documentan capacidades de tool calling, agentes, multilingüismo (solo persa), visión, audio bidireccional ni modo de razonamiento.

## Casos de uso

- Transcripción de notas de voz de mensajería: el modelo está optimizado para audio de banda estrecha a 8 kHz, típico de grabaciones de voz comprimidas en aplicaciones de mensajería, y puede transcribirlas en CPU sin infraestructura GPU.
- Procesamiento de grabaciones telefónicas: las llamadas telefónicas suelen codificarse a 8 kHz; este modelo está ajustado específicamente para esa condición acústica, lo que reduce el error de palabra frente al modelo base.
- Generación de subtítulos y transcripciones de vídeos en persa: el modo `--json` proporciona marcas de tiempo de inicio y fin, útil para construir subtítulos sincronizados a partir de audio extraído de plataformas de vídeo.
- Investigación en ASR de bajo recurso: el modelo sirve como punto de partida para estudiar el impacto del ajuste fino en banda estrecha sobre un modelo base pequeño, y puede reentrenarse con los scripts de tinyasr.
- Transcripción embebida en dispositivos de borde: con 70 MB en cuantización int8 y ejecución en CPU, puede integrarse en dispositivos con recursos limitados para dictado o comandos de voz en persa.
- Análisis de archivos de audio históricos: grabaciones antiguas o de baja calidad codificadas a 8 kHz pueden transcribirse sin necesidad de remuestreo de alta fidelidad, siempre que se remuestreen a 16 kHz como entrada del modelo.
- Aplicaciones de accesibilidad: transcripción local de audio en persa para personas con discapacidad auditiva, sin enviar datos a servicios en la nube gracias a la inferencia en CPU.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (menor es mejor; se ignora la puntuación y se normalizan variantes ortográficas y dígitos del persa):

| Prueba | Error de palabra original | Este modelo | Error de letra original | Este modelo |
|---|---|---|---|---|
| Habla leída, banda estrecha simulada a 8 kHz | 12,3 % | 7,8 % | 3,3 % | 2,7 % |
| Mismos clips, audio limpio | 7,4 % | 7,3 % | no disponible | no disponible |
| Vídeos de YouTube no vistos, banda estrecha simulada a 8 kHz | 40,2 % | 33,7 % | no disponible | no disponible |

Las puntuaciones corresponden a los pesos de precisión completa. La prueba de habla leída usa 300 clips del conjunto de test de persa de FLEURS. Las transcripciones de YouTube son automáticas y no verificadas, por lo que esa fila debe leerse solo como comparación.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo está diseñado para ejecutarse en CPU convencional. En cuantización int8 ocupa 70 MB; los pesos completos en safetensors ocupan 258 MB (repositorio de 0,3 GB).
- GPU recomendadas: no disponible; no se documentan requisitos ni pruebas en GPU.
- Compatibilidad con GPU de consumo: no aplica (inferencia en CPU); cabe en cualquier máquina con al menos unos cientos de MB de RAM libre.
- Opciones de despliegue: librería tinyasr compilada con Rust (`cargo rustc --release --features c-api --crate-type cdylib`) y el script `transcribe.py`; requiere Python 3.9 o superior, git y Rust. También puede usarse con los scripts de entrenamiento de tinyasr para finetuning con los pesos completos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ibadhanif/tinyasr-persian-8k | 64,4 M | no disponible (ASR) | ASR persa banda estrecha 8 kHz, CPU | Apache 2.0 | Hugging Face |
| TelegramMessenger/TinyASR (modelo persa base) | no disponible en la información proporcionada | no disponible | ASR multilingüe ligero, base del ajuste | no disponible en la información proporcionada | Hugging Face |
| Otros modelos ASR persa (p. ej. familia Whisper) | no disponible en la información proporcionada | no disponible | ASR multilingüe generalista | no disponible en la información proporcionada | no disponible |

La comparación cuantitativa solo está disponible frente al modelo base persa de TinyASR, con las mejoras de error de palabra indicadas en la sección de benchmarks.

## Limitaciones y advertencias

- El audio de banda estrecha usado en las pruebas es simulado; el modelo no se ha evaluado con grabaciones reales a 8 kHz, por lo que conviene medirlo sobre audio propio antes de confiar en él en producción.
- La prueba de habla leída es pequeña (300 clips) y esta versión se eligió entre varios candidatos tras ver las puntuaciones en esos clips, por lo que el 7,8 % es ligeramente optimista.
- No se ha probado con hablantes solapados, ruido intenso ni dialectos marcados.
- Las transcripciones de YouTube son automáticas y no verificadas, lo que limita la fiabilidad de esa métrica.
- El modelo solo cubre persa (farsi); no hay soporte documentado para otros idiomas.
- El modelo espera entrada a 16 kHz: si se alimenta con audio a 8 kHz sin remuestrear, los resultados pueden degradarse.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la model card.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; los pesos fueron modificados respecto al modelo original mediante ajuste fino.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ibadhanif/tinyasr-persian-8k
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Scripts de entrenamiento de TinyASR: https://huggingface.co/TelegramMessenger/TinyASR/blob/main/train/README.md
- Librería tinyasr: https://github.com/dkaraush/tinyasr
- Dataset de entrenamiento: https://huggingface.co/datasets/PerSets/youtube-persian-asr
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Rust (dependencia de compilación): https://rustup.rs
