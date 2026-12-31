# aimlapi/MiniCPM-o-5_5-Uncensored-Abliterated-GGUF

## Resumen

MiniCPM-o 5.5 Uncensored Abliterated GGUF es una cuantización en formato GGUF del modelo multimodal MiniCPM-o 5.5 de OpenBMB, publicada por aimlapi, en la que se han eliminado (abliterated) los mecanismos de rechazo para reducir las negativas a responder. El modelo base es un modelo any-to-any de 35.000 millones de parámetros totales con 3.000 millones activos por token (arquitectura MoE) y una ventana de contexto de 262.144 tokens, orientado a conversación en tiempo real con voz y vídeo de forma bidireccional (full-duplex).

El problema que resuelve es doble: por un lado, el modelo original habilita interacción continua por voz y vídeo con baja latencia; por otro, esta variante busca eliminar los rechazos del modelo alineado, algo relevante para investigadores que estudian el comportamiento de modelos sin restricciones o para aplicaciones donde las políticas de seguridad del modelo base resultan demasiado restrictivas.

Es relevante ahora porque el repositorio se anuncia con los pesos "próximos" (listado de archivos planificado: IQ2_M, IQ3_S, Q4_K_M y Q5_K_M), y porque el ecosistema llama.cpp ya soporta el modelo base desde la build b13762 para texto e imagen, mientras que voz y vídeo en directo requieren llama.cpp-omni. En el momento de redactar esta ficha, el repositorio tiene 0 descargas y 0 likes, por lo que la disponibilidad efectiva de los archivos debe verificarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal any-to-any (full-duplex, voz y vídeo en directo) sobre modelo base MiniCPM-o 5.5 |
| Parametros totales | 35B (dato del modelo base) |
| Parametros activos | 3B por token (dato del modelo base) |
| Longitud de contexto | 262K tokens (dato del modelo base) |
| Tipos de cuantizacion | GGUF: IQ2_M, IQ3_S, Q4_K_M, Q5_K_M (planificados, pueden cambiar tras pruebas) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado desde openbmb/MiniCPM-o-5_5) |

## Arquitectura y entrenamiento

El modelo deriva de openbmb/MiniCPM-o-5_5, un modelo multimodal any-to-any con arquitectura MoE de 35B parámetros totales y 3B activos por token, con una ventana de contexto de 262.144 tokens. Su rasgo diferencial es la operación full-duplex: mantiene conversaciones de voz y vídeo en directo y sigue escuchando mientras habla. Esta variante concreta es una edición abliterada y cuantizada a GGUF; no se dispone de datos sobre el proceso de abliteración (número de capas/direcciones modificadas, dataset usado) ni sobre el entrenamiento del modelo base (tokens de entrenamiento, composición del dataset, uso de RLHF/DPO) en la información proporcionada.

La cuantización se apoya en el formato GGUF para su despliegue con llama.cpp. Según la model card, llama.cpp abre MiniCPM-o 5.5 desde la build b13762 para texto e imagen únicamente, mientras que la voz y el vídeo en directo requieren llama.cpp-omni (fork de tc-mb). El repositorio no incluye todavía el comando de lanzamiento ni los archivos finales, y los conteos de rechazos del modelo original frente al editado se publicarán junto a los archivos; la model card advierte de que pueden quedar algunos rechazos.

Como referencia de escala, OpenBMB publica un Q4_K_M del modelo original de 21,17 GB, a los que se suman unos 3,5 GB de archivos de voz y visión.

## Capacidades

- Generación de texto e interacción multimodal any-to-any (texto, imagen, voz y vídeo, según el modelo base).
- Conversación full-duplex: escucha y habla de forma simultánea en la modalidad de voz/vídeo en directo.
- Contexto largo de 262K tokens para conversaciones extensas o documentos largos.
- Multilingüe limitado a inglés y chino.
- Edición abliterada orientada a reducir los rechazos; no se garantiza la eliminación completa (la model card señala que pueden permanecer algunos).
- El soporte de tool calling, function calling, agentes y razonamiento multi-paso no está documentado en la información proporcionada (no disponible).
- El modo thinking explícito no está documentado en la información proporcionada (no disponible).

## Casos de uso

- Asistentes de voz en tiempo real: el modelo base mantiene conversación full-duplex y sigue escuchando mientras habla, lo que permite agentes telefónicos o de atención al cliente con solapamiento de turnos y baja latencia percibida.
- Análisis de vídeo en directo: con soporte de vídeo y contexto de 262K tokens, puede procesar flujos continuos para supervisión de entornos, accesibilidad o descripción en directo de escenas.
- Investigación sobre alineación y censura: la edición abliterada permite comparar respuestas del modelo alineado frente al editado y medir el efecto de la abliteración en tasas de rechazo, sesgos y calidad.
- Transcripción y descripción combinadas: al ser any-to-any, puede consumir audio e imagen y devolver texto o audio, útil en pipelines de accesibilidad o documentación multimedia.
- Documentos e imágenes de gran extensión: con 262K tokens de contexto puede resumir o responder preguntas sobre documentos largos junto con imágenes asociadas, en despliegue local con llama.cpp.
- Prototipado en entornos sin GPU de gran tamaño: las cuantizaciones IQ2_M/IQ3_S/Q4_K_M permiten ejecutar el modelo en equipos con recursos limitados mediante llama.cpp, sacrificando calidad frente a los pesos originales.
- Evaluación comparativa de cuantizaciones: el repositorio prevé varias cuantizaciones (IQ2_M a Q5_K_M) que permiten medir el compromiso calidad/tamaño en un mismo modelo multimodal.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo original (MiniCPM-o 5.5), según OpenBMB; aimlapi no ha re-ejecutado las pruebas y advierte de que una versión cuantizada obtendrá resultados distintos. No hay benchmarks de esta variante abliterada cuantizada.

