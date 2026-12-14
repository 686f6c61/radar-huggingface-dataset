# litert-community/North-Micro-Vision-Instruct

## Resumen

North-Micro-Vision-Instruct en formato LiteRT-LM es una conversión del modelo multimodal CohereLabs/North-Micro-Vision-Instruct (propiedad de Cohere) realizada por la comunidad litert-community para ejecución en dispositivo (on-device). Se trata de un modelo de visión y lenguaje (VLM) de 2,48B parámetros que combina una torre de visión SigLIP2-SO400M de aproximadamente 400M parámetros con un decodificador Cohere de 2B, y que llega empaquetado en el formato `.litertlm` del runtime LiteRT-LM de Google para inferencia local en móviles, tablets y ordenadores.

La relevancia de esta conversión radica en que es el primer modelo de la familia Cohere disponible en formato LiteRT-LM, lo que permite ejecutar inferencia multimodal (imagen más texto) completamente en el dispositivo sin depender de la nube. El repositorio publica dos variantes cuantizadas: `wi8` (3,07 GB, pesos int8 dinámicos) e `int4` (2,19 GB, cuantización int4 blockwise-32), ambas con una ventana de contexto de 4096 tokens y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: torre de visión ViT (27 bloques, hidden 1152, 16 cabezas, patch 16) + adaptador DeepStack + decodificador Cohere transformer (28 capas, hidden 2048, GQA kv8, bloques paralelos attn+MLP, atención deslizante/completa 3:1) |
| Parametros totales | 2,48B (aproximadamente 400M en torre de visión + 2B en decodificador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (KV cache) |
| Tipos de cuantizacion | int8 dinámico (wi8) e int4 blockwise-32 (int4); activaciones en precisión mixta fp32_fp16; embedder externo en int8 |
| Idiomas soportados | 11 idiomas (según la model card; no se detalla la lista) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM): `North-Micro-Vision-Instruct_wi8.litertlm` (3,07 GB) y `North-Micro-Vision-Instruct_int4.litertlm` (2,19 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de visión y lenguaje compuesta. La torre de visión es un ViT de 27 bloques con dimensión oculta 1152, 16 cabezas de atención y tamaño de parche 16, que opera sobre imágenes redimensionadas de forma estática a 512×512 píxeles. Esto produce 1024 parches que, tras una fusión 2×2, se reducen a 256 tokens de imagen. La normalización `(x/255−0.5)/0.5` está integrada en el encoder. El adaptador combina el merger de parches con tres mergers adicionales de DeepStack (sumados), en int8, y proyecta la salida a la dimensión oculta de texto de 2048.

El decodificador es un transformer Cohere de 2B parámetros con 28 capas, dimensión oculta 2048, GQA con 8 cabezas KV, bloques paralelos de atención y MLP, patrón de atención deslizante/completa en proporción 3:1 y embedding de vocabulario de 262k tokens con pesos atados. En la variante wi8 los pesos son int8 dinámicos; en la int4, cuantización int4 blockwise-32. El embedder está externalizado en int8. El formato de chat utiliza tokens de turno de Cohere (`<|START_OF_TURN_TOKEN|>`, `<|USER_TOKEN|>`, `<|END_OF_TURN_TOKEN|>`) con BOS id 2, y las imágenes se representan como `<|VISION_START|><image_soft_token><|VISION_END|>`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card indica que el modelo base fue entrenado para 11 idiomas.

## Capacidades

- Generación de texto y razonamiento multimodal: responde preguntas fundamentadas en imágenes adjuntas (pipeline image-text-to-text).
- Comprensión de imágenes: la torre de visión procesa imágenes a 512×512 y las convierte en 256 tokens de imagen integrados en la secuencia de texto.
- Conversación multi-turno con formato de chat de Cohere y ventana de contexto de 4096 tokens.
- Soporte multilingüe en 11 idiomas (lista no detallada en la información disponible).
- Ejecución completamente en dispositivo mediante el runtime LiteRT-LM, con delegación a GPU (OpenCL en Android, Metal en iOS) o CPU.
- Capacidades de tool calling, function calling, agentes y razonamiento multi-paso: no disponibles en la información proporcionada.
- Modo thinking, audio u otras modalidades: no disponibles en la información proporcionada.

## Casos de uso

- Asistente visual en móvil sin conexión: el modelo puede describir, clasificar o responder preguntas sobre fotos tomadas con la cámara del teléfono, ejecutándose íntegramente en el dispositivo con LiteRT-LM y sin enviar datos a la nube, lo que resulta adecuado para aplicaciones con requisitos de privacidad.
- Accesibilidad para personas con discapacidad visual: integrado en una app móvil, el modelo puede leer en voz alta el contenido de imágenes o documentos capturados, con latencias de TTFT de 685 ms a 2,41 s según el dispositivo medido.
- Digitalización de documentos en el dispositivo: extracción de información de facturas, recibos o formularios fotografiados, aprovechando la ventana de 4096 tokens para incluir contexto adicional junto a la imagen.
- Control de calidad en inspección visual en campo: técnicos que fotografían equipos o productos y obtienen una evaluación preliminar en el propio dispositivo, útil en entornos sin cobertura.
- Clasificación y etiquetado de imágenes en aplicaciones de archivo personal: organización automática de galerías fotográficas mediante descripciones generadas localmente.
- Prototipado de aplicaciones edge de visión: desarrolladores que necesitan validar flujos multimodales en Android o iOS antes de invertir en infraestructura en la nube, usando el formato `.litertlm` con el runtime LiteRT-LM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye mediciones de rendimiento en dispositivo:

| Dispositivo / backend | Prefill (tok/s) | Decode (tok/s) | TTFT | Notas |
|---|---|---|---|---|
| Galaxy S26, GPU, LiteRT-LM 0.16.0, wi8 anterior | 280 | 10,4 | 810 ms | 1380/1380 ops delegadas; prompt de 199 tokens |
| Pixel 8a, GPU, LiteRT-LM 0.16.1, wi8 anterior | 124 | 4,3 | 2,41 s | 1380/1380 ops delegadas; prompt de 271 tokens |
| iPhone 17 Pro, GPU, LiteRT-LM 0.16.0, wi8 anterior | 244 | 13,6 | 685 ms | — |
| Galaxy S26, GPU, LiteRT-LM 0.19.0, int4 (2026-11-16) | 241 | 23,3 | no disponible | Prefill de 1024 tokens; mediana de iteraciones 2-3 |
| Pixel 8a, GPU, LiteRT-LM 0.16.1, wi8 anterior, solo texto | 181,1 | 6,4 | no disponible | Prompt de 247 tokens |
| Pixel 8a, CPU, wi8 anterior | no disponible | 0,6 | no disponible | Se recomienda GPU en este dispositivo |
| Apple M4 Max, CPU, LiteRT-LM 0.16.0, wi8 anterior | 671,8 | 27,3 | init 6,7 s | `-p 256 -d 256 --runs 3 --cache no` |
| Apple M4 Max, GPU, LiteRT-LM 0.16.0, wi8 anterior | 1236,6 | 80,6 | init 1,8 s | Verificado con generación de imagen real |

El archivo int4 del 16 de noviembre de 2026 decodifica entre 1,7 y 1,9 veces más rápido que el int4 anterior en Galaxy S26, con un aumento del contador de asignación GPU (`kgsl_page_alloc`) de 6,02 GB frente a 4,74 GB. En Pixel 11 Pro decodifica 1,7-1,8 veces más rápido con prefill similar (0,97-1,01×). En CPU de Galaxy S26 las medianas difieren menos de un 1,1 % entre ambos archivos. En iPhone 17 Pro con el archivo wi8 de 3,07 GB la memoria residente pico fue de 2,9-3,0 GB.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2,9-3,0 GB de memoria residente pico con el archivo wi8 (3,07 GB en disco) medido en iPhone 17 Pro; el archivo int4 ocupa 2,19 GB en disco y en Galaxy S26 el contador GPU subió 6,02 GB durante la ejecución.
- GPU recomendadas: GPU integradas de móviles de gama alta (Galaxy S26, Pixel 11 Pro, iPhone 17 Pro) con delegación completa de operadores; Apple M4 Max para escritorio. En Pixel 8a la GPU es claramente preferible al CPU (4,3 tok/s frente a 0,6 tok/s).
- Cabe en GPU de consumo: sí, en ordenadores Apple Silicon (M4 Max medido) y en móviles de gama alta; no se han publicado mediciones para GPUs NVIDIA de consumo.
- Opciones de despliegue: runtime LiteRT-LM (CLI y librería) en Android, iOS y macOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: decodificación de 4,3 a 23,3 tok/s en móviles según dispositivo y variante; prefill de 124 a 280 tok/s en móviles y hasta 1236,6 tok/s en Apple M4 Max GPU; TTFT de 685 ms a 2,41 s en móviles.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la información proporcionada. Como referencia interna, las dos variantes del propio repositorio se comparan así:

| Variante | Tamano en disco | Cuantizacion | Decode en Galaxy S26 (tok/s) | Prefill en Galaxy S26 (tok/s) |
|---|---|---|---|---|
| `North-Micro-Vision-Instruct_wi8.litertlm` | 3,07 GB | int8 dinámico | no medido con el programa actual | no medido con el programa actual |
| `North-Micro-Vision-Instruct_int4.litertlm` | 2,19 GB | int4 blockwise-32 | 23,3 | 241 |

## Limitaciones y advertencias

- La información sobre sesgos conocidos no está disponible en la documentación proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o tasas de alucinación; al ser un modelo de 2,48B parámetros, cabe esperar capacidad limitada en tareas de razonamiento complejo.
- Limitación de contexto: la ventana es de 4096 tokens, insuficiente para documentos largos o conversaciones extensas; además, las imágenes se fijan a 512×512, lo que limita la lectura de texto pequeño en imágenes.
- El archivo int4 solo se ha probado con LiteRT-LM 0.19.0 (móviles y Mac) y 0.19.1-0.19.2 (Mac); no se han probado runtimes anteriores con él.
- El archivo wi8 no se volvió a medir tras la actualización del int4, por lo que las comparaciones directas entre ambas variantes con el mismo programa y carga de trabajo no están disponibles.
- La model card advierte de que las mediciones de la línea superior corresponden a un archivo wi8 anterior, no al publicado actualmente.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base pertenece a Cohere y puede estar sujeto a las condiciones de uso de Cohere; conviene revisar la licencia del modelo base antes de producción.
- En Pixel 8a el backend CPU decodifica a 0,6 tok/s, lo que lo hace inviable para uso interactivo; es necesario usar la GPU.
- El consumo de memoria GPU en Galaxy S26 con el archivo int4 (6,02 GB de asignación) puede ser problemático en dispositivos con memoria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/North-Micro-Vision-Instruct
- Modelo base: https://huggingface.co/CohereLabs/North-Micro-Vision-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Ficha de mediciones edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/north-micro-vision-instruct-wi8/CARD.md
- Issue sobre el cálculo de init time: https://github.com/google-ai-edge/LiteRT-LM/issues/4057
