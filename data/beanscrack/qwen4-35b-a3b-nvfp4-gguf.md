# beanscrack/Qwen4-35B-A3B-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-NVFP4-GGUF es una cuantizacion comunitaria del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario beanscrack en Hugging Face. Se trata de un GGUF en formato NVFP4 (FP4 con escalas calibradas por tensor) pensado para llama.cpp sobre hardware Blackwell, con el objetivo de reducir el peso del modelo desde los 113 GB del GGUF BF16 hasta 44,7 GB manteniendo una calidad muy proxima al original. El modelo base es un transformer con mezcla de expertos (MoE) de 35B parametros nominales y aproximadamente 3B activos por token, e incorpora atencion lineal, atencion QSA y embeddings n-gram PLE por capa.

La relevancia de esta ficha es doble: por un lado documenta el modelo base Qwen4-35B-A3B y, por otro, describe una tecnica de cuantizacion poco habitual (NVFP4 con calibracion mediante NVIDIA Model Optimizer) que permite ejecutar un MoE de gran tamano en una sola GPU profesional Blackwell con perdidas de perplejidad inferiores al 1,5%. No es una cuantizacion realizada con `llama-quantize`, sino una conversion directa de un checkpoint calibrado, lo que explica que las escalas esten presentes en el fichero.

El repositorio tiene 44,7 GB, licencia Apache 2.0 heredada del modelo base, y solo incluye el modelo de texto (sin proyector de vision). Esta pensado para inferencia en llama.cpp con soporte de `qwen4exp` y NVFP4, y ha sido probado unicamente en una RTX PRO 6000 Blackwell (SM120).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal, atencion QSA y embeddings n-gram PLE por capa |
| Parametros totales | 56.376.752.381 (segun safetensors del modelo base); nominal 35B-A3B |
| Parametros activos | Aproximadamente 3B por token (MoE, segun nomenclatura A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de uso emplea `-c 32768` |
| Tipos de cuantizacion | NVFP4 para expertos enrutados; F8_E4M3 para atencion lineal, QSA y PLE; BF16 para embeddings, output, expertos compartidos, router, hyper-connections e indexador QSA |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico `Qwen4-35B-A3B-NVFP4.gguf`, 44,7 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) en el que solo se activan aproximadamente 3B parametros por token, lo que reduce el coste computacional frente a un denso de 35B. Incorpora mecanismos poco comunes: atencion lineal, atencion QSA (con un indexador propio) y una tabla de embeddings n-gram PLE por capa (`per_layer_token_embd`) que en este GGUF ocupa unos 20 GB en FP8. El checkpoint incluye una cabeza MTP (multi-token prediction), aunque la build de llama.cpp empleada no la utiliza.

Sobre el entrenamiento del modelo base no se proporciona informacion en la documentacion disponible (numero de tokens, composicion del dataset, RLHF/DPO). Lo que si se documenta es el proceso de cuantizacion: se parte de un checkpoint calibrado con NVIDIA Model Optimizer usando 512 muestras de 2048 tokens, mayoritariamente codigo y trazas de agentes de ingenieria de software. Las escalas de peso e input por tensor se calculan durante esa calibracion y se exportan junto a los pesos; despues se convierten a GGUF con `convert_hf_to_gguf.py`, requiriendo un parche de unas 8 lineas en `conversion/qwen4exp.py` para aceptar la tabla PLE fusionada que exporta ModelOpt.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y resolucion de problemas matematicos: en GSM8K-200 obtiene un 97,0% con thinking desactivado en esta cuantizacion.
- Generacion de codigo: la calibracion se centro en Python y C++, y la perplejidad en codigo es de 3,19 frente a 3,14 en BF16.
- Soporte de modo thinking (la model card menciona que el benchmark se ejecuto con thinking off, lo que implica que existe un modo con etiquetas think).
- Capacidades de agente multi-paso y trazas de ingenieria de software, segun la mezcla de calibracion empleada.
- Tool calling / function calling: no se documenta explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.
- Vision: el repositorio no incluye proyector de vision (mmproj), por lo que esta cuantizacion es solo de texto.

## Casos de uso

