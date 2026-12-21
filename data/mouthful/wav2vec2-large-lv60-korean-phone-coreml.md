# mouthful/wav2vec2-large-lv60-korean-phone-coreml

## Resumen

`mouthful/wav2vec2-large-lv60-korean-phone-coreml` es la conversion a Core ML (ML Program, precision fp16) del reconocedor de fonemas en coreano `mouthful/wav2vec2-large-lv60-korean-phone`, un modelo basado en wav2vec2-large-lv60 de Meta afinado para reconocimiento de telefonos (fonemas) en coreano. El autor, mouthful, lo publica como artefacto listo para ejecutar en iPhone dentro del juego de pronunciacion Mouthful.

El modelo no se distribuye como pesos PyTorch, sino como un paquete `model.mlmodelc` compilado de 602 MB, pensado para inferencia local en dispositivo con `MLComputeUnitsCPUAndGPU`. Su relevancia practica es acotada: es un artefacto de despliegue concreto para una aplicacion movil, no un modelo generalista, y su utilidad fuera de ese contexto depende de que el desarrollador necesite exactamente un reconocedor de fonemas coreano en Core ML.

La arquitectura subyacente es wav2vec2-large-lv60 (transformer codificador sobre representaciones de audio auto-supervisadas), con una cabeza CTC para clasificacion de fonemas. El repositorio ocupa 0,6 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-large-lv60 (transformer auto-supervisado para audio) con cabeza CTC |
| Parametros totales | no disponible (el modelo base wav2vec2-large-lv60 tiene del orden de 300 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de audio de 2, 4, 6, 8 o 12 segundos (32000, 64000, 96000, 128000, 192000 muestras a 16 kHz) |
| Tipos de cuantizacion | fp16 (Core ML ML Program) |
| Idiomas soportados | coreano (fonemas); no se detallan otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML ML Program compilado (`model.mlmodelc`), 602 MB; incluye `vocab.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo es una conversion directa del checkpoint `mouthful/wav2vec2-large-lv60-korean-phone`, que a su vez parte de wav2vec2-large-lv60 de Meta y se afina para reconocimiento de fonemas en coreano. La tarea es clasificacion de secuencia a nivel de frame mediante CTC: la salida son logits de forma (1, n_frames, vocab), con un frame cada 20 ms, y `pad_token_id` en `config.json` corresponde al token blank de CTC.

La conversion se realizo con `coremltools` a ML Program en fp16. La entrada es un tensor `xm` de tipo float32 con forma (1, 2, n): el canal 0 contiene la forma de onda a 16 kHz normalizada a media cero y varianza unitaria, rellenada con ceros hasta n; el canal 1 es una mascara (1 para muestras reales, 0 para relleno). n debe ser uno de 32000, 64000, 96000, 128000 o 192000. Para obtener la salida valida se conservan los primeros `(len - 400) // 320 + 1` frames. No se proporcionan datos sobre el dataset de entrenamiento, numero de tokens ni si hubo RLHF/DPO.

## Capacidades

- Reconocimiento de fonemas (telefonos) en coreano a partir de audio de 16 kHz.
- Salida a nivel de frame con CTC, un frame cada 20 ms.
- Procesamiento por lotes de duraciones fijas de 2, 4, 6, 8 y 12 segundos con relleno y mascara.
- Inferencia local en dispositivo Apple via Core ML, con ejecucion recomendada en GPU (`MLComputeUnitsCPUAndGPU`).
- No se documentan capacidades de generacion de texto, vision, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Juego de pronunciacion en iPhone: el modelo alimenta la evaluacion de pronunciacion de Mouthful, comparando los fonemas reconocidos con los esperados; la model card indica que los veredictos de aprobado/suspenso fueron identicos en 1222 clips de prueba.
- Correccion de pronunciacion en apps de aprendizaje de coreano: al obtener una secuencia de fonemas por frame, la aplicacion puede localizar en que segmento de 20 ms el usuario se desvia del fonema objetivo.
- Transcripcion fonetica offline en dispositivo: al ejecutarse en local sin red, es adecuado para apps de privacidad o entornos sin conectividad.
- Evaluacion de calidad de audio o de locucion en pipelines moviles: el modelo permite detectar inserciones, omisiones o sustituciones de fonemas en grabaciones cortas de hasta 12 segundos.
- Prototipado de reconocimiento de voz en coreano en el ecosistema Apple: al estar en Core ML, se integra directamente en apps Swift sin dependencias de Python.
- Filtrado o validacion de grabaciones en un flujo de captura: con latencias de 22 a 101 ms en iPhone 17 (GPU), se puede dar retroalimentacion casi en tiempo real tras cada clip.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad frente al modelo PyTorch original y tiempos de ejecucion:

| Metrica | Valor |
|---|---|
| Coincidencia de token por frame frente a PyTorch | 99,9 % de frames |
| Veredictos de aprobado/suspenso identicos | 1222 clips de prueba |
| Latencia en iPhone 17 (GPU), audio de 2 s | ~22 ms |
| Latencia en iPhone 17 (GPU), audio de 4 s | ~42 ms |
| Latencia en iPhone 17 (GPU), audio de 6 s | ~54 ms |
| Latencia en iPhone 17 (GPU), audio de 8 s | ~75 ms |
| Latencia en iPhone 17 (GPU), audio de 12 s | ~101 ms |

## Requisitos de hardware

- Despliegue previsto en dispositivos Apple (iPhone) mediante Core ML; tamano del paquete compilado: 602 MB.
- Ejecucion recomendada en GPU con `MLComputeUnitsCPUAndGPU`; la model card advierte explicitamente de no usar el Neural Engine porque su aritmetica de media precision altera los logits aproximadamente 9 veces mas.
- Memoria necesaria: no disponible de forma explicita; el artefacto ocupa 602 MB en fp16.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el formato es exclusivamente Core ML.
- Latencia medida en iPhone 17 (GPU): 22 / 42 / 54 / 75 / 101 ms para 2 / 4 / 6 / 8 / 12 s de audio. No se proporciona throughput en otros dispositivos.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa:

| Modelo | Tipo | Formato | Licencia | Notas |
|---|---|---|---|---|
| mouthful/wav2vec2-large-lv60-korean-phone-coreml | Reconocedor de fonemas coreano (wav2vec2) | Core ML (fp16) | Apache 2.0 | Conversion para iPhone; 602 MB |
| mouthful/wav2vec2-large-lv60-korean-phone | Reconocedor de fonemas coreano (wav2vec2) | Pesos del modelo base (no detallado) | Apache 2.0 | Modelo original en PyTorch del que deriva |
| wav2vec2-large-lv60 (Meta) | Modelo auto-supervisado de audio | Pesos del modelo base (no detallado) | No disponible en la informacion proporcionada | Checkpoint base; requiere afinado para fonemas |

## Limitaciones y advertencias

- Es un artefacto de despliegue especifico: solo acepta duraciones de 2, 4, 6, 8 o 12 segundos y entradas de 16 kHz normalizadas; no es un modelo de proposito general.
- La salida es de fonemas en coreano, no texto ni traduccion; no sirve para transcripcion ortografica directa sin un paso adicional.
- El uso del Neural Engine degrada la precision (los logits cambian unas 9 veces mas); debe ejecutarse en GPU.
- La model card no documenta sesgos, tasa de alucinacion ni cobertura de acentos o variantes dialectales del coreano.
- No se detallan los datos de entrenamiento ni el proceso de afinado, lo que limita la evaluacion de riesgos y generalizacion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus condiciones deben verificarse en el repositorio original.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/mouthful/wav2vec2-large-lv60-korean-phone-coreml
- Modelo base: https://huggingface.co/mouthful/wav2vec2-large-lv60-korean-phone
