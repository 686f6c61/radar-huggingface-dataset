# macotoKCC/Qwen3-1.7B-Q4_0-embd-Q8_0-GGUF

## Resumen

Qwen3-1.7B-Q4_0-embd-Q8_0-GGUF es una cuantizacion requantizada del modelo Qwen3-1.7B de Alibaba Qwen, publicada por el usuario macotoKCC en Hugging Face. Se trata de un artefacto de inferencia en formato GGUF pensado para ejecutarse con llama.cpp y sus derivados (Ollama, LM Studio, etc.), no de un modelo entrenado desde cero. El autor parte del fichero oficial Qwen3-1.7B-Q8_0.gguf y lo requantiza con `llama-quantize`, aplicando Q4_0 a todas las matrices de pesos salvo el tensor de embeddings de tokens (`token_embd.weight`), que conserva la precision Q8_0 original.

La relevancia de esta variante concreta es de ingenieria: mantiene el embedding de tokens (compartido con la capa de salida por weight tying) en 8 bits mientras comprime el resto del transformer a 4 bits, lo que reduce el tamano del fichero a aproximadamente 1,1 GB. El objetivo es preservar algo mas de calidad en la representacion lexica y en la proyeccion final a vocabulario, que suelen ser sensibles a la cuantizacion agresiva, a cambio de un coste de memoria ligeramente superior al de un Q4_0 homogeneo.

El modelo subyacente, Qwen3-1.7B, es un transformer denso de 1.720.574.976 parametros con licencia Apache-2.0, orientado a generacion de texto y conversacion. Esta requantizacion no altera pesos, tokenizador ni plantilla de chat respecto al original: solo cambia el formato y la precision numerica de almacenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), derivado de Qwen/Qwen3-1.7B |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_0 en todas las matrices de pesos; Q8_0 en `token_embd.weight` |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero unico, 1.129.782.944 bytes) |

## Arquitectura y entrenamiento

Esta publicacion no entrena ni afina ningun modelo: es una requantizacion del GGUF oficial Qwen3-1.7B-Q8_0.gguf mediante el comando `llama-quantize --allow-requantize --token-embedding-type q8_0 --output-tensor-type q8_0 ... Q4_0`. El resultado aplica Q4_0 a cada matriz de pesos y deja intacto el tensor de embeddings de tokens en Q8_0, aprovechando que en Qwen3-1.7B dicho tensor esta atado (weight tying) a la proyeccion de salida al vocabulario. No se empleo matriz de importancia (importance matrix) ni se modificaron tokenizador ni plantilla de chat.

