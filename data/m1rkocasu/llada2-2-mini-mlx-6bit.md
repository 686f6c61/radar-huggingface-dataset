# m1rkocasu/LLaDA2.2-mini-MLX-6bit

## Resumen

LLaDA2.2-mini-MLX-6bit es una conversión a formato MLX, cuantizada a 6 bits, del modelo inclusionAI/LLaDA2.2-mini: un modelo de lenguaje de difusión con arquitectura de mezcla de expertos (MoE) de 16.255.643.392 parámetros totales y aproximadamente 1.400 millones activos por token. A diferencia de los modelos autorregresivos convencionales, genera bloques de 32 tokens en paralelo rellenando máscaras y refinando su propio borrador, lo que cambia por completo el perfil de latencia y el tipo de infraestructura necesaria para servirlo.

La relevancia de esta ficha concreta es doble. Por un lado, documenta la familia LLaDA2.2, que introduce enrutamiento por bloque (48 de 256 expertos retenidos por bloque, 8 por token), un muestreador con tokens de edición `DELETE` e `INSERT` y pasadas de refinamiento, además de un resampler antirrepetición. Por otro, la conversión de m1rkocasu resuelve tres incompatibilidades reales de mlx-vlm con la versión 2.2 que hacían que el modelo respondiera de forma incorrecta sin lanzar ningún error.

