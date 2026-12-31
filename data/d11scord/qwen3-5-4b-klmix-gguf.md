# d11scord/Qwen3.5-4B-KLmix-GGUF

## Resumen

Qwen3.5-4B-KLmix-GGUF es una cuantizacion de precision mixta en formato GGUF del modelo Qwen/Qwen3.5-4B, publicada por el usuario d11scord. El archivo `Qwen3.5-4B-KLmix-Q4_K.gguf` ocupa 2,44 GB, con 4,63 bits por peso de media, y esta disenado para ejecutarse en llama.cpp sin modificaciones: todos los tensores emplean tipos K-quant estandar. El objetivo del autor es minimizar la divergencia KL respecto al modelo original en BF16 con un presupuesto de tamano equivalente al de Unsloth UD-Q3_K_XL.

El modelo base tiene 4.205.751.296 parametros segun los metadatos del Hub y esta publicado bajo licencia Apache 2.0. El repositorio es solo texto: no incluye proyector de vision ni cabecera MTP. La relevancia de esta variante esta en la metodologia: seleccion de tipos de cuantizacion por sensibilidad matricial (249 matrices) combinada con GPTQ sobre las rejillas K-quant de llama.cpp y una correccion QEP de intensidad reducida (alpha = 0,5), con el objetivo de reducir el error frente a cuantizaciones de referencia de igual tamano.

