# mlx-community/Qwen4-35B-A3B-oQ2.5e-mtp

## Resumen

Qwen4-35B-A3B-oQ2.5e-mtp es una cuantizacion mixta en formato MLX del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje y vision con arquitectura de mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. El checkpoint lo publica la comunidad mlx-community y esta pensado para ejecutar el modelo en hardware Apple Silicon mediante la libreria MLX. El modelo base combina un transformer MoE de 35B parametros con 3B activos por token, un codificador de vision y una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa.

La relevancia de esta variante concreta esta en su tamano: con 27,8 GB de almacenamiento y un promedio efectivo de 3,918 bits por peso, es la compilacion oQ mas pequena del modelo en mlx-community, disenada para equipos donde la version oQ3e-mtp (30,9 GB) no cabe. La cuantizacion es mixta: la mayoria de los pesos del transformer se guardan a 2 bits (grupo 64), mientras que la tabla de embeddings n-gram de 20B parametros se mantiene a 4 bits y algunas capas criticas suben a 3, 4 u 8 bits.

El checkpoint incluye el modelo de lenguaje, el embedding n-gram, el codificador de vision y la cabeza MTP. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, por lo que admite entradas multimodales de imagen y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision encoder y cabeza MTP (familia qwen4_moe) |
| Parametros totales | 56.823.261.843 (incluye 20,48B de embedding n-gram) |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 2/3/4/8 bits (grupo 64 y 128), BF16, n-gram a 4 bits (grupo 32); promedio efectivo 3,918 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

Desglose de almacenamiento: modelo de lenguaje 13,622 GB, embedding n-gram 12,800 GB, vision 0,893 GB, cabeza MTP 0,510 GB. Total 27,826 GB (25,915 GiB).

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo vision-language con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional por paso de decodificacion frente a un modelo denso del mismo tamano. Incorpora un codificador de vision (0,447B parametros) que permite procesar imagenes junto con texto, y una cabeza de prediccion multi-token (MTP) de 0,859B parametros que se usa para decodificacion especulativa en oMLX. Ademas, el checkpoint incluye una tabla de embeddings n-gram de 20,48B parametros, almacenada a 4 bits, que forma parte del diseno del modelo base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La cuantizacion se realizo con oQ (oMLX v0.8.5), un esquema de precision mixta que asigna distintos anchos de bit segun la sensibilidad de cada tensor: el 49,13% de los pesos logicos queda a 2 bits, el 36,04% corresponde al embedding n-gram a 4 bits y el resto se reparte entre 3, 4, 8 bits y BF16.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el checkpoint incluye el codificador de vision.
- Razonamiento con modo thinking activable y desactivable (la plantilla de chat soporta ambos modos).
- Tool calling / function calling: la plantilla de chat gestiona llamadas a herramientas, con la restriccion de que los argumentos deben pasarse como objeto JSON, no como cadena.
- Razonamiento multi-paso y uso en agentes, segun el soporte de herramientas y modo thinking de la plantilla.
- Decodificacion especulativa mediante la cabeza MTP (activable en oMLX), con salida greedy identica con MTP encendido o apagado.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo cabe en 27,8 GB y puede ejecutarse con MLX en equipos Apple Silicon de 32 GB o mas, permitiendo un asistente privado sin conexion con modo thinking para consultas complejas.
- Analisis de documentos con imagenes: al incluir codificador de vision, puede procesar capturas, diagramas o formularios escaneados junto con instrucciones de texto para extraer o resumir informacion.
- Generacion de codigo asistida: los resultados de HumanEval (90,9) indican un rendimiento solido en generacion de codigo, adecuado para autocompletado o explicacion de fragmentos en un IDE local.
- Agentes con tool calling: la plantilla de chat soporta llamadas a funciones, lo que permite integrar el modelo en flujos que consultan APIs o bases de datos, pasando los argumentos como objetos JSON.
- Razonamiento matematico en entornos educativos o de analisis: GSM8K de 92,4 permite resolver problemas aritmeticos de varios pasos en local.
- Prototipado rapido en investigacion: al ser un checkpoint MLX cuantizado, permite experimentar con un MoE de 35B en un portatil sin GPU dedicada, con velocidades de 84,7 a 119,6 tok/s en un M3 Max.
- Despliegue en equipos con memoria limitada: es la opcion recomendada cuando la version oQ3e-mtp (30,9 GB) no entra en el equipo, manteniendo una fidelidad del 83,7% respecto a la referencia oQ8h.

## Benchmarks y rendimiento

Evaluacion en oMLX v0.8.5, decodificacion greedy, thinking desactivado, mismas preguntas semilla por fila (MMLU 500, ARC-Challenge 300, GSM8K 250, HumanEval 164).

