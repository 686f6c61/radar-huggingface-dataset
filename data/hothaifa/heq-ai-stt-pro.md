# Hothaifa/heq-ai-stt-pro

## Resumen

heq-ai-stt-pro es un modelo de reconocimiento automático del habla (ASR) especializado en árabe y, de forma más concreta, en recitaciones coránicas. Lo desarrolla Hothaifa Eqbal dentro del proyecto HEQ-AI / HEQ WERDK y se distribuye con licencia Apache 2.0. Se trata de un ajuste fino completo (full fine-tuning) del modelo base openai/whisper-small, por lo que hereda su arquitectura encoder-decoder transformer orientada a tareas de transcripción.

El modelo tiene 241.734.912 parámetros (aproximadamente 244 M, coherente con whisper-small) y su propósito declarado es convertir audio de recitación coránica y habla árabe en texto árabe ortográfico "limpio", es decir, sin diacríticos (tashkil). El autor reporta un WER del 20,68 % sobre un conjunto de recitaciones "variadas y complejas", aunque no se detalla la composición exacta de dicho conjunto de evaluación.

Su relevancia es acotada pero clara: cubre un nicho (ASR árabe coránico) poco atendido por los modelos generalistas, con un tamaño reducido que permite desplegarlo en hardware modesto. No obstante, el número de descargas (59) y la ausencia de benchmarks públicos independientes aconsejan tratarlo como un modelo experimental o de nicho más que como una solución de producción validada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small, ajuste fino completo) |
| Parámetros totales | 241.734.912 (~244 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper small trabaja con ventanas de audio de 30 s) |
| Tipos de cuantización | no disponible (pesos en safetensors; admite cuantización estándar de Whisper vía herramientas externas) |
| Idiomas soportados | árabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-small, un transformer encoder-decoder con atención estándar diseñado para ASR multilingüe y entrenado originalmente sobre grandes corpus de audio supervisado. Sobre esa base, el autor declara haber realizado un full fine-tuning (actualización de todos los pesos) empleando GPUs A100 y datos de audio procedentes de la red "HEQ-CDN". No se especifica el volumen de horas de audio, la composición del dataset, ni si se aplicaron técnicas de aumento de datos, regularización o decodificación especulativa.

Tampoco se documenta el uso de RLHF, DPO ni ningún proceso de alineación posterior; en ASR estos mecanismos no son habituales, pero la model card no aporta detalles sobre la estrategia de entrenamiento más allá del ajuste fino supervisado. La innovación principal es la especialización en dominio (recitación coránica) y la normalización de salida a texto sin diacríticos, lo que simplifica el post-procesado para aplicaciones de transcripción.

## Capacidades

- Transcripción de audio a texto en árabe, con salida en ortografía árabe sin diacríticos (tashkil).
- Reconocimiento de recitación coránica, incluyendo variaciones de entonación y estilo de recitadores.
- Reconocimiento de habla árabe general, aunque el foco declarado es el dominio coránico.
- Procesamiento de audio en ventanas de hasta 30 segundos, limitación heredada de Whisper.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje generativo de propósito general).
- No se documenta capacidad multilingüe más allá del árabe.
- No se documentan modos especiales (thinking, visión, audio de entrada adicional) distintos de la transcripción.

## Casos de uso

- Transcripción de recitaciones coránicas para aplicaciones religiosas: el modelo convierte audio de tilawa en texto sin diacríticos, adecuado para indexación o búsqueda de versículos.
- Generación de subtítulos para vídeos de recitación: con ventanas de 30 s y un WER reportado del 20,68 %, puede usarse como primera pasada de subtitulado con revisión humana posterior.
- Herramientas de aprendizaje de recitación: comparar la transcripción del modelo con el texto de referencia para detectar errores de pronunciación, asumiendo la tasa de error como límite.
- Archivado y catalogación de audio árabe: transcripción automática de grabaciones para metadatos y búsqueda textual en bibliotecas de audio.
- Asistentes de voz en árabe de nicho: integración en pipelines de ASR para comandos o dictado en aplicaciones centradas en contenido religioso.
- Investigación en ASR árabe: modelo de referencia de bajo coste (244 M) para experimentos de ajuste fino o comparación de técnicas de normalización ortográfica.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| WER (recitaciones variadas y complejas) | 20,68 % | Reportado por el autor; conjunto de evaluación no detallado |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 1 GB para los pesos (244 M de parámetros), más overhead de activaciones y audio; cómodo en GPUs de 4-8 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; A100/H100 no son necesarias para inferencia.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 4 GB de VRAM; también puede ejecutarse en CPU con latencia mayor.
- Opciones de despliegue: transformers (pipeline de ASR), faster-whisper, whisper.cpp, vLLM (soporte de Whisper), TGI (si soporta la arquitectura Whisper en la versión desplegada).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| heq-ai-stt-pro | ~244 M | ventanas de 30 s (heredado) | árabe | Apache 2.0 | Ajuste fino de whisper-small para coránico; WER 20,68 % reportado por el autor |
| openai/whisper-small | ~244 M | ventanas de 30 s | multilingüe | Apache 2.0 | Modelo base; ASR generalista, sin especialización coránica |
| openai/whisper-medium | ~769 M | ventanas de 30 s | multilingüe | Apache 2.0 | Mayor tamaño y, en general, menor WER en ASR general |
| Modelos ASR árabes especializados (p. ej. variantes de whisper ajustadas a árabe) | variable | variable | árabe | variable | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- El WER del 20,68 % es elevado para producción sin revisión humana; implica aproximadamente una palabra errónea de cada cinco en el conjunto evaluado.
- El conjunto de evaluación no está documentado, por lo que el WER reportado no es verificable de forma independiente.
- Especialización estrecha: el rendimiento en árabe general (no coránico) y en otros dialectos no está medido.
- Salida sin diacríticos: pierde información de vocalización que puede ser relevante en contextos lingüísticos o religiosos.
- Limitación de ventana de 30 s heredada de Whisper; audios largos requieren segmentación.
- Riesgo de alucinación típico de los modelos Whisper en segmentos con ruido o silencio.
- No se documentan sesgos específicos, pero al entrenarse sobre un corpus concreto ("HEQ-CDN") puede presentar sesgo hacia ese dominio y estilo de recitación.
- Licencia Apache 2.0 permite uso comercial, pero el autor recomienda revisar la licencia del modelo base; conviene citar adecuadamente openai/whisper-small.
- Modelo de nicho con muy pocas descargas y sin validación comunitaria: tratar como experimental.

## Enlaces

- Hugging Face: https://huggingface.co/Hothaifa/heq-ai-stt-pro
- Modelo base: https://huggingface.co/openai/whisper-small
- HEQ WERDK: https://heqwerdk.com
- GitHub del autor: https://github.com/HothaifaEqbal
- LinkedIn del autor: https://www.linkedin.com/in/hothaifa-eqbal-913662397
- Organización HEQ-AI en Hugging Face: https://huggingface.co/HEQ-AI
