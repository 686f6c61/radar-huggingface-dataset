# barozp/Inkling-2-Mini-MLX-3bit

## Resumen

Inkling-2-Mini-MLX-3bit es una cuantizacion mixta a 3 bits del modelo thinkingmachines/Inkling-2-Mini, publicada por el usuario barozp para su ejecucion en Macs con Apple Silicon y 24 GB de memoria unificada. El modelo base es un transformer con mezcla de expertos (MoE) y capas de bucle (looped transformer), distribuido originalmente con los expertos enrutados ya comprimidos en NVFP4 y MXFP8, lo que ocupa unos 20 GB. Esta version reduce el peso en disco a 14,65 GB requantizando tambien los propios expertos, un paso que las conversiones a 4 bits no realizan.

La relevancia de esta publicacion esta en el metodo: en lugar de aplicar una receta generica de 3/4 bits, el autor disena una receta por capas basada en la estructura del modelo. Las 12 capas del nucleo de bucle (6-17) se ejecutan tres veces por token, de modo que sus errores se acumulan, y por eso reciben 4 bits en las proyecciones gate/up de los expertos. Las proyecciones down de los expertos en las capas 0-19 se mantienen en el NVFP4 original byte a byte, la atencion queda a 8 bits, el embedding a 5 bits y la cabeza de salida a 6 bits.

