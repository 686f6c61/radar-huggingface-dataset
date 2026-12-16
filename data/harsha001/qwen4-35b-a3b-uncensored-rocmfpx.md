# Harsha001/Qwen4-35B-A3B-Uncensored-ROCmFPX

## Resumen

Qwen4-35B-A3B-Uncensored-ROCmFPX es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Qwen, en su variante sin rechazos (uncensored) creada por OpenUncensored, publicada por el usuario Harsha001. Se trata de un modelo de mezcla de expertos (MoE) de 56.376.711.040 parametros totales segun los metadatos del Hub, con unos 3B de parametros activos por token (256 expertos, 8 activos), soporte de modos de razonamiento ("thinking modes"), entrada de vision y una ventana de contexto de 1M tokens.

La particularidad de este repositorio es que los pesos estan cuantizados con los tipos de bajo bit propios del fork ROCmFPX de llama.cpp, orientados a GPUs AMD (Vulkan y HIP/ROCm), e incluye una tabla n-gram (`per_layer_token_embd`) de 20.5 mil millones de pesos que puede residir en GPU, RAM del sistema o SSD, lo que permite ejecutar el modelo en equipos de memoria unificada como Strix Halo o DGX Spark, o en GPUs dedicadas de 8-24 GB.

Es relevante ahora porque demuestra una via practica de despliegue de un MoE de 35B con vision y contexto de 1M en hardware AMD de consumo y semi-profesional, con cuantizaciones de 4 bits que se acercan mas al BF16 que las de llama.cpp estandar (KL 0.068 frente a 0.111), aunque el autor advierte explicitamente de que los archivos solo se han verificado en CPU y no en GPU AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer; 256 expertos, 8 activos por token; incluye torre de vision (mmproj F16) |
| Parametros totales | 56.376.711.040 (metadatos del Hub); 20.5 mil millones corresponden a la tabla n-gram `per_layer_token_embd` |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | Q8_0_ROCMFPX, Q6_0_ROCMFPX (etiquetado como Q6_K), Q4_0_ROCMFP4_Q8BASE, IQ2_XXS_ROCMIQ, mmproj F16; tabla n-gram en Q8_0 o IQ4_NL segun archivo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf; requiere el fork ROCmFPX, rama `qwen4`) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un MoE de Qwen con 256 expertos de los que 8 se activan por token, lo que da unos 3B de parametros activos sobre 56.4B totales. Incluye modos de razonamiento (etiquetas think), entrada de imagenes mediante una torre de vision separada en el archivo `mmproj-Qwen4-35B-A3B-F16.gguf` (0.90 GB) y una ventana de contexto de 1M tokens. El proceso de "uncensoring" aplicado por OpenUncensored consiste en una ablacion direccional sobre 78 tensores en las capas 8-33 del modelo, que elimina los rechazos del modelo original manteniendo arquitectura y tamano.

