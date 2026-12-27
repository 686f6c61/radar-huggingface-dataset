# KrynexAI/Gemma-3-270m-it-GGUF

## Resumen

Gemma 3 270M IT GGUF es la version cuantizada en formato GGUF del modelo google/gemma-3-270m-it, la variante mas pequena de la familia Gemma 3 de Google DeepMind, publicada en este repositorio por KrynexAI (KrynexLabs). El modelo original es un transformer denso de 270 millones de parametros con 32K tokens de ventana de contexto, disenado para tareas de generacion de texto en entornos con recursos muy limitados y con soporte multilingue en mas de 140 idiomas.

La relevancia de esta ficha radica en que KrynexAI ofrece hasta 19 variantes de cuantizacion GGUF (desde IQ3_XXS de ~225 MB hasta BF16 de ~518 MB), lo que permite ejecutar el modelo en telefonos, portatiles y dispositivos de borde sin GPU dedicada mediante llama.cpp, Ollama o LM Studio. El modelo base esta entrenado con 6 billones de tokens y la fecha de corte del conocimiento es agosto de 2024.

Se trata de una adaptacion de pesos, no de un modelo nuevo: la arquitectura, el entrenamiento y las evaluaciones corresponden a Google DeepMind, y el uso comercial esta sujeto a los terminos de la licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 3) |
| Parametros totales | 268.098.176 (aprox. 270M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K tokens (variante 270M; las variantes 4B/12B/27B de Gemma 3 llegan a 128K) |
| Tipos de cuantizacion | IQ3_XXS, IQ3_XS, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q4_K_L, Q5_K_S, Q5_K_M, Q5_K_L, Q6_K, Q6_K_L, Q8_0, BF16, imatrix |
| Idiomas soportados | Mas de 140 idiomas (segun la model card de Gemma 3) |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | GGUF (llama.cpp); el repositorio ocupa 4,3 GB |

## Arquitectura y entrenamiento

Arquitectura de transformer denso de 270 millones de parametros, derivada de la familia Gemma 3 de Google DeepMind. En esta variante de 270M no hay vision (el soporte de imagen se limita a los tamanos 4B, 12B y 27B) y la ventana de contexto se reduce a 32K tokens, frente a los 128K de los modelos mayores de la familia.

El modelo base fue entrenado con 6 billones (trillion) de tokens sobre una mezcla de documentos web dominados por 140 idiomas, codigo y matematicas, con fecha de corte de agosto de 2024. La version "-it" es la variante instruction-tuned, orientada a conversacion y seguimiento de instrucciones; la model card no detalla el proceso de ajuste (RLHF, DPO) ni hiperparametros de entrenamiento. Este repositorio de KrynexAI no anade entrenamiento: solo aplica cuantizacion GGUF, incluyendo variantes IQ con matrices de importancia (imatrix) para preservar calidad en bitrates bajos.

## Capacidades

- Generacion de texto y conversacion multi-turno con formato de chat de Gemma (`<start_of_turn>user` / `<start_of_turn>model`).
- Seguimiento de instrucciones y respuesta a preguntas (variante instruction-tuned).
- Generacion y comprension basica de codigo y matematicas, segun la composicion del dataset de entrenamiento.
- Soporte multilingue en mas de 140 idiomas.
- No incluye vision: la entrada de imagen solo existe en los tamanos 4B, 12B y 27B de Gemma 3.
- No se documenta soporte de tool calling, function calling ni modo thinking en la informacion disponible.
- Ejecucion en CPU y GPU mediante llama.cpp, con servidor compatible con la API de OpenAI.

## Casos de uso

- Clasificacion y enrutado de texto en dispositivos: con 225-241 MB en cuantizaciones IQ3/Q4 puede ejecutarse en telefonos y dispositivos IoT para etiquetar tickets, correos o mensajes en movil sin conexion.
- Asistentes embebidos en aplicaciones de escritorio o moviles: el modelo cabe en RAM de consumo y responde en local, lo que evita enviar datos sensibles a la nube.
- Autocompletado y sugerencias de texto: para editores o formularios donde se necesita baja latencia y un modelo pequeno que no consuma VRAM de GPU dedicada.
- Prototipado rapido en investigacion: permite probar prompts, formatos de chat y pipelines de evaluacion en maquinas modestas antes de escalar a Gemma 3 4B o superior.
- Traduccion y resumen ligero multilingue: la cobertura de mas de 140 idiomas y la ventana de 32K tokens permiten resumir documentos cortos en local.
- Generacion de codigo en herramientas de linea de comandos: integracion via llama-server con API compatible con OpenAI para completar snippets o explicar codigo en entornos sin GPU.
- Pruebas de cuantizacion y benchmarking de llama.cpp: el repositorio ofrece hasta 19 variantes de cuantizacion para comparar calidad frente a tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM en inferencia: entre ~225 MB (IQ3_XXS) y ~278 MB (Q8_0); ~518 MB en BF16. Con overhead de contexto y runtime, el modelo cabe holgadamente en menos de 1 GB de memoria.
- Cabe en cualquier GPU de consumo, incluida una GTX 1060 o superior, y en iGPU modernas; en la practica esta pensado para ejecucion en CPU.
- GPU recomendadas: no necesita GPU dedicada; funciona en CPU de portatiles y moviles. En GPU, cualquiera con al menos 1 GB de VRAM es suficiente.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), LM Studio, Ollama y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Recomendacion del autor: Q4_K_M, Q4_0 o IQ4_NL para moviles y poca RAM; IQ3_XXS o Q3_K_S para el menor tamano; Q8_0 o BF16 para maxima calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma 3 270M IT (este, GGUF) | 270M | 32K | Gemma Terms of Use | GGUF en este repo; safetensors en google/gemma-3-270m-it |
| Gemma 3 1B IT | ~1B (no confirmado) | 32K | Gemma Terms of Use | Safetensors y GGUF (no incluido en este repo) |
| Gemma 3 4B IT | 4B | 128K | Gemma Terms of Use | Safetensors y GGUF |
| SmolLM2 135M / Qwen3 0.6B | ~135M / ~0.6B | no disponible | Apache 2.0 (segun sus repos) | no verificado en esta busqueda |

