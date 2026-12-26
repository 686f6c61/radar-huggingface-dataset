# Convergent-ch/Quasar-Hybor3.8

## Resumen

Quasar-Hybor3.8 (Hybor 3.8) es el primer modelo de mezcla de expertos (MoE) publicado por Convergent-ch, un experimento derivado del modelo denso Zynthos-1 mediante "upcycling" de sus capas MLP. Cuenta con 246.131.712 parametros totales y aproximadamente 173 millones activos por token, con arquitectura Qwen2-MoE de 18 capas, tamano oculto 1024, 16 cabezas de atencion (8 cabezas KV), vocabulario de 32.768 tokens y una ventana de contexto de 2.048 tokens.

Resuelve un caso de estudio poco frecuente en modelos pequenos: mostrar el proceso completo de convertir un transformer denso de 246M en un MoE del mismo tamano fisico sin anadir parametros, y documentar con honestidad los resultados. Su relevancia actual es metodologica y educativa, no de rendimiento: en la bateria de chat del propio autor queda aproximadamente al nivel de su denso comparable (Quasar 3.2-246M), con 53/111 comprobaciones frente a 54/111.

Esta pensado para investigacion y aprendizaje sobre tecnicas de upcycling y enrutado top-2, no para cargas de produccion exigentes. El autor advierte explicita y repetidamente que es experimental y que no conviene esperar mejoras claras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2-MoE (transformer decoder con capas MLP de mezcla de expertos) |
| Parametros totales | 246.131.712 |
| Parametros activos | Aproximadamente 173M por token |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | GGUF (se distribuye Q8_0 de 329 MB); otras no especificadas |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

Detalles adicionales de arquitectura: 18 capas, tamano oculto 1024, 16 cabezas de atencion y 8 cabezas KV. Por capa hay 1 experto compartido de 1.056 neuronas (siempre activo) y 8 expertos enrutados de 220 neuronas cada uno, con enrutado top-2. El tokenizador es el de Zynthos-1 (32.768 tokens). Formato de chat: `<|user|>\n...<|end|>\n<|assistant|>\n`, con plantilla incluida en el repositorio.

## Arquitectura y entrenamiento

El modelo parte de Zynthos-1, un transformer denso de 246M con capas MLP de 2.816 neuronas. Mediante "split upcycling", cada MLP se corto en un experto compartido (las 1.056 neuronas mas activas) y 8 expertos enrutados de 220 neuronas agrupadas por co-activacion, ajustando un router a las activaciones de cada grupo. El numero total de pesos no cambia, pero se activa una fraccion menor por token. Los pesos de enrutado top-k no se normalizan (`norm_topk_prob: false`), lo que garantiza el mismo comportamiento en Transformers y en llama.cpp/Ollama.

El entrenamiento consta de tres fases documentadas: continuo pretraining con 0,75B tokens de texto web educativo, matematicas, libros de texto, soluciones matematicas y codigo verificado (la perdida de validacion bajo de 3,75 a 3,03 en web, de 2,83 a 1,45 en matematicas y de 3,51 a 2,25 en libros de texto); un ajuste fino de chat de 67M tokens con la mezcla de Quasar 3.2 (conversaciones, instrucciones, matematicas paso a paso, codigo y ejemplos de llamadas a herramientas, con perdida solo en las respuestas del modelo, bajando de 2,02 a 1,47); y un ajuste de identidad de 65 pasos (unos 4M tokens) para que el modelo se describa correctamente como derivado de Zynthos-1. Datasets referenciados: HuggingFaceFW/fineweb-edu, HuggingFaceTB/finemath, HuggingFaceTB/smollm-corpus, nvidia/OpenMathInstruct-2 y nvidia/OpenCodeInstruct.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles con plantilla de chat propia.
- Ajuste y edicion de texto: destaca relativamente en reescritura y edicion (13/15 en la prueba del autor, frente a 10/15 del denso).
- Aritmetica paso a paso: obtiene 13/24 en la seccion de matematicas, por encima de su denso comparable.
- Codigo: entrenado con datos de codigo verificado y ejemplos de llamadas a herramientas, aunque el modelo no documenta soporte formal de function calling en produccion.
- Razonamiento en varios pasos limitado, con tendencia a entrar en bucles en respuestas largas (9 de 180 respuestas con bucles).
- Capacidades multilingues: solo ingles.
- Capacidades especiales: no dispone de modo de razonamiento explicito, vision ni audio. La model card no menciona etiquetas think.
- Autoidentificacion coherente: todas sus respuestas de identidad se nombran "Hybor 3.8" y mencionan Convergent.

## Casos de uso

