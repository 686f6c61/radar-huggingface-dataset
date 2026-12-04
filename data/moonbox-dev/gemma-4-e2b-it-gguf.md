# moonbox-dev/gemma-4-E2B-it-GGUF

## Resumen

Gemma 4 E2B es un modelo multimodal any-to-any desarrollado por Google DeepMind, distribuido originalmente en formato safetensors y aqui presentado como una coleccion de cuantizaciones GGUF elaboradas por moonbox-dev para su uso en llama.cpp. El modelo integra decodificador de texto, codificador de vision y codificador de audio en una unica arquitectura, lo que le permite procesar y generar contenido a partir de imagenes, audio y texto. Con 4.647.450.147 parametros totales segun los pesos en safetensors, se posiciona como una opcion de tamano medio orientada a despliegue en dispositivo.

Esta ficha se centra en el repositorio GGUF `moonbox-dev/gemma-4-E2B-it-GGUF`, que ofrece seis precisiones (F16, BF16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) mas un archivo `mmproj` compartido que contiene los codificadores de vision y audio. La relevancia actual del modelo radica en su naturaleza any-to-any combinada con una licencia Apache 2.0 y la disponibilidad de builds GGUF listos para llama.cpp en Metal, CUDA, Vulkan y CPU, lo que facilita su integracion en entornos de produccion y en hardware de consumo.