La cuantizacion ROCmFPX anade tipos de pesos de bajo bit para GPUs AMD (Vulkan y HIP/ROCm) sobre el fork de llama.cpp de HarshaVardhan3002, en su rama `qwen4`, que incorpora el soporte de Qwen4 de llama.cpp upstream (PR #33626). Una innovacion estructural destacable es la separacion de la tabla n-gram (`per_layer_token_embd`, 20.5B de pesos, 41 GB en BF16) del resto del modelo: la tabla se puede ubicar en GPU, RAM o SSD con `-ot per_layer_token_embd=CPU`, de modo que solo los expertos, la atencion y el resto deben caber en VRAM. Los datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento explicito mediante modos de pensamiento (etiquetas think), activables o desactivables.
- Entrada de imagenes y texto (pipeline image-text-to-text) usando el archivo mmproj F16 con `--mmproj`.
- Generacion de codigo: el autor verifico respuestas correctas para una funcion Python `merge_sorted(a, b)` y un one-liner de bash.
- Conocimiento factual: verificado con preguntas como las tres ciudades mas grandes de Alemania.
- Respuestas a peticiones que los modelos con ajuste de seguridad suelen rechazar (8/8 en la prueba del autor, sin rechazos).
- Multilingue: no disponible (los idiomas no estan declarados en el repositorio).
- Tool calling / function calling y soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en equipos de memoria unificada (Strix Halo, DGX Spark de 128 GB): cargando el archivo Q6 o Q8 completo, el modelo ofrece razonamiento y contexto de 1M tokens sin depender de la nube, con la tabla n-gram en RAM o SSD si se necesita liberar VRAM.
- Analisis de documentos e imagenes en un solo flujo: la torre de vision (mmproj F16) permite pasar capturas, diagramas o paginas escaneadas junto con texto y aprovechar el contexto largo para resumir o extraer datos de documentos extensos.
- Generacion de codigo en pipelines de desarrollo: el modelo produce funciones y scripts correctos en las pruebas del autor (Python, bash); puede integrarse en herramientas de edicion o revision de codigo en local, aunque conviene validar la salida por el riesgo de alucinacion.
- Despliegue en GPUs AMD dedicadas de 8-24 GB: colocando la tabla n-gram en RAM del sistema (`-ot per_layer_token_embd=CPU --no-mmap`) o en SSD, solo el resto del modelo (12.2 GB en IQ2_XXS, 21.6 GB en Q4) debe caber en VRAM, lo que permite ejecutar un MoE de 35B en tarjetas de gama media.
- Investigacion sobre alineacion y seguridad: la variante uncensored (ablacion direccional en 78 tensores) sirve para estudiar el comportamiento de modelos sin ajuste de rechazo, comparando tasas de rechazo (0/8 frente al modelo original) y calidad (perplejidad 6.57-7.30 frente a 6.60 en BF16).
- Evaluacion de cuantizaciones de bajo bit: el repositorio publica KL divergence, coincidencia de token top y perplejidad por archivo, lo que lo convierte en un banco de pruebas para medir el impacto de ROCmFP4/ROCMIQ frente a cuantizaciones estandar de llama.cpp.
- Razonamiento de contexto largo en local: con 1M tokens de ventana, es adecuado para tareas de resumen de repositorios, analisis de logs extensos o conversaciones con historial muy largo, siempre que el hardware soporte la memoria necesaria.

## Benchmarks y rendimiento

Metricas de cuantizacion publicadas por el autor (40 fragmentos de 512 tokens de WikiText-2, frente a BF16 GGUF sin censura, en CPU; perplejidad BF16 = 6.60):

| Archivo | Tamano total | Tabla n-gram | Resto del modelo | KL vs BF16 | Mismo token top que BF16 | Perplejidad | Rechazos |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0_ROCMFPX | 59.0 GB | 21.8 GB | 37.2 GB | 0.028 | 93.2% | 6.58 | 0/8 |
| Q6_K_ROCMFPX | 51.6 GB | 21.8 GB | 29.9 GB | 0.032 | 92.5% | 6.57 | 0/8 |
| Q4_0_ROCMFP4_Q8BASE | 37.0 GB | 15.4 GB | 21.6 GB | 0.068 | 89.4% | 6.61 | 0/8 |
| IQ2_XXS_ROCMIQ | 23.7 GB | 11.5 GB | 12.2 GB | 0.369 | 76.4% | 7.30 | 0/8 |
| mmproj F16 | 0.90 GB | - | 0.90 GB | - | - | - | - |

Referencia de cuantizaciones estandar de llama.cpp con la misma matriz de importancia (no subidas): Q8_0 60.0 GB, KL 0.030 (93.0%); Q4_K_M 36.1 GB, KL 0.111 (86.4%).

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del archivo y de donde se coloque la tabla n-gram. Con todo en GPU: 59.0 GB (Q8), 51.6 GB (Q6), 37.0 GB (Q4), 23.7 GB (IQ2_XXS), mas unos pocos GB para el contexto. Con la tabla en RAM o SSD: 37.2 GB (Q8), 29.9 GB (Q6), 21.6 GB (Q4), 12.2 GB (IQ2_XXS) en VRAM, mas el contexto.
- GPUs recomendadas: equipos de memoria unificada de 128 GB (Strix Halo, DGX Spark) para Q8 o Q6; GPUs dedicadas AMD con soporte ROCm/Vulkan para Q4 e IQ2_XXS; el autor menciona el rango de 8-24 GB para GPUs pequenas con la tabla fuera de VRAM.
- Cabe en GPU de consumo: si, en el rango de 8-24 GB usando IQ2_XXS o Q4 con la tabla n-gram en RAM del sistema (`-ot per_layer_token_embd=CPU --no-mmap`) o en SSD (carga mapeada en memoria, leyendo solo las filas usadas).
- Opciones de despliegue: exclusivamente el fork ROCmFPX de llama.cpp, rama `qwen4` (https://github.com/HarshaVardhan3002/ROCmFPX/tree/qwen4). llama.cpp estandar, LM Studio y Ollama no cargan estos archivos. Para vision, cargar `mmproj-Qwen4-35B-A3B-F16.gguf` con `--mmproj`.
- Latencia y throughput: no disponibles. El autor solo indica que los archivos se verificaron en CPU y que las nuevas operaciones de Qwen4 pueden no funcionar en Vulkan o HIP hasta que se prueben en GPU AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original, Qwen) | 56.4B totales, ~3B activos | 1M | Si | Apache 2.0 (segun este repo) | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B-Uncensored (OpenUncensored) | 56.4B totales, ~3B activos | 1M | Si | Apache 2.0 | Hugging Face (pesos sin cuantizar) |
| Este repo (ROCmFPX GGUF) | 56.4B totales, ~3B activos | 1M | Si (mmproj F16) | Apache 2.0 | Hugging Face, 9725 descargas |
| Cuantizaciones estandar llama.cpp del mismo modelo (referencia del autor) | 56.4B totales | 1M | Si | Apache 2.0 | No subidas; Q4_K_M 36.1 GB con KL 0.111 |

La diferencia principal frente al modelo original es la eliminacion de rechazos (ablacion direccional en 78 tensores) y la cuantizacion ROCmFPX, que a igual tamano aproxima mejor el BF16 que Q4_K_M estandar (KL 0.068 frente a 0.111). No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: responde a peticiones que el Qwen4 original rechaza (el autor cita ejemplos como puentear un coche o fabricar una bump key); la responsabilidad de uso recae en el usuario.
- Verificacion incompleta: los archivos solo se han comprobado en CPU; no se han probado en GPU AMD y las nuevas operaciones de Qwen4 pueden no ejecutarse en Vulkan o HIP.
- Dependencia de un fork: no funciona con llama.cpp estandar, LM Studio ni Ollama; requiere la rama `qwen4` de ROCmFPX.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; el autor solo valido tres preguntas concretas con decodificacion greedy, no evaluaciones exhaustivas.
- La cuantizacion IQ2_XXS se aleja notablemente del BF16 (KL 0.369, 76.4% de coincidencia de token top, perplejidad 7.30), por lo que puede degradar tareas sensibles a precision.
- Idiomas soportados no declarados en el repositorio; no hay garantia documentada de cobertura multilingue.
- El nombre del archivo Q6 usa `Q6_K` por visibilidad en el panel de hardware del Hub, pero los pesos de expertos son en realidad `Q6_0_ROCMFPX`.
- Licencia Apache 2.0 declarada, pero el modelo no es una release oficial de Qwen; el credito corresponde al equipo de Qwen y a OpenUncensored.
- El repositorio ocupa 346.9 GB y contiene archivos de hasta 59 GB; la descarga y el almacenamiento requieren planificacion.
- La model card promociona otro modelo (DeepSeek-V4.1-Flash-1214 para Strix Halo) que el autor indica que no ha probado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Qwen4-35B-A3B-Uncensored-ROCmFPX
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- Rama qwen4 del fork: https://github.com/HarshaVardhan3002/ROCmFPX/tree/qwen4
- Otro modelo del autor (no probado): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
- PR de soporte Qwen4 en llama.cpp upstream: PR #33626 (referenciado en la model card, sin URL directa)
