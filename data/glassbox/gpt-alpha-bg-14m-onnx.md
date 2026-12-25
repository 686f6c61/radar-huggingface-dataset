# glassbox/gpt-alpha-bg-14m-onnx

## Resumen

`gpt-alpha-bg-14m-onnx` es un modelo de lenguaje en búlgaro entrenado desde cero por el autor `glassbox`, con 13.772.172 parámetros (etiquetado como 14M). Emplea una arquitectura transformer decoder-only de tipo GPT con 384 dimensiones de embedding, 6 cabezas de atención y 6 capas, y una ventana de contexto de 256 tokens. Se ha exportado a ONNX y cuantizado dinámicamente a int8, lo que reduce el grafo a 17,3 MB y permite ejecutarlo íntegramente en el navegador con `onnxruntime-web`.

El modelo está entrenado sobre una pasada única de un corpus mixto búlgaro limpio (libros, noticias, wiki, foro) de aproximadamente 300 millones de tokens, procedente del dataset `hasankursun/bulgarian-corpus-33b`. Su propósito declarado es la generación de texto en registro búlgaro y la puntuación de naturalidad de frases en cliente, no el razonamiento ni el seguimiento de instrucciones. Obtiene 2,0638 bits por carácter (int8) en un conjunto de validación externo de 100.000 caracteres, con una penalización de solo +0,0018 bpc respecto al grafo fp32.

Su relevancia radica en demostrar que un modelo de 14M parámetros cuantizado a 17,3 MB puede desplegarse en el navegador con una calidad de modelo de lenguaje cercana a la de modelos más grandes del mismo proyecto (el hermano de 29,37M obtiene 2,0765 bpc), a costa de una navegación puramente local sin servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT (RoPE, RMSNorm, SwiGLU, pesos atados, residuales con compuerta highway) |
| Parametros totales | 13.772.172 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (block size 256) |
| Tipos de cuantizacion | int8 dinamico (17,3 MB) y fp32 (68,0 MB) |
| Idiomas soportados | Bulgaro (bg) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17, ejes dinamicos de batch y secuencia, sin KV cache), safetensors y tokenizer JSON (BPE byte-level, vocab 8192) |

## Arquitectura y entrenamiento

El modelo tiene 384 dimensiones de embedding, 6 cabezas y 6 capas, con un tamaño de bloque de 256 y un vocabulario de 8192 tokens mediante BPE byte-level. Incorpora RoPE, RMSNorm, SwiGLU, pesos atados entre embedding y proyección final, y residuales con compuerta de tipo highway. Se entrenó con AdamW, 200 pasos de calentamiento y posterior decaimiento coseno desde un learning rate de 3e-4, con batch size 64 y dropout de 0,2 sobre GPU en la nube.

El entrenamiento consistió en una única pasada sobre un corpus mixto búlgaro (libros, noticias, wiki, foro) de aproximadamente 300 millones de tokens a lo largo de 18.300 iteraciones. No se menciona RLHF ni DPO. El grafo ONNX exportado no incluye KV cache, por lo que cada paso recomputa todo el contexto. El autor advierte de que los kernels wasm y CPU int8 de ONNX Runtime difieren hasta en 0,12 en un logit, lo que en 72 pasos greedy cambió un argmax y alteró el resto de la salida; recomienda condicionar cada paso sobre un prefijo fijo y comparar distribuciones en lugar de cadenas muestreadas.

## Capacidades

- Generación de texto en búlgaro en registro natural, con continuaciones greedy o por muestreo de un contexto de hasta 256 tokens.
- Puntuación de naturalidad de frases búlgaras mediante el cálculo de log-verosimilitud o perplejidad en cliente.
- Ejecución en navegador con `onnxruntime-web` y un port a TypeScript del tokenizer BPE byte-level verificado id-a-id frente a Python sobre 512 frases reales.
- Ejecución local con `onnxruntime` y `tokenizers` en Python (API de un único input `idx` int64 y un único output `logits` float32 de forma [batch, seq, 8192]).
- No soporta tool calling, function calling, agentes, capacidades multimodales ni modo thinking.
- No sigue instrucciones ni mantiene coherencia más allá de los 256 tokens de ventana.

## Casos de uso

- Autocompletado de texto búlgaro en cliente: el modelo puede integrarse en un editor web con `onnxruntime-web` y generar continuaciones de 256 tokens sin enviar datos a un servidor, dado su grafo de 17,3 MB.
- Corrección y puntuación de frases búlgaras: se usa para puntuar pares error/corrección mediante log-verosimilitud, ya que el autor lo plantea como ranking de naturalidad en cliente (aunque recomienda el hermano de 91,26M para esta tarea).
- Prototipado de modelos de lenguaje pequeños en investigación: permite reproducir la arquitectura (384 dim, 6 cabezas, 6 capas, 8192 vocab) y validar pipelines de exportación ONNX y cuantización int8 con una huella mínima.
- Demostraciones educativas de inferencia en navegador: el modelo sirve para explicar de forma práctica cómo funciona un BPE byte-level y un grafo ONNX en `onnxruntime-web` con el port TypeScript verificado frente a Python.
- Generación de texto en registro búlgaro para tareas de relleno o inspiración: aunque el ejemplo de la model card muestra derivas semánticas, el modelo puede usarse para generar texto de relleno en búlgaro con una calidad de lenguaje \(bpc\) de 2,06 en validación externa.
- Evaluación de cuantización dinámica: el repo incluye un registro `bg15m.export.json` con tamaños, diferencias de logits, top-1 agreement y bpc por grafo, útil como caso de estudio de la pérdida (+0,0018 bpc) de int8 frente a fp32.

