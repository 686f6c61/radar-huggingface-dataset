# Animateus/gemma-3-1b-pt-zh-en-GGUF

## Resumen

Animateus/gemma-3-1b-pt-zh-en-GGUF es una cuantizacion GGUF del checkpoint base google/gemma-3-1b-pt de Google, publicada por el usuario Animateus (desarrollador de TypeSeer) para su uso con llama.cpp. No es una version oficial de Google: se trata de una conversion a bf16 con convert_hf_to_gguf.py, seguida de un recorte del vocabulario y una cuantizacion Q6_K con matriz de importancia (imatrix). El modelo conserva intactas las capas y los pesos del checkpoint original; solo se modifica la tabla de embeddings y el tokenizador.

La innovacion principal es el recorte del vocabulario: de los 262.144 tokens del vocabulario original se conservan 103.264, seleccionados por frecuencia en texto web en chino e ingles estadounidense (FineWeb y FineWeb-2, unos 40 millones de caracteres por idioma), mas los tokens de control, byte y ASCII imprimible. Esto reduce el tamano del archivo de 1,01 GB a 0,81 GB, con una perdida de calidad minima en chino e ingles y una degradacion notable en otros idiomas.

El modelo esta pensado para sugerencias de texto en dispositivo (on-device) dentro de TypeSeer. Con 816.856.192 parametros y una ventana de contexto nativa de 32.768 tokens en la familia Gemma 3 (aunque la model card no lo explicita), es un checkpoint base sin ajuste de instrucciones: debe usarse con texto plano para continuar, no con formato de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3), pesos originales sin modificar |
| Parametros totales | 816.856.192 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (Gemma 3 1B soporta 32.768 tokens de forma nativa) |
| Tipos de cuantizacion | Q6_K con matriz de importancia (unico archivo publicado) |
| Idiomas soportados | Chino y ingles estadounidense (vocabulario optimizado); otros idiomas funcionan de forma degradada |
| Licencia | Gemma Terms of Use (con Gemma Prohibited Use Policy) |
| Formato de pesos | GGUF (un unico archivo de 0,81 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 3, con 816.856.192 parametros. No se ha reentrenado ni ajustado: las capas y los pesos son identicos a google/gemma-3-1b-pt. La unica modificacion estructural es el recorte del vocabulario: se eliminan las filas de token_embd correspondientes a tokens poco frecuentes y se reasignan los identificadores de token (incluidos los tokens especiales). El tokenizador tambien se recorta, eliminando entradas y merges innecesarios.

El proceso de construccion fue: conversion a bf16 con convert_hf_to_gguf.py (build b11115), recorte con scripts propios de TypeSeer y cuantizacion a Q6_K con la misma imatrix que Animateus/gemma-3-1b-pt-GGUF. La seleccion de tokens conserva todo token que aparezca al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), ademas de los tokens necesarios para construir el tokenizador y todos los tokens de control, byte y ASCII imprimible. No se documentan detalles sobre RLHF, DPO ni composicion del dataset de entrenamiento original, ya que se trata de un checkpoint base de Google.

## Capacidades

- Generacion de texto y continuacion de texto plano (modelo base, no instruido).
- Prediccion de siguiente token optimizada para chino e ingles estadounidense.
- Sugerencias de texto en dispositivo (autocompletado) con latencia baja y huella de memoria reducida.
- Tokenizacion eficiente en chino e ingles: el 100,0% de las lineas de prueba en chino y el 97,6% en ingles se dividen exactamente en los mismos tokens que el modelo completo.
- Soporte de otros idiomas de forma degradada: las palabras ausentes del vocabulario se representan con tokens mas cortos o bytes, con peor prediccion.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso de forma nativa (es un checkpoint base sin ajuste).
- No dispone de modo thinking, vision ni audio en esta variante.

## Casos de uso

