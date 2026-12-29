# justanurag/ashLM

## Resumen

ashLM es un modelo de lenguaje conversacional de pequeno tamano entrenado desde cero por un desarrollador independiente (Anurag, @oganuragmaurya). El proyecto cubre la cadena completa de entrenamiento: preentrenamiento sobre ClimbMix, ajuste supervisado (SFT) con alrededor de 925.000 conversaciones y una fase final de refuerzo con una variante simplificada de GRPO centrada en problemas de matematicas de primaria. El modelo completo ocupa aproximadamente 1.680 millones de parametros contando las tablas de embedding, de los cuales unos 918 millones estan en matrices de pesos.

Es relevante por su caracter didactico y de investigacion: demuestra que es posible entrenar un modelo conversacional funcional con 7.350 millones de tokens y un coste de unos 160 dolares de GPU en un nodo de 8 x H200, e incluye una build para navegador con WebGPU. La arquitectura es un transformer pre-norm con RoPE, QK-norm, MLP de ReLU al cuadrado, atencion de ventana deslizante, value embeddings y soft-cap en logits, con un contexto muy limitado de 2.048 tokens y soporte exclusivo de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer pre-norm: RoPE, QK-norm, MLP ReLU^2, atencion de ventana deslizante (3 capas cortas de 512 tokens y 1 completa), value embeddings, residual lambdas, embeddings no compartidos, logit soft-cap |
| Parametros totales | 1.681.786.938 (~918 M en matrices de pesos, el resto en tablas de embedding) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (los pesos se publican en fp32 para matrices y bf16 para embeddings; la build de navegador usa bf16) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), mas `config.json` y `tokenizer.tiktoken`; build WebGPU en 43 ficheros bf16 con `manifest.json` y checksums SHA-256 |

Otros datos: 26 capas x 1664 de ancho, 13 cabezas de 128, vocabulario de 32.768 tokens con tokenizador BPE propio. Tamano del repositorio: 8,6 GB.

## Arquitectura y entrenamiento

El modelo usa una arquitectura transformer propia, no compatible con `transformers`, lo que obliga a ejecutarlo con el codigo del proyecto (`ashlm`). Las innovaciones tecnicas mas destacables son la atencion de ventana deslizante en un patron de tres capas de 512 tokens seguidas de una completa, los value embeddings, las residual lambdas, el QK-norm y el logit soft-cap. En GPU Linux emplea FlashAttention-3; en Mac o CPU recurre a la atencion estandar de PyTorch.

El preentrenamiento consumio 7.350 millones de tokens de ClimbMix (~8 tokens por parametro) durante 7.007 pasos en 181 minutos sobre 8 x H200, con Muon y AdamW como optimizadores, alcanzando una loss de validacion final de 0,699 bits por byte. El SFT se realizo sobre unas 925.000 conversaciones que combinan SmolTalk, auxiliares de MMLU, ARC, GSM8K con herramienta calculadora, tareas sinteticas de ortografia y aritmetica, y conversaciones sobre la identidad del modelo (con una segunda pasada breve para restaurar dicha identidad). El RL consistio en un GRPO simplificado sobre GSM8K: 16 muestras por problema, congelando embeddings y escalares y entrenando solo las matrices de pesos a una tasa de aprendizaje baja; se selecciono el checkpoint 100 de 197 por puntuacion de GSM8K.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento aritmetico directo (99,9 % en la prueba de aritmetica del autor) y conteo de letras (98,6 % en Spelling bee).
- Uso de herramienta calculadora para aritmetica y conteo de letras, activado cuando el modelo lo solicita.
- Resolucion de problemas matematicos de primaria con la calculadora (17,4 % en GSM8K).
- Respuestas de opcion multiple en el rango de un modelo pequeno (ARC-Easy 65,9 %, ARC-Challenge 53,2 %, MMLU 37,8 %; el azar es 25 %).
- Identidad propia: se identifica como ashLM, de Anurag, en 26 de 28 muestras.
- Ejecucion en navegador mediante WebGPU con la misma flatten de pesos en bf16.
- No dispone de vision, audio, modo pensamiento explicito ni soporte multilingue.

## Casos de uso

