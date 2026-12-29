# entity2260/AetherLoop-4B-Think-GGUF

## Resumen
AetherLoop-4B-Think-GGUF es el repositorio de cuantizaciones oficiales en formato GGUF del modelo AetherLoop-4B-Think, desarrollado por el usuario entity2260. Se trata de un modelo de generacion de texto en ingles, derivado de google/gemma-4-E4B-it, orientado a razonamiento adaptativo, programacion en Python y respuesta con abultencion calibrada mediante la etiqueta ABSTAIN.

El modelo anade sobre la base Gemma un entrenamiento en dos etapas con calibracion de Brier (segun la model card, la perdida de entropia cruzada pasa de 2,37 a 0,61 y la puntuacion Brier de 0,43 a 0,0007), de modo que el modelo emite ABSTAIN en lugar de alucinar cuando la respuesta no esta en el contexto proporcionado. Esta cuantizacion esta pensada para ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Atomic Chat.

Es relevante ahora porque permite desplegar un modelo de razonamiento y codigo de 7,46 mil millones de parametros con contexto nativo de 128K en hardware de consumo, con cuantizaciones desde Q2_K (4 GB) hasta BF16 (18+ GB), y porque la abultencion calibrada es una caracteristica poco comun en modelos de este tamano.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de google/gemma-4-E4B-it (detalles de capas y atencion no disponibles) |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K nativo (segun la model card) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma (terminos de Google) |
| Formato de pesos | GGUF (safetensors en el modelo base BF16) |

## Arquitectura y entrenamiento
El modelo base es una adaptacion de google/gemma-4-E4B-it mediante tecnicas de ajuste de bajo rango (LoRA, arXiv:2106.09685) y un esquema de entrenamiento en dos etapas descrito por el autor como "Adaptive Equilibrium Reasoning" y "Brier-Calibrated Abstention". La model card cita como fundamentos los modelos de equilibrio profundo (Deep Equilibrium Models, Bai et al. 2019) y una referencia adicional con identificador arXiv:1603.08983 (no disponible el titulo). No se detallan la composicion del dataset, el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

Las innovaciones declaradas son el razonamiento adaptativo con cadena de pensamiento para aritmetica multi-paso y la calibracion por puntuacion de Brier que produce una abultencion fiable: el modelo aprende a emitir la etiqueta ABSTAIN cuando la consulta exige respuesta estricta basada en contexto y este no contiene la informacion. Se mencionan ademas los papers arXiv:1909.01377, arXiv:2409.02897 y arXiv:2610.14162 en las etiquetas del repositorio, aunque no se especifica su papel.

## Capacidades
- Generacion de texto conversacional en ingles con identidad declarada como AetherLoop-4B-Think.
- Razonamiento aritmetico multi-paso con cadena de pensamiento (ejemplo en la model card: 17 * 24 = 340 + 68 = 408).
- Generacion de codigo Python limpio y ejecutable con explicaciones y ejemplos de test.
- Abultencion calibrada: emision de ABSTAIN ante preguntas no respondibles en modo QA estricto con contexto.
- Modo pensamiento (etiquetas think) integrado en el nombre y la descripcion del modelo.
- Compatibilidad nativa con llama.cpp, Ollama, LM Studio, Jan y Atomic Chat.
- Soporte de chat con system prompt.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno en ingles con una ventana de hasta 128K tokens, lo que permite mantener historial extenso y documentacion de producto en el contexto.
- Control de calidad para pruebas unitarias: genera funciones Python y sus tests a partir de una especificacion, ejecutables directamente en pipelines de CI/CD.
- QA sobre documentacion interna con abultencion: en modo estricto, si la respuesta no esta en los documentos adjuntos el modelo responde ABSTAIN en lugar de inventar, lo que reduce el riesgo de respuestas falsas en sistemas RAG.
- Asistente de calculo y verificacion aritmetica: util para tareas de contabilidad, presupuestos o ingenieria donde se requiere cadena de pensamiento verificable paso a paso en local.
- Despliegue local en portatiles: con cuantizaciones Q4_K_M a partir de 6 GB de RAM/VRAM se puede ejecutar en equipos de 8 GB, lo que permite privacidad total sin conexion a la nube.
- Prototipado rapido con Ollama y LM Studio: el repositorio ofrece comandos directos para ejecutar el modelo desde Hugging Face y comparar cuantizaciones sobre el mismo conjunto de prompts.
- Generacion de respuestas como API compatible con OpenAI: llama.cpp expone un servidor con API OpenAI en localhost:8080 para integrarlo en herramientas existentes.

