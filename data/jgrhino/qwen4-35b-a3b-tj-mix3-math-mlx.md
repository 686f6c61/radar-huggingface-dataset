# JGrhino/Qwen4-35B-A3B-TJ-Mix3-Math-MLX

## Resumen

Qwen4-35B-A3B-TJ-Mix3-Math-MLX es una cuantizacion experimental del modelo Qwen4-35B-A3B-FP8 de Qwen, publicada por el usuario JGrhino bajo la etiqueta teamJupiter. Se trata de un checkpoint de generacion de texto con arquitectura MoE (mixture of experts) adaptado al runtime MLX de Apple Silicon, con cuantizacion de precision mixta: expertos en 3 bits, tabla N-gram en 2 bits y algunas capas con mayor precision. El objetivo declarado es reducir el peso en disco y acelerar la generacion en hardware Apple manteniendo una calidad cercana a la cuantizacion comunitaria de 4 bits.

El checkpoint incorpora un ajuste matematico final que modifica las escalas y sesgos de la proyeccion descendente de los expertos de la capa 39, ya fusionado en los pesos y sin coste adicional en inferencia. Segun la model card, el modelo base fue sometido a cuantizacion de precision mixta, destilacion y calibracion matematica.

Es relevante ahora porque demuestra una via para ejecutar un MoE de gran tamano en memoria unificada de Apple Silicon con un tamano de pesos de 20,78 GB, aunque los resultados internos muestran una ligera perdida de exactitud frente a la cuantizacion de 4 bits (92/100 frente a 96/100 en una muestra de 100 preguntas GSM8K). El modelo no incluye el runtime propietario de teamJupiter, las kernels, los artefactos de decodificacion especulativa ni el pipeline de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) |
| Parametros totales | 55.518.065.827 (55,5 mil millones, segun safetensors) |
| Parametros activos | 3 mil millones (denominacion A3B del modelo base; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta: expertos en 3 bits, tabla N-gram en 2 bits, capas seleccionadas en mayor precision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (convencion de nombres MLX), 57 archivos, 2.930 tensores indexados |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B-FP8 emplea una arquitectura MoE con 40 capas, segun los chequeos de nombres y formas de tensores realizados por el autor contra mlx-lm 0.32.3. La variante TJ-Mix3-Math aplica cuantizacion de precision mixta con grupos de distintos tamanos y anchos de bit registrados en la configuracion: los expertos se cuantizan a 3 bits, la tabla N-gram a 2 bits y determinadas capas conservan mayor precision. El ajuste matematico final altera las escalas y sesgos de la proyeccion descendente de los expertos de la capa 39, fusionado directamente en el checkpoint.

El proceso de creacion incluye, segun la model card, cuantizacion de precision mixta, destilacion y calibracion matematica a partir de Qwen4-35B-A3B-FP8. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El autor indica que el runtime propietario de teamJupiter, las kernels, los artefactos de decodificacion especulativa y el pipeline de entrenamiento quedan excluidos de la publicacion, por lo que la decodificacion especulativa mencionada en los resultados no esta disponible en este repositorio. El tamano de archivo no predice el pico de memoria en tiempo de ejecucion.

## Capacidades

- Generacion de texto conversacional y de proposito general, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento matematico, reforzado mediante el ajuste de calibracion matematica de la capa 39.
- Razonamiento multi-paso y capacidad de resolucion de problemas, segun la evaluacion interna con GSM8K.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card incluye texto en coreano e ingles, pero no se declara un conjunto de idiomas soportados.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.
- Ejecucion en Apple Silicon mediante MLX-LM (se requiere una version de MLX-LM compatible con Qwen4).

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint ocupa 20,78 GB, lo que permite cargarlo en equipos con memoria unificada suficiente (por ejemplo, Mac con 32 GB o mas) y ejecutar generacion de texto sin GPU dedicada, usando MLX-LM.
- Razonamiento matematico en local: el ajuste de calibracion de la capa 39 y los resultados en GSM8K lo hacen adecuado para resolver problemas aritmeticos y de varios pasos en entornos sin conexion.
- Prototipado y evaluacion de tecnicas de cuantizacion: sirve como referencia para estudiar el compromiso entre tamano de pesos (20,78 GB frente a 31,24 GB de la cuantizacion de 4 bits) y exactitud en tareas de matematicas.
- Asistencia conversacional de proposito general: al derivar de un modelo instructivo de Qwen, puede gestionar dialogos multi-turno, aunque la longitud de contexto no esta documentada y debe validarse.
- Procesamiento por lotes en estaciones de trabajo Mac: con prefill de 360,63 tokens/s y decodificacion de 84,54 tokens/s medidos en el arnes de teamJupiter en un M6, es viable para tareas de generacion de volumen moderado.
- Investigacion sobre decodificacion especulativa: aunque los artefactos no se incluyen, el checkpoint permite reproducir y comparar configuraciones de draft vocabularies en MLX, como hicieron los autores en sus muestras posteriores.
- Educacion y tutoria matematica offline: util para desplegar un asistente de resolucion de problemas en dispositivos Apple sin depender de servicios en la nube.

## Benchmarks y rendimiento

Resultados de la primera ejecucion interna emparejada sobre las mismas 100 preguntas GSM8K, con entradas tokenizadas identicas y limite de generacion de 192 tokens, ejecutados ambos modelos en el arnes de teamJupiter sobre el mismo M6. Las tasas incluyen optimizaciones del runtime y no son predicciones para MLX-LM estandar.

| Metrica | TJ-Mix3-Math | MLX 4 bits comunitario |
|---|---:|---:|
| Pesos de texto, tensores coincidentes | 20,78 GB | 31,24 GB |
| Prefill (tokens/s) | 360,63 | 330,37 |
| Decodificacion incluyendo primer token (tokens/s) | 84,54 | 78,24 |
| Decodificacion excluyendo primer token (tokens/s) | 83,53 | 77,32 |
| Respuestas finales correctas | 92/100 | 96/100 |

Dos muestras posteriores con vocabularios de draft revisados dieron 89 frente a 90 y 82 frente a 71; en la ultima tambien cambio el prompt y se alcanzo el limite de generacion en 14 frente a 26 preguntas. El autor advierte que estas muestras pequenas no establecen paridad de exactitud ni constituyen una puntuacion completa de GSM8K. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: los pesos de texto suman 20,78 GB; debe anadirse memoria adicional para contexto, caches y asignaciones temporales.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente; el autor no especifica un minimo exacto, pero el tamano del repo (20,8 GB) sugiere al menos 32 GB de memoria unificada para margen operativo.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles; el modelo esta empaquetado para MLX y no se documenta soporte CUDA.
- Cabe en GPU de consumo: no disponible para CUDA; en Apple Silicon depende del modelo de chip y de la memoria unificada.
- Opciones de despliegue: MLX-LM (version compatible con Qwen4), con el comando `mlx_lm.generate --model . --prompt "What is 51 + 32?" --max-tokens 64`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 360,63 tokens/s y decodificacion de 84,54 tokens/s medidos en un M6 con el runtime de teamJupiter; no verificados con MLX-LM estandar.
- El autor no ha verificado una ejecucion completa de generacion con MLX-LM estandar en esta version; solo se comprobaron nombres y formas de tensores de las 40 capas contra mlx-lm 0.32.3.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TJ-Mix3-Math-MLX | 55,5 mil millones | no disponible | 3 bits mixta (MLX) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8 (base) | no disponible | no disponible | FP8 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-OmniQ3-MLX (mismo autor) | no disponible | no disponible | 3 bits (MLX) | Apache 2.0 | Hugging Face |
| Cuantizacion MLX 4 bits comunitaria | no disponible | no disponible | 4 bits (MLX) | no disponible | no disponible |

En la comparacion interna de GSM8K, TJ-Mix3-Math obtuvo 92/100 frente a 96/100 de la cuantizacion de 4 bits, con un tamano de pesos un 33,5 % menor y una velocidad de generacion un 8,0 % mayor. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de exactitud: 92/100 frente a 96/100 en la muestra interna de GSM8K; el autor no establece paridad de calidad con la cuantizacion de 4 bits.
- Muestras pequenas y no concluyentes: los resultados provienen de 100 preguntas y dos muestras posteriores de tamano reducido; no constituyen una evaluacion completa de GSM8K.
- Runtime propietario excluido: las velocidades reportadas incluyen optimizaciones del runtime de teamJupiter, que no se distribuye; el rendimiento con MLX-LM estandar puede ser inferior.
- Ejecucion no verificada: el autor no ha validado una generacion completa con MLX-LM estandar en esta version; solo se comprobaron formas y nombres de tensores.
- Memoria: el tamano de archivo no predice el pico de memoria en tiempo de ejecucion; deben reservarse recursos adicionales para contexto y caches.
- Idiomas: no se declara el conjunto de idiomas soportados; el comportamiento multilingue no esta documentado.
- Contexto: la longitud de contexto no esta disponible, lo que limita la planificacion de cargas con ventanas largas.
- Tool calling y agentes: no documentados en la informacion disponible.
- Sesgos y alucinacion: no se documentan sesgos conocidos ni tasas de alucinacion; al derivar de un modelo de lenguaje general, cabe esperar riesgo de alucinacion no cuantificado.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y el proceso de destilacion deben revisarse para cumplir las condiciones de Qwen.
- Checkpoint experimental: publicado bajo la etiqueta teamJupiter como checkpoint de evaluacion, con cero descargas y cero likes en el momento de la consulta; no debe considerarse una version estable para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JGrhino/Qwen4-35B-A3B-TJ-Mix3-Math-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Release anterior OmniQ3-MLX: https://huggingface.co/JGrhino/Qwen4-35B-A3B-OmniQ3-MLX
- Licencia Apache 2.0: https://huggingface.co/JGrhino/Qwen4-35B-A3B-TJ-Mix3-Math-MLX/blob/main/LICENSE
- Sumas de verificacion SHA256: https://huggingface.co/JGrhino/Qwen4-35B-A3B-TJ-Mix3-Math-MLX/blob/main/SHA256SUMS
