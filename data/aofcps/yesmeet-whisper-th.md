# Aofcps/yesmeet-whisper-th

## Resumen

yesmeet-whisper-th es una distribución en formato ggml del modelo Thonburian Whisper (distill-whisper-th-large-v3), desarrollado originalmente por el Biomedical and Data Lab de la Universidad Mahidol y convertido y cuantizado por el usuario Aofcps. Se trata de un modelo de reconocimiento automático del habla (ASR) especializado en tailandés, basado en la arquitectura Whisper de OpenAI en su variante large-v3 destilada, que reduce el coste computacional manteniendo la calidad de transcripción.

El problema que resuelve es la transcripción precisa de audio en tailandés en entornos de escritorio sin conexión. El autor lo publica como artefacto listo para usar con whisper.cpp, cuantizado a q5_0, lo que reduce el peso de 1,5 GB a aproximadamente 547 MB. Está pensado para la aplicación de escritorio YesMeet!, que realiza transcripción de reuniones en el propio dispositivo.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo entrenado desde cero, sino de una conversión de formato y cuantización de un modelo existente, sin reentrenamiento ni ajuste adicional. Su interés práctico reside en la disponibilidad de pesos ggml optimizados para inferencia local en tailandés, un idioma con menos cobertura en el ecosistema ASR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3 destilado) |
| Parametros totales | no disponible (variante destilada de large-v3, sin cifra publicada en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | q5_0 (ggml); conversion intermedia a f16 |
| Idiomas soportados | tailandes (th) |
| Licencia | MIT |
| Formato de pesos | ggml (binario para whisper.cpp); original en safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es Thonburian Whisper, un fine-tuning y destilación del Whisper large-v3 de OpenAI sobre datos de tailandés, publicado por el Biomedical and Data Lab de la Universidad Mahidol (Aung et al., ICNLSP 2024). La arquitectura es la estándar de Whisper: un transformer encoder-decoder que procesa ventanas de audio de 30 segundos y genera transcripciones autorregresivamente. La variante destilada reduce el número de capas del decodificador respecto al large-v3 original, lo que disminuye el coste de inferencia.

Esta distribución concreta no introduce entrenamiento nuevo. El proceso documentado consiste en convertir los pesos safetensors a ggml f16 usando el script `convert-h5-to-ggml.py` de whisper.cpp y aplicar después `quantize` con el tipo q5_0 sobre whisper.cpp v1.8.3. No se describe ninguna fase de RLHF, DPO ni ajuste adicional. La innovación es puramente operativa: empaquetar el modelo en un formato ligero y portable para inferencia en CPU y dispositivos de escritorio.

## Capacidades

- Transcripción automática de voz en tailandés, orientada a audio de reuniones.
- Generación de texto a partir de audio con marcas de tiempo a nivel de segmento (funcionalidad propia de Whisper).
- Detección de idioma y tareas de traducción al inglés heredadas de la arquitectura Whisper (no verificadas para esta variante destilada).
- Ejecución local sin conexión mediante whisper.cpp.
- Inferencia en CPU sin necesidad de GPU.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No dispone de visión ni audio más allá de la transcripción.
- Capacidad multilingüe limitada: el modelo está especializado en tailandés.

## Casos de uso

- Transcripción de reuniones en tailandés en el escritorio: es el caso de uso declarado por el autor; el modelo se integra en YesMeet! para convertir audio de reuniones en texto en el propio dispositivo, sin enviar datos a la nube.
- Subtitulado de vídeo y pódcast en tailandés: el modelo puede generar transcripciones con marcas de tiempo que después se convierten en subtítulos, gracias al formato de salida segmentado de Whisper.
- Actas y resúmenes de reuniones: combinado con un modelo de lenguaje posterior, la transcripción sirve de base para generar actas automáticas en entornos corporativos tailandeses.
- Investigación en ASR de bajos recursos: sirve como referencia cuantizada para comparar calidad de transcripción en tailandés frente a modelos genéricos como large-v3-turbo, tal como hace el propio autor.
- Despliegue en equipos sin GPU: al ocupar unos 547 MB en q5_0 y ejecutarse en CPU con whisper.cpp, es adecuado para portátiles y estaciones de trabajo modestas.
- Prototipado de aplicaciones de voz en tailandés: permite validar rápidamente pipelines de ASR local antes de invertir en infraestructura GPU.
- Archivado y búsqueda de audio corporativo: transcripción masiva de grabaciones internas para indexación y búsqueda textual sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente afirma, de forma cualitativa, que el fichero q5_0 produce casi el mismo texto que el f16 a la misma velocidad y que es claramente más preciso en tailandés que `ggml-large-v3-turbo-q5_0`, sin aportar métricas (WER, CER) ni cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no aplica en la ruta principal, ya que whisper.cpp ejecuta el modelo en CPU; el fichero q5_0 ocupa aproximadamente 547 MB (574.041.195 bytes), por lo que la memoria RAM necesaria es del orden de 1 GB o algo superior durante la inferencia.
- GPU recomendadas: no especificadas por el autor; cualquier GPU compatible con whisper.cpp (CUDA, Metal, Vulkan) puede acelerar la inferencia, pero no hay datos de rendimiento publicados.
- GPU de consumo: el modelo cabe holgadamente en cualquier GPU de consumo moderna, aunque la ganancia frente a CPU no está cuantificada en la información disponible.
- Opciones de despliegue: whisper.cpp (herramienta `whisper-cli`), con el fichero `ggml-thonburian-distill-large-v3-q5_0.bin`; no se documentan otras rutas como vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| yesmeet-whisper-th (q5_0) | destilado de large-v3, cifra no disponible | ventana de 30 s | tailandes | MIT | ggml | Conversion sin reentrenamiento; ~547 MB |
| biodatlab/distill-whisper-th-large-v3 | destilado de large-v3, cifra no disponible | ventana de 30 s | tailandes | MIT (segun modelo base) | safetensors | Modelo original del que deriva esta distribucion |
| openai/whisper-large-v3-turbo | 809 M (aproximado, variante turbo) | ventana de 30 s | multilingue | MIT | safetensors, ggml | Referencia generica; el autor indica menor precision en tailandes |
| openai/whisper-large-v3 | 1,55 G (aproximado) | ventana de 30 s | multilingue | MIT | safetensors, ggml | Mayor coste computacional que la variante destilada |

## Limitaciones y advertencias

- Es una conversión de formato y cuantización, no un modelo nuevo: no aporta mejoras sobre el modelo base biodatlab/distill-whisper-th-large-v3 más allá de la reducción de tamano.
- La cuantización q5_0 introduce una pérdida de precisión no cuantificada; el autor solo afirma que es "casi la misma" que f16 en sus pruebas.
- Especializado en tailandés: no debe esperarse un rendimiento fiable en otros idiomas, pese a heredar la arquitectura multilingüe de Whisper.
- Riesgo de alucinación propio de los modelos ASR de Whisper, especialmente en audio con ruido, silencios largos o habla solapada.
- Sesgos no documentados: no hay información sobre el dominio, acento o calidad de audio del corpus de entrenamiento original.
- Licencia MIT, que permite uso comercial, pero se mantienen los avisos de copyright de OpenAI y del modelo original.
- Ausencia total de benchmarks publicados: la idoneidad para producción debe validarse con pruebas propias.
- El repositorio tiene un único fichero de pesos y cero descargas en el momento de la consulta, lo que indica un artefacto reciente y sin validación comunitaria.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Aofcps/yesmeet-whisper-th)
- [Modelo base: biodatlab/distill-whisper-th-large-v3](https://huggingface.co/biodatlab/distill-whisper-th-large-v3)
- [whisper.cpp](https://github.com/ggml-org/whisper.cpp)
- Paper de referencia: Aung et al., "Thonburian Whisper: Robust Fine-tuned and Distilled Whisper for Thai", ICNLSP 2024, pp. 149-156 (sin URL directa en la informacion disponible)