- Autocompletado en teclados moviles: el modelo predice la continuacion de texto en chino e ingles con una ventana de contexto suficiente para frases y parrafos, y su tamano de 0,81 GB permite ejecutarlo en dispositivo sin conexion.
- Sugerencias de escritura en aplicaciones de mensajeria: integrado en TypeSeer, genera continuaciones de texto a partir de las pulsaciones del usuario con latencia de 1,7 s para 120 pulsaciones y un pico de 263 MB de memoria.
- Procesamiento de texto en el borde (edge computing): al caber en dispositivos con poca memoria, se puede desplegar en moviles, tablets o portatiles sin GPU dedicada mediante llama.cpp.
- Generacion de texto en chino para aplicaciones localizadas: el vocabulario recortado mantiene el 90,6% de sugerencias identicas al modelo completo en chino, con una ligera mejora en caracteres ahorrados (0,23 a 0,24) y en primera palabra correcta (26,3% a 27,3%).
- Prototipado rapido de continuacion de texto: al ser un GGUF unico y ligero, se puede cargar con llama-cli o llama.cpp en entornos de desarrollo sin infraestructura GPU.
- Filtrado y clasificacion de texto bilingue: el modelo puede usarse como base para tareas de continuacion y puntuacion de texto en chino e ingles en pipelines de procesamiento por lotes.
- Investigacion sobre recorte de vocabulario: sirve como caso de estudio reproducible para medir el impacto del pruning de embeddings en calidad y tamano, con mediciones publicadas por el autor.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). El autor publica mediciones propias de su test de continuacion de texto en TypeSeer (longitud media, temperatura 0), comparando el modelo recortado con el completo:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| zh | si | 100,0% | 90,6% | 0,23 → 0,24 | 26,3% → 27,3% |
| en | si | 97,6% | 77,6% | 2,26 → 2,27 | 55,3% → 55,4% |
| pl | no | 0,0% | 13,8% | 1,27 → 0,33 | 35,9% → 11,2% |

Mediciones de rendimiento en 120 pulsaciones: modelo completo 2,1 s, 0,7 s de CPU, 335 MB de pico; modelo recortado 1,7 s, 0,4 s de CPU, 263 MB de pico.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,81 GB para el archivo Q6_K; con overhead de llama.cpp, el pico medido en CPU es de 263 MB, por lo que en GPU la huella es inferior a 1 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060, etc.); tambien funciona en CPU sin GPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en dispositivos moviles.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (previa importacion del GGUF), y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM o TGI en esta variante.
- Latencia y throughput: 1,7 s para 120 pulsaciones con 0,4 s de CPU y 263 MB de pico en el test del autor; no se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-zh-en-GGUF | 816.856.192 | no disponible | GGUF Q6_K (0,81 GB) | Gemma Terms of Use | Hugging Face |
| Animateus/gemma-3-1b-pt-GGUF | 816.856.192 | no disponible | GGUF (1,01 GB) | Gemma Terms of Use | Hugging Face |
| google/gemma-3-1b-pt | 816.856.192 | no disponible | safetensors | Gemma Terms of Use | Hugging Face |

La comparativa se limita a las variantes del mismo checkpoint base, ya que la informacion proporcionada no incluye otros modelos de la misma categoria con datos verificables. El modelo recortado sacrifica cobertura de vocabulario (103.264 frente a 262.144 tokens) a cambio de un 20% menos de tamano y una mejora de latencia y memoria.

## Limitaciones y advertencias

- Es un checkpoint base, no ajustado a instrucciones: no debe usarse con formato de chat ni con prompts instructivos; hay que alimentarlo con texto plano para continuar.
- El recorte de vocabulario degrada gravemente idiomas distintos del chino y el ingles: en polaco, la tasa de mismos tokens cae al 0,0% y la primera palabra correcta del 35,9% al 11,2%.
- Riesgo de alucinacion y sesgos inherentes al checkpoint base de Gemma 3, no evaluados en esta variante.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y la Gemma Prohibited Use Policy; es necesario revisar ambas antes de un despliegue en produccion.
- No es una release oficial de Google; "Gemma" es una marca de Google LLC y este repositorio no esta afiliado ni respaldado por Google.
- Los identificadores de token estan renumerados: cualquier herramienta que asuma el vocabulario original de Gemma 3 fallara o producira resultados incorrectos.
- No se documentan resultados de benchmarks estandar, por lo que no es posible comparar su calidad con otros modelos de forma objetiva.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-zh-en-GGUF
- Modelo completo de referencia: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- Checkpoint base de Google: https://huggingface.co/google/gemma-3-1b-pt
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
