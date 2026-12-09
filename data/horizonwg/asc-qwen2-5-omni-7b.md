# HorizonWg/ASC-Qwen2.5-Omni-7B

## Resumen

ASC-Qwen2.5-Omni-7B es un ajuste fino (finetune) del modelo multimodal Qwen/Qwen2.5-Omni-7B desarrollado por el autor HorizonWg. El checkpoint adapta el modelo base para implementar Anchor-Segment Consolidation (ASC), una tecnica de compresion de tokens orientada a la comprension eficiente de video en modelos omni (audio + vision + texto). ASC utiliza la saliencia de audio y visual para determinar los limites de segmentos de video, poda parches redundantes antes del codificador de vision y consolida tokens de audio alrededor de anclas relevantes.

La propuesta se enmarca en el articulo "Anchor-Segment Consolidation for Token-Efficient Omni-Model Video Understanding", aceptado en AAAI 2027. El objetivo es reducir el coste computacional de la inferencia sobre video sin degradar la calidad de las respuestas: segun la model card, el checkpoint retiene el 50% de los tokens visuales y el 50% de los tokens de audio en el punto de operacion reportado, lo que se traduce en una reduccion de latencia de aproximadamente 2,17x en TTFT solo GPU y en una reduccion del pico de memoria GPU de 28,9 GB a 22,1 GB sobre una NVIDIA H200.

El modelo hereda la arquitectura omni del Qwen2.5-Omni-7B (procesamiento conjunto de texto, imagen, audio y video) y anade el modulo ASC-ViT con embeddings de fotograma aprendidos. El repositorio contiene 10.732.245.888 parametros en formato safetensors y ocupa 22,4 GB. Es relevante para investigadores y desarrolladores que necesiten desplegar comprension de video multimodal con latencias y memoria reducidas, manteniendo la calidad del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal omni (base Qwen2.5-Omni) con modulo ASC-ViT para compresion de tokens |
| Parametros totales | 10.732.245.888 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | licencia upstream de Qwen reproducida en el archivo LICENSE del repositorio (no se especifica el identificador exacto) |
| Formato de pesos | safetensors (incluye frame_embeddings.safetensors) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen2.5-Omni-7B, un modelo omni que procesa texto, audio, imagen y video de forma conjunta. Sobre esa base, el autor introduce Anchor-Segment Consolidation, un mecanismo que opera en dos fases: primero determina los limites de segmentos de video a partir de la saliencia de audio y visual, y despues poda parches redundantes antes de que entren al codificador de vision (ViT). Los parches supervivientes de cada segmento se codifican de forma conjunta, y los tokens de audio se consolidan alrededor de anclas salientes.