La arquitectura subyacente es la de Qwen3-1.7B, un transformer denso decoder-only. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del corpus, fases de RLHF/DPO) no se detallan en la informacion proporcionada; para ello debe consultarse la model card oficial de Qwen/Qwen3-1.7B. El SHA-256 del fichero publicado es `c1ede04f067441d1bb5d185949073c0a9694e1d29ed47151ff5215bd8ebb2899`, lo que permite verificar la integridad de la descarga.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3-1.7B.
- Razonamiento y matematicas basicas a la escala propia de un modelo de 1.7B parametros.
- Generacion de codigo, con el mismo nivel que el modelo base sin cuantizar (sujeto a la perdida por Q4_0).
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`) y con el ecosistema llama.cpp.
- Soporte de plantilla de chat original de Qwen3, sin modificaciones.
- Capacidades multilingues: no detalladas en la informacion proporcionada.
- Tool calling, modo thinking, vision o audio: no disponibles en la informacion proporcionada para esta variante.

## Casos de uso

- Prototipado local en portatiles: el fichero de 1,1 GB permite cargar el modelo en CPU o en GPUs de gama baja para pruebas rapidas de prompts y plantillas de chat sin depender de servicios externos.
- Asistentes conversacionales embebidos: util para integrar un chatbot ligero en aplicaciones de escritorio o moviles donde el presupuesto de memoria es limitado y se prioriza baja latencia sobre calidad maxima.
- Generacion de texto asistida en herramientas de linea de comandos: mediante llama.cpp se puede invocar el modelo para autocompletar, resumir o reformular texto en scripts y pipelines locales.
- Filtrado y clasificacion de texto: tareas de etiquetado simple, deteccion de intencion o extraccion de entidades donde un modelo de 1.7B es suficiente y el coste por inferencia importa.
- Educacion y experimentacion: sirve como banco de pruebas para comparar el efecto de la cuantizacion mixta (Q4_0 + embedding Q8_0) frente a otras variantes sobre la misma base.
- Despliegue en entornos con GPU integrada o Apple Silicon: el formato GGUF y el tamano reducido permiten ejecucion en Metal o en GPUs integradas con memoria unificada, sin necesidad de aceleradores dedicados.
- Base para fine-tuning ligero o evaluacion comparativa: al estar en GGUF no es directamente entrenable, pero sirve como referencia de rendimiento frente a otras cuantizaciones del mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del autor no incluye metricas de calidad (MMLU, HumanEval, GSM8K u otras) ni comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB con contexto corto, considerando el fichero de 1,1 GB mas el overhead de KV cache y buffers de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores funcionan sobradamente. Tambien A100/H100 para despliegues por lotes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU dedicada moderna e incluso en iGPUs con memoria compartida y en Apple Silicon con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependeran del hardware, del backend (CPU, CUDA, Metal) y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Q4_0-embd-Q8_0-GGUF (esta ficha) | 1,72B | no disponible | Q4_0 + embedding Q8_0 | Apache-2.0 | GGUF en HF |
| Qwen/Qwen3-1.7B-GGUF (Q8_0 oficial) | 1,72B | no disponible | Q8_0 | Apache-2.0 | GGUF en HF |
| Qwen/Qwen3-1.7B (safetensors) | 1,72B | no disponible | BF16/FP16 | Apache-2.0 | safetensors en HF |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de rendimiento que permitan contrastar con otras familias (Llama 3.2 1B, Gemma 3 1B, etc.). La diferencia practica entre las tres filas es el tamano en disco y la fidelidad numerica: Q8_0 ocupa aproximadamente el doble y preserva mas precision; la variante de esta ficha busca un equilibrio manteniendo el embedding en 8 bits.

## Limitaciones y advertencias

- La cuantizacion Q4_0 es agresiva y puede degradar la coherencia, la fidelidad factual y el rendimiento en tareas de razonamiento respecto al modelo en Q8_0 o BF16. No hay benchmarks publicados que cuantifiquen esta perdida.
- El autor no proporciona matriz de importancia, por lo que la requantizacion no esta optimizada por capas.
- Riesgo de alucinacion inherente a un modelo de 1.7B parametros, agravado por la cuantizacion a 4 bits.
- Idiomas soportados no documentados en esta variante; debe consultarse la model card de Qwen3-1.7B para conocer la cobertura linguistica real.
- Longitud de contexto no indicada en la informacion disponible; verificar en la documentacion oficial del modelo base antes de usarlo con prompts largos.
- Licencia Apache-2.0 permite uso comercial, pero la titularidad de los pesos corresponde al equipo Qwen; conviene revisar la licencia original enlazada.
- Al ser un artefacto GGUF no es directamente entrenable ni compatible con pipelines de fine-tuning en PyTorch.
- Repositorio con 0 likes y 366 descargas: no hay validacion comunitaria significativa de la calidad de esta requantizacion concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/macotoKCC/Qwen3-1.7B-Q4_0-embd-Q8_0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- GGUF oficial de Qwen: https://huggingface.co/Qwen/Qwen3-1.7B-GGUF
- Licencia original: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
- llama.cpp (herramienta de cuantizacion): https://github.com/ggerganov/llama.cpp
