# Jadro-ML/Nejtron-1-25M-Base-GGUF

## Resumen

Nejtron-1-25M-Base-GGUF es la distribucion en formato GGUF del modelo base Nejtron-1-25M-Base, desarrollado por Jadro ML. Se trata de un modelo de lenguaje de 24,6 millones de parametros entrenado desde cero sobre el conjunto de datos TinyStories, una coleccion de cuentos infantiles sencillos en ingles. El modelo es un modelo base puro: recibe el inicio de una historia y la continua, sin capacidad de chat ni de seguir instrucciones.

La relevancia de esta publicacion reside en su caracter didactico y experimental: ofrece cuantizaciones en todos los tipos que soporta llama.cpp, desde F16 (16 bits por peso, 49,5 MB) hasta IQ1_S (2,3 bits por peso, 7,4 MB), lo que permite estudiar el efecto de la cuantizacion extrema en un modelo de tamano minimo. El repositorio ocupa 0,4 GB y esta pensado para ejecutarse en llama.cpp y en aplicaciones construidas sobre el (LM Studio, Ollama y similares).

La arquitectura concreta, el numero de tokens de entrenamiento y la longitud de contexto no se detallan en la informacion disponible. La licencia es Apache-2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 24.648.192 (24,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q2_K, Q2_K_S, Q2_0, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S, Q1_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tambien existe el modelo base en formato original en Jadro-ML/Nejtron-1-25M-Base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en los datos proporcionados. Se sabe que es un modelo de lenguaje de 24,6 millones de parametros entrenado desde cero por Jadro ML sobre TinyStories, un dataset de cuentos infantiles sencillos en ingles. El modelo base del que derivan estas cuantizaciones se publica en Jadro-ML/Nejtron-1-25M-Base, donde el autor remite para los detalles de entrenamiento.

Las cuantizaciones (salvo F16 y Q8_0) se generaron con una matriz de importancia calculada sobre texto de entrenamiento de TinyStories, mediante las herramientas `convert_hf_to_gguf.py` y `llama-quantize` de llama.cpp. La tabla de tokens se mantiene a mayor precision en todas las cuantizaciones, lo que en un modelo tan pequeno hace que los bits por peso efectivos sean superiores a los que sugiere el nombre del tipo de cuantizacion. Los archivos terminan la historia con el token `<|endoftext|>` y no anaden un token `<s>` al inicio del prompt, siguiendo el formato con el que se entreno el modelo.

## Capacidades

- Generacion de texto en ingles: continuacion de historias a partir de un inicio dado.
- Modelo base sin ajuste instruccional: no mantiene conversaciones ni sigue instrucciones.
- Entrenado sobre TinyStories, por lo que su dominio es el de cuentos infantiles sencillos en ingles.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Experimentacion educativa sobre cuantizacion: el repositorio ofrece todos los tipos de cuantizacion de llama.cpp, desde F16 hasta IQ1_S, lo que permite comparar calidad y tamano en un modelo minimo y observar donde empieza el deterioro (el autor senala que solo Q1_0 se rompe, repitiendo una palabra).
- Pruebas de integracion en llama.cpp y derivados: util para validar flujos de carga de modelos GGUF, configuracion de `llama-completion` con `-no-cnv` y comportamiento de los tokens de fin de secuencia en herramientas como LM Studio u Ollama.
- Generacion de cuentos infantiles en ingles: dado un inicio de historia, el modelo la continua en el estilo de TinyStories, adecuado para prototipos de generacion narrativa sencilla.
- Docencia e investigacion sobre modelos de lenguaje: por su tamano (24,6 M de parametros) y su entrenamiento desde cero sobre un dataset conocido, sirve como caso de estudio reproducible de entrenamiento y despliegue.
- Pruebas de despliegue en entornos con recursos minimos: las cuantizaciones de 7 a 15 MB permiten ejecutar el modelo en dispositivos con memoria muy limitada, como ejercicios de inferencia en CPU o entornos embebidos.
- Evaluacion de tecnicas de cuantizacion con importance matrix: el hecho de que las cuantizaciones se generen con una matriz de importancia sobre TinyStories permite estudiar el impacto de esta tecnica en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: practicamente nula. El archivo F16 ocupa 49,5 MB y las cuantizaciones van de 6,5 MB (Q1_0) a 26,4 MB (Q8_0), por lo que cabe en cualquier GPU, CPU o dispositivo con unos pocos megabytes de memoria libre.
- GPU recomendadas: no se requiere GPU; cualquier GPU consumer (incluso integradas) es mas que suficiente. No tiene sentido hablar de A100 o H100 para este modelo.
- Cabe en cualquier GPU consumer y en CPU; el cuello de botella no sera la memoria sino la velocidad de generacion.
- Opciones de despliegue: llama.cpp (`llama-completion` con `-no-cnv`), LM Studio, Ollama y cualquier aplicacion construida sobre llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia de categoria, el modelo se situa en la familia de modelos entrenados sobre TinyStories (del orden de decenas de millones de parametros), pero no se ofrecen resultados comparativos con alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nejtron-1-25M-Base-GGUF | 24,6 M | no disponible | Apache-2.0 | Hugging Face (GGUF) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene conversaciones; usar modo chat no tiene sentido segun el propio autor.
- Entrenado exclusivamente sobre TinyStories, por lo que su dominio y estilo estan restringidos a cuentos infantiles sencillos en ingles.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Riesgo de alucinacion y de incoherencia narrativa fuera del dominio de TinyStories.
- Las cuantizaciones por debajo de IQ1_S pueden degradar la calidad; Q1_0 esta marcado como roto (repite una palabra continuamente).
- La tabla de tokens se mantiene a mayor precision, por lo que los bits por peso efectivos no coinciden exactamente con el nombre del tipo de cuantizacion.
- Licencia Apache-2.0 para el modelo; el dataset TinyStories esta bajo CDLA-Sharing-1.0, lo que conviene revisar si se redistribuye el modelo junto con datos derivados.
- No apto para tareas de produccion que requieran razonamiento, codigo, matematicas o instrucciones complejas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Base-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Base
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper de TinyStories: https://arxiv.org/abs/2305.07759
- llama.cpp: https://github.com/ggml-org/llama.cpp
