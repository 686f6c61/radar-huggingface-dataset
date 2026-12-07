# EastonS/qwen3-1.7b-platos-key

## Resumen

Qwen3-1.7b-platos-key es un ajuste fino del modelo base Qwen/Qwen3-1.7B-Base publicado por el usuario EastonS en Hugging Face. El modelo se ha entrenado para responder preguntas factuales cortas sobre entidades con nombre (personas, lugares, obras) de forma mas precisa que el modelo base, y para detenerse tras emitir la respuesta en lugar de continuar generando texto. El entrenamiento se enmarca en la competicion White Circle Halo, pista `ft-hf`, y utiliza una tecnica de alineacion de claves inspirada en el trabajo "Plato's Key" de Hazy Research.

El modelo conserva la arquitectura y el tamano del Qwen3-1.7B-Base: 1.720.574.976 parametros en formato safetensors, licencia Apache 2.0 y un unico idioma declarado, el ingles. No es un modelo de instrucciones ni un modelo conversacional; es un modelo base post-entrenado con cross-entropy sobre frases factuales de Wikidata y pasajes web cortos, mas un termino de alineacion de estados ocultos contra Qwen3-8B-Base.

Su relevancia es fundamentalmente experimental: demuestra que un ajuste fino ligero con una regularizacion de alineacion de claves puede mejorar la exactitud en hechos no vistos (del 6,4 % al 16,0 % sin ejemplos en el prompt) a costa de un ligero deterioro en tareas de trivia general. Es un modelo de nicho, con cero descargas en el momento de redactar esta ficha, orientado a investigacion sobre representaciones factuales mas que a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B-Base, un transformer decoder-only de la familia Qwen3 con 1.720.574.976 parametros. El post-entrenamiento consistio en cross-entropy sobre frases factuales de Wikidata y pasajes web cortos, durante 2 epocas en una unica GPU H100. Ademas, se anadio un termino de alineacion de claves: para 999 nombres sin hechos asociados, en el ultimo token de cada nombre se empuja el estado oculto del modelo hacia el de Qwen3-8B-Base mediante una rotacion fija. Los pesos entrenados se mezclan despues con los del modelo base en proporcion tres a uno.

La tecnica se apoya en dos trabajos: "Plato's Key" (Hazy Research), que observo que los estados de dos modelos en la posicion de un nombre se alinean tras aplicar una rotacion, y WiSE-FT (arxiv:2109.01903), que propone mezclar pesos ajustados con los originales para preservar capacidades. El dataset utilizado es EastonS/platos-key-facts. No se documentan tecnicas de RLHF ni DPO; el entrenamiento es puramente supervisado con una regularizacion de representacion.

## Capacidades

- Generacion de texto y completado de frases de tipo factual sobre entidades con nombre.
- Respuesta a preguntas factuales cortas, con tendencia a detenerse tras la respuesta (mejora de 17,0 % a 31,7 % en TriviaQA "responde y se detiene").
- Mejora en hechos no vistos sin ejemplos en el prompt (6,4 % a 16,0 % de exactitud en 5.160 hechos).
- Razonamiento de sentido comun basico (ARC-Easy: 70,2 % a 76,2 %).
- Capacidades multilingues: solo ingles declarado.
- No soporta tool calling, function calling ni agentes de forma nativa (es un modelo base, no de instrucciones).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre representaciones factuales: el modelo sirve como banco de pruebas para estudiar como se codifican los hechos sobre entidades en los estados ocultos y como la alineacion de claves afecta a la recuperacion de conocimiento.
- Evaluacion de tecnicas de merging de pesos: permite reproducir el experimento de mezcla tres-a-uno con WiSE-FT y medir su impacto en exactitud factual frente al modelo base.
- Completado de frases factuales en pipelines de extraccion: en tareas donde se necesita que el modelo emita unicamente el dato solicitado sobre una entidad, su tendencia a detenerse tras la respuesta reduce el ruido en la salida.
- Benchmark de referencia para ajustes finos pequenos: con 1,7 B de parametros y entrenamiento en una sola H100, es util como linea base reproducible en experimentos academicos de post-entrenamiento.
- Analisis de degradacion controlada: al documentarse una perdida de 2,5 puntos en TriviaQA y 1,3 en PopQA con ejemplos en el prompt, sirve para estudiar el compromiso entre especializacion y capacidades generales.
- Generacion de respuestas cortas en ingles para tareas de QA cerrado sin instrucciones: adecuado cuando el prompt ya contiene el formato deseado y no se requiere seguimiento de instrucciones.

## Benchmarks y rendimiento

| Benchmark | Base | Este modelo |
|---|---|---|
| 5.160 hechos sin fila de entrenamiento, tres ejemplos en el prompt | 17,2 % | 18,7 % |
| Los mismos hechos, sin ejemplos | 6,4 % | 16,0 % |
| TriviaQA, 2.000 preguntas, tres ejemplos | 34,6 % | 32,1 % |
| TriviaQA, responde y se detiene | 17,0 % | 31,7 % |
| ARC-Easy | 70,2 % | 76,2 % |
| MMLU | 61,8 % | 61,3 % |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 6-8 GB en GPU.
- En cuantizacion de 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1 GB, aunque el autor no documenta cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; una RTX 4090, A100 o H100 ofrece margen holgado. Cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4070 o superiores.
- Despliegue: compatible con transformers y text-generation-inference segun los tags; tambien es viable en llama.cpp u Ollama si se generan pesos GGUF, aunque no se distribuyen oficialmente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| EastonS/qwen3-1.7b-platos-key | 1,72 B | no disponible | Apache 2.0 | Ajuste factual especializado, solo ingles, modelo base |
| Qwen/Qwen3-1.7B-Base | 1,72 B | no disponible | Apache 2.0 | Modelo original sin post-entrenamiento factual |
| Qwen/Qwen3-1.7B | 1,72 B | no disponible | Apache 2.0 | Variante de instrucciones de la misma familia |
| Qwen3-8B-Base | 8 B (aprox.) | no disponible | Apache 2.0 | Modelo mayor usado como referencia de alineacion |

## Limitaciones y advertencias

- Es un modelo base: completa texto y no sigue instrucciones; no debe usarse como asistente conversacional sin un formato de prompt muy controlado.
- Con ejemplos en el prompt rinde peor que el base en trivia general: 2,5 puntos menos en TriviaQA y 1,3 en PopQA.
- Solo soporta ingles; no se declaran capacidades multilingues.
- Riesgo de alucinacion en hechos no cubiertos por el dataset de entrenamiento, especialmente fuera de las entidades vistas en Wikidata.
- La mejora en hechos sin ejemplos es modesta en terminos absolutos (16,0 % de exactitud), por lo que no es fiable como fuente de verdad factual.
- No se documentan sesgos especificos, pero al entrenarse sobre Wikidata y pasajes web hereda los sesgos de esas fuentes.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias y el caracter experimental del ajuste desaconsejan su uso en produccion sin evaluacion adicional.
- El modelo tiene cero descargas y dos likes en el momento de la ficha; no hay evidencia de uso en produccion ni comunidad de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EastonS/qwen3-1.7b-platos-key
- Dataset de entrenamiento: https://huggingface.co/datasets/EastonS/platos-key-facts
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Blog "Plato's Key" (Hazy Research): https://hazyresearch.stanford.edu/blog/2026-11-25-platos-key
- Paper WiSE-FT: https://arxiv.org/abs/2109.01903
