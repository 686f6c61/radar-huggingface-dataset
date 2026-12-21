# ismaildlml/Qwen3.5-0.8B-ToolCalling-TR-EN-W4W8

## Resumen

Qwen3.5-0.8B-ToolCalling-TR-EN-W4W8 es un ajuste fino experimental del modelo Qwen/Qwen3.5-0.8B orientado a tool calling y function calling bilingüe (turco e inglés), publicado por el usuario ismaildlml. El modelo aplica un LoRA de rango 16 sobre el modelo base y posteriormente una compresión híbrida de pesos en 4 y 8 bits (W4W8) con un cargador CUDA personalizado, seguida de cuatro épocas de entrenamiento de recuperación.

El objetivo es demostrar que un modelo de menos de mil millones de parámetros puede ejecutar llamadas a herramientas con precisión razonable en turco e inglés tras una compresión agresiva, reduciendo un 63 % la memoria GPU residente respecto a BF16 en una NVIDIA L4. La contrapartida es una pérdida notable de precisión en tareas aritméticas (GSM8K cae de 53,30 % a 30,33 %) y una degradación de entre 6 y 15 puntos en varias tareas de tool calling.

Se trata de un checkpoint de investigación, no de un modelo listo para producción: requiere Transformers 5.21.0, CUDA, Triton y safetensors, y su licencia no está declarada explícitamente en la ficha, aunque los pesos originales de Qwen son Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-0.8B); no se detalla en la información disponible |
| Parametros totales | ~0,8 mil millones (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4W8 (mezcla de pesos de 4 y 8 bits) con cargador CUDA propio; checkpoints BF16 e INT8 también publicados |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | no disponible en la ficha; pesos base Apache-2.0, kernels personalizados con licencia por revisar |
| Formato de pesos | safetensors (repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de aproximadamente 0,8 mil millones de parámetros. Sobre él se aplicó un LoRA de rango 16 entrenado con 2.080 ejemplos (1.633 únicos, 70 % en turco), que combinan datos sintéticos bilingües con tres fuentes públicas: bilalabic/turkish-tool-calling (CC BY 4.0), Dbmaxwell/turkish-function-calling (MIT) y el subconjunto de function calling de NousResearch/hermes-function-calling-v1 (Apache-2.0). Los datasets turcos fueron filtrados y remuestreados.

Tras el ajuste, los pesos se comprimieron en una mezcla W4W8 (4 y 8 bits) y se sometieron a cuatro épocas de entrenamiento de recuperación para mitigar la pérdida de calidad. La inferencia requiere un cargador personalizado (`oz_loader.py`) y kernels CUDA/Triton propios, lo que implica revisar el código antes de ejecutarlo. No se especifican datos sobre el número de tokens de entrenamiento, la composición exacta del dataset sintético ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto y respuesta conversacional en turco e inglés.
- Tool calling y function calling: selección de herramienta y generación de argumentos en formato JSON, evaluado con BFCL y pruebas mixtas.
- Manejo de dominios nuevos de herramientas (new domains) con buen rendimiento en inglés (100 % en W4W8) y moderado en turco (62,78 %).
- Comprensión de instrucciones (IFEval 47,50 % en W4W8).
- Razonamiento gramatical en turco (TurBLiMP 72,11 %) y conocimiento general limitado (TurkishMMLU 24,56 %).
- Comprensión lectora y QA extractiva (Belebele y XQuAD) con F1 de 31,97 en turco y 61,52 en inglés.
- No se documentan capacidades de visión, audio, modo thinking explícito ni razonamiento multi-paso avanzado más allá del tool calling.

## Casos de uso

- Asistentes de atención al cliente en turco: el modelo puede gestionar conversaciones multi-turno y emitir llamadas a funciones como `cancel_order` con argumentos validados, aunque la tasa de acierto en pares de comandos y prohibiciones turcos es baja (37,50 %), por lo que conviene validar la intención antes de ejecutar.
- Automatización de flujos de back-office con function calling en inglés: con un 74 % en BFCL EN y un 80,40 % en uso mixto de herramientas, es adecuado para prototipos de agentes que consultan APIs internas en entornos controlados.
- Enrutamiento de comandos en aplicaciones de voz o chat: el modelo distingue entre ejecutar y no ejecutar acciones (43 % de llamadas no deseadas en turco), útil como primera capa de clasificación con verificación posterior.
- Investigación sobre compresión de pesos: el checkpoint sirve para reproducir experimentos de cuantización híbrida W4W8 y medir el impacto en tareas de tool calling frente a BF16 e INT8.
- Despliegue en GPU de gama media o baja (L4, T4, RTX 3060/4060): con 535 MiB residentes en L4 para batch 1 × 128 tokens, cabe en GPUs consumer con 8 GB o menos.
- Evaluación comparativa de modelos pequeños bilingües: útil como baseline para medir la brecha entre modelos de 0,8B y modelos mayores en BFCL turco e inglés.
- Generación de código asistida por herramientas: aunque no se reportan benchmarks de código, el soporte de function calling permite integrarlo en pipelines que invocan funciones de utilidad, con la advertencia de su bajo rendimiento aritmético.

## Benchmarks y rendimiento

Resultados de tool calling (% de acierto):

| Tarea | Original Qwen | BF16 | INT8 | W4W8 |
|---|---:|---:|---:|---:|
| BFCL · TR | 25,60 | 66,80 | 66,80 | 60,40 |
| BFCL · EN | 64,40 | 82,80 | 83,20 | 74,00 |
| Mixed tool use · TR | 62,00 | 80,00 | 72,00 | 60,40 |
| Mixed tool use · EN | 93,60 | 94,80 | 90,00 | 80,40 |
| New domains · TR | 47,78 | 77,22 | 73,89 | 62,78 |
| New domains · EN | 81,11 | 98,33 | 93,33 | 100,00 |
| Command pairs · TR | 5,00 | 53,00 | 47,00 | 37,50 |
| Unwanted calls · TR (menor es mejor) | 83,50 | 43,50 | 49,00 | 43,00 |

Resultados de lenguaje y razonamiento (%):

| Tarea | Original Qwen | BF16 | INT8 | W4W8 |
|---|---:|---:|---:|---:|
| TurBLiMP · gramática | 76,31 | 75,12 | 74,67 | 72,11 |
| TurkishMMLU · conocimiento | 24,22 | 23,56 | 23,22 | 24,56 |
| Belebele · TR | 37,56 | 39,11 | 37,44 | 35,33 |
| Belebele · EN | 63,11 | 64,11 | 64,00 | 59,22 |
| XQuAD · TR F1 | 33,91 | 35,57 | 34,47 | 31,97 |
| XQuAD · EN F1 | 67,76 | 70,22 | 69,90 | 61,52 |
| IFEval · seguimiento de instrucciones | 52,50 | 57,86 | 56,19 | 47,50 |
| GSM8K · matemáticas | 51,10 | 53,30 | 51,55 | 30,33 |

Rendimiento en NVIDIA L4:

| Batch × tokens de entrada | Memoria residente (MiB) | Pico (MiB) | Primer token (ms) | Decodificación (tokens/s) |
|---|---:|---:|---:|---:|
| 1 × 128 | 535,73 | 609,74 | 105,03 | 19,41 |
| 8 × 512 | 535,76 | 1.192,89 | 416,23 | 160,55 |

## Requisitos de hardware

- VRAM estimada: ~536 MiB residentes y ~610 MiB de pico para batch 1 × 128 tokens en W4W8 sobre L4; ~1,2 GB de pico para batch 8 × 512.
- GPU recomendadas: NVIDIA L4 (medido), T4, RTX 3060/4060/4070, A10, A100 y H100 (estas últimas no medidas en la información disponible).
- Cabe en GPU consumer con 8 GB o menos, siempre que se use el cargador personalizado y CUDA/Triton.
- Opciones de despliegue: requiere `oz_loader.py` con kernels CUDA/Triton propios y Transformers 5.21.0; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: primer token de 105,03 ms (batch 1) y 416,23 ms (batch 8); decodificación de 19,41 tokens/s en batch 1 y 160,55 tokens/s en batch 8 en L4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling (TR/EN) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-ToolCalling-TR-EN-W4W8 | ~0,8B | no disponible | BFCL 60,40 / 74,00 | no disponible (base Apache-2.0) | Hugging Face, 57 descargas |
| Qwen3.5-0.8B (base) | ~0,8B | no disponible | BFCL 25,60 / 64,40 | Apache-2.0 | Hugging Face |
| Qwen3.5-0.8B-ToolCalling-TR-EN (BF16) | ~0,8B | no disponible | BFCL 66,80 / 82,80 | no disponible | Hugging Face (colección del autor) |
| Qwen3.5-0.8B-ToolCalling-TR-EN (INT8) | ~0,8B | no disponible | BFCL 66,80 / 83,20 | no disponible | Hugging Face (colección del autor) |

## Limitaciones y advertencias

- El checkpoint W4W8 pierde entre 6 y 15 puntos de precisión en tool calling respecto a BF16 e INT8, especialmente en turco (BFCL TR 60,40 frente a 66,80).
- GSM8K cae de 53,30 % en BF16 a 30,33 % en W4W8: no es adecuado para tareas aritméticas.
- Riesgo de llamadas no deseadas: 43 % de llamadas no deseadas en las 200 prohibiciones turcas evaluadas.
- Los pares de comandos y prohibiciones en turco solo aciertan el 37,50 %, por lo que la distinción entre "hacer" y "no hacer" es poco fiable.
- Licencia del checkpoint no declarada explícitamente; hay que retener avisos de Qwen (Apache-2.0) y revisar las licencias de los kernels personalizados y de los datos fuente antes de redistribuir.
- Requiere un cargador y kernels personalizados (`oz_loader.py`), lo que añade riesgo de seguridad y dificulta el despliegue estándar.
- En una comprobación separada de 64 casos, el cargador empaquetado W4W8 alteró tres salidas sin cambiar los juicios de corrección.
- Algunos tests de evaluación influyeron en la selección del checkpoint, lo que puede sesgar los resultados.
- Sesgos conocidos: no se documentan; el conocimiento general en turco es bajo (TurkishMMLU 24,56 %).
- No se documenta la longitud de contexto máxima ni el comportamiento más allá de ella.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ismaildlml/Qwen3.5-0.8B-ToolCalling-TR-EN-W4W8
- Snapshot de inferencia: https://huggingface.co/ismaildlml/Qwen3.5-0.8B-ToolCalling-TR-EN-W4W8/tree/c3dbc6f660dd2f07c3cab32052cca76d1cfd86fa
- Colección con los tres checkpoints: https://huggingface.co/collections/ismaildlml/qwen35-08b-toolcalling-tr-en-6b23fea220354b8287381e81
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Revisión del modelo base usada en la comparación: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Artículo de investigación (turco): https://ismail-konak.com/writing/kucuk-dil-modellerinde-davranis-muhendisligi/
- Dataset bilalabic/turkish-tool-calling: https://huggingface.co/datasets/bilalabic/turkish-tool-calling/tree/bc5c18c7da15811c740682844cdf7a801c7a65f5
- Dataset Dbmaxwell/turkish-function-calling: https://huggingface.co/datasets/Dbmaxwell/turkish-function-calling/tree/46428fa0727ca9b3cf8a64bbe46aba00f0491d78
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1/tree/dae3e1d28cfbcf4b915c04ea1e072030529b4bda