- Evaluacion de pipelines de entrenamiento: el modelo sirve como banco de pruebas de bajo coste para validar recetas de preentrenamiento, SFT y RL (Muon, GRPO) antes de escalar.
- Investigacion educativa sobre RL: reproducir el experimento de GRPO simplificado sobre GSM8K con 16 muestras por problema y analizar la ganancia (13,9 % -> 17,4 %).
- Demostraciones de inferencia en navegador: la build WebGPU con 43 ficheros bf16 permite desplegar un chatbot en una pagina web sin backend, util para demos y articulos tecnicos.
- Pruebas de integracion de tool calling: el motor `Engine` ejecuta la calculadora cuando el modelo la invoca, escenario adecuado para validar el bucle de llamada a herramienta en un entorno controlado.
- Tareas de chat breve en ingles: conversaciones cotidianas con SmolTalk como base de SFT, apropiadas para prototipos de asistente con ventana de 2.048 tokens.
- Aritmetica y conteo de caracteres en preprocesado ligero: ejecucion en CPU o Mac mediante la atencion PyTorch de respaldo, para tareas de verificacion numerica sin GPU.
- Experimento de identificacion de modelo: analizar hasta que punto el SFT y el RL degradan o preservan la identidad del modelo (26 de 28 respuestas correctas) y disenar mitigaciones.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre conjuntos de test completos con decodificacion greedy:

| Prueba | ashLM-sft | ashLM (este modelo) |
|---|---|---|
| GSM8K (1.319 problemas, con calculadora) | 13,9 % | 17,4 % |
| ARC-Easy | 65,6 % | 65,9 % |
| ARC-Challenge | 53,2 % | 53,2 % |
| MMLU | 37,6 % | 37,8 % |
| Spelling bee | 98,4 % | 98,6 % |
| Aritmetica | 99,8 % | 99,9 % |

No se han publicado comparativas con modelos de terceros en la informacion disponible.

## Requisitos de hardware

- Peso total de los parametros: 1,68 B. Con los pesos exactos de entrenamiento (fp32 en matrices, bf16 en embeddings) el repositorio ocupa 8,6 GB.
- En bf16 el modelo ronda los 3,4 GB de pesos mas activaciones para 2.048 tokens de contexto, por lo que cabe en GPU de consumo con 8 GB o mas (por ejemplo RTX 3070, RTX 4060 Ti, RTX 4090).
- En CPU o Mac es ejecutable mediante la atencion PyTorch de respaldo, con mayor latencia no medida en la informacion disponible.
- Entrenamiento original: 1 nodo de 8 x H200 durante 181 minutos de preentrenamiento y un coste aproximado de 160 dolares de GPU en total.
- Despliegue: solo con el codigo del proyecto (`ashlm`, `scripts.chat_cli`, `ashlm.engine.Engine`) o el motor WebGPU para navegador; no hay soporte para vLLM, llama.cpp, Ollama ni TGI porque la arquitectura no es compatible con `transformers`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Compatibilidad `transformers` |
|---|---|---|---|---|---|
| ashLM | 1,68 B (918 M en pesos) | 2.048 | Ingles | Apache 2.0 | No |
| SmolLM2-1.7B | ~1,7 B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Si |
| Qwen2.5-1.5B | ~1,5 B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Si |

No se dispone de datos comparativos de rendimiento entre ashLM y estos modelos dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Modelo pequeno: comete con frecuencia errores de hechos y razonamiento y alucina con seguridad, segun el propio autor.
- Solo ingles y contexto de 2.048 tokens, insuficiente para documentos largos o dialogos extensos.
- Sin entrenamiento de seguridad ni de rechazo: no debe usarse en escenarios donde una respuesta danina pueda causar perjuicio.
- La herramienta calculadora solo resuelve aritmetica y conteo de letras.
- Requiere codigo ajeno a `transformers`, lo que complica la integracion en infraestructura estandar (vLLM, TGI, llama.cpp, Ollama).
- Sin datos publicados de cuantizacion ni de rendimiento en produccion; la cuantizacion a 4 o 8 bits habria que generarla y validarla por cuenta propia.
- Licencia Apache 2.0 del modelo; los datos de entrenamiento tienen licencias propias (ClimbMix MIT, SmolTalk Apache 2.0, MMLU MIT, GSM8K MIT, ARC CC BY-SA 4.0), a tener en cuenta en redistribucion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/justanurag/ashLM
- Modelo SFT: https://huggingface.co/justanurag/ashLM-sft
- Modelo base: https://huggingface.co/justanurag/ashLM-base
- Codigo fuente: https://github.com/justanuragmaurya/ashLM
- Build WebGPU: https://github.com/justanuragmaurya/ashLM/tree/main/web
- Dataset ClimbMix: https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset MMLU: https://huggingface.co/datasets/cais/mmlu
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset ARC: https://huggingface.co/datasets/allenai/ai2_arc
- Proyecto de referencia nanochat: https://github.com/karpathy/nanochat
- Perfil del autor: https://x.com/oganuragmaurya