| Benchmark | MiniCPM-o 5.5 | GPT-Live-1 | Gemini 4 Live | Doubao-Seed-Realtime-1.0 |
|---|---:|---:|---:|---:|
| Omni-StreamingEval | 76.6 | – | 48.9 | 61.5 |
| OmniInteract | 54.4 | – | 46.9 | 65.2 |
| FDB v1.5 | 86.4 | 80.1 | 49.3 | 61.3 |
| FDB v3 | 60.0 | 45.0 | 59.0 | 56.0 |

Las pruebas cubren conversación de voz y vídeo en directo, y las puntuaciones proceden de OpenBMB.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial para esta variante. Como referencia, el Q4_K_M del modelo original pesa 21,17 GB, más unos 3,5 GB de archivos de voz y visión, lo que sitúa el requisito en torno a 24-25 GB de VRAM para Q4_K_M con componentes multimodales; las cuantizaciones IQ2_M e IQ3_S reducirán sustancialmente ese requisito, pero no se han publicado tamaños exactos.
- GPU recomendadas: no se especifican en la información proporcionada. Por tamaño de pesos, Q4_K_M con voz y vídeo requiere GPUs de 24 GB o más (por ejemplo, RTX 4090, A6000, L40S) o inferencia en memoria unificada/CPU+GPU con llama.cpp.
- Cabe en GPU de consumo: sí, previsiblemente, para cuantizaciones bajas (IQ2_M/IQ3_S) mediante descarga a CPU con llama.cpp; Q4_K_M completo con voz y vídeo excede 24 GB de VRAM.
- Opciones de despliegue: llama.cpp desde la build b13762 (solo texto e imagen en el modelo base); llama.cpp-omni (fork tc-mb) para voz y vídeo en directo. No se documentan vLLM, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 Uncensored Abliterated GGUF (esta ficha) | 35B totales / 3B activos | 262K | Any-to-any, full-duplex | Apache 2.0 | GGUF planificado, pesos "próximos", 0 descargas |
| MiniCPM-o 5.5 (openbmb) | 35B totales / 3B activos | 262K | Any-to-any, full-duplex | Apache 2.0 | Pesos y GGUF oficiales disponibles |
| GPT-Live-1 | no disponible | no disponible | Conversación en directo | Propietaria (servicio) | API |
| Gemini 4 Live | no disponible | no disponible | Conversación en directo | Propietaria (servicio) | API |
| Doubao-Seed-Realtime-1.0 | no disponible | no disponible | Conversación en directo | Propietaria (servicio) | API |

En los benchmarks publicados por OpenBMB, el modelo base supera a los modelos en directo comparados en Omni-StreamingEval, FDB v1.5 y FDB v3, y queda por detrás de Doubao-Seed-Realtime-1.0 en OmniInteract (54,4 frente a 65,2).

## Limitaciones y advertencias

- Disponibilidad: el repositorio anuncia los pesos como "próximos"; en la fecha de la ficha no hay archivos verificados ni descargas, y la lista de cuantizaciones puede cambiar tras las pruebas.
- La abliteración reduce los rechazos, pero la model card advierte de que pueden quedar algunos; no hay conteos publicados todavía.
- No se han publicado métricas de esta variante abliterada y cuantizada; los benchmarks de la tabla son del modelo original y no son directamente aplicables.
- Riesgo de alucinación y de contenido inapropiado: al eliminar los mecanismos de rechazo se reduce la protección frente a solicitudes nocivas, sesgos o errores; requiere filtros y supervisión adicionales en producción.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Las cuantizaciones IQ2_M e IQ3_S pueden degradar la calidad y la coherencia multimodal del modelo original.
- Voz y vídeo en directo no funcionan con llama.cpp estándar: dependen de llama.cpp-omni, un fork externo, lo que afecta al mantenimiento y al soporte en producción.
- La edición proviene de un tercero (aimlapi) y no de OpenBMB; aunque la licencia declarada es Apache 2.0, conviene verificar las condiciones de uso comercial de la variante publicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aimlapi/MiniCPM-o-5_5-Uncensored-Abliterated-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- GGUF oficial del modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf
- Guía de despliegue con llama.cpp-omni: https://github.com/OpenSQZ/MiniCPM-V-CookBook/blob/main/deployment/llama.cpp-omni/minicpmo_5_5_llamacpp_omni.md
- llama.cpp (release b13762): https://github.com/ggml-org/llama.cpp/releases/tag/b13762
- llama.cpp-omni: https://github.com/tc-mb/llama.cpp-omni
- API de modelos sin censura de aimlapi: https://aimlapi.com/uncensored-ai
- Discord de soporte: https://discord.gg/pnv9K7D3Dg