## Benchmarks y rendimiento
La model card no publica resultados de MMLU, HumanEval, GSM8K ni benchmarks estandar. Los unicos datos numericos de evaluacion son del proceso de entrenamiento: perdida de entropia cruzada de 2,37 a 0,61 y puntuacion de Brier de 0,43 a 0,0007.

| Metrica | Valor |
|---|---|
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |
| Perdida CE (entrenamiento) | 2,37 -> 0,61 |
| Brier (calibracion) | 0,43 -> 0,0007 |

## Requisitos de hardware
- BF16: 18+ GB de RAM/VRAM con KV cache; orientado a GPU de servidor.
- Q8_0: 10-12 GB; recomendado para Apple Silicon de 16 GB o mas y RTX 3060-4090.
- Q6_K: 8-10 GB; GPUs de 12 GB para matematicas y codigo de alta precision.
- Q5_K_M: 7-8 GB; equilibrio entre fidelidad de razonamiento y velocidad.
- Q4_K_M: 6 GB; opcion por defecto para portatiles de 8 GB.
- Q3_K_M: 5 GB; dispositivos con memoria limitada e inferencia rapida en CPU.
- Q2_K: 4 GB; compresion extrema, con perdida de calidad apreciable.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama, LM Studio, Jan y Atomic Chat.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se dispone de datos de rendimiento de AetherLoop-4B-Think-GGUF ni de comparativas publicadas por el autor con modelos de la misma categoria. Como referencia estructural, su base es google/gemma-4-E4B-it (modelo de ~7,5B de parametros con contexto de 128K y licencia Gemma), por lo que la comparativa mas directa es contra ese modelo base.

| Modelo | Parametros | Contexto | Licencia | Evaluacion | Disponibilidad |
|---|---|---|---|---|---|
| AetherLoop-4B-Think-GGUF | 7.463.013.674 | 128K | Gemma | Sin benchmarks publicados; CE/Brier de entrenamiento | Hugging Face GGUF, Ollama, llama.cpp |
| google/gemma-4-E4B-it | no disponible (base del modelo) | no disponible | Gemma | no disponible | Hugging Face |
| entity2260/AetherLoop-4B-Think (BF16) | 7.463.013.674 | 128K | Gemma | Iguales al GGUF; permiten transformers y vLLM | Hugging Face |

## Limitaciones y advertencias
- Solo soporta ingles; la ficha y la model card no declaran capacidades en castellano ni en otros idiomas.
- Los sesgos conocidos no estan documentados en la informacion proporcionada.
- Riesgo de alucinacion reducido solo en modo estricto con contexto y ABSTAIN; fuera de ese patron no hay garantia.
- Licencia Gemma: restricciones y condiciones de uso comercial segun los terminos de Google (ai.google.dev/gemma/terms); conviene revisarlos antes de un despliegue en produccion.
- En cuantizacion Q2_K la perdida de calidad es notable segun la propia model card.
- El modelo tiene un tamano de repositorio de 106,6 GB, lo que dificulta la descarga completa en entornos con poco ancho de banda.
- El contexto de 128K es nativo pero la degradacion con ventanas muy largas no se documenta.
- Los datos de evaluacion disponibles provienen del propio autor; no hay verificacion independiente ni benchmarks de terceros.

## Enlaces
- [Repositorio Hugging Face (GGUF)](https://huggingface.co/entity2260/AetherLoop-4B-Think-GGUF)
- [Modelo base BF16](https://huggingface.co/entity2260/AetherLoop-4B-Think)
- [Coleccion C-LPNCM / AetherLoop](https://huggingface.co/collections/entity2260/c-lpncm-next-concept-modeling)
- [Modelo de origen google/gemma-4-E4B-it](https://huggingface.co/google/gemma-4-E4B-it)
- [Licencia Gemma](https://ai.google.dev/gemma/terms)
- Paper LoRA (arXiv:2106.09685): no disponible enlace directo
- Paper Deep Equilibrium Models (Bai et al. 2019): no disponible enlace directo
- Referencias citadas en etiquetas: arXiv:1603.08983, arXiv:2409.02897, arXiv:2610.14162
