# Liusuthu/RLT-3layers-2loops

## Resumen

RLT-3layers-2loops es un modelo de lenguaje causal publicado por el desarrollador independiente Liusuthu, basado en la arquitectura Rectified Looped Transformer (RLT). Se trata de un transformer con pesos compartidos: un unico bloque de 3 capas se aplica de forma iterativa (2 bucles por defecto en inferencia), de modo que el modelo reutiliza los mismos parametros varias veces para profundizar el calculo sin aumentar el numero de pesos. Cuenta con 278.169.600 parametros totales en safetensors FP32 y una longitud de contexto de 1.024 tokens.

La innovacion central es el esquema de "rectificacion" entre bucles: en cada iteracion el bloque compartido predice un estado final y, cuando quedan r bucles, el modelo avanza una fraccion 1/r de la distancia entre el estado actual y esa prediccion. Esto convierte el numero de bucles en un presupuesto de computo ajustable en tiempo de inferencia sin reentrenar.

Es relevante como pieza de investigacion sobre transformers con profundidad recurrente y eficiencia de parametros, no como modelo de produccion: es un checkpoint pequeno, entrenado desde cero sobre Pile deduplicado con solo 6.881 millones de tokens y una ventana de 1.024 tokens, lo que limita su calidad frente a modelos de escala similar entrenados con ordenes de magnitud mas de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Rectified Looped Transformer (transformer causal con bloque compartido y bucles iterativos) |
| Parametros totales | 278.169.600 |
| Parametros activos | no disponible (no es MoE; el bloque de 3 capas se reutiliza en cada bucle) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32 safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible para los pesos; el codigo de inferencia incluido se rige por la licencia LoopFormer/nanoGPT y el tokenizador por la licencia del vocabulario GPT-2 |
| Formato de pesos | safetensors (FP32), con embeddings de entrada y salida atados |
| Tamano del repositorio | 1,1 GB |
| Libreria | transformers (requiere trust_remote_code=True) |
| Version de referencia | Transformers 4.57.3 |

## Arquitectura y entrenamiento

El modelo es un transformer causal con atencion multi-cabeza de 32 cabezas, tamano oculto de 2.048 y un unico bloque de 3 capas cuyos pesos se comparten entre iteraciones. En cada bucle el bloque produce una prediccion del estado final; el mecanismo de rectificacion desplaza el estado actual una fraccion 1/r de la distancia hacia esa prediccion, siendo r el numero de bucles restantes. El presupuesto de inferencia es configurable mediante el argumento `num_loops` (2 por defecto), lo que permite intercambiar computo por calidad sin cambiar los pesos.

El entrenamiento se realizo desde cero sobre EleutherAI/the_pile_deduplicated, con 6.881.280.000 tokens, 14.000 pasos y semilla 3407. No se documenta en la informacion disponible el uso de RLHF, DPO u otras fases de alineacion, ni la composicion detallada del dataset mas alla del corpus Pile deduplicado. El tokenizador es el vocabulario y merges de GPT-2 (OpenAI). El checkpoint se distribuye en FP32 con embeddings atados.

## Capacidades

- Generacion de texto causal autorregresiva en ingles.
- Presupuesto de computo ajustable en inferencia mediante el parametro `num_loops` (por ejemplo, `num_loops=4`).
- Razonamiento iterativo implicito derivado de la reutilizacion del bloque compartido entre bucles.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso orquestado.
- Cobertura multilingue limitada al ingles.
- No se documentan capacidades de vision, audio, thinking mode ni etiquetas think.
- Compatible con la API estandar de `AutoModelForCausalLM` y `generate` de Transformers con `trust_remote_code=True`.

## Casos de uso

