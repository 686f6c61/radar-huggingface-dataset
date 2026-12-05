# abhishekgautamm/whisper-tiny-hinglish

## Resumen

Whisper-tiny Hinglish (Romanized) es un ajuste fino de `openai/whisper-tiny` desarrollado por Abhishek Gautam, orientado a transcripción automática de voz (ASR) en hindi, inglés y habla code-switched hinglish de India, con una particularidad: emite directamente texto en script romano natural (el modo en que los usuarios escriben hinglish, p. ej. `kya scene hai`), sin pasar por devanagari ni por un paso posterior de transliteración.

El modelo resuelve un problema práctico de los pipelines de dictado y subtitulado para usuarios indios: la mayoría de ASR devuelve devanagari para el hindi, lo que obliga a un módulo adicional de romanización en tiempo de inferencia. Aquí la romanización se aprende de extremo a extremo, de modo que la salida ya es copiable y pegable.

Con 37,7 millones de parámetros (4 capas de encoder y 4 de decoder, 80 mel, 16 kHz), hereda la arquitectura y el tamaño de Whisper-tiny y está pensado para ejecución en CPU y dispositivos de borde. Es un modelo pequeño y rápido, no un modelo de referencia en precisión: el propio autor lo presenta como una herramienta de conveniencia para audio corto y claro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), 4 capas encoder + 4 capas decoder, 80 mel, 16 kHz |
| Parametros totales | 37.760.640 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s por segmento (nativa de Whisper); entrenado con utterances de ~0,5-20 s |
| Tipos de cuantizacion | safetensors fp32 (~150 MB); el autor indica que cuantiza bien, sin detallar formatos |
| Idiomas soportados | hindi, inglés y hinglish (code-switching hindi-inglés, acento indio) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper-tiny sin modificaciones estructurales: un transformer encoder-decoder con 4 capas en cada bloque, entrada de espectrograma mel de 80 canales a 16 kHz y ventana de 30 segundos. El ajuste fino conserva el tokenizador y la cabeza de salida del modelo base, pero cambia la distribución de los targets.

El entrenamiento se realizó sobre corpus de habla india con alto grado de code-switching: HiACC (adultos y niños, habla leída y conversacional con acento indio), MUCS 2021 Hindi-English (enunciados code-switched segmentados con Kaldi) y Common Voice Hindi/Indic. Las utterances se filtraron a un rango de ~0,5-20 s. La innovación clave está en la preparación de datos: todos los targets en devanagari se convirtieron a romano natural mediante LIPI, un modelo CTC compacto devanagari→romano que genera grafías del tipo `क्या` → `kya`, `है` → `hai`; los tramos en inglés se dejaron intactos. Así el modelo aprende audio → romano de extremo a extremo y LIPI solo se usa en la fase de datos, no en inferencia. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Transcripción de voz a texto (ASR/STT) en hindi, inglés y hinglish code-switched dentro de una misma frase.
- Salida directa en script romano natural, sin necesidad de token de idioma forzado ni transliteración posterior.
- Manejo de cambios de idioma intra-oración en una sola pasada.
- Inferencia en tiempo real en CPU y por debajo del segundo en GPU modesta.
- Procesamiento de audio largo mediante chunking (`chunk_length_s=30` en el pipeline de Transformers).
- Entrada de audio crudo a 16 kHz mono o ficheros WAV vía `transformers.pipeline`.
- No soporta tool calling, function calling, razonamiento multi-paso ni otras capacidades de agente: es exclusivamente un modelo ASR.

## Casos de uso