El repositorio ocupa 35,5 GB e incluye un banco de evaluacion propio del autor (12 prompts, 8 en ingles y 4 en chino) que mide la divergencia KL respecto a BF16 y la coincidencia del token mas probable, con un umbral de aprobado de KL <= 0,01 nats y coincidencia >= 90 %. F16, Q8_0 y Q6_K superan el criterio; Q5_K_M y Q4_K_M se marcan como experimentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (decodificador de texto + codificadores de vision y audio), segun pipeline `any-to-any` |
| Parametros totales | 4.647.450.147 (safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (GGUF); mmproj en F16 |
| Idiomas soportados | no disponible (el banco de evaluacion usa 8 prompts en ingles y 4 en chino) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

La model card del repositorio no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base. La informacion disponible indica que Gemma 4 E2B combina un decodificador de texto con un codificador de vision y un codificador de audio, empaquetados en el archivo `mmproj-gemma-4-e2b-it-F16.gguf` (985,7 MB) que se usa junto con cualquier precision del decodificador. El decodificador incluye una tabla de embeddings por capa (per-layer embedding table) de 2.300 millones de valores, que en el modelo representa una parte sustancial del total de parametros.

El proceso de cuantizacion si esta documentado con detalle: se parte de la revision `4adf15748d` del modelo original y se usa llama.cpp `b12621`. `convert_hf_to_gguf.py` genera los archivos BF16 y mmproj; `llama-quantize` produce las demas precisiones. Q6_K, Q5_K_M y Q4_K_M se cuantizaron con importance matrix calculada sobre 200 x 512 tokens de WikiText-2 train (no sobre los prompts de test). Se verifico que 1998 de 2011 tensores coinciden byte a byte con el checkpoint original; los 13 restantes se reescriben deliberadamente por el conversor (escalas del codificador de audio como softplus(x) y reordenacion de la proyeccion de parches de imagen al orden de pixeles de llama.cpp). No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagenes: el mmproj incluye codificador de vision y proyecciones para entrada de imagenes.
- Procesamiento de audio: el mmproj incluye codificador de audio; la prueba de humo reporta transcripcion de un clip de LibriSpeech con una tasa de error de palabras del 7,1 %.
- Capacidad any-to-any: entrada y salida multimodal segun el pipeline declarado.
- Modo de razonamiento previo a la respuesta: llama-server devuelve el pensamiento como `reasoning_content` (etiquetas think).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el banco de evaluacion incluye prompts en ingles y chino.
- Despliegue via API compatible con OpenAI (`/v1/chat/completions`) con partes `image_url` e `input_audio`.

## Casos de uso

- Asistente multimodal en dispositivo: el modelo puede recibir imagenes y audio junto con texto en un unico endpoint compatible con OpenAI, lo que permite construir asistentes locales que describan fotos o transcriban notas de voz sin salir del dispositivo. La prueba de humo del autor confirma descripcion correcta de una foto de escritorio (auriculares, raton Dell, teclado y cables).
- Transcripcion y analisis de audio: con el codificador de audio del mmproj y una tasa de error de palabras del 7,1 % en LibriSpeech, es adecuado para actas de reuniones, notas de voz y subtitulado en entornos con requisitos de privacidad.
- Analisis de documentos con imagenes: al combinar vision y texto, puede extraer informacion de capturas, diagramas o fotografias de documentos en flujos de digitalizacion.
- Despliegue en hardware de consumo: las cuantizaciones Q6_K (3,85 GB) y Q8_0 (4,97 GB) caben en GPUs de consumo y en equipos con 8-16 GB de memoria, lo que habilita prototipos y demos locales sin infraestructura cloud.
- Integracion en pipelines llama.cpp: al ser GGUF compatible con llama-server, se puede incorporar en servicios existentes que ya usan la API compatible con OpenAI, con soporte de Metal, CUDA, Vulkan y CPU.
- Evaluacion de cuantizaciones en produccion: el repositorio incluye metricas de divergencia KL y coincidencia de token por precision, utiles para seleccionar el equilibrio tamano/calidad adecuado antes de desplegar.
- Educacion e investigacion: la licencia Apache 2.0 y la disponibilidad de pesos en multiples precisiones facilitan su uso en laboratorios y cursos sin restricciones comerciales adicionales.

## Benchmarks y rendimiento

El autor publica un banco de evaluacion propio (12 prompts cortos, 8 en ingles y 4 en chino, plantilla de chat del modelo, referencia BF16 con decodificacion greedy hasta 64 tokens, 768 en total, ejecutado con llama-server en CUDA sobre RTX 3080 Laptop). Las metricas son divergencia KL respecto a BF16 (sobre su top 64) y porcentaje de coincidencia del token mas probable. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Precision | Tamano | Distancia de pesos a BF16 | KL de chat | Mismo token top | Veredicto |
|---|---|---|---|---|---|
| F16 | 9,31 GB | igual a BF16 | 0,00001 | 99,9 % | pasa |
| BF16 | 9,31 GB | referencia | referencia | referencia | referencia |
| Q8_0 | 4,97 GB | 0,56 % | 0,0018 | 99,1 % | pasa |
| Q6_K | 3,85 GB | 1,85 % | 0,0045 | 99,2 % | pasa (importance matrix) |
| Q5_K_M | 3,63 GB | 2,50 % | 0,0111 | 98,4 % | experimental (importance matrix) |
| Q4_K_M | 3,43 GB | 3,83 % | 0,0510 | 96,1 % | experimental (importance matrix) |

Umbral de aprobado del autor: KL <= 0,01 nats y coincidencia de token top >= 90 %. Prueba de humo con Q4_K_M y mmproj: pregunta factual respondida correctamente, transcripcion de LibriSpeech con tasa de error de palabras del 7,1 % y descripcion correcta de una foto de escritorio.

## Requisitos de hardware

- VRAM estimada para inferencia: F16/BF16 ~9,3 GB solo para pesos, mas overhead de contexto y mmproj (~1 GB); Q8_0 ~5 GB; Q6_K ~3,9 GB; Q5_K_M ~3,6 GB; Q4_K_M ~3,4 GB. Sumar el mmproj (985,7 MB) si se usan imagenes o audio.
- GPU recomendadas: RTX 3080 Laptop (usada por el autor para la evaluacion), RTX 4090, A100, H100 para las precisiones mas altas y contextos largos.
- Cabe en GPU de consumo: si. Q4_K_M y Q5_K_M caben en GPUs de 8 GB; Q6_K y Q8_0 requieren 8-12 GB; F16/BF16 requieren 16 GB o mas.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), con soporte de Metal, CUDA, Vulkan y CPU. Compatible con endpoint `/v1/chat/completions`. Requiere llama.cpp `b12621` o superior.
- Latencia y throughput estimados: no disponibles; el autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar ni de especificaciones completas de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a los datos objetivos disponibles.

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma 4 E2B (este repo, GGUF) | 4,65 B | no disponible | texto, vision, audio (any-to-any) | Apache 2.0 | GGUF |
| Gemma 4 E2B (base, google) | 4,65 B | no disponible | texto, vision, audio | Apache 2.0 | safetensors |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Q5_K_M y Q4_K_M estan marcados como experimentales por el propio autor: superan el umbral de KL (0,0111 y 0,0510 frente a 0,01) y su calidad puede degradarse en tareas sensibles.
- En Q5_K_M y Q4_K_M, llama.cpp mantiene ambas tablas de embeddings a 6 bits (3,0 B de los 4,6 B de parametros), por lo que solo 1,6 B estan a 5 o 4 bits y los archivos no son mucho mas pequenos que Q6_K.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion, limitaciones de contexto o cobertura idiomatica del modelo base.
- La licencia declarada es Apache 2.0, pero el enlace apunta a la licencia especifica de Gemma 4; conviene revisar los terminos de uso comercial del modelo base antes de desplegarlo en produccion.
- El banco de evaluacion del autor es propio y reducido (12 prompts), por lo que no sustituye a una evaluacion estandarizada.
- El uso de imagenes y audio requiere cargar el mmproj; sin el, el modelo solo procesa texto.
- La fecha de creacion del repositorio (2026-11-26) y la referencia al paper arXiv:2607.02770 no han podido verificarse en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/moonbox-dev/gemma-4-E2B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper referenciado en tags: arXiv:2607.02770 (no verificado)
- Archivos individuales:
  - https://huggingface.co/moonbox-dev/gemma-4-E2B-it-GGUF/blob/main/gemma-4-e2b-it-F16.gguf
  - https://huggingface.co/moonbox-dev/gemma-4-E2B-it-GGUF/blob/main/gemma-4-e2b-it-BF16.gguf
  - https://huggingface.co/moonbox-dev/gemma-4-E2B-it-GGUF/blob/main/gemma-4-e2b-it-Q8_0.gguf
  - https://huggingface.co/moonbox-dev/gemma-4-E2B-it-GGUF/blob/main/gemma-4-e2b-it-Q6_K.gguf
  - https://huggingface.co/moonbox-dev/gemma-4-E2B-it-GGUF/blob/main/gemma-4-e2b-it-Q5_K_M.gguf
  - https://huggingface.co/moonbox-dev/gemma-4-E2B-it-GGUF/blob/main/gemma-4-e2b-it-Q4_K_M.gguf
  - https://huggingface.co/moonbox-dev/gemma-4-E2B-it-GGUF/blob/main/mmproj-gemma-4-e2b-it-F16.gguf