No hay informacion disponible sobre longitud de contexto oficial del base, idiomas soportados ni arquitectura detallada mas alla de su naturaleza transformer propia de la familia Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo denso (familia Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K (86% de los bytes de tensor), Q5_K, Q6_K, Q8_0 y un tensor Q3_K; 4,63 bits por peso de media |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El repositorio contiene una unica cuantizacion GGUF generada a partir de Qwen/Qwen3.5-4B, un modelo denso de 4,2 mil millones de parametros. El proceso de cuantizacion del autor consta de tres fases: primero, un analisis de sensibilidad cuantizando cada una de las 249 matrices de pesos de forma aislada a Q3_K, Q4_K, Q5_K, Q6_K y Q8_0 y midiendo la divergencia KL del modelo completo sobre 8 fragmentos de C4; segundo, una asignacion de tipo por matriz mediante un problema de mochila greedy con presupuesto de tamano igual al de UD-Q3_K_XL; tercero, la cuantizacion efectiva con GPTQ para elegir los codigos enteros dentro de las rejillas K-quant de llama.cpp, con correccion QEP a intensidad mitad (alpha = 0,5) para propagar el error de capas anteriores. La calibracion uso 128 secuencias de 2048 tokens de C4. La matriz de embedding compartida con la salida se cuantizo solo con importance matrix, sin GPTQ ni QEP.

El tokenizer y la plantilla de chat se toman del GGUF BF16 de Unsloth. El autor advierte de que la medida principal de similitud se fijo antes de ejecutar las pruebas de GSM8K y CRUXEval, aunque habia usado WikiText-2 para escoger metodos, por lo que las cifras de WikiText-2 estan potencialmente sesgadas por seleccion.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento matematico: 88,4% de aciertos en GSM8K (1319 tareas) frente a 89,3% del modelo original en BF16.
- Ejecucion de codigo Python: 42,4% en CRUXEval-O (800 tareas) frente a 44,5% del original.
- Modo de razonamiento activado: `llama-server` activa el modo de pensamiento por defecto para este modelo; se desactiva con `--reasoning off`. Las etiquetas think estan presentes en la plantilla.
- Compatibilidad con `endpoints_compatible` del Hub.
- Sin capacidades de vision: el repositorio no incluye proyector visual.
- Sin cabecera MTP (multi-token prediction) en este repositorio.
- Soporte de tool calling y funcionamiento como agente: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en local: con 2,44 GB de peso y 4,2B de parametros, puede ejecutarse en portatiles con GPU integrada o Apple Silicon y atender chat multi-turno sin depender de la nube.
- Razonamiento matematico de nivel escolar: el 88,4% en GSM8K permite usarlo como tutor o verificador en problemas aritmeticos y algebraicos basicos con thinking desactivado para reducir latencia.
- Evaluacion de codigo Python: las tareas de CRUXEval miden prediccion de la salida de funciones; sirve para asistencia ligera de revision de fragmentos cortos de codigo, con la advertencia de que el 74,1% de coincidencia con el original implica que hay que validar la salida.
- Despliegue en entornos con recursos limitados: llama.cpp permite integrarlo en Raspberry Pi, portatiles sin GPU dedicada o contenedores CPU con cuantizacion Q4_K a ~80 tok/s en Apple M5 Pro y mucho menos en CPU.
- Prototipado de pipelines RAG: el modelo puede insertarse con `llama-server` y su API compatible con OpenAI para servir respuestas sobre documentacion interna con 8K de contexto configurado.
- Experimentacion en cuantizacion: el repositorio incluye `recipe.json` con el mapa completo de tipos por matriz, lo cual lo convierte en un caso de estudio reproducible para metodologias de asignacion de bits por sensibilidad.
- Base para fine-tuning posterior en formato GGUF: al derivar de un Qwen3.5-4B original, el tokenizer y la plantilla son compatibles con adaptadores LoRA entrenados sobre el modelo base antes de recuantizar.

## Benchmarks y rendimiento

### Similitud con el original (KL, llama-perplexity, llama.cpp 0c8a972)

| Conjunto | Fragmentos | KLmix | knapquant 4.6bpw | UD-Q3_K_XL |
|---|---:|---:|---:|---:|
| WikiText-2, contexto 2048 | 145 | 0,0287 | 0,0315 | 0,0601 |
| WikiText-2, contexto 512 | 240 | 0,0264 | 0,0262 | 0,0578 |
| GSM8K preguntas y soluciones | 121 | 0,0086 | 0,0072 | 0,0164 |
| CRUXEval codigo | 26 | 0,0136 | 0,0080 | 0,0198 |

### Similitud frente a un archivo mayor (PyTorch, WikiText-2 test, 148.335 posiciones)

| Metrica | KLmix | UD-Q3_K_XL | Q4_K_M |
|---|---:|---:|---:|
| Tamano (GB) | 2,44 | 2,44 | 2,74 |
| KL medio (menor es mejor) | 0,0282 | 0,0603 | 0,0263 |
| Perplejidad (original: 8,620) | 8,830 | 8,986 | 8,663 |
| Mismo top-1 que el original | 92,6% | 89,7% | 93,5% |

### Tareas (greedy, thinking off, llama.cpp Metal)

| Metrica | KLmix | UD-Q3_K_XL | Q4_K_M | Original BF16 |
|---|---:|---:|---:|---:|
| GSM8K (1319) | 88,4% | 88,7% | 88,2% | 89,3% |
| CRUXEval-O (800) | 42,4% | 42,3% | 45,1% | 44,5% |
| Misma respuesta final en GSM8K | 89,4% | 89,4% | 90,2% | — |
| Misma respuesta final en CRUXEval-O | 74,1% | 64,4% | 73,8% | — |

### Velocidad (Apple M5 Pro, 24 GB, Metal, medianas de 6 ejecuciones)

| Metrica | KLmix | UD-Q3_K_XL | Q4_K_M |
|---|---:|---:|---:|
| Generacion, prompt 512 tok (tok/s) | 82,1 | 76,2 | 75,0 |
| Generacion, prompt 4096 tok (tok/s) | 79,8 | 74,0 | 71,1 |
| TTFT 512 / 4096 tok (ms) | 309 / 2491 | 292 / 2478 | 294 / 2471 |

## Requisitos de hardware

- VRAM/RAM estimada: 2,44 GB de pesos mas cache KV; con `-c 8192` y 4B de parametros el consumo total ronda los 3,5-4 GB en ejecucion. No hay medidas publicadas de huesped exactas.
- GPU recomendadas: el repositorio no especifica; la medicion fue con Apple M5 Pro 24 GB via Metal. Cualquier GPU con 4-6 GB de VRAM libre (RTX 3060 6 GB, RTX 4060 8 GB, RTX 4090) puede ejecutarlo con `-ngl 99`.
- GPU consumer: si, cabe en GPUs de gama media con 4-6 GB de VRAM y tambien en Apple Silicon.
- Opciones de despliegue: llama.cpp (`llama-server -hf d11scord/Qwen3.5-4B-KLmix-GGUF -ngl 99 -c 8192`), y cualquier frontend compatible con GGUF (Ollama, LM Studio, kobold.cpp). No hay safetensors en este repo, por lo que vLLM o TGI no aplican sin reconvertir.
- Throughput: ~82 tok/s en generacion con M5 Pro 24 GB; TTFT de 309 ms con prompt de 512 tokens y 2491 ms con prompt de 4096. No hay datos de latencia en CUDA.

## Comparativa con modelos similares

| Modelo | Tamano | Bits/peso | KL WikiText-2 2048 | GSM8K | Licencia |
|---|---:|---:|---:|---:|---|
| Qwen3.5-4B KLmix (este) | 2,44 GB | 4,63 | 0,0287 | 88,4% | Apache 2.0 |
| Qwen3.5-4B-knapquant 4.6bpw | ~2,44 GB | 4,6 | 0,0315 | — | No disponible |
| Unsloth Qwen3.5-4B UD-Q3_K_XL | 2,44 GB | ~3,5 (no disponible) | 0,0601 | 88,7% | Apache 2.0 (base) |
| Unsloth Qwen3.5-4B Q4_K_M | 2,74 GB | 4,85 (no disponible) | 0,0263 (PyTorch) | 88,2% | Apache 2.0 (base) |
| Original Qwen3.5-4B BF16 | ~8,4 GB (no disponible) | 16 | ~0 (referencia) | 89,3% | Apache 2.0 |

En similitud, KLmix mejora a UD-Q3_K_XL en KL un 53,2% (IC 95%: 51,1-55,2) segun la medicion en PyTorch, pero queda un 7,4% por detras de Q4_K_M pese a ocupar 300 MB menos. Frente a knapquant, KLmix gana en WikiText-2 2048 (8,8% menor) y pierde en GSM8K (KL 20% mayor) y CRUXEval (70% mayor).

## Limitaciones y advertencias

- Calibracion unica: el autor ha validado con una sola muestra de C4 y no ha medido como varian los resultados con otros datos de calibracion.
- Sesgo de seleccion en WikiText-2: las cifras de WikiText-2 se usaron para escoger metodos, por lo que estan optimizadas para ese conjunto. Las pruebas de GSM8K y CRUXEval son la verificacion mas independiente.
- CRUXEval: KLmix acierta menos que Q4_K_M (42,4% frente a 45,1%, diferencia 2,75 puntos con IC 95% 0,75-4,75). Aunque coincide mas con el original (74,1% frente a 73,8% en Q4_K_M y 64,4% en UD-Q3_K_XL), la mayoria de coincidencias extra son tareas que el original responde mal.
- Solo texto: no incluye proyector de vision ni cabecera MTP; para uso multimodal hay que buscar otra variante.
- Contexto efectivo no verificado: el autor no publica pruebas de longitud de contexto del modelo base; las evaluaciones se hacen a 2048 y 512 tokens, y el ejemplo usa 8192.
- Thinking activado por defecto en `llama-server`: los benchmarks se midieron con thinking desactivado, por lo que en uso real el rendimiento percibido puede diferir si se deja activado.
- Repositorio sin descargas ni likes en el momento de la ficha: modelo de autor individual, sin validacion independiente mas alla de las mediciones del propio autor.
- Licencia Apache 2.0 heredada del base, que permite uso comercial sin restricciones; pero el modelo base Qwen3.5-4B impone sus propias condiciones que hay que consultar en el enlace de licencia del base.
- Riesgo de alucinacion y sesgos: no hay estudio especifico sobre este checkpoint; el autor recomienda evaluar en la tarea objetivo antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d11scord/Qwen3.5-4B-KLmix-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Variante knapquant comparada: https://huggingface.co/MissingPackage/Qwen3.5-4B-knapquant-GGUF
- GGUF de Unsloth (referencia revision e87f176): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Papers citados en tags: arXiv 2604.13440 (no verificado) y arXiv 2210.17323 (https://arxiv.org/abs/2210.17323)
- Mapa de cuantizacion: `recipe.json` dentro del propio repositorio