El resultado es un paquete de 13,2 GB en disco que cabe en memoria unificada de Apple Silicon (12,4 GiB de pico) y que corre sobre la librería MLX, no sobre PyTorch. No es un modelo para servidores con GPU NVIDIA ni para LM Studio u oMLX, que decodifican de forma autorregresiva y no pueden ejecutar un modelo de difusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con decodificación por difusión de bloques (dLLM), 19 capas MoE |
| Parametros totales | 16.255.643.392 |
| Parametros activos | ~1.4B por token (8 de 256 expertos por token, 48 retenidos por bloque) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (6,5 bits por peso efectivos; el router se mantiene en precisión completa). Existen variantes 4-bit y 5-bit del mismo autor |
| Idiomas soportados | no disponible (la model card menciona pruebas en inglés e italiano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx`, requiere `trust_remote_code` para el tokenizer |
| Tamano en disco | 13,2 GB |
| Memoria pico | 12,4 GiB |
| Longitud de bloque | 32 tokens (fija por el enrutamiento, no modificable) |
| Descargas | 77 |
| Fecha de creacion | 2026-09-19 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos y 19 capas MoE, entrenado con un objetivo de difusión sobre texto enmascarado en lugar de predicción del siguiente token. La innovación de la versión 2.2 frente a 2.0 y 2.1 es el enrutamiento por bloque: primero se seleccionan 48 expertos para el bloque completo de 32 tokens y después cada token elige 8 entre esos 48. Esto reduce la dispersión del enrutamiento y hace que el cómputo sea más predecible, pero ata la longitud de bloque a la topología del router.

El muestreador también cambia. Además de rellenar máscaras, el modelo reescribe tokens ya generados y emite tokens especiales `DELETE` e `INSERT` que encogen o alargan el borrador, con un resampler antirrepetición y varias pasadas de refinamiento por bloque. Los valores por defecto de decodificación son umbral 0,5, umbral de edición 0,0, 16 pasadas de refinamiento y bloques de 32. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La conversión de m1rkocasu añade el paquete `llada22_mlx`, que son dos ficheros de la implementación LLaDA2 de mlx-vlm (`language.py` y `config.py`, licencia MIT) con las modificaciones para 2.2: enrutamiento por bloque, el muestreador nuevo y la corrección del tokenizer tras la conversión. La verificación se hizo capa a capa en float32 contra la implementación de referencia en PyTorch, con error de estado oculto entre 1e-9 y 8e-7, coincidencia del 100 % en los expertos elegidos (96 de 96 tokens en las 19 capas MoE) y coincidencia del 100 % en el argmax de los logits en posiciones enmascaradas. El muestreador se validó token a token sobre tres prompts (aritmética, italiano y código) con 167, 104 y 256 tokens idénticos; al sustituirlo por el de 2.1, divergía en los tokens 67, 29 y 47 respectivamente.

## Capacidades

- Generación de texto por difusión de bloques: escribe 32 tokens a la vez y los refina en pasadas sucesivas, en lugar de decodificar token a token.
- Edición de su propio borrador mediante tokens `DELETE` e `INSERT`, lo que permite corregir texto ya emitido dentro del bloque.
- Razonamiento aritmético y resolución de operaciones, validado con pruebas de respuesta exacta.
- Generación de código: la model card reporta velocidades de 54 a 89 tokens por segundo en código sobre un M4 Pro, y las pruebas incluyen funciones generadas ejecutadas contra casos de prueba.
- Conversación multi-turno con plantilla de chat (`apply_chat_template`).
- Capacidad multilingüe parcial: las pruebas de la model card cubren inglés e italiano; no hay lista oficial de idiomas.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Generación de código en local sobre Apple Silicon: con 54-89 tokens/s en código sobre un M4 Pro y 12,4 GiB de pico, es viable para autocompletado y generación de funciones en un portátil o Mac mini sin GPU dedicada, usando `generate.py` o la API de `mlx_vlm`.
- Prototipado e investigación en modelos de difusión de lenguaje: el repositorio incluye el paquete `llada22_mlx` con el enrutamiento por bloque y el muestreador con tokens de edición, lo que permite estudiar decodificación no autorregresiva sin montar la implementación de referencia en PyTorch de 30 GB.
- Evaluación comparativa de cuantizaciones: al existir variantes 4-bit, 5-bit y 6-bit del mismo autor, se puede medir el compromiso entre memoria (12,4 GiB en 6 bits) y calidad para un mismo modelo base.
- Asistente conversacional de escritorio: la plantilla de chat y la licencia Apache 2.0 permiten integrarlo en aplicaciones locales de escritorio para macOS, siempre que el backend soporte decodificación por difusión.
- Tareas de reescritura y edición de texto: los tokens `DELETE` e `INSERT` y las pasadas de refinamiento están diseñados para revisar y corregir borradores, lo que encaja en flujos de corrección ortográfica o estilística dentro de un bloque.
- Pruebas de aritmética y validación de respuestas exactas: la batería de la model card incluye tareas con respuesta numérica exacta y JSON que debe parsearse, útil como banco de pruebas reproducible en inglés e italiano.
- Despliegue en entornos sin NVIDIA: al depender solo de MLX y de memoria unificada, sirve para escenarios donde no hay A100 ni H100 disponibles y se quiere ejecutar un MoE de 16B en hardware de consumo Apple.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Lo que sí aporta son métricas de velocidad y una comparación cualitativa con LLaDA2.1-mini sobre una batería de 12 tareas en inglés e italiano, con respuestas verificadas por código:

| Metrica | LLaDA2.2-mini MLX 6-bit |
|---|---|
| Velocidad en codigo (M4 Pro) | 54-89 tokens/s |
| Velocidad en prosa (M4 Pro) | 22-28 tokens/s |
| Memoria pico | 12,4 GiB |
| Tamano en disco | 13,2 GB |
| Error de estado oculto por capa (float32) | 1e-9 a 8e-7 |
| Coincidencia de expertos del router | 96/96 tokens, 19 capas MoE |
| Coincidencia de argmax en posiciones enmascaradas | 100 % |
| Coincidencia de tokens del muestreador | 167, 104 y 256 tokens en tres prompts |

La comparación con LLaDA2.1-mini 4-bit (mlx-community) y con las variantes 4-bit y 5-bit de LLaDA2.2 se anuncia en la model card, pero la información proporcionada se corta antes de mostrar la tabla de resultados, por lo que no se pueden reproducir sus cifras.

## Requisitos de hardware

- Memoria: 12,4 GiB de pico y 13,2 GB en disco para la variante de 6 bits; las variantes de 4 y 5 bits reducen ambos valores.
- Hardware objetivo: Apple Silicon con memoria unificada. La model card cita un M4 Pro como referencia de velocidad; un equipo de 16 GB de memoria unificada queda muy justo y uno de 24 GB o más es el entorno recomendado.
- GPU NVIDIA: no aplica. El paquete depende de MLX y no se ha validado en CUDA; el checkpoint bf16 de referencia ocupa 30 GB y no cabe en la GPU de un Mac de 24 GB.
- Opciones de despliegue: `mlx-vlm` (versiones verificadas 0.7.1 y 0.8.2) más `mlx-lm`, con el paquete `llada22_mlx` incluido en el repositorio. No funciona en LM Studio ni en oMLX, que decodifican de forma autorregresiva.
- Latencia y throughput: 54-89 tokens/s en código y 22-28 tokens/s en prosa sobre M4 Pro, medidos en respuestas de 230 a 512 tokens.
- Requisito de software: `trust_remote_code=True` para cargar la clase de tokenizer del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaDA2.2-mini MLX 6-bit (este) | 16,25B totales, ~1,4B activos | no disponible | MLX safetensors 6-bit | Apache 2.0 | Hugging Face, 77 descargas |
| LLaDA2.2-mini MLX 4-bit | mismo base | no disponible | MLX safetensors 4-bit | Apache 2.0 | Hugging Face |
| LLaDA2.2-mini MLX 5-bit | mismo base | no disponible | MLX safetensors 5-bit | Apache 2.0 | Hugging Face |
| LLaDA2.1-mini 4-bit (mlx-community) | no disponible | no disponible | MLX safetensors 4-bit | no disponible | Hugging Face |
| inclusionAI/LLaDA2.2-mini (original) | 16,25B totales | no disponible | PyTorch bf16 (~30 GB) | Apache 2.0 | Hugging Face |

La comparación con modelos autorregresivos de tamaño similar no está disponible en la información proporcionada, y no sería del todo pertinente: la decodificación por difusión cambia el perfil de latencia y las herramientas de despliegue compatibles.

## Limitaciones y advertencias

- No funciona en LM Studio ni en oMLX por ser un modelo de difusión; cualquier backend que asuma decodificación autorregresiva dará resultados incorrectos o directamente fallará.
- La longitud de bloque está fijada en 32 tokens por el enrutamiento y no se puede cambiar; esto limita el control fino sobre la latencia y la calidad.
- Cargar el modelo con mlx-vlm sin el paquete `llada22_mlx` produce respuestas erróneas sin lanzar error: se usa el enrutamiento de 2.1 y el muestreador antiguo deja los tokens de edición en el texto.
- El tokenizer convertido puede degradarse en transformers 5 si se recarga sin `trust_remote_code`: reconstruye el BPE sin merges y codifica un carácter por token, lo que provoca turnos vacíos. Los ficheros de tokenizer de este repositorio son los correctos.
- Riesgo de alucinación y sesgos: no hay información publicada sobre evaluación de sesgos ni sobre tasas de alucinación.
- Cobertura de idiomas no documentada; las pruebas se limitan a inglés e italiano, por lo que el rendimiento en castellano no está verificado.
- No se documenta soporte de tool calling ni de agentes, lo que descarta su uso directo en pipelines que dependan de function calling.
- Licencia Apache 2.0: permite uso comercial, pero al ser una conversión de un modelo de terceros conviene conservar los avisos de atribución del modelo base y del código MIT de mlx-vlm incluido.
- Solo 77 descargas y ninguna validación externa más allá de la del autor; la verificación está bien documentada pero es interna.
- El router se mantiene en precisión completa, de modo que el ahorro de memoria es menor que el que sugiere el valor nominal de 6 bits (6,5 bits por peso efectivos).

## Enlaces

- Repositorio de la conversión: https://huggingface.co/m1rkocasu/LLaDA2.2-mini-MLX-6bit
- Modelo base: https://huggingface.co/inclusionAI/LLaDA2.2-mini
- Variante 4-bit: https://huggingface.co/m1rkocasu/LLaDA2.2-mini-MLX-4bit
- Variante 5-bit: https://huggingface.co/m1rkocasu/LLaDA2.2-mini-MLX-5bit
- LLaDA2.1-mini 4-bit de mlx-community: https://huggingface.co/mlx-community/LLaDA2.1-mini-4bit
