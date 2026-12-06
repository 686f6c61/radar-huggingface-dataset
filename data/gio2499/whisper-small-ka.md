# gio2499/whisper-small-ka

## Resumen

whisper-small-ka es un ajuste fino del modelo openai/whisper-small para reconocimiento automático de voz en georgiano (ქართული). Lo desarrolla el usuario independiente gio2499 y se distribuye con licencia MIT. El modelo resuelve un problema concreto: el whisper-small original falla de forma catastrófica en georgiano, con un WER superior al 100 % porque tiende a entrar en bucles y a repetir texto; este ajuste lo reduce a un 27,92 % de WER y un 8,81 % de CER sobre el conjunto de test de Common Voice 27.0.

Arquitecturalmente es un transformer encoder-decoder de tipo Whisper, con 241,7 millones de parámetros y una ventana de audio de 30 segundos por segmento, que es el límite nativo de la familia Whisper. El ajuste se ha realizado sobre las 99.768 clips del split oficial de entrenamiento de Mozilla Common Voice Scripted Speech 27.0 en georgiano, con fine-tuning completo durante 5.000 pasos en una única GPU de consumo.

Su relevancia es práctica: el georgiano es un idioma de bajos recursos con poca cobertura en modelos ASR multilingües, y este modelo ofrece un punto de partida funcional y reproducible (código de entrenamiento público) para transcripción de voz leída en georgiano, con un tamaño de repositorio de 1 GB que lo hace desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), con encoder de audio y decoder de texto |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 30 segundos de audio por segmento (límite nativo de Whisper); clips más largos requieren chunking |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (los pesos se publican en safetensors; al ser un modelo Whisper es convertible a GGUF/ONNX con herramientas externas, pero el autor no lo documenta) |
| Idiomas soportados | georgiano (ka) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,0 GB |
| Modelo base | openai/whisper-small |
| Pipeline | automatic-speech-recognition |
| Descargas | 78 |
| Fecha de creacion | 2026-11-14 |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-small, un transformer encoder-decoder entrenado originalmente por OpenAI para ASR multilingüe. El encoder procesa espectrogramas mel de 30 segundos y el decoder genera tokens de texto de forma autorregresiva, con tokens especiales para el idioma y la tarea (transcribe o translate). El ajuste fino es completo (todos los pesos), no mediante adaptadores ni LoRA.

El entrenamiento se realizó sobre el split oficial de train de Mozilla Common Voice Scripted Speech 27.0 en georgiano, con 99.768 clips, dejando intactos los splits de dev y test. La configuración fue de 5.000 pasos, batch efectivo de 16 (8 × 2 de acumulación de gradiente), learning rate de 1e-5 con 500 pasos de warmup, precisión fp16 y gradient checkpointing. Todo el entrenamiento se ejecutó en una única NVIDIA RTX 4070 Laptop GPU de 8 GB en aproximadamente 4,5 horas. El autor documenta que la mejora frente a un ajuste previo público (sanchit-gandhi/whisper-small-ka-1k-steps) se explica en buena parte por entrenar 5.000 pasos sobre el corpus 27.0 en lugar de 1.000 pasos sobre Common Voice 11.

## Capacidades

- Transcripción de voz a texto en georgiano (tarea transcribe) sobre audio de hasta 30 segundos por segmento.
- Traducción de voz a texto en inglés (tarea translate), heredada de la arquitectura Whisper, aunque el ajuste se ha validado solo para transcripción en georgiano.
- Manejo de audio con puntuación y normalización de texto: el autor reporta evaluaciones con normalización Unicode NFC, conversión de Mtavruli a Mkhedruli y eliminación de puntuación.
- Procesamiento por lotes y chunking de audio largo mediante el pipeline de transformers con chunk_length_s=30.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio más allá de ASR.
- Capacidad multilingüe limitada al georgiano en la práctica; el modelo base conserva el vocabulario multilingüe de Whisper, pero no hay evaluación de otros idiomas.

## Casos de uso