- Investigacion sobre upcycling de MoE: replicar o analizar el metodo de particion de neuronas MLP y el ajuste de routers a partir de un modelo denso base de solo 246M, ideal porque las ablaciones son economicas en GPU.
- Docencia de arquitecturas MoE: demostrar en un modelo pequeno el efecto de activar menos peso por token y del enrutado top-2 con experto compartido, en sesiones practicas con llama.cpp u Ollama.
- Prototipado local de asistentes conversacionales en ingles: con ventana de 2.048 tokens puede gestionar conversaciones cortas (dos o tres intercambios largos) en un portatil, util para validar interfaces antes de pasar a un modelo mayor.
- Reescritura y edicion de texto breve: es su mejor area relativa (13/15 en la prueba de edicion y reescritura), por lo que sirve para pruebas de estilo en parrafos cortos y correccion de redaccion en ingles.
- Pruebas de cuantizacion y comparativa de runtimes: el modelo se libera en Q8_0 (329 MB) y con `norm_topk_prob: false`, lo que permite comparar salidas entre Transformers, llama.cpp y Ollama sin discrepancias por normalizacion.
- Generacion de datos sinteticos de baja entidad para pruebas de pipelines: evaluar embeddings, plantillas de chat o sistemas de puntuacion con un modelo de 250M bajo licencia Apache 2.0 sin coste de inferencia apreciable.
- Base para continuar pretraining: con 0,75B tokens se observaron reducciones fuertes de perdida de validacion, de modo que el checkpoint es un punto de partida economico para experimentos de destilacion o de entrenamiento adicional con datos de dominio.

## Benchmarks y rendimiento

Prueba de chat fija de Convergent: 60 prompts, 111 comprobaciones automaticas (conocimiento, matematicas, seguimiento de instrucciones, identidad, edicion), tres semillas, temperature 0.3, top_p 0.9, repetition penalty 1.15. Ambos modelos medidos con el mismo script.

| Prueba | Quasar 3.2-246M (denso) | Quasar-Hybor3.8 |
|---|---|---|
| Chat test, todas las comprobaciones | 54 / 111 | 53 / 111 |
| Chat test, sin comprobaciones de identidad | 48 / 105 | 50 / 105 |
| Conocimiento | 22 / 36 | 20 / 36 |
| Matematicas | 11 / 24 | 13 / 24 |
| Seguimiento de instrucciones | 5 / 30 | 4 / 30 |
| Edicion y reescritura | 10 / 15 | 13 / 15 |
| Identidad (comprobacion por palabra clave) | 6 / 6 | 3 / 6 |
| Bucles interminables (de 180 respuestas) | 16 | 9 |
| Longitud media de respuesta | 137 palabras | 140 palabras |

Nota del autor: la comprobacion de identidad busca la palabra "Quasar"; Hybor responde que es "Hybor 3.8, un modelo de lenguaje hecho por Convergent", lo que es correcto pero falla la palabra clave. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el Q8_0 distribuido ocupa 329 MB, por lo que caben en menos de 0,5 GB. En bfloat16, con 246M parametros, el peso ronda 0,5 GB mas overhead de activaciones y KV cache (contexto 2.048, 8 cabezas KV, 18 capas), lo que situa el total practico en torno a 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna o integrada con 1 GB libre es suficiente; no requiere A100 ni H100. Corre con soltura en una RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU actual y tambien en CPU de forma interactiva.
- Opciones de despliegue: Transformers, llama.cpp, Ollama (se incluye Modelfile con temperature 0.3, top_p 0.9 y repeat_penalty 1.15), y cualquier backend compatible con GGUF. No se documenta soporte de vLLM ni TGI en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en chat | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quasar-Hybor3.8 | 246M (173M activos) | 2.048 tokens | 53/111 (prueba propia de Convergent) | Apache 2.0 | HF (safetensors y GGUF) |
| Quasar 3.2-246M | 246M denso | no disponible | 54/111 (prueba propia) | no disponible en la informacion proporcionada | HF, segun referencias del autor |
| Zynthos-1 | Base densa, ~246M | no disponible | no disponible | Apache 2.0 | HF (modelo base) |

No se dispone de datos comparativos con MoE pequenos de otras familias (por ejemplo, alternativas tipo Qwen-MoE de escala pequeña) en la informacion proporcionada; para esas comparaciones el dato es "no disponible".

## Limitaciones y advertencias

- El propio autor indica que no es claramente superior a Quasar 3.2-246M: una comprobacion menos en total y menos conocimiento factual (20/36 frente a 22/36).
- Ventana de contexto y modelo muy limitados: 2.048 tokens y solo ingles.
- Tendencia a la alucinacion: inventa hechos, nombres y cifras, y comete errores aritmeticos; hay que verificar cualquier dato relevante.
- Bucles: 9 de 180 respuestas entraron en repeticion infinita, aunque menos que el denso comparable.
- Seguimiento de instrucciones debil: 4/30 en la bateria del autor.
- Sin ajuste de seguridad mas alla de los datos de chat; no es apto para uso interactivo con usuarios finales sin filtros adicionales.
- Licencia Apache 2.0 permite uso comercial sin restricciones de atribucion severas, pero al ser un experimento el riesgo de resultados fiables en produccion es alto.
- La baja ventana de contexto limita aplicaciones con documentos largos, RAG o historiales extensos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Quasar-Hybor3.8
- Modelo base Zynthos-1: https://huggingface.co/Convergent-ch/Zynthos-1
- Modelo denso de comparacion citado por el autor: Quasar 3.2-246M (referenciado en la model card; no se proporciona URL)
- Datasets referenciados: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu, https://huggingface.co/datasets/HuggingFaceTB/finemath, https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus, https://huggingface.co/datasets/nvidia/OpenMathInstruct-2, https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Papers, blogs, repositorios y demos: no disponibles en la informacion proporcionada.