- Dictado en dispositivos móviles: el modelo convierte voz hinglish en texto romano listo para insertar en un campo de texto, sin módulo de transliteración, gracias a su tamaño de 37,7 M de parámetros que permite ejecución en CPU.
- Subtitulado de vídeo corto en redes sociales: para clips de menos de 30 s con habla india mixta hindi-inglés, el pipeline con `chunk_length_s=30` produce subtítulos en roman que el usuario final puede editar directamente.
- Transcripción de notas de voz en aplicaciones de mensajería: el formato de salida coincide con el estilo de escritura real de los usuarios de hinglish, lo que reduce la fricción de corrección manual.
- Asistentes de voz para mercados indios: la salida romana simplifica el post-procesado de intenciones en sistemas que no manejan devanagari en su capa de NLU.
- Indexación y búsqueda de audio conversacional corto: transcripción rápida en CPU de grabaciones de atención al cliente de hasta 20 s para búsqueda por texto en roman.
- Prototipado y evaluación de pipelines ASR: como modelo ligero sirve de baseline para medir la ganancia de modelos mayores en tareas de code-switching hinglish.
- Herramientas de accesibilidad en entornos con hardware limitado: transcripción en tiempo real en dispositivos de borde sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas WER, MMLU, HumanEval ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en fp32 (~150 MB de pesos más activaciones y buffers de audio); en cuantización int8 el peso baja de forma notable, aunque el autor no publica cifras exactas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) ejecuta el modelo con latencia inferior al segundo por clip; también es viable en GPU de datacenter (A100, H100) aunque sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en CPU y dispositivos de borde.
- Opciones de despliegue: `transformers.pipeline` con `chunk_length_s=30`; al ser un Whisper estándar es compatible con los formatos y runners habituales de Whisper (por ejemplo, conversión a GGUF para llama.cpp/whisper.cpp y despliegue con servidores de inferencia compatibles con Transformers), si bien el autor solo documenta el uso vía pipeline.
- Latencia y throughput: el autor indica tiempo real en CPU y por debajo del segundo en GPU modesta; no se publican cifras de throughput (tokens/s o RTF) medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| whisper-tiny-hinglish (este) | 37,7 M | 30 s por segmento | hindi, inglés, hinglish | MIT | Salida romana directa, sin transliteración |
| openai/whisper-tiny | 39 M | 30 s por segmento | multilingüe (99 idiomas) | MIT | Modelo base; salida en script nativo (devanagari para hindi) |
| openai/whisper-small | 244 M | 30 s por segmento | multilingüe | MIT | Mayor precisión, más coste computacional; requiere romanización posterior |

No se dispone de datos de rendimiento comparativo (WER) entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Precisión propia de un modelo pequeño: errores esperables en audio con ruido, habla rápida, acentos fuertes, hablantes solapados o jerga de dominio.
- Deriva ortográfica en inglés: palabras poco comunes pueden salir con grafía fonética (`crackers` → `crakers`) por el sesgo hacia el acento indio y el peso del hindi en el entrenamiento.
- La romanización es fonética, no canónica: variantes como `hai`/`hain` o `ki`/`kii` son legítimas y no hay una grafía única correcta.
- Formato corto: entrenado con utterances de hasta ~20 s; la calidad en grabaciones muy largas no está probada.
- Puntuación y mayúsculas poco fiables: la salida está ligeramente puntuada como máximo.
- Alcance lingüístico limitado a hindi, inglés e hinglish con acento indio; otras lenguas indicas quedan fuera.
- Dominio restringido a habla leída o guiada; el habla de campo lejano, telefonía y ruido de fondo intenso está infrarrepresentada.
- Riesgo de alucinación en transcripciones: como todo modelo generativo de ASR, puede producir texto plausible no presente en el audio, especialmente con silencios o ruido.
- Licencia MIT para los pesos, pero los datos de entrenamiento incluyen MUCS 2021 (CC BY-SA 4.0); la aplicación de la cláusula ShareAlike a los pesos derivados es jurídicamente discutida, por lo que conviene revisarla antes de uso comercial.
- Sesgos potenciales derivados de los corpus (acento indio, habla leída, posible desequilibrio de género y edad en HiACC y Common Voice), no cuantificados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhishekgautamm/whisper-tiny-hinglish
- Modelo base: https://huggingface.co/openai/whisper-tiny
- LIPI (romanizador devanagari→romano usado en preparación de datos): https://github.com/ABHISHEKgauti25/lipi
- HiACC (corpus): https://doi.org/10.5281/zenodo.15551669
- MUCS 2021 Hindi-English (OpenSLR SLR104): https://openslr.org/104/