- Transcripción de entrevistas y material oral en georgiano: el modelo convierte grabaciones de voz leída en texto con un WER del 27,92 % sobre Common Voice, adecuado para generar borradores que un humano revisa después.
- Subtitulado de vídeos y pódcasts en georgiano: con chunking a 30 segundos se pueden procesar archivos largos y generar subtítulos en formato SRT con marcas temporales.
- Digitalización de archivos de audio de dominio público: al estar entrenado sobre frases de Wikipedia leídas, encaja bien en la transcripción de contenido enciclopédico y de narración clara.
- Búsqueda y indexación de contenido hablado: transcribir audio a texto permite indexar y buscar por palabras clave en archivos de voz georgianos.
- Asistentes de voz para aplicaciones en georgiano: el modelo puede servir como capa ASR en un pipeline de comandos de voz, siempre que el audio sea limpio y el vocabulario acotado.
- Evaluación comparativa de ASR de bajos recursos: el código de entrenamiento público en GitHub permite reproducir el ajuste y usarlo como línea base para experimentos con otros corpus georgianos.
- Prototipado en hardware de consumo: con 241,7 millones de parámetros y 1 GB de pesos, se puede ejecutar en una GPU de 8 GB o incluso en CPU para pruebas de concepto.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de Mozilla Common Voice Scripted Speech 27.0 (georgiano), con 14.258 clips y la misma normalización de texto para todos los modelos:

| Modelo | WER ↓ | CER ↓ |
|---|---|---|
| openai/whisper-small (zero-shot) | 448,30 | 162,36 |
| sanchit-gandhi/whisper-small-ka-1k-steps | 46,33 | 12,22 |
| gio2499/whisper-small-ka (este modelo) | 27,92 | 8,81 |

El autor señala que el WER zero-shot supera el 100 % porque el modelo base a menudo entra en bucles y repite texto sobre audio georgiano. Las métricas del model-index están marcadas como no verificadas (verified: false).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,5 GB de pesos más memoria de activaciones y caché; en la práctica cabe con holgura en GPUs de 4 GB o más.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; el propio autor entrenó en una RTX 4070 Laptop de 8 GB, y para inferencia bastan modelos como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4 GB o más; también es viable en CPU para volúmenes moderados.
- Opciones de despliegue: pipeline de transformers (Python), y al ser un modelo Whisper es compatible con implementaciones habituales como faster-whisper, whisper.cpp o vLLM (previa conversión de pesos), aunque el autor solo documenta el uso con transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER (CV ka test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gio2499/whisper-small-ka | 241,7 M | 30 s | 27,92 | MIT | Hugging Face, 78 descargas |
| sanchit-gandhi/whisper-small-ka-1k-steps | ~241,7 M (whisper-small) | 30 s | 46,33 | no disponible en la informacion proporcionada | Hugging Face |
| openai/whisper-small (zero-shot) | 241,7 M | 30 s | 448,30 | MIT (modelo base) | Hugging Face, ampliamente disponible |

La comparativa se limita a los tres modelos evaluados por el autor con el mismo script y normalización; no se dispone de datos de otros sistemas ASR para georgiano en la informacion proporcionada.

## Limitaciones y advertencias

- El entrenamiento se basa en habla leída de Common Voice: frases cortas, limpias y en su mayoría de Wikipedia. Se espera un WER notablemente mayor en habla espontánea, audio con ruido de fondo, llamadas telefónicas y dialectos regionales.
- Los clips de más de 30 segundos deben dividirse con chunk_length_s=30 en el pipeline; el modelo no procesa audio más largo de forma nativa.
- Riesgo de alucinación y bucles de repetición inherente a Whisper, especialmente en segmentos con silencio, ruido o audio fuera de dominio; conviene aplicar detección de repeticiones en producción.
- El modelo solo se ha evaluado en georgiano; no hay datos sobre su comportamiento en otros idiomas ni sobre la tarea de traducción.
- Las métricas del model-index están marcadas como no verificadas por el autor; el WER de 27,92 % procede de su propia evaluación.
- Licencia MIT: permite uso comercial y modificación, pero el modelo base openai/whisper-small también se distribuye bajo MIT, por lo que no hay restricciones adicionales conocidas.
- Modelo de un autor individual con 78 descargas y sin validación independiente; para producción se recomienda evaluar sobre un conjunto propio representativo del dominio de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gio2499/whisper-small-ka
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio de código de entrenamiento: https://github.com/gio24-99/georgian-whisper
- Modelo previo comparable: https://huggingface.co/sanchit-gandhi/whisper-small-ka-1k-steps
- Dataset Mozilla Common Voice: https://commonvoice.mozilla.org/