## Benchmarks y rendimiento

| Modelo | Parametros | Corpus | bpc en held-out externo |
|---|---|---|---|
| **gpt-alpha-bg-14m-onnx (int8)** | 13,77M | mixto, una epoca | **2,0638** |
| **gpt-alpha-bg-14m-onnx (fp32)** | 13,77M | mixto, una epoca | **2,0620** |
| Hermano books-only | 29,37M | ficcion | 2,0765 |
| Modelo books-era anterior | 29,36M | ficcion | 2,1304 |

El conjunto de validación externo es de 100.000 caracteres extraídos de las frases `correct` de `thebogko/bulgarian-grammar-mistakes`. El margen entre modelos no está medido porque solo se entrenó una semilla por configuración, y la loss de validación no es comparable entre modelos por usar tokenizers distintos.

Comprobación de cuantización frente a PyTorch sobre el mismo texto de validación:

| Grafo | Tamano | Max abs logit diff vs PyTorch | Top-1 agreement | bpc held-out |
|---|---|---|---|---|
| `bg15m.onnx` (fp32) | 68,0 MB | 1,7e-05 | 1,00 | 2,0620 |
| `bg15m.int8.onnx` (int8 dinamico) | 17,3 MB | 0,55 | 1,00 | 2,0638 |

int8 cuesta +0,0018 bpc. Como referencia de escala, cambiar de un corpus solo de ficción a un corpus mixto supuso 0,086 bpc en este tamaño.

Resultados declarados en knowledge benchmarks: EXAMS (exámenes escolares búlgaros, 1472 ítems, 25,0% de azar) da **25,07%**, es decir, aproximadamente azar. El hermano de 91,26M llega a 27,85% (5,0 puntos por encima de una red sin entrenar de su forma, z = 3,1). En Belebele, la red sin entrenar iguala o supera a todos los modelos entrenados, por lo que el benchmark no informa a esta escala.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en int8 (grafo de 17,3 MB) y del orden de 68 MB en fp32 para los pesos; el coste real es el de recomputar el contexto completo en cada paso al no haber KV cache.
- GPU recomendadas: el modelo no requiere GPU. Corre en CPU con `onnxruntime` (kernels CPU o wasm) y en navegador con `onnxruntime-web`.
- Cabe holgadamente en cualquier GPU consumer, incluida cualquier integrada, y en Raspberry Pi y similares, dado el tamaño del grafo.
- Opciones de despliegue: `onnxruntime` en Python, `onnxruntime-web` en navegador, y exportación desde PyTorch mediante `model.safetensors` y `config.json`. No hay soporte declarado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor señala que cada paso recomputa todo el contexto de hasta 256 tokens y que los backends wasm y CPU int8 difieren en logits de hasta 0,12.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| **gpt-alpha-bg-14m-onnx** | 13,77M | 256 | MIT | Corpus mixto, 1 semilla, 2,0638 bpc int8 |
| gpt-alpha-bg-91m | 91,26M | no disponible | MIT | Hermano flagship; 93,05% en 2000 pares error/corrección; 27,85% en EXAMS |
| Hermano books-only | 29,37M | no disponible | MIT | Solo ficción; 2,0765 bpc en fp32 |
| Modelo books-era anterior | 29,36M | no disponible | MIT | Solo ficción; 2,1304 bpc |

No se dispone de comparación con modelos externos al proyecto `glassbox` en la información proporcionada.

## Limitaciones y advertencias

- En benchmarks de conocimiento está a nivel de azar: 25,07% en EXAMS (25,0% es azar), sin fiabilidad factual ni seguimiento de instrucciones.
- Coherencia limitada a 256 tokens; el texto puede derivar semánticamente (el ejemplo de la model card muestra una continuación incorrecta).
- No es un detector de guion ni de gibberish: el búlgaro romanizado puede puntuar mejor que el cirílico natural.
- Solo búlgaro, un único corpus y una única semilla por configuración; el margen frente a otros modelos no está medido.
- La cuantización int8 no garantiza salidas idénticas: top-1 agreement 1,00 en la sonda, pero un cambio de argmax observado en 72 pasos greedy por diferencias entre kernels wasm y CPU.
- Licencia MIT: permisiva para uso comercial, pero el modelo no ofrece garantías de calidad en ninguna tarea productiva.
- Para tareas de fluidez y corrección se recomienda usar el hermano `gpt-alpha-bg-91m`, no este.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glassbox/gpt-alpha-bg-14m-onnx
- Demo en navegador: https://restorer-interp-lab.iksnerd.workers.dev/live-lm
- Hermano flagship `gpt-alpha-bg-91m`: https://huggingface.co/glassbox/gpt-alpha-bg-91m
- Dataset de entrenamiento: https://huggingface.co/datasets/hasankursun/bulgarian-corpus-33b
- Dataset de validación: https://huggingface.co/datasets/thebogko/bulgarian-grammar-mistakes