Los datos de SmolLM2 y Qwen3 son estimaciones de categoria y no se han confirmado en la informacion proporcionada; la comparativa de rendimiento entre ellos no esta disponible.

## Limitaciones y advertencias

- Modelo de 270M de parametros: capacidad de razonamiento, codigo y seguimiento de instrucciones muy inferior a modelos de 4B o superiores; no es apto para tareas complejas sin validacion.
- Riesgo alto de alucinacion en hechos concretos y matematicas por el tamano reducido.
- Sin vision: la entrada de imagen no esta soportada en la variante 270M.
- La cuantizacion IQ3 y Q3 puede degradar la calidad; el autor recomienda Q4_K_M o superior para uso general.
- La licencia Gemma Terms of Use impone obligaciones (incluida la politica de uso prohibido de Google) y no es Apache 2.0; revisar antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no existe validacion comunitaria de estas cuantizaciones.
- Las cuantizaciones GGUF corregidas por terceros no estan garantizadas por Google DeepMind; ante problemas, usar los pesos originales en safetensors.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KrynexAI/Gemma-3-270m-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Informe tecnico de Gemma 3 (arXiv): https://arxiv.org/abs/2503.19786
- Gemma en Kaggle: https://www.kaggle.com/models/google/gemma-3
- Gemma en Vertex Model Garden: https://console.cloud.google.com/vertex-ai/publishers/google/model-garden/gemma3
- Responsible Generative AI Toolkit: https://ai.google.dev/responsible/docs/rai-toolkit