| Modelo | MMLU | ARC-Challenge | GSM8K | HumanEval | Misma respuesta que oQ8h |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8h | 69,2 | 90,7 | 96,4 | 92,1 | referencia |
| Qwen4-35B-A3B-oQ6e-mtp | 72,2 | 90,7 | 95,6 | 89,6 | 91,7% |
| Qwen4-35B-A3B-oQ4h | 72,0 | 94,0 | 95,6 | 90,9 | 89,6% |
| Qwen4-35B-A3B-oQ3e-mtp | 74,2 | 92,3 | 94,4 | 90,2 | 87,5% |
| Qwen4-35B-A3B-oQ2.5e-mtp (este modelo) | 71,8 | 90,7 | 92,4 | 90,9 | 83,7% |
| Qwen4-35B-A3B-3bit | 51,6 | 78,3 | 75,2 | 62,2 | 62,4% |

Velocidad de decodificacion en oMLX v0.8.5 sobre Apple M3 Max, 128 GB, greedy, thinking desactivado, promediada sobre un prompt de historia, uno de codigo y uno de matematicas (unos 600 tokens cada uno).

| Modelo | MTP off | MTP on | Aceleracion |
|---|---|---|---|
| Qwen4-35B-A3B-oQ2.5e-mtp (este modelo) | 84,7 tok/s | 119,6 tok/s | x1,41 |
| Qwen4-35B-A3B-oQ8h-mtp | 73,0 tok/s | 92,4 tok/s | x1,27 |
| Qwen4-35B-A3B-oQ3e-mtp | 101,8 tok/s | 122,9 tok/s | x1,21 |

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 28 GB para cargar los pesos; se recomienda al menos 32 GB de memoria unificada en Apple Silicon para dejar margen al contexto y a la cache KV.
- GPU recomendadas: el formato es MLX, por lo que esta pensado para Apple Silicon (M1/M2/M3/M4, especialmente variantes Max y Ultra). No es un checkpoint para CUDA.
- Cabe en consumer GPU: si, en equipos Apple con 32 GB o mas de memoria unificada; en GPUs NVIDIA consumer no es directamente compatible por el formato MLX.
- Opciones de despliegue: oMLX (recomendado, necesario para activar la cabeza MTP), MLX y mlx-lm. Para CUDA habria que recurrir al modelo base Qwen/Qwen4-35B-A3B o a otras cuantizaciones.
- Latencia y throughput: 84,7 tok/s con MTP off y 119,6 tok/s con MTP on en un M3 Max de 128 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto | MMLU | HumanEval | Licencia |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2.5e-mtp (este) | 56,8B (3B activos) | 27,8 GB | no disponible | 71,8 | 90,9 | Apache 2.0 |
| Qwen4-35B-A3B-oQ3e-mtp | 56,8B (3B activos) | 30,9 GB | no disponible | 74,2 | 90,2 | Apache 2.0 |
| Qwen4-35B-A3B-oQ8h | 56,8B (3B activos) | no disponible | no disponible | 69,2 | 92,1 | Apache 2.0 |
| Qwen4-35B-A3B-3bit | 56,8B (3B activos) | 25,2 GB | no disponible | 51,6 | 62,2 | Apache 2.0 |

## Limitaciones y advertencias

- La cuantizacion a 2 bits reduce la fidelidad: solo coincide con la referencia oQ8h en el 83,7% de las respuestas, frente al 87,5% de oQ3e-mtp.
- La plantilla de chat incluida no requiere Trust Remote Code, pero convierte texto con tokens especiales (como marcadores de turno) en tokens de control reales. Si el prompt contiene texto de terceros no confiables, existe riesgo de inyeccion de turnos; se recomienda usar oQ3e-mtp o eliminar esos literales del texto.
- Los argumentos de las llamadas a herramientas deben pasarse como objeto JSON; una cadena JSON provoca un error en la plantilla.
- Los mensajes que empiezan o terminan con espacios en blanco pueden tokenizarse de forma ligeramente distinta en los bordes.
- El rendimiento en GSM8K baja a 92,4 frente a 96,4 de la referencia oQ8h; en tareas aritmeticas de varios pasos la perdida es medible.
- Licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales del modelo base en la informacion disponible.
- No hay datos publicados sobre sesgos, idiomas soportados ni longitud de contexto en la informacion proporcionada.
- El checkpoint es exclusivo de MLX; no es portable a vLLM, llama.cpp ni TGI sin conversion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ2.5e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante oQ3e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ3e-mtp
- Variante oQ8h: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8h
- Variante oQ8h-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8h-mtp
- Variante oQ6e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Variante oQ4h: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4h
- Variante 3bit: https://huggingface.co/mlx-community/Qwen4-35B-A3B-3bit
- Repositorio de oQ/oMLX: https://github.com/jundot/omlx