El checkpoint incluye los embeddings de fotograma aprendidos que utiliza ASC-ViT (archivo frame_embeddings.safetensors), que deben mantenerse junto a los shards de pesos y los archivos del procesador en una copia local. En el punto de operacion reportado se retiene el 50% de los tokens visuales y el 50% de los tokens de audio. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Comprension de video multimodal: responde preguntas sobre el contenido de un video combinando informacion visual y auditiva.
- Comprension de audio: hereda las capacidades de audio del modelo base Qwen2.5-Omni.
- Procesamiento de imagen y texto: al estar basado en Qwen2.5-Omni, conserva las capacidades multimodales del modelo original.
- Compresion eficiente de tokens: poda parches visuales redundantes y consolida tokens de audio, reduciendo el coste de inferencia sobre video.
- Generacion de texto y razonamiento: capacidades heredadas del modelo base (no se detallan especificamente en la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de video de vigilancia: el modelo puede procesar secuencias largas con menor coste de tokens visuales, lo que permite resumir o detectar eventos en grabaciones extensas manteniendo la latencia controlada gracias a la poda de parches redundantes.
- Descripcion automatica de videos para accesibilidad: generar descripciones y subtitulos combinando pistas visuales y de audio, con un TTFT reducido que mejora la experiencia en aplicaciones interactivas.
- Moderacion de contenido audiovisual: clasificar y describir contenido de video subido por usuarios, aprovechando la consolidacion de tokens de audio para detectar discurso relevante sin procesar todo el audio.
- Asistentes de videollamadas y reuniones: resumir reuniones grabadas combinando audio (voz) y video (presentaciones, gestos), con menor pico de memoria GPU (22,1 GB frente a 28,9 GB) para despliegues en infraestructura mas ajustada.
- Investigacion en eficiencia multimodal: servir como checkpoint de referencia para reproducir y extender los resultados del articulo ASC, comparando calidad y latencia frente al modelo base con tokens completos.
- Busqueda semantica sobre archivos de video: indexar y responder consultas sobre bibliotecas de video, donde la reduccion de tokens visuales y de audio abarata el coste por minuto procesado.
- Prototipado de pipelines omni en produccion: integrar el checkpoint en scripts de inferencia (infer.py del repositorio ASC-Token-Compress) para validar latencias y calidad antes de escalar a modelos mayores de la misma familia (ASC-Qwen3-Omni-30B-A3B).

## Benchmarks y rendimiento

Resultados reportados en la model card (punto de operacion con 50% de tokens visuales y 50% de tokens de audio, medidos en una NVIDIA H200 de 141 GB):

| Metrica de eficiencia | Tokens completos | ASC |
|---|---:|---:|
| Latencia ViT | 939 ms | 423 ms |
| TTFT total solo GPU | 2.561 ms | 1.182 ms |
| Aceleracion solo GPU | 1,00x | 2,17x |
| TTFT extremo a extremo | 3.247 ms | 1.868 ms |
| Pico de memoria GPU | 28,9 GB | 22,1 GB |

| Benchmark | Tokens completos | ASC |
|---|---:|---:|
| VideoMME | 70,6 | 70,6 |
| VideoMME v2 | 32,2 | 32,2 |
| DailyOmni | 63,5 | 65,8 |
| WorldSense | 51,0 | 50,1 |
| OmniVideoBench | 39,2 | 39,8 |
| Puntuacion media | 51,3 | 51,7 |

## Requisitos de hardware

- VRAM estimada para inferencia: el pico de memoria GPU reportado es de 22,1 GB con ASC y 28,9 GB con tokens completos, medido en una NVIDIA H200.
- GPU recomendadas: NVIDIA H200 (usada en las mediciones del articulo); por el pico de memoria, se requiere una GPU con al menos 24 GB de VRAM para el checkpoint en precision de referencia.
- GPU de consumo: una RTX 4090 (24 GB) queda en el limite para el punto de operacion ASC (22,1 GB de pico); no se documenta comportamiento en GPUs con menos memoria ni variantes cuantizadas.
- Opciones de despliegue: el autor proporciona un script de inferencia (infer.py) del repositorio ASC-Token-Compress; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: TTFT extremo a extremo de 1.868 ms y TTFT solo GPU de 1.182 ms en H200 con ASC; latencia ViT de 423 ms. No se reporta throughput de generacion (tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ASC-Qwen2.5-Omni-7B | 10.732.245.888 | no disponible | Compresion de tokens en video omni | Licencia upstream de Qwen | Hugging Face (HorizonWg) |
| Qwen/Qwen2.5-Omni-7B | no disponible en la informacion | no disponible | Omni multimodal base | Licencia Qwen | Hugging Face (Qwen) |
| ASC-Qwen3-Omni-30B-A3B | no disponible en la informacion | no disponible | Misma tecnica ASC sobre base mayor | no disponible | Hugging Face (HorizonWg) |

## Limitaciones y advertencias

- El checkpoint es un finetune de investigacion con muy poca adopcion (27 descargas, 1 like en el momento de la consulta), por lo que no hay validacion externa de su robustez.
- La licencia no se especifica con un identificador concreto; el autor indica que el archivo LICENSE reproduce la licencia upstream de Qwen, por lo que las restricciones de uso comercial dependen de dicha licencia.
- No se documentan sesgos conocidos, tasas de alucinacion ni comportamiento en idiomas distintos de los del modelo base.
- La tecnica ASC poda el 50% de los tokens visuales y de audio; aunque la puntuacion media mejora ligeramente (51,7 frente a 51,3), WorldSense empeora (50,1 frente a 51,0), lo que sugiere perdida de informacion en algunos escenarios.
- Requiere mantener frame_embeddings.safetensors junto a los shards de pesos y los archivos del procesador; una copia local incompleta puede impedir la inferencia correcta.
- No se publican datos sobre cuantizacion, por lo que el despliegue en GPUs de consumo con menos de 24 GB de VRAM no esta validado.
- El checkpoint esta disenado para el pipeline de inferencia del repositorio ASC-Token-Compress; no se garantiza su funcionamiento con otros runners multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HorizonWg/ASC-Qwen2.5-Omni-7B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Omni-7B
- Checkpoint complementario: https://huggingface.co/HorizonWg/ASC-Qwen3-Omni-30B-A3B
- Codigo: https://github.com/HorizonWg/ASC-Token-Compress
- Articulo: Wang et al. "Anchor-Segment Consolidation for Token-Efficient Omni-Model Video Understanding", AAAI 2027 (sin enlace directo en la informacion disponible)
