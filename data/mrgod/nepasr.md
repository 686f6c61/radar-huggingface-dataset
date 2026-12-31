# MRGod/NepASR

## Resumen

NepASR es un modelo de reconocimiento automático del habla (ASR) para nepalí, desarrollado por MRGod como un fine-tuning de TelegramMessenger/TinyASR. Utiliza una arquitectura Zipformer con cabeza CTC sobre caracteres devanagari y cuenta con 56.991.691 parámetros totales, lo que lo convierte en un sistema ligero pensado para inferencia offline incluso en CPU.

El modelo resuelve la transcripción de audio en nepalí a texto devanagari, un idioma con relativamente pocos recursos ASR de calidad. Su relevancia radica en que ofrece una alternativa de código abierto (licencia Apache 2.0) con un checkpoint compacto de 40,69 MiB que puede ejecutarse localmente sin GPU, y un checkpoint completo en FP32 de 217,51 MiB para evaluación y ajuste fino.

El modelo ha sido entrenado y evaluado sobre Google OpenSLR 54 (nepalí) con una partición disjunta por hablante, reportando un CER de 6,82% y un WER de 29,38% sobre 9.241 clips de test. Su tamaño reducido y su licencia permisiva lo hacen adecuado para aplicaciones de transcripción en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (encoder) + cabeza CTC sobre caracteres devanagari |
| Parametros totales | 56.991.691 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (checkpoint completo); checkpoint compacto de 40,69 MiB expandido a FP32 en memoria |
| Idiomas soportados | nepalí (ne), escritura devanagari |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

NepASR se construye sobre TelegramMessenger/TinyASR, combinando un encoder Zipformer con una cabeza CTC que emite caracteres del alfabeto devanagari para nepalí. El modelo cuenta con 56.991.691 parámetros y se distribuye en dos checkpoints: `best.safetensors` (217,51 MiB, FP32 completo) para evaluación y ajuste fino, y `nepali.compact.safetensors` (40,69 MiB, un 81,3% más pequeño) orientado a CPU y a la aplicación web local, que se expande a FP32 en memoria durante la inferencia.

El entrenamiento se realizó sobre Google OpenSLR 54 (nepalí) con una partición disjunta por hablante: 143.602 clips de entrenamiento (479 hablantes), 5.028 clips de validación (16 hablantes) y 9.241 clips de test (32 hablantes). No se dispone de información sobre el número total de tokens, la composición exacta del dataset ni sobre si se aplicaron técnicas de RLHF o DPO. El autor publica notas completas de entrenamiento en el repositorio de GitHub del proyecto.

## Capacidades

- Transcripción de voz a texto en nepalí con salida en escritura devanagari.
- Reconocimiento automático del habla offline, sin necesidad de conexión a red.
- Inferencia en CPU gracias al checkpoint compacto de 40,69 MiB.
- Evaluación y ajuste fino adicional mediante el checkpoint FP32 completo.
- Integración en una aplicación web local con micrófono incluida en el repositorio del proyecto.
- No se dispone de información sobre soporte de tool calling, capacidades de agente, modo de razonamiento, visión, audio distinto de ASR ni otras capacidades multilingües más allá del nepalí.

## Casos de uso

- Transcripción de audio en nepalí en dispositivos sin GPU: el checkpoint compacto de 40,69 MiB permite ejecutar la inferencia en CPU con requisitos mínimos de memoria, adecuado para equipos de bajo coste o entornos embebidos.
- Aplicación web local de dictado por micrófono: el repositorio incluye `web/mic.py`, que permite transcribir voz en tiempo real desde el navegador sin enviar datos a servicios externos.
- Subtitulado de contenido audiovisual en nepalí: el modelo convierte pistas de audio en texto devanagari, útil para accesibilidad y documentación de vídeos o grabaciones.
- Digitalización de archivos de voz históricos: permite transcribir grabaciones almacenadas en nepalí para su indexación y búsqueda posterior.
- Investigación en ASR de bajos recursos: al estar construido sobre TinyASR y publicar notas de entrenamiento, sirve como base para experimentos de ajuste fino en nepalí u otros idiomas con escritura similar.
- Integración en pipelines de procesamiento por lotes: el checkpoint FP32 de 217,51 MiB puede procesar grandes volúmenes de clips de forma offline en servidores sin GPU dedicada.
- Evaluación comparativa de sistemas ASR: los resultados reportados sobre OpenSLR 54 (CER 6,82%, WER 29,38%) permiten usar el modelo como referencia en benchmarks de nepalí.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Checkpoint | Split | CER | WER | Loss |
|---|---|---|---|---|
| `best.safetensors` (FP32) | 9.241 clips de test (OpenSLR 54, nepalí) | 6,82% | 29,38% | 0,2601 |
| `best.safetensors` (FP32) | Muestra de 18 clips | 7,12% | 33,33% | no disponible |
| `nepali.compact.safetensors` | Muestra de 18 clips | 7,46% | 33,33% | no disponible |

En la muestra de 18 clips, los checkpoints compacto y FP32 produjeron 17/18 transcripciones idénticas. No se han publicado resultados de benchmarks comparativos con otros modelos ASR en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint compacto de 40,69 MiB se expande a FP32 en memoria, por lo que el consumo de RAM será del orden de cientos de megabytes.
- GPU recomendadas: no disponible; el modelo está diseñado para ejecutarse en CPU.
- Cabe en GPU consumer: sí, cualquier GPU con al menos unos pocos cientos de MB de VRAM podría ejecutarlo, aunque no se especifican requisitos concretos.
- Opciones de despliegue: inferencia offline en CPU mediante los scripts del repositorio (aplicación web local con `python web/mic.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El modelo base TelegramMessenger/TinyASR es la referencia directa, pero no se han publicado métricas comparativas entre ambos en la documentación disponible.

| Modelo | Parametros | Contexto | CER (OpenSLR 54) | WER (OpenSLR 54) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NepASR | 56.991.691 | no disponible | 6,82% | 29,38% | Apache 2.0 | Hugging Face y GitHub |
| TelegramMessenger/TinyASR | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados; no han sido validados de forma independiente.
- El modelo solo soporta nepalí; no se ha documentado rendimiento en otros idiomas ni en code-switching.
- El WER del 29,38% sobre el conjunto de test indica un margen de error considerable en transcripciones largas o con ruido.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación en ASR ni comportamiento en dominios fuera del dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero no se han documentado restricciones adicionales ni condiciones de atribución específicas más allá de las de la propia licencia.
- El checkpoint compacto presenta un CER ligeramente superior (7,46% frente a 7,12% en la muestra de 18 clips), por lo que en aplicaciones sensibles a la precisión conviene usar el checkpoint FP32.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar despliegues en producción sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MRGod/NepASR
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Repositorio GitHub (código, informe y aplicación web): https://github.com/bhagwanprasai/NepASR
- Informe de entrenamiento: https://github.com/bhagwanprasai/NepASR/blob/main/docs/REPORT.md
- Dataset Google OpenSLR 54 (nepalí): no se proporciona enlace directo en la información disponible.
