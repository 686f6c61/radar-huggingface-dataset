# jbk958/Inkling-2-Mini-ternary

## Resumen

Inkling-2-Mini-ternary es una cuantizacion ternaria (1.58 bits) del modelo thinkingmachines/Inkling-2-Mini, publicada por el usuario jbk958. El modelo base es un transformer con arquitectura MoE y bucle de capas (looped transformer) de 26.4B parametros totales, del cual aproximadamente 24.5B corresponden a expertos enrutados (128 expertos por capa en 24 capas). La cuantizacion convierte todos los pesos de los expertos a valores en {-1, 0, +1} con una escala fp16 por cada 128 entradas, mientras que atencion, router, normalizaciones, embeddings y lm_head permanecen sin cambios.

El objetivo es claro: hacer que un modelo de 26.4B parametros quepa y funcione integramente en memoria en un Mac Apple Silicon de 16 GB. Los ficheros ocupan 8.3 GB frente a los aproximadamente 20 GB del checkpoint original en NVFP4/MXFP8. La innovacion tecnica principal es que la cuantizacion se calibra teniendo en cuenta el bucle del modelo: las capas 6-17 se ejecutan tres veces por token y cada pasada posterior lee mensajes de la anterior, un camino que amplifica el error de cuantizacion si no se trata.

