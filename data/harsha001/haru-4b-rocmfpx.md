# Harsha001/Haru-4B-ROCmFPX

## Resumen

Haru-4B-ROCmFPX es una distribución en formato GGUF del modelo de diálogo hablado full-duplex higurashi-ai/Haru-4B, publicada por el usuario Harsha001 junto con un runtime nativo en C++ (`llama-haru`) integrado en un fork de llama.cpp denominado ROCmFPX. El modelo escucha y habla simultáneamente: cada 133 ms procesa una trama de audio del interlocutor y genera una trama de audio propia más texto, lo que permite conversaciones solapadas sin turnos estrictos.

La arquitectura combina un backbone de lenguaje Qwen3.5-4B, una cabeza MeanFlow que proyecta el estado oculto a un latente de audio de 64 dimensiones y un códec causal VibeVoice que sintetiza audio a 24 kHz. El repositorio incluye cuantizaciones de 8 y 6 bits con escalas por tensor (ROCmFPX), además de un fichero F16 con los componentes de audio (proyectores, cabeza MeanFlow y códec).

La relevancia de esta ficha es doble: por un lado, ofrece una vía de ejecución local de un modelo speech-to-speech full-duplex fuera del ecosistema PyTorch; por otro, documenta con detalle la fidelidad numérica de la implementación C++ frente al código oficial. El modelo base está liberado bajo Apache 2.0 y está pensado para investigación, no como asistente fiable de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer Qwen3.5-4B + cabeza MeanFlow + codec causal VibeVoice (audio-to-audio full-duplex) |
| Parametros totales | 1.064.254.723 (safetensors del repo; el nombre comercial "4B" hace referencia al backbone de lenguaje) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 ROCmFPX (4,37 GB), Q6_0 ROCmFPX (3,48 GB), audio en F16 (2,30 GB) |
| Idiomas soportados | en, es, pt, de, fr, zh, ja, ru, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un sistema de diálogo hablado full-duplex construido sobre un backbone de lenguaje Qwen3.5-4B. Sobre el estado oculto del transformer se aplica una cabeza MeanFlow que produce un latente de audio de 64 dimensiones por trama; un códec causal VibeVoice convierte ese latente en audio PCM a 24 kHz. El bucle opera a tramas de 133 ms, de modo que entrada y salida de audio avanzan en paralelo y el modelo puede responder mientras sigue escuchando. Los proyectores de audio convierten la señal entrante en embeddings para el backbone.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos deben consultarse en la model card original de higurashi-ai/Haru-4B. La innovación destacable de esta publicación no es el entrenamiento sino la implementación: el fork ROCmFPX de llama.cpp introduce cuantización de 8 y 6 bits con escalas por tensor y un objetivo `llama-haru` que reproduce el pipeline completo (códec, proyectores, backbone y cabeza MeanFlow) en C++. La model card reporta verificaciones de fidelidad frente a PyTorch en float32: similitud coseno de 1.000000 en codificación y decodificación del códec y en los proyectores, 0.999998 en estados ocultos del LM y 0.999999 en logits de texto, con el mismo token top en 24 de 24 tramas.

## Capacidades

- Diálogo hablado full-duplex: escucha y genera audio de forma simultánea a tramas de 133 ms.
- Speech-to-speech con salida de texto alineada con el audio generado.
- Clonación e imitación de voz a partir de un clip de referencia de 3 segundos a 3 minutos, con un único hablante.
- Conversación multi-turno con audio estéreo de salida (usuario en canal izquierdo, modelo en derecho).
- Soporte multilingüe declarado en nueve idiomas: inglés, español, portugués, alemán, francés, chino, japonés, ruso y coreano.
- Personalización mediante tarjeta de personaje (system prompt) con el formato empleado en el entrenamiento.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso orientado a agentes.

## Casos de uso

- Investigación en diálogo full-duplex: permite experimentar con modelos que escuchan y hablan a la vez sin depender de PyTorch, usando el runtime C++ y ficheros WAV de entrada y salida.
- Evaluación de cuantización en pipelines de audio: los ficheros Q8_0 y Q6_0 con escalas por tensor permiten medir el impacto de la compresión en la calidad del habla generada con métricas reproducibles (KLD, coseno de estados ocultos).
- Prototipado de asistentes conversacionales con voz sintética: la tarjeta de personaje define el rol y el clip de referencia fija la voz, lo que facilita demos de personajes hablados.
- Generación de audio conversacional por lotes: el modo offline (fichero de entrada, fichero de salida) encaja en procesos por lotes donde se sintetizan respuestas habladas a partir de preguntas grabadas.
- Doblaje y locución experimental: la imitación de voz de referencia permite probar variantes de una misma respuesta con distintas voces, siempre con derechos de uso sobre el clip.
- Benchmarking de runtimes de inferencia: el objetivo `llama-haru` sirve para comparar latencia y fidelidad numérica entre implementaciones C++ y PyTorch en hardware ARM o x86.
- Investigación multilingüe en habla: los nueve idiomas declarados permiten estudiar comportamiento del modelo en conversaciones cross-lingüe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye métricas de fidelidad de la implementación y de cuantización:

| Modelo de lenguaje | Tamano | KLD en wiki text | Coseno de estados ocultos en diálogo |
|---|---|---|---|
| Q8_0_ROCMFPX (este repo) | 4,37 GB | 0,0019 | 0,9966 |
| Q8_0 estándar (no publicado) | 4,48 GB | 0,0031 | 0,9954 |
| Q6_0_ROCMFPX (este repo) | 3,48 GB | 0,0113 | 0,9915 |
| Q6_K estándar (no publicado) | 3,46 GB | 0,0153 | 0,9913 |

Fidelidad frente a PyTorch en float32: códec (codificación, decodificación y streaming) 1.000000; proyectores de audio 1.000000; estados ocultos del LM 0.999998; logits de texto 0.999999 (mismo token top en 24/24 tramas); latentes de la cabeza MeanFlow 1.000000. El fichero de audio en F16 alcanza un coseno de 0.9999997 en la cabeza. En CPU, con builds anteriores al commit `4310e2480`, el fichero Q8_0 caía a 0,966 en las tramas de diálogo.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de lenguaje Q8_0 ocupa 4,37 GB y el de audio F16 2,30 GB; con overhead de runtime, se requiere del orden de 8-10 GB de memoria para el conjunto Q8_0 y algo menos para Q6_0 (3,48 GB + 2,30 GB).
- GPU recomendadas: no hay validación publicada de backends GPU con este runtime; por tamaño, encaja en RTX 4090, RTX 3090, A100 y H100, pero la model card indica que los backends GPU no se han probado.
- Consumer GPU: sí por tamaño (una GPU de 12-16 GB debería alojar el conjunto Q8_0), aunque sin validación oficial.
- Opciones de despliegue: exclusivamente el fork ROCmFPX de llama.cpp con el objetivo `llama-haru`; no se documenta compatibilidad con vLLM, Ollama, TGI ni llama.cpp estándar.
- Latencia y throughput: en CPU (ARM) el modelo es más lento que tiempo real; el uso en tiempo real requiere compilación con backend GPU, no probada en esta release. El runtime es offline (fichero a fichero), sin modo de micrófono en vivo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo orientativo, el modelo base higurashi-ai/Haru-4B es la referencia directa (mismos pesos, licencia Apache 2.0, ejecución en PyTorch); esta distribución añade cuantizaciones GGUF y un runtime C++. Otras alternativas de la categoría speech-to-speech full-duplex no se han evaluado con datos verificables en esta ficha.

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| Haru-4B-ROCmFPX | 1.064 M (safetensors) | No disponible | GGUF | Apache 2.0 |
| higurashi-ai/Haru-4B | No disponible | No disponible | safetensors | Apache 2.0 |
| Otras alternativas full-duplex | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo base es un modelo preentrenado liberado para investigación: mantiene una conversación natural, pero no es una fuente fiable de hechos y no sigue instrucciones como un asistente al uso.
- Riesgo de alucinación alto en contenido factual, coherente con su naturaleza de modelo preentrenado sin alineamiento de asistente.
- El runtime solo se ha verificado en CPU (ARM); en CPU es más lento que tiempo real y los backends GPU no se han probado.
- El modo de ejecución es offline (fichero de entrada, fichero de salida); no hay modo de micrófono en vivo en esta release.
- La clonación de voz exige usar únicamente voces sobre las que se tenga derecho de uso; el modelo imita el clip de referencia.
- El clip de referencia debe ser de un solo hablante, entre 3 segundos y 3 minutos, y con habla limpia.
- Para el fichero Q8_0 ROCMFPX en CPU se requiere el fork en el commit `4310e2480` o posterior; builds anteriores degradan la fidelidad en tramas de diálogo a 0,966.
- No se documentan sesgos específicos por idioma ni evaluaciones de seguridad; la licencia Apache 2.0 permite uso comercial, pero la idoneidad para producción no está avalada por el autor del modelo base.
- La longitud de contexto no está publicada, lo que impide planificar conversaciones de larga duración con garantías.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Haru-4B-ROCmFPX
- Modelo base: https://huggingface.co/higurashi-ai/Haru-4B
- Fork ROCmFPX de llama.cpp: https://github.com/HarshaVardhan3002/ROCmFPX
- Código oficial de Haru: https://github.com/higurashi-ai/Haru
