# eval-apply/silvann_tq_D4_ministral_3_14b

## Resumen

silvann_tq_D4_ministral_3_14b es una conversión de pesos del modelo mistralai/Ministral-3-14B-Instruct-2512 de Mistral AI, empaquetada para el motor de inferencia SiLVANN (el intérprete GPU de Eval-Apply y su librería de redes neuronales). No se trata de un modelo nuevo ni de un fine-tuning: el autor, eval-apply, solo modifica cómo se almacenan los pesos, aplicando TurboQuant con 4 bits por peso en las matrices de cada capa, 8 bits en el embedding y en la cabeza de salida, y manteniendo las normas sin pérdida.

El resultado es un repositorio de unos 7,4 GB que contiene únicamente el modelo de texto (el codificador de visión no está incluido). La cuantización usa una escala por fila y una rotación bloqueada de Hadamard y signos a lo largo del eje de entrada, una técnica que busca preservar la calidad numérica a baja precisión. El sufijo D4 indica "dense 4": el modelo es denso, sin expertos.

La relevancia de esta ficha es doble. Por un lado, permite ejecutar un modelo de 14B en hardware modesto (el autor reporta 51 tokens por segundo en una AMD Instinct MI50). Por otro, introduce un formato propietario, `silvann-packed-v3`, que no es compatible con transformers ni con los runtimes habituales, lo que limita seriamente su adopción fuera del ecosistema SiLVANN.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Mistral 3, Ministral-3-14B-Instruct-2512) |
| Parámetros totales | 14 000 millones (heredados del modelo base) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | la del modelo base, limitada por la memoria de la GPU; aproximadamente 625 posiciones por cada 100 MB de VRAM |
| Tipos de cuantización | TurboQuant 4 bits por peso en matrices de capa, 8 bits en embedding y cabeza, normas sin pérdida |
| Idiomas soportados | no disponible (los del modelo base, no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | `silvann-packed-v3` (pack.json, layers/NNN/, global.pkl); no compatible con transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Mistral 3 Ministral-3-14B-Instruct-2512, un transformer denso de 14 000 millones de parámetros. El repositorio no entrena ni ajusta el modelo: lo único que cambia es el códec de almacenamiento. Cada matriz de capa se guarda a 4 bits por peso con una escala por fila, y antes de cuantizar se aplica una rotación bloqueada de Hadamard y signos a lo largo del eje de entrada, una transformación ortogonal que reparte la energía de los valores y reduce el error de redondeo. El embedding y la cabeza de salida se mantienen a 8 bits, y las capas de normalización se conservan exactas.

El formato `silvann-packed-v3` se describe mediante `pack.json` (códec y política de anchura por tensor), los registros de cada capa en `layers/NNN/` y `global.pkl` para embedding, cabeza y norma final. El tokenizador, la plantilla de chat, el prompt de sistema y las configuraciones son los originales del modelo de Mistral. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre si el modelo base usó RLHF o DPO, más allá de lo que publique Mistral AI en su propia model card.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Ministral-3-14B-Instruct-2512.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno mediante la plantilla de chat original.
- Capacidades multilingües del modelo base (no detalladas en esta model card).
- Capacidad de visión no disponible en este paquete: el codificador visual ha sido excluido.
- Soporte de tool calling y function calling: no confirmado en la información disponible para este paquete; depende de lo que ofrezca el modelo base y de que el runtime SiLVANN lo implemente.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Inferencia en GPU de gama alta con memoria limitada: con 7,4 GB de pesos, el modelo cabe en tarjetas de 16 GB o incluso en algunas de 12 GB, lo que permite desplegar un 14B en hardware que no admitiría la versión en fp16.
- Despliegue en AMD Instinct MI50 o GPUs con poca VRAM: el autor reporta 51 tokens por segundo en una MI50, un escenario realista para laboratorios con hardware de segunda mano.
- Experimentación con cuantización extrema: útil para investigadores que quieran evaluar el impacto de TurboQuant a 4 bits con rotación de Hadamard frente a otras técnicas (GPTQ, AWQ, GGUF Q4).
- Generación de texto por lotes en entornos controlados: al ser un formato cerrado, encaja en pipelines internos donde ya se use el runtime SiLVANN.
- Evaluación de perplejidad y calidad: el autor publica 0,778 bits por byte en WikiText-2 (16 ventanas de 512 tokens), lo que permite comparar la degradación frente al modelo original.
- Prototipado de asistentes conversacionales en estaciones de trabajo con una sola GPU, gracias a la ventana de contexto escalable según la memoria disponible (unas 625 posiciones por cada 100 MB).

## Benchmarks y rendimiento

| Métrica | Valor | Contexto |
|---|---|---|
| Throughput de decodificación | 51 tokens/s | AMD Instinct MI50, una GPU |
| Bits por byte en WikiText-2 | 0,778 | 16 ventanas de 512 tokens |
| Tamaño del repositorio | 7,4 GB | Pesos empaquetados |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores son medidas del autor sobre el motor SiLVANN y no son directamente comparables con evaluaciones del modelo base en fp16.

## Requisitos de hardware

- VRAM estimada: unos 7,4 GB solo para los pesos; hay que añadir la caché KV, que según el autor ocupa aproximadamente 100 MB por cada 625 posiciones de contexto.
- GPU recomendadas: AMD Instinct MI50 (medida por el autor), así como GPUs con al menos 12-16 GB de VRAM para contextos moderados.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más (por ejemplo, RTX 3060 de 12 GB, RTX 4070 Ti, RTX 4080), siempre que el runtime SiLVANN esté disponible para esa plataforma.
- Opciones de despliegue: exclusivamente el runtime SiLVANN de Eval-Apply; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 51 tokens/s en una MI50 según el autor; no hay datos para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| silvann_tq_D4_ministral_3_14b | 14B (denso) | el del base, limitado por VRAM | silvann-packed-v3 | Apache 2.0 | Solo runtime SiLVANN |
| mistralai/Ministral-3-14B-Instruct-2512 | 14B (denso) | el del modelo original | safetensors | Apache 2.0 | transformers, vLLM, etc. |
| Versiones GGUF Q4 de modelos 14B | 14B (denso) | el del modelo original | GGUF | según modelo base | llama.cpp, Ollama |

La comparación directa con otras cuantizaciones de 4 bits (GGUF Q4_K_M, AWQ, GPTQ) no está disponible en la información proporcionada, ya que no se han publicado métricas equivalentes de calidad ni de velocidad en el mismo hardware.

## Limitaciones y advertencias

- Formato propietario: los pesos solo los lee el runtime SiLVANN; no funcionan con transformers, vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y la integración en producción.
- Sin visión: el codificador visual ha sido eliminado, por lo que el modelo no puede procesar imágenes aunque el base sí pudiera.
- Contexto dependiente de la memoria: la ventana útil no es fija, sino que depende de la VRAM disponible (unas 625 posiciones por cada 100 MB), lo que complica el dimensionamiento en producción.
- Riesgo de degradación por cuantización: aunque el autor reporta 0,778 bits por byte en WikiText-2, no hay comparación con el modelo en fp16 ni con otras técnicas, por lo que no se puede cuantificar la pérdida de calidad en tareas de razonamiento o código.
- Sesgos y alucinaciones: no documentados en esta model card; se heredan los del modelo base de Mistral AI, que no se detallan aquí.
- Idiomas: no declarados; deben consultarse en la model card original de Ministral-3-14B-Instruct-2512.
- Licencia: Apache 2.0, lo que permite uso comercial, pero conviene verificar las condiciones del modelo base de Mistral AI.
- Madurez: 140 descargas y 0 likes; proyecto de un solo autor sin validación externa conocida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eval-apply/silvann_tq_D4_ministral_3_14b
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512
- Página de resultados de SiLVANN: mencionada en la model card, sin URL explícita en la información disponible.
- Paper o blog de TurboQuant: no disponible en la información proporcionada.