- Asistente de codigo en local sobre GPU Blackwell: con 44,7 GB y cuantizacion NVFP4, el modelo cabe en una RTX PRO 6000 y permite autocompletado, refactorizacion y explicacion de codigo Python y C++ con una perdida de perplejidad del 1,5% respecto a BF16.
- Razonamiento matematico en produccion: el 97,0% en GSM8K-200 con decoding greedy lo hace adecuado para resolver problemas aritmeticos y de varios pasos en pipelines internos donde no se quiere depender de APIs externas.
- Agentes de ingenieria de software: la calibracion con trazas de agentes sugiere buen comportamiento en tareas de edicion de repositorios, ejecucion de comandos y correccion de errores en bucles multi-paso.
- Despliegue en servidor con llama.cpp: el comando `llama-server -m ... -ngl 99 -fa on --jinja -c 32768` permite exponer un endpoint compatible con la API de OpenAI para integracion en herramientas internas.
- Prototipado de aplicaciones conversacionales de contexto largo: con `-c 32768` se pueden mantener conversaciones multi-turno y procesar documentos extensos, aunque el limite real de contexto del modelo base no esta documentado.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye metricas de KLD (media 0,0940, mediana 0,0102) y coincidencia top-1 (91,2%), utiles como referencia para comparar otras cuantizaciones del mismo modelo.
- Investigacion sobre MoE de gran tamano en hardware consumer/prosumer: sirve para estudiar el equilibrio entre VRAM, RAM de sistema y rendimiento en arquitecturas Blackwell.

## Benchmarks y rendimiento

Resultados medidos por el autor contra un GGUF BF16 del mismo modelo en llama.cpp sobre RTX PRO 6000 Blackwell, contexto de 512 tokens:

| Metrica | BF16 | NVFP4 (esta cuantizacion) |
|---|---|---|
| Perplejidad Wikitext-2 (80 chunks) | 7,2988 ± 0,137 | 7,3496 ± 0,137 (+0,7%) |
| Perplejidad codigo Python + C++ (60 chunks) | 3,1448 ± 0,057 | 3,1911 ± 0,058 (+1,5%) |
| KLD media en codigo vs BF16 | — | 0,0940 |
| KLD mediana en codigo | — | 0,0102 |
| Coincidencia top-1 con BF16 en codigo | — | 91,2% |
| GSM8K-200 (thinking off, greedy) | 98,0% (196/200) | 97,0% (194/200) |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni otros benchmarks estandar del modelo base.

## Requisitos de hardware

- VRAM estimada: el GGUF BF16 de 113 GB usaba unos 66 GB de VRAM con `-ngl 99`; el NVFP4 de 44,7 GB deberia reducir esa cifra de forma proporcional, aunque el autor no da el dato exacto.
- RAM de sistema: la tabla de embeddings PLE n-gram ocupa unos 20 GB en FP8 y llama.cpp la mantiene en memoria de host incluso con `-ngl 99`, por lo que hay que prever al menos esa cantidad de RAM.
- GPU recomendadas: RTX PRO 6000 Blackwell (SM120), unica plataforma probada por el autor. Otras GPU Blackwell podrian funcionar; backends no Blackwell no fueron testados.
- GPU consumer: no se confirma compatibilidad con RTX 4090 u otras consumer, ya que el soporte NVFP4 y `qwen4exp` en llama.cpp esta orientado a Blackwell.
- Opciones de despliegue: llama.cpp con soporte `qwen4exp` y NVFP4 (probado en master `59b7165` compilado con CUDA para SM120); se usa `llama-server` con `--jinja` y `-fa on`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-GGUF (este) | 56,4B totales, ~3B activos | No disponible | GGUF NVFP4/F8/BF16, 44,7 GB | Apache 2.0 | Solo texto, probado en Blackwell |
| Qwen4-35B-A3B (BF16 GGUF) | 56,4B totales, ~3B activos | No disponible | GGUF BF16, 113 GB | Apache 2.0 | Referencia de calidad; requiere ~66 GB VRAM |
| beanscrack/Qwen4-35B-A3B-NVFP4 (safetensors) | 56,4B totales, ~3B activos | No disponible | Safetensors NVFP4 calibrado | Apache 2.0 | Mismo contenido que este GGUF antes de la conversion |
| Otros MoE de ~30-50B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Cuantizacion comunitaria: no esta hecha ni respaldada por Qwen ni por NVIDIA; la responsabilidad de validacion recae en quien la despliega.
- Solo texto: no incluye proyector de vision (mmproj), por lo que no puede procesar imagenes.
- Requiere una build especifica de llama.cpp con soporte `qwen4exp` y NVFP4; no funciona con versiones estandar ni con `llama-quantize`.
- Solo probada en Blackwell (SM120); otros backends no fueron testados y pueden no funcionar.
- Consumo de RAM de host elevado: la tabla PLE en FP8 ocupa unos 20 GB y se mantiene fuera de la VRAM.
- Perdida de calidad medible: +0,7% de perplejidad en Wikitext-2, +1,5% en codigo y 1 punto menos en GSM8K (98,0% a 97,0%).
- La cabeza MTP esta en el fichero pero no se usa en la build probada.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se remite a la model card del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la model card upstream por si Qwen anade terminos adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion independiente por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/beanscrack/Qwen4-35B-A3B-NVFP4-GGUF
- Checkpoint safetensors calibrado del mismo autor: https://huggingface.co/beanscrack/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- llama.cpp: https://github.com/ggml-org/llama.cpp