El resultado es una perdida de calidad muy contenida: la divergencia KL media frente al checkpoint oficial es de 0,0125 en texto crudo y 0,0729 en conversaciones con plantilla de chat, con una perplejidad de 3,623 frente a 3,595 del original. En las tareas de lm-evaluation-harness la media cae de 0,7200 a 0,7164, una diferencia dentro de un error estandar. El modelo conserva el pipeline image-text-to-text del original, por lo que mantiene capacidad de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y looped transformer (capas 6-17 ejecutadas tres veces por token) |
| Parametros totales | no disponible (el recuento del repo no esta verificado y no debe inferirse el tamano de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma explicita; se validan recuperaciones con prompts de 31.543 tokens |
| Tipos de cuantizacion | Mixta: expertos gate/up a 4 bits en capas de bucle, expertos down en NVFP4 original en capas 0-19, atencion a 8 bits, embedding a 5 bits, cabeza de salida a 6 bits, GPTQ con act-order en matrices de expertos de 4 bits o menos |
| Idiomas soportados | no disponible (la calibracion incluye mezcla de chat, codigo, turco y general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos en el que los expertos enrutados representan el 77% de los pesos. Presenta una innovacion estructural notable: las capas 6 a 17 forman un nucleo de bucle que se ejecuta tres veces por token, de manera que cualquier error de cuantizacion en esas capas se propaga y acumula tres veces. El checkpoint oficial se distribuye ya comprimido, con expertos en NVFP4 en las capas 0-19 y MXFP8 en las capas 20-23, y el resto de componentes en BF16.

Esta conversion parte directamente del checkpoint oficial tal como se publica, sin copia intermedia en BF16 ni paso por GGUF. La receta se obtuvo mediante una busqueda guiada por la estructura del modelo, con GPTQ y act-order aplicados sobre una mezcla de calibracion de chat, codigo, turco y texto general. No se dispone de informacion sobre el volumen de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y explicativo, con calidad medida en MMLU, ARC-Challenge, Winogrande y HellaSwag.
- Generacion de codigo: la calibracion incluye Python y el modelo rinde en prompts de funciones y listas de consejos sobre JavaScript.
- Razonamiento de sentido comun y conocimiento general en formato de eleccion multiple.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del modelo base.
- Recuperacion de informacion en contexto largo: 3 de 3 aciertos en needle retrieval con prompts de 7.931 y 31.543 tokens.
- Soporte multilingue parcial: se valida una pregunta en turco y la calibracion incluye turco, aunque no se publica la lista completa de idiomas.
- Compatibilidad con decodificacion especulativa mediante el pack hermano con cabeza DSpark (MTPLX), que acelera la generacion.
- Soporte de tool calling y de agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac: el modelo genera funciones Python y consejos de JavaScript a unos 38 tokens por segundo en un M5 Pro con 24 GB, suficiente para autocompletado interactivo y explicaciones sin enviar codigo a la nube.
- Procesamiento de documentos largos en el dispositivo: la recuperacion validada a 31.543 tokens permite resumir contratos, informes o actas extensas manteniendo el contexto completo en memoria.
- Analisis de imagenes con descripcion textual: al conservar el pipeline image-text-to-text, puede recibir una imagen y generar descripciones, respuestas sobre su contenido o extraccion de texto en flujos de accesibilidad.
- Atencion al cliente multilingue en local: la calidad en conversaciones con plantilla de chat (KL 0,0729 y 91,17% de acuerdo top-1) y la validacion en turco lo hacen apto para bots de soporte desplegados en hardware propio.
- Prototipado de agentes y pipelines de razonamiento: la ventana de contexto amplia y el formato MLX permiten iterar rapido en Mac sin depender de APIs externas, con la opcion de activar decodificacion especulativa mediante el pack MTPLX.
- Educacion y tutoria automatica: explicaciones de conceptos cientificos (por ejemplo, por que el cielo es azul) con una latencia baja y sin coste por token, adecuado para entornos con conectividad limitada.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio publica sus propias metricas de KL, perplejidad y tareas, lo que lo convierte en una referencia practica para investigadores que estudian recetas mixtas en modelos MoE con capas de bucle.

## Benchmarks y rendimiento

Resultados de tareas con lm-evaluation-harness 0.4.13, 0-shot, loglikelihood, plantilla de chat desactivada. MMLU con las primeras 50 preguntas por materia (2.847), ARC-Challenge completo (1.172), Winogrande completo (1.267) y HellaSwag con las primeras 1.000.

| Tarea | Metrica | Original (20 GB) | Este repo (14,65 GB) | Delta | ± error estandar |
|---|---|---:|---:|---:|---:|
| mmlu | acc | 0,7954 | 0,7940 | -0,0014 | 0,0072 |
| arc_challenge | acc_norm | 0,6971 | 0,6911 | -0,0060 | 0,0135 |
| winogrande | acc | 0,7253 | 0,7245 | -0,0008 | 0,0126 |
| hellaswag | acc_norm | 0,6620 | 0,6560 | -0,0060 | 0,0150 |
| media | | 0,7200 | 0,7164 | -0,0036 | |

Metricas de fidelidad frente al checkpoint oficial:

| Metrica | Valor |
|---|---:|
| Divergencia KL media, texto crudo (prosa y codigo) | 0,0125 |
| Divergencia KL media, conversaciones con plantilla de chat | 0,0729 |
| Acuerdo top-1, texto crudo / chat | 96,36% / 91,17% |
| Perplejidad, original / este repo | 3,595 / 3,623 |
| Needle retrieval, prompt de 7.931 tokens | 3/3 |
| Needle retrieval, prompt de 31.543 tokens | 3/3 |

En el protocolo qbench de ExLlamaV3 (35 conversaciones, 61.240 posiciones de respuesta), este repo obtiene una KL de 0,0109 con 12,73 GiB, frente a 0,0237 del build de 4 bits de mlx-community (15,28 GiB). La version EXL3 de turboderp a tamano similar queda en aproximadamente 0,0053, por delante de este repositorio.

Velocidad medida en Apple M5 Pro, 24 GB de memoria unificada, macOS 27.2.1, mlx 0.32.4 y mlx-lm PR #2086, decodificacion greedy, prefill-step-size 512:

| Prompt | Tokens de prompt | Tokens generados | Tokens/s de generacion |
|---|---:|---:|---:|
| Funcion Python (codigo) | 37 | 256 | 37,8 |
| Por que el cielo es azul (explicacion) | 25 | 256 | 38,3 |
| Pregunta en turco | 39 | 256 | 38,4 |
| Consejos de JavaScript (lista) | 29 | 256 | 38,4 |

## Requisitos de hardware

- Memoria unificada: el autor indica 24 GB como objetivo de diseno; el peso en disco es de 14,65 GB, lo que deja margen para contexto y cache en un Mac de 24 GB.
- GPU recomendadas: Apple Silicon con al menos 24 GB de memoria unificada; el autor valida en un M5 Pro. Tambien se ha medido en Google Colab con A100 80GB y L4 usando el backend MLX sobre CUDA.
- Cabe en GPU de consumo: si, en Macs con 24 GB o mas de memoria unificada. No hay datos para GPUs de consumo discretas como la RTX 4090, ya que el formato es MLX.
- Opciones de despliegue: mlx y mlx-lm (con la PR #2086), backend MLX sobre CUDA en entornos Linux con GPU NVIDIA. No se distribuye en GGUF ni en formato compatible con vLLM, TGI o llama.cpp.
- Latencia y throughput: aproximadamente 38 tokens por segundo en generacion con prompts cortos en un M5 Pro de 24 GB; la variante MTPLX con cabeza DSpark permite decodificacion especulativa para aumentar el rendimiento.

## Comparativa con modelos similares

| Modelo | Tamano | MMLU | ARC-Challenge | Winogrande | HellaSwag | Media | Licencia | Nota |
|---|---:|---:|---:|---:|---:|---:|---|---|
| Este repo (MLX 3 bits mixto) | 14,65 GB | 0,7940 | 0,6911 | 0,7245 | 0,6560 | 0,7164 | Apache 2.0 | Referencia de la comparativa |
| mlx-community/Inkling-2-Mini-4bit | 17,3 GB | 0,7905 | 0,6937 | 0,7143 | 0,6560 | 0,7136 | Apache 2.0 | 2,65 GB mas grande; practicamente empatado |
| turboderp/Inkling-2-Mini-exl3 | ~12,7 GiB (qbench) | no disponible | no disponible | no disponible | no disponible | no disponible | Apache 2.0 | Runtime ExLlamaV3; KL de 0,0053 en qbench, por delante de este repo |
| mlx-community/Inkling-2-Mini-oQ3e-mtp | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | Apache 2.0 | No comparado por el autor en el protocolo de tareas |

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion medible aunque pequena: la perplejidad sube de 3,595 a 3,623 y el acuerdo top-1 en conversaciones de chat baja al 91,17%.
- La divergencia KL en conversaciones con plantilla de chat (0,0729) es casi seis veces mayor que en texto crudo (0,0125), por lo que el deterioro se concentra en el dialogo.
- El formato es exclusivo de MLX: no hay pesos GGUF ni compatibilidad directa con vLLM, TGI o llama.cpp, lo que limita el despliegue a Apple Silicon o a MLX sobre CUDA.
- Requiere una version concreta de mlx-lm (PR #2086) para funcionar correctamente; otras versiones pueden no cargar el modelo.
- No se publica la lista de idiomas soportados; la validacion multilingue se limita a una pregunta en turco.
- No hay informacion sobre sesgos del modelo base ni sobre tasas de alucinacion medidas.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base thinkingmachines/Inkling-2-Mini, que conviene revisar por separado.
- Existe una variante sin censura del mismo autor (Inkling-2-Mini-Uncensored-MLX-3bit) que no debe confundirse con este repositorio.
- El recuento de parametros del repositorio no esta verificado; no debe usarse para inferir el tamano real del modelo ni los requisitos de memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/barozp/Inkling-2-Mini-MLX-3bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pack MTPLX con cabeza DSpark (decodificacion especulativa): https://huggingface.co/barozp/Inkling-2-Mini-MTPLX-3bit
- Variante sin censura: https://huggingface.co/barozp/Inkling-2-Mini-Uncensored-MLX-3bit
- Build de 4 bits de mlx-community: https://huggingface.co/mlx-community/Inkling-2-Mini-4bit
- Build oQ3e de mlx-community: https://huggingface.co/mlx-community/Inkling-2-Mini-oQ3e-mtp
- Build EXL3 de turboderp: https://huggingface.co/turboderp/Inkling-2-Mini-exl3
