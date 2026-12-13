# AxionLabsAI/solan-stt-148m

## Resumen

Solan STT es un modelo de reconocimiento automático del habla (ASR) en inglés de 148 millones de parámetros desarrollado por Sennoric (publicado en Hugging Face bajo la organización AxionLabsAI). Se trata de un modelo entrenado desde cero, sin reutilizar pesos de terceros, pensado para dictado en dispositivo. Es el motor que impulsa la función de dictado de Solan chat, donde se ejecuta en el navegador y el audio no abandona el dispositivo del usuario.

La arquitectura combina un codificador de estilo Conformer sobre características log-mel de 64 bandas con una cabeza CTC, y un decodificador de atención transformer sobre un vocabulario SentencePiece de 1.024 piezas. El modelo se distribuye principalmente en formato ONNX cuantizado a int8 (163 MB en total), lo que lo hace adecuado para inferencia en entornos con recursos limitados.

Su relevancia radica en su tamaño compacto, su licencia Apache 2.0 y su enfoque from-scratch, que lo convierten en una opción interesante para integrar transcripción en inglés en aplicaciones locales o web sin depender de servicios en la nube. No obstante, su rendimiento en audio ruidoso (28,36 % de WER en URGENT 2024) limita su uso a escenarios controlados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador Conformer-style con cabeza CTC + decodificador de atención transformer |
| Parámetros totales | 147,9 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | clips de hasta ~22 segundos; audio más largo se corta en puntos de silencio |
| Tipos de cuantización | int8 (ONNX) y precisión completa (ONNX y fp16 en PyTorch) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8 y fp32), PyTorch fp16 (.pt) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura híbrida de dos componentes: un codificador de estilo Conformer que procesa características log-mel de 64 bandas (16 kHz, salto de 20 ms) y una cabeza CTC, junto con un decodificador de atención transformer que opera sobre un vocabulario SentencePiece de 1.024 piezas. La salida se restringe a palabras en inglés en minúsculas y apóstrofos, sin puntuación ni mayúsculas.

El entrenamiento se realizó desde cero con aproximadamente 10.300 horas de habla en inglés procedentes de LoquaciousSet (fuentes CC-BY y CC0) y AMI (CC-BY 4.0). El proceso constó de una primera ejecución de 40 minutos en una NVIDIA B200 y una segunda de 10,3 horas en una NVIDIA A100 de 80 GB, con 89.067 pasos y 58.745 horas de audio vistas (unas 5,7 pasadas sobre los datos). No se menciona el uso de RLHF ni DPO; el entrenamiento se orienta a la optimización directa de la transcripción.

## Capacidades

- Transcripción de voz a texto en inglés (ASR) sobre audio de hasta ~22 segundos por clip.
- Salida en minúsculas con apóstrofos, sin puntuación ni mayúsculas.
- Inferencia en dispositivo mediante ONNX Runtime (int8 o precisión completa).
- Ejecución en navegador (es el motor del dictado de Solan chat).
- No soporta tool calling ni function calling (no es un modelo de lenguaje generativo).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio más allá de la transcripción.
- Multilingüismo: únicamente inglés.

## Casos de uso

- Dictado en aplicaciones web: el modelo puede ejecutarse en el navegador con ONNX Runtime y transcribir la voz del usuario sin enviar audio a un servidor, gracias a su tamaño int8 de 163 MB y a que el audio no sale del dispositivo.
- Transcripción de reuniones en inglés: adecuado para audio de salas con calidad media, con un WER del 12,30 % en AMI, siempre que se acepte la ausencia de puntuación y mayúsculas.
- Subtitulado de llamadas de resultados: con un WER del 18,98 % en Earnings-22, puede usarse para generar borradores de transcripción que luego revise un humano.
- Procesamiento por lotes de audio corto: para clips de hasta 22 segundos (notas de voz, comandos, fragmentos de podcast), con un WER del 10,77 % en el conjunto de test reservado.
- Integración en pipelines de accesibilidad: transcripción local de voz a texto para personas con dificultades motoras, sin dependencia de la nube y con licencia Apache 2.0 para uso comercial.
- Prototipado e investigación en ASR: al incluir el código de entrenamiento (`pytorch/solan_stt.py`) y los registros de resultados, sirve como base reproducible para experimentos con Conformer + CTC + decodificador de atención.
- Aplicaciones de transcripción offline en dispositivos de bajos recursos: el formato int8 y el script autónomo `transcribe.py` facilitan el despliegue en entornos sin GPU dedicada.

## Benchmarks y rendimiento

Tasa de error de palabras (WER, menor es mejor), decodificador de atención con decodificación greedy y texto normalizado a palabras en minúsculas:

| Conjunto de test | WER |
|---|---|
| Test reservado (2.000 clips no vistos) | 10,77 % |
| AMI (reuniones) | 12,30 % |
| Earnings-22 (llamadas de resultados) | 18,98 % |
| GigaSpeech | 13,70 % |
| SPGISpeech | 6,08 % |
| URGENT 2024 (habla ruidosa) | 28,36 % |
| VoxPopuli | 5,63 % |
| Media de los seis conjuntos públicos | 14,17 % |

Nota: los seis conjuntos públicos se evaluaron sobre los datos de test del Open ASR Leaderboard, pero la media de 14,17 % no es la media oficial del leaderboard (que incluye un séptimo conjunto y otra versión de Earnings-22). No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 147,9 M de parámetros, el modelo int8 (163 MB) cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; el entrenamiento usó una NVIDIA B200 y una A100 de 80 GB, pero la inferencia no requiere GPU dedicada.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~1 GB de memoria libre; también funciona en CPU con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (principal), script `transcribe.py` incluido, checkpoint PyTorch fp16. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a ASR).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia de categoría, el modelo se sitúa en el segmento de ASR compacto en inglés (≈150 M de parámetros, licencia Apache 2.0, distribución ONNX), pero no se dispone de datos de otros modelos para establecer una comparación rigurosa de parámetros, contexto, rendimiento o disponibilidad.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas.
- Sin puntuación ni mayúsculas: la salida son palabras en minúsculas y apóstrofos, lo que limita su uso directo en documentos formales.
- Precisión degradada en ruido intenso, acentos marcados y conversaciones cruzadas (WER del 28,36 % en URGENT 2024).
- Riesgo de alucinación y errores de transcripción: el autor advierte explícitamente de no usarlo donde una palabra incorrecta pueda causar daños sin revisión humana.
- Contexto limitado a clips de ~22 segundos; el audio más largo se corta en puntos de silencio, lo que puede fragmentar transcripciones.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las condiciones de los datasets de entrenamiento (LoquaciousSet CC-BY/CC0 y AMI CC-BY 4.0) si se redistribuye el modelo.
- Sin datos de sesgos conocidos publicados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AxionLabsAI/solan-stt-148m
- Sitio del autor (Sennoric): https://sennoric.com
- Solan chat: https://sennoric.com/chat
- Open ASR Leaderboard (datos de test): https://huggingface.co/datasets/hf-audio/open-asr-leaderboard
- Dataset LoquaciousSet: https://huggingface.co/datasets/speechbrain/LoquaciousSet
- Dataset AMI: https://huggingface.co/datasets/edinburghcstr/ami