Es relevante ahora porque demuestra que la cuantizacion ternaria con calibracion especifica de arquitectura permite ejecutar modelos MoE de gran tamano en hardware de consumo, a costa de una perdida medible de calidad (MMLU cae de 79.9% a 71.5%, GSM8K de 96.9% a 68.8% en las primeras 32 preguntas). El modelo es solo texto y requiere un runtime propio en PyTorch con kernels Metal; no es cargable con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de capas (looped transformer); capas 6-17 se ejecutan 3 veces por token |
| Parametros totales | 26.4B |
| Parametros activos | no disponible (128 expertos enrutados por capa × 24 capas; ~24.5B en expertos) |
| Longitud de contexto | no disponible (el runtime usa max_len configurable, ejemplo con 1024) |
| Tipos de cuantizacion | Ternaria 1.58-bit (pesos en {-1, 0, +1}) con escala fp16 por cada 128 entradas; atencion, router, norms, embeddings y lm_head sin cuantizar |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (runtime propio en `inkling_ternary/`); no compatible con transformers |
| Tamano del repo | 8.9 GB (ficheros del modelo: 8.3 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con una innovacion estructural: las capas 6 a 17 se ejecutan tres veces por token, y cada pasada posterior consume los mensajes de la pasada anterior. Esto significa que un token atraviesa efectivamente 48 aplicaciones de capa (24 capas mas las 12 repetidas dos veces adicionales). Los expertos enrutados (128 por capa, 24 capas, 3.072 en total) son los unicos pesos cuantizados a ternario; el resto de componentes mantiene su precision original.

La cuantizacion se construyo con GPTQ calibrado por trayectoria. Para las capas del bucle, las matrices de Hessian se suman sobre las tres pasadas, de modo que los codigos ternarios se optimizan considerando el efecto acumulado del bucle. El autor diagnostico primero que el redondeo ternario ingenuo eleva la perplejidad en wikitext-2 de 10.05 a 22.13, y que dar al modelo cuantizado los estados originales de la pasada anterior del bucle reduce su KL un 65%. La calibracion uso unas 1.3k secuencias de 512 tokens (0.65M tokens) de fineweb-edu, codeparrot, ultrachat_200k, NuminaMath-CoT y wikitext, con el modelo original NVFP4/MXFP8 como profesor. Todo el proceso se ejecuto en un unico M1 Pro de 16 GB.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat y soporte de esfuerzo de razonamiento (`--effort`, por defecto `none`).
- Razonamiento matematico de varios pasos (GSM8K), aunque con perdida notable respecto al original.
- Conocimiento general y respuesta a preguntas de opcion multiple (MMLU).
- Generacion de codigo, dado que el dataset de calibracion incluye codeparrot.
- Modo de razonamiento visible mediante etiquetas think (opcion `--show-thinking`).
- Decodificacion por lotes de varios prompts simultaneamente (`generate.py` acepta varios `--prompt`).
- Evaluacion de scoring: `model.forward_hidden` y `model.logits` permiten obtener distribuciones de siguiente token.
- No incluye vision ni cabeza de prediccion multi-token del modelo original.
- Solo texto y solo ingles.

## Casos de uso

- Inferencia local en Mac Apple Silicon: el caso de uso central. Un M1 Pro de 16 GB carga el modelo en unos 10 s usando 7.5 GB de GPU y genera texto sin conexion, adecuado para prototipos y demos en portatil.
- Asistente conversacional offline: con plantilla de chat y decodificacion multi-turno, sirve para asistentes que deben funcionar sin red ni GPU dedicada, aceptando el coste de ~0.8 s por token.
- Experimentacion con cuantizacion ternaria: investigadores que estudian el impacto del redondeo ternario en arquitecturas MoE con bucle pueden usar este checkpoint como referencia reproducible frente al original.
- Generacion de codigo asistida en local: el modelo conserva capacidad de codigo por su calibracion con codeparrot, util para autocompletado o explicacion de fragmentos en entornos sin GPU.
- Evaluacion de calidad post-cuantizacion: los scripts de scoring permiten medir KL y top-1 frente al profesor, util para validar pipelines de compresion.
- Razonamiento matematico de un solo paso: para problemas aritmeticos simples donde la perdida en GSM8K es tolerable, con esfuerzo de razonamiento configurable.
- Despliegue por lotes en hardware limitado: la decodificacion de cuatro secuencias simultaneas a ~2 tokens/s con 196 KB de KV cache por token permite servir varias peticiones cortas en un solo Mac.

## Benchmarks y rendimiento

Evaluacion sobre 32 secuencias de 512 tokens (16 de wikitext-2 test y 16 de documentos held-out de web, codigo y chat). KL medida frente a la distribucion del modelo original (top 64 tokens mas un bucket):

| Modelo | wikitext-2 PPL | KL | top-1 | held-out PPL | KL | top-1 |
|---|---|---|---|---|---|---|
| original (NVFP4/MXFP8) | 10.05 | – | – | 6.32 | – | – |
| redondeo ternario ingenuo | 22.13 | 0.801 | 0.62 | no disponible | no disponible | no disponible |
| codigos GPTQ sin correcciones | 16.77 | 0.515 | 0.68 | 8.38 | 0.317 | 0.786 |
| este modelo | 12.91 | 0.249 | 0.787 | 6.99 | 0.161 | 0.851 |

Benchmarks de tareas:

| Benchmark | Original | Este modelo | GPTQ sin correcciones |
|---|---|---|---|
| MMLU 0-shot, 1.140 preguntas (20 por materia) | 79.9% | 71.5% | 63.5% |
| GSM8K, primeras 32 preguntas | 96.9% | 68.8% | 53.1% |
| GSM8K, primeras 48 preguntas | 91.7% | 72.9% | no disponible |
| GSM8K, primeras 100 preguntas | no disponible | 73.0% | no disponible |

Notas del autor: MMLU usa prompt de lm-eval con respuesta como token mas probable entre " A" y " D". GSM8K usa plantilla de chat, esfuerzo de razonamiento "none", decodificacion greedy, maximo 512 tokens nuevos y correccion sobre una linea final "Answer: N". De los 27 fallos en las primeras 100 preguntas de GSM8K, 17 se cortaron por el limite de 512 tokens y 10 fueron respuestas erroneas. Los intervalos de confianza al 95% son de aproximadamente ±3 puntos para MMLU y ±9 puntos para GSM8K con 100 preguntas.

## Requisitos de hardware

- VRAM/memoria: 7.5 GB de GPU en carga residente; requiere un Mac Apple Silicon con 16 GB o mas.
- GPU: probado en M1 Pro de 16 GB con macOS 27, Python 3.11 y torch 2.8.0. Los kernels fusionados son exclusivos de Metal (MPS); no se ha probado en CUDA ni CPU.
- Consumer GPU: si, en Apple Silicon de 16 GB; no hay soporte documentado para GPUs NVIDIA consumer.
- Despliegue: runtime propio en PyTorch (`inkling_ternary/`) con `generate.py`; no compatible con vLLM, llama.cpp, Ollama ni TGI. transformers no puede cargar los ficheros.
- Latencia y throughput: ~0.8 s por token para una secuencia (greedy, KV cache) y ~2 tokens/s para cuatro secuencias decodificadas juntas en M1 Pro. La mayor parte del tiempo se va en el despacho de operaciones PyTorch a traves de 48 aplicaciones de capa por token, no en la aritmetica ternaria.
- KV cache: 196 KB por token; cuatro secuencias de 768 tokens caben en 16 GB.
- Carga: unos 10 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-ternary | 26.4B (MoE, ternario) | no disponible | 71.5% | 68.8% (32 preguntas) | apache-2.0 | Hugging Face, runtime propio |
| thinkingmachines/Inkling-2-Mini (original NVFP4/MXFP8) | 26.4B (MoE) | no disponible | 79.9% | 96.9% (32 preguntas) | no disponible | Hugging Face, ~20 GB |
| Codigos GPTQ sin correcciones (variante del autor) | 26.4B (MoE, ternario) | no disponible | 63.5% | 53.1% (32 preguntas) | apache-2.0 | no disponible como checkpoint independiente |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad significativa: MMLU cae 8.4 puntos y GSM8K cae 28.1 puntos en las primeras 32 preguntas respecto al original; el deterioro es mayor en aritmetica multi-paso que en conocimiento.
- El limite de 512 tokens nuevos corta el razonamiento en muchos problemas de GSM8K (17 de 27 fallos en las primeras 100 preguntas), lo que puede infravalorar o distorsionar la evaluacion.
- Solo texto: no incluye el codificador de vision ni la cabeza de prediccion multi-token del modelo original.
- Solo ingles; no hay soporte multilingue documentado.
- Runtime propietario y no estandar: no carga con transformers ni con herramientas habituales (vLLM, llama.cpp, Ollama, TGI); solo se ha probado en Apple Silicon con MPS y kernels Metal.
- Sin soporte CUDA ni CPU documentado, lo que limita el despliegue en servidores convencionales.
- Riesgo de alucinacion inherente al modelo base, agravado por el error de cuantizacion en las capas del bucle.
- Sesgos del dataset de entrenamiento (fineweb-edu, codeparrot, ultrachat_200k) no evaluados por el autor.
- Muestras de evaluacion pequenas: ±3 puntos en MMLU y ±9 puntos en GSM8K con 100 preguntas; los resultados deben interpretarse con cautela.
- Licencia apache-2.0 declarada, pero conviene verificar la licencia y condiciones del modelo base thinkingmachines/Inkling-2-Mini antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/jbk958/Inkling-2-Mini-ternary
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset codeparrot-clean-valid: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset NuminaMath-CoT: https://huggingface.co/datasets/AI-MO/NuminaMath-CoT
- Dataset wikitext: https://huggingface.co/datasets/Salesforce/wikitext