- Investigacion sobre profundidad recurrente: permite estudiar como varia la perplejidad y la calidad de generacion al aumentar `num_loops` con un mismo conjunto de pesos, sin reentrenar.
- Experimentos de eficiencia de parametros: con 278 millones de parametros y 3 capas fisicas, sirve como base para comparar transformers profundos frente a transformers recurrentes en tareas controladas.
- Prototipado de pipelines de generacion en ingles sobre GPU de consumo: el checkpoint FP32 ocupa aproximadamente 1,1 GB, por lo que cabe en tarjetas con 4 GB o mas de VRAM.
- Educacion y docencia: el codigo de inferencia incluido y el tokenizador GPT-2 facilitan explicar el funcionamiento de un transformer con pesos compartidos en un cuaderno de PyTorch.
- Generacion de texto corto y completado de prompts en entornos de prueba, con la ventana de 1.024 tokens como limite practico para contextos.
- Reproduccion de resultados academicos: la semilla 3407, el numero de pasos y el corpus estan documentados, lo que permite replicar el entrenamiento a pequena escala.
- Base para fine-tuning ligero en dominios acotados en ingles, dado el reducido coste de almacenamiento y de computo del checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP32: aproximadamente 1,1 GB solo para pesos, mas memoria de activaciones y cache KV; en la practica, entre 2 y 3 GB para secuencias de 1.024 tokens con lote pequeno.
- VRAM estimada en FP16/BF16: aproximadamente 0,6 GB para pesos, si se convierte el checkpoint manualmente.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son suficientes y quedan sobradamente dimensionadas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU discreta moderna con 4 GB o mas.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (via oficial documentada); no se documenta soporte verificado en vLLM, llama.cpp, Ollama ni TGI, y la naturaleza de codigo personalizado del checkpoint hace probable que requiera adaptaciones.
- Latencia y throughput: no disponibles en la informacion proporcionada; el coste escala de forma aproximadamente lineal con `num_loops`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RLT-3layers-2loops | 278 M | 1.024 | Transformer con bloque compartido y bucles rectificados | no disponible | Hugging Face |
| GPT-2 small | 124 M | 1.024 | Transformer causal denso | MIT | Hugging Face |
| GPT-2 medium | 355 M | 1.024 | Transformer causal denso | MIT | Hugging Face |
| Pythia-410M | 410 M | 2.048 | Transformer causal denso (suite de interpretabilidad) | Apache 2.0 | Hugging Face |

La comparacion es orientativa por escala de parametros; no se dispone de resultados de benchmarks del RLT-3layers-2loops que permitan contrastar calidad frente a estas alternativas. Frente a GPT-2 y Pythia, el RLT ofrece un presupuesto de computo ajustable en inferencia y un numero de capas fisicas mucho menor, pero cuenta con muchas menos senales de entrenamiento y una licencia no declarada.

## Limitaciones y advertencias

- Entrenado con solo 6.881 millones de tokens, muy por debajo de los regimenes habituales (cientos de miles de millones o billones), lo que limita la calidad y la cobertura de conocimiento.
- Ventana de contexto de 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo ingles; no se documenta soporte de castellano ni de otros idiomas.
- Riesgo elevado de alucinacion y de generacion incoherente en temas especializados o prompts complejos.
- No se documentan fases de alineacion (RLHF/DPO) ni filtros de seguridad; no es adecuado para aplicaciones de cara al usuario sin capas adicionales de moderacion.
- Sesgos conocidos: no documentados, pero el corpus Pile contiene sesgos de web, libros y codigo que el modelo puede reproducir.
- Licencia de los pesos no disponible: no puede asumirse uso comercial sin aclaracion del autor.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar el archivo de implementacion antes de desplegarlo.
- El codigo de inferencia se rige por la licencia LoopFormer/nanoGPT y el tokenizador por la de GPT-2; ambas deben respetarse en cualquier redistribucion.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Liusuthu/RLT-3layers-2loops
- Paper (arXiv): https://arxiv.org/abs/2611.16265
- Pagina del proyecto: https://mushengli.dev/blogs/rectified-looped-transformer/
- Tokenizador GPT-2 (OpenAI): https://huggingface.co/openai-community/gpt2/tree/607a30d783dfa663caf39e06633721c8d4cfcd7e
- Dataset de entrenamiento (EleutherAI/the_pile_deduplicated): https://huggingface.co/datasets/EleutherAI/the_pile_deduplicated
- Licencia del codigo de inferencia: ./LICENSE-CODE (dentro del repositorio)
- Aviso del tokenizador: ./LICENSE-TOKENIZER (dentro del repositorio)
