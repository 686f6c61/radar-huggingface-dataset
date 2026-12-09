# Jlfn/Qwen4-35B-A3B-hVQ-GGUF

## Resumen

Qwen4-35B-A3B-hVQ-GGUF es una conversion cuantizada del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Jlfn mediante el toolkit JLFN/vq-tools. Se trata de una variante MoE (mixture of experts) de 35.896 mil millones de parametros logicos con 3 mil millones activos por token, cuantizada con la tecnica hVQ (una evolucion de iVQ basada en realimentacion de error estilo GPTQ sobre el flujo de indices de cada experto enrutado) y empaquetada en formato GGUF. El resultado ocupa 2.2848 bits por peso en las tres partes principales del tronco, lo que permite almacenar el modelo en unos 10,25 GB frente a los 52,65 GB del release completo con sidecar PLE en BF16 y torre de vision.

El modelo resuelve el problema del despliegue eficiente de un MoE grande con contexto muy largo (1.048.576 tokens) y capacidades multimodales, manteniendo el esqueleto denso en precisiones mixtas (Q8_0, BF16, F32) y comprimiendo agresivamente solo los expertos enrutados. Incluye ademas un sidecar de memoria predictiva latente (PLE) respaldado en SSD, una torre de vision como mmproj y un drafter de decodificacion especulativa DFlash2 opcional.

Es relevante ahora porque demuestra una via de compresion extrema (por debajo de 2 bits por peso en los expertos) sin reentrenamiento, aunque el autor advierte explicitamente de que el release aun no es cargable por el loader de referencia ds4-dfm-rs al estar dividido el bloque nextn en una parte opcional. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion completa cada cuarto bloque, 40 bloques de tronco mas bloque nextn embebido |
| Parametros totales | 35.896 mil millones (logicos); 508.559.360 en safetensors del repo |
| Parametros activos | 3 mil millones (top-8 de 256 expertos enrutados) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | hVQ (codebooks E4M3FN de 8192 palabras de 8 valores), Q8_0, BF16, F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tronco, embedding, mtp, mmproj, drafter) y binario BF16 para el sidecar PLE |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con geometria declarada en el config del checkpoint: 40 bloques de tronco mas un bloque nextn embebido, hidden de 2048, 256 expertos enrutados con top-8, intermedio de experto de 512, experto compartido de 512, vocabulario de 248.320 tokens y atencion completa cada cuarto bloque. El checkpoint declara `tie_word_embeddings: false`, por lo que la tabla `token_embd` va en una parte GGUF separada en Q8_0.

La conversion hVQ no reentrena nada: mantiene el codebook denso congelado del iVQ base y solo reasigna el flujo de indices de cada experto enrutado mediante realimentacion de error estilo GPTQ a traves del segundo momento de entrada del propio experto, reajustando las ganancias por minimos cuadrados bajo esa metrica. Con la fuerza de realimentacion de error a cero, el payload reproduce el iVQ base bit a bit. El tronco contiene 31.560 tensores: 30.720 matrices VQ de dimension 8 con su flujo de indices y el esqueleto denso (273 tensores Q8_0, 193 BF16 y 294 F32 para normas, routers, atencion, experto compartido y estado de convolucion). Los stacks de expertos enrutados se almacenan a 1.6338 bits por peso. El sidecar PLE es una tabla BF16 de 128 valores por fila (256 bytes) en cuatro ficheros de 10.240.262.144 bytes, verificada contra su manifiesto. La torre de vision (mmproj-BF16.gguf) tiene 27 bloques, hidden 1152, FF 4304, 16 cabezas de 72, patch 16 con par temporal, merge 2, tabla de posiciones de 2304 filas para entrada 768x768, merger de 4608 a 2048 y media/desviacion 0.5. El drafter DFlash2 consta de cinco capas causales GQA sobre los taps ocultos del target en los bloques 19, 23, 27, 31 y 35, tamano de bloque 8, rango de selector 256 con top-16.

## Capacidades

