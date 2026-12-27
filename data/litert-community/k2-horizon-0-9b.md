# litert-community/K2-Horizon-0.9B

## Resumen

K2-Horizon-0.9B es un modelo de lenguaje de 0,9 mil millones de parámetros desarrollado por el Institute of Foundation Models (IFM) y redistribuido por la comunidad litert-community en formato LiteRT-LM. Se trata de una cuantización int8 del modelo original IFM/K2-Horizon-0.9B, empaquetada específicamente para ejecutarse con LiteRT-LM, el runtime de inferencia en dispositivo de Google AI Edge, orientado a móviles, portátiles y CPU sin aceleración dedicada.

El modelo está diseñado para generación de texto con modo de razonamiento declarado (etiquetas think), y su relevancia principal radica en la combinación de tamaño reducido y despliegue en hardware cotidiano: el archivo pesa 1,1 GB, ocupa unos 2,0 GB de memoria en GPU de Apple M4 Max y alcanza 327 tokens por segundo en pruebas de velocidad sobre M5 Max. Su ventana de contexto es de 4.096 tokens compartidos entre entrada, razonamiento y respuesta, lo que lo limita a interacciones cortas.

Ligado al modelo original de IFM, mantiene licencia Apache 2.0 y soporte declarado para inglés y chino. La versión publicada por litert-community es la más pequeña de una familia que también incluye una variante de 7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura detallada no disponible) |
| Parametros totales | 0,9B (según nombre del modelo) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 4.096 tokens (entrada, pensamiento y respuesta combinados) |
| Tipos de cuantizacion | int8 (única variante publicada) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | litertlm (LiteRT-LM) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo más allá de ser un transformer de aproximadamente 0,9 mil millones de parámetros. La model card de esta redistribución no documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. El modelo declara capacidad de razonamiento con etiquetas think y soporta un parámetro de esfuerzo de razonamiento (high, medium, low) en el runtime.

La innovación relevante en esta publicación no está en el entrenamiento, sino en el empaquetado: cuantización int8 del modelo base IFM/K2-Horizon-0.9B en el formato litertlm, ejecutable en GPU y CPU mediante LiteRT-LM 0.21.0. El runtime permite rebajar el presupuesto de pensamiento (por defecto 1.024 tokens en el script de ejemplo) y usa decodificación por streaming con canales separados para el pensamiento y la respuesta.

## Capacidades

- Generación de texto general con soporte de razonamiento paso a paso mediante etiquetas think.
- Selector de esfuerzo de razonamiento (high, medium, low) expuesto por el runtime.
- Conversation multi-turno gestionada a través de la API de LiteRT-LM (Engine y create_conversation).
- Soporte multilingüe en inglés y chino.
- Ejecución en dispositivo (on-device) en GPU y CPU, incluyendo móviles Android, macOS y Linux x86-64.
- Sin capacidades de visión ni audio (declaradas como false en el manifiesto).
- Sin soporte verificado de tool calling o function calling en la información disponible.
- Sin capacidad demostrada de agentes multi-paso; el límite de 4.096 tokens compartidos lo hace inviable para cadenas largas.

## Casos de uso

- Asistente de razonamiento corto en móvil Android: integrado vía LiteRT-LM en un dispositivo Galaxy S26 o Pixel 9 Pro, el modelo responde preguntas de aritmética, lógica simple o resumen breve con un contexto de 4.096 tokens, funcionando íntegramente en la GPU del teléfono sin conexión.
- Autocompletado y ayuda a la redacción en aplicaciones de escritorio macOS: con 327 tokens por segundo en Apple M5 Max y 2,0 GB de memoria, sirve para sugerencias inline y reescritura de frases cortas en un editor.
- Clasificación y extracción de información estructurada sobre textos breves: tareas de clasificación de hasta unas pocas páginas que no requieren razonamiento largo, aprovechando la ventana de 4.096 tokens.
- Chatbot ligero en entornos Linux x86-64 sin GPU: al ejecutarse en CPU con 2,7 GB de memoria (Intel Core Ultra 9 386H), es viable para herramientas de línea de comandos, bots de terminal o asistentes de documentación local.
- Prototipado de pipelines LiteRT-LM: los desarrolladores pueden usar esta variante para validar integraciones con la API de LiteRT-LM (streaming, thinking_config, extra_context) antes de escalar a la variante de 7B.
- Educación y demo interactiva: para mostrar el funcionamiento del modo de razonamiento (canal de pensamiento separado y budget configurable), útil en talleres y pruebas de concepto sobre modelos on-device.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de velocidad y memoria en pruebas propias:

| Metrica | Valor | Entorno |
|---|---|---|
| Tamaño del archivo | 1,1 GB | Variante int8 |
| Memoria usada en inferencia | 2,0 GB | GPU de Apple M4 Max (128 GB) |
| Memoria usada en inferencia | 2,7 GB | CPU Intel Core Ultra 9 386H |
| Velocidad de generación | 327 tokens/s | GPU de Apple M5 Max, prompt 1.024 tokens, respuesta 256, contexto 2.048, decodificación greedy |
| Contexto máximo verificado | 4.096 tokens | Galaxy S26 y Pixel 9 Pro, respuestas correctas en preguntas cortas |

## Requisitos de hardware

- VRAM/RAM estimada: 2,0 GB de memoria en GPU Apple M4 Max; 2,7 GB de memoria en CPU x86-64 (Intel Core Ultra 9 386H).
- GPU verificadas: Apple M4 Max, Apple M5 Max, Galaxy S26 (Snapdragon SM8850), Pixel 9 Pro (GPU del dispositivo).
- CPU verificadas: Intel Core Ultra 9 386H sobre Ubuntu 24.04 en WSL 2.
- No probado según el autor: GPU en Linux, CPU de Mac, Windows fuera de WSL, iPhones, CPU de teléfono.
- Opciones de despliegue: LiteRT-LM 0.21.0 (runtime oficial), con backend GPU o CPU; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 327 tokens/s en Apple M5 Max (GPU); sin mediciones en el resto de plataformas.
- Entorno de instalación: Python 3.11 o superior, `pip install litert-lm==0.21.0 huggingface_hub`, descarga del archivo con `hf download`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime/Formato | Notas |
|---|---|---|---|---|---|
| K2-Horizon-0.9B (esta versión LiteRT-LM int8) | 0,9B | 4.096 | apache-2.0 | litertlm, LiteRT-LM | Cuantizado int8, on-device |
| K2-Horizon-0.9B (IFM, modelo base) | 0,9B | No disponible | No disponible en la información | No disponible | Modelo original sin cuantizar |
| K2-Horizon-7B (litert-community) | 7B | No disponible | apache-2.0 (según repo) | litertlm | Variante grande de la misma familia, 6,66 GB |

No se dispone de comparativa con modelos de otras familias (por ejemplo, Qwen, Gemma o Llama de tamaño similar) en la información disponible.

## Limitaciones y advertencias

- Contexto de 4.096 tokens compartido entre entrada, razonamiento y respuesta: el propio autor avisa de que IFM recomienda espacio para al menos 32.768 tokens de salida, por lo que este archivo debe usarse para preguntas cortas y no para problemas largos.
- El modo de razonamiento no se puede desactivar en esta versión; siempre consume parte del presupuesto de tokens de contexto.
- LiteRT-LM trunca thoughts largos cuando se alcanza el presupuesto sin notificarlo explícitamente; el script de ejemplo incluye una heurística para detectarlo.
- No se ha medido si la calidad de respuesta es inferior a la del modelo original IFM/K2-Horizon-0.9B tras la cuantización int8.
- Riesgo de sesgos y alucinaciones: no se documenta evaluación de sesgos ni de robustez en la información disponible.
- Idioma: soporte declarado en inglés y chino; el rendimiento en castellano no está verificado.
- Sin visión ni audio; sin tool calling documentado, lo que limita su integración en agentes.
- Se requiere LiteRT-LM 0.21.0 (el manifiesto indica min_runtime_version "0.21.0", aunque el texto menciona 0.19.0 como mínimo); versiones anteriores podrían fallar.
- Plataformas no verificadas: GPU Linux, CPU de Mac, Windows fuera de WSL, iPhone y CPU de teléfono quedan sin garantías de funcionamiento.
- Advertencia de rendimiento: la velocidad "sigue afinándose" según el autor, con updates previstos.

## Enlaces

- Hugging Face (esta versión): https://huggingface.co/litert-community/K2-Horizon-0.9B
- Modelo base original (IFM): https://huggingface.co/IFM/K2-Horizon-0.9B
- Variante 7B de la familia: https://huggingface.co/litert-community/K2-Horizon-7B
- Repositorio LiteRT-LM (Google AI Edge): https://github.com/google-ai-edge/LiteRT-LM