- Generacion de texto y razonamiento sobre ventanas de contexto de hasta 1.048.576 tokens.
- Soporte multimodal de imagen a texto mediante la torre de vision mmproj-BF16.gguf (entrada 768x768, parche 16, merger a 2048).
- Memoria predictiva latente (PLE) respaldada en SSD para ampliar la capacidad efectiva sin cargar toda la tabla en VRAM.
- Decodificacion especulativa opcional con el drafter DFlash2 (Q8_0/F32/BF16) para acelerar la generacion.
- Capacidad MoE con 256 expertos enrutados y top-8, mas experto compartido de 512.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos: con 1.048.576 tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola pasada, usando el sidecar PLE en SSD para no saturar la VRAM.
- Asistentes con memoria extendida: el sidecar PLE respaldado en disco permite mantener una tabla de memoria latente grande fuera de la GPU, adecuado para agentes conversacionales de larga duracion.
- Procesamiento de imagenes en pipelines documentales: la torre de vision integrada permite extraer texto y estructura de capturas, formularios o diagramas de 768x768 en flujos de digitalizacion.
- Despliegue en hardware de gama media: los 10,25 GB del tronco cuantizado caben en GPUs de consumo de 12-16 GB, lo que habilita inferencia local de un MoE de 35B logicos.
- Generacion acelerada en produccion: el drafter DFlash2 permite decodificacion especulativa sobre el target, reduciendo el coste por token en servicios de generacion de texto.
- Investigacion en cuantizacion extrema: el release sirve como referencia reproducible (hashes sha256 por fichero, manifiestos y toolkit vq-tools) para estudiar tecnicas de compresion por debajo de 2 bits por peso en MoE.
- Experimentacion con atencion de contexto largo: la combinacion de atencion completa cada cuarto bloque y contexto de 1M tokens permite probar tareas de recuperacion y resumen sobre corpus masivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no reclama evaluacion de logits: las cifras aportadas son a nivel de pesos y estructurales, y una comparacion KL y top-1 contra el checkpoint requeriria los estados finales de profesor y alumno del runtime.

| Metrica | Valor |
|---|---|
| Bits por peso (tres partes principales) | 2.2848 |
| Bits por peso (expertos enrutados) | 1.6338 |
| Tamano de las tres partes principales | 10.251.909.888 bytes |
| Tamano total del release | 52.651 GB |
| MMLU / HumanEval / GSM8K | no disponible |

## Requisitos de hardware

- VRAM estimada para el tronco cuantizado: unos 10,25 GB para las tres partes principales (tronco, embedding y mtp) en sus cuantizaciones actuales.
- El release completo con sidecar PLE BF16 y torre de vision ocupa 52,65 GB; el sidecar PLE esta pensado para residir en SSD, no en VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el tronco cabe en GPUs de consumo con 12-16 GB o mas, y el release completo requiere aceleradores con 48-80 GB o descarga del sidecar a disco.
- Opciones de despliegue: formato GGUF, compatible con runtimes que lean GGUF; el autor menciona el loader ds4-dfm-rs, que en la revision indicada aun no acepta la parte nextn opcional.
- Latencia y throughput: no disponible en la informacion proporcionada.
- El drafter DFlash2 opcional ocupa 539.373.856 bytes adicionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-hVQ-GGUF (este) | 35.896B totales, 3B activos | 1.048.576 | Apache 2.0 | GGUF, no cargable aun en ds4-dfm-rs |
| Qwen/Qwen4-35B-A3B (base) | 35.896B totales, 3B activos | 1.048.576 | Apache 2.0 | safetensors en 33 shards |
| Jlfn/Qwen4-35B-A3B-Mixed-Quant-SSD-PLE-GGUF | 35.896B totales, 3B activos | 1.048.576 | Apache 2.0 | GGUF con mmproj identico |
| RadixArk/Qwen4-35B-A3B-Dflash2 | drafter especulativo | no disponible | no disponible | pesos del drafter |

## Limitaciones y advertencias

- El release dividido no es cargable por el loader Qwen4 de ds4-dfm-rs en la revision del 2026-12-09: exige el bloque 40 dentro del tronco y comprueba `blk.40.nextn.*`, por lo que un runtime que quiera un solo fichero no debe usar este repositorio todavia.
- No se ha realizado evaluacion de logits ni comparacion KL/top-1 contra el checkpoint; el rendimiento real de la cuantizacion hVQ no esta verificado empiricamente.
- El sidecar PLE requiere almacenamiento SSD de al menos 40,96 GB (cuatro ficheros de 10.240.262.144 bytes) y su verificacion contra el manifiesto.
- La torre de vision es un sidecar independiente; el forward de la torre y la colocacion de tokens de imagen viven en el runtime, no en este repositorio.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada.
- Idiomas soportados: no disponible.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones habituales de atribucion y aviso.
- El repositorio registra 0 descargas y 0 likes, sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jlfn/Qwen4-35B-A3B-hVQ-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Toolkit de conversion: https://github.com/JLFN/vq-tools
- Release Mixed-Quant relacionado: https://huggingface.co/Jlfn/Qwen4-35B-A3B-Mixed-Quant-SSD-PLE-GGUF
- Drafter especulativo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
