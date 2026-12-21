# MalyVitalosnik/ThinkingCap-Qwen4-35B-A3B-exl3

## Resumen

ThinkingCap-Qwen4-35B-A3B-exl3 es una conversion cuantizada en formato EXL3 (ExLlamaV3) del modelo ThinkingCap-Qwen4-35B-A3B de BottleCap, un modelo de mezcla de expertos (MoE) de 35 mil millones de parametros totales con aproximadamente 3 mil millones activos por token. El autor de la conversion, MalyVitalosnik, publica cinco tamanos de cuantizacion (2.1, 2.3, 4.35, 6.0 y 8.0 bits por peso) en un unico repositorio, cada uno en su propia carpeta autocontenida.

El modelo base esta orientado a generacion de texto con capacidades de razonamiento y vision (la conversion incluye los pesos del proyector visual y una tabla de n-gramas para decodificacion especulativa). La relevancia practica de esta publicacion es que permite ejecutar un MoE de 35B en GPUs de consumo: la variante de 2.1 bpw ocupa 22,73 GB de pesos y esta pensada para tarjetas de 12 GB con contexto de 32K, mientras que la de 4.35 bpw ocupa 32,55 GB y soporta 256K de contexto en dos GPUs de 32 GB.

La licencia es Apache 2.0 y el formato de pesos es safetensors con cuantizacion EXL3, compatible con ExLlamaV3 1.7.2 o superior, TabbyAPI y una extension personalizada de vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen4`, clase `Qwen4ExpForConditionalGeneration`) |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | ~3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | 32K en 2.1 bpw; 256K en 2.3, 4.35, 6.0 y 8.0 bpw (2.3 bpw pendiente de confirmar) |
| Tipos de cuantizacion | EXL3 a 2.08, 2.3, 4.35, 5.989 y 8.0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3), con tabla de n-gramas en RAM del sistema (`ngram_embedding.safetensors` o `ngram_bf16.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de tipo Qwen4, con 35B de parametros totales y aproximadamente 3B activos por token. La conversion EXL3 preserva los pesos del proyector de vision, lo que indica que el modelo base es multimodal (entrada de texto e imagen). El repositorio incluye ademas una tabla de n-gramas para decodificacion especulativa, que se carga en RAM del sistema (unos 10 GiB para la tabla de 4 bits en las variantes de 2.1 a 4.35 bpw; 41 GB en la variante de 8.0 bpw).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO al modelo base. La conversion EXL3 en si no reentrena el modelo: solo comprime los pesos, y el autor reporta metricas de fidelidad (divergencia KL frente al modelo BF16 original) para cada tamano.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) segun el nombre y el uso de `xhigh` en los benchmarks del autor.
- Comprension de imagenes: los pesos de vision estan incluidos en todas las conversiones, y el autor evalua con RealWorldQA (765 imagenes).
- Razonamiento cientifico y de conocimiento experto: evaluado con GPQA Diamond (198 preguntas, dos semillas).
- Capacidades multilingues: no disponible (no se listan idiomas en la model card).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Ejecucion local en GPU de consumo: la variante de 2.1 bpw (22,73 GB de pesos) permite ejecutar un MoE de 35B en una tarjeta de 12 GB con contexto de 32K, util para prototipado y pruebas de razonamiento en estacion de trabajo sin servidor dedicado.
- Analisis de imagenes con contexto largo: la variante de 4.35 bpw soporta 256K de contexto y conserva el proyector visual, adecuada para tareas de VQA sobre documentos o capturas extensas donde el modelo debe razonar sobre varias imagenes en una misma conversacion.
- Evaluacion de cuantizaciones: el repositorio publica metricas de fidelidad (KL frente a BF16) y de precision (GPQA Diamond, RealWorldQA) por tamano, lo que permite elegir el punto de equilibrio entre VRAM y calidad sin reentrenar.
- Servicio de inferencia con TabbyAPI o vLLM: las variantes de 4.35 y 6.0 bpw estan probadas en configuraciones de dos GPUs de 32 GB con cache FP8 y contexto de 262.144 tokens, aptas para servir un endpoint de generacion con ventana muy larga.
- Razonamiento cientifico asistido: la variante de 6.0 bpw obtuvo el mejor GPQA Diamond del conjunto (85,61%), por lo que es la opcion recomendada cuando la prioridad es precision en preguntas de nivel experto y se dispone de 39,44 GB de pesos.
- Reproduccion de predicciones del modelo original: la variante de 8.0 bpw (80,13 GB de pesos, tabla BF16 de 41 GB en RAM) esta pensada para quien necesita acercarse a las predicciones del BF16 original, no para uso diario.

## Benchmarks y rendimiento

El autor publica resultados locales de GPQA Diamond (198 preguntas, dos semillas) y RealWorldQA (765 imagenes, una semilla) a `xhigh`, junto con divergencia KL frente a BF16 en dos muestras de 32 explicaciones humanas de GPQA (5.641 y 5.997 posiciones puntuadas, en nats por token).

| Build | Pesos (GB) | GPQA Diamond | RealWorldQA | KL A | KL B |
|---|---:|---:|---:|---:|---:|
| EXL3 2.1 | 22,73 | 77,02% | 80,92% | n/a | n/a |
| EXL3 4.35 | 32,55 | 82,83% | 83,92% | 0,05136 | 0,04742 |
| EXL3 6.0 | 39,44 | 85,61% | 83,01% | 0,03596 | 0,03069 |
| EXL3 8.0 | 80,13 | 83,84% | 83,53% | 0,02062 | 0,01804 |
| GGUF IQ4_XS | 32,94 | 82,58% | 83,14% | 0,07152 | 0,06253 |
| GGUF Q4_K_M | 36,08 | 86,36% | 83,53% | 0,05292 | 0,04748 |
| GGUF Q6_K | 52,21 | 83,59% | 84,84% | 0,03983 | 0,03729 |
| GGUF Q8_0 | 60,89 | 85,10% | 82,22% | 0,03011 | 0,02518 |

Notas del autor: Q4_K_M lidero GPQA con 342 respuestas correctas y Q6_K lidero RealWorldQA con 649. La variante EXL3 4.35 bpw tuvo un KL un 28,2% menor que IQ4_XS en la muestra A y un 24,2% menor en la B, y su KL fue cercana a Q4_K_M en ambas muestras (el intervalo pareado en B incluye cero). Los resultados de 2.3 bpw no pudieron verificarse contra los ficheros publicados del decoder.

## Requisitos de hardware

- VRAM estimada para inferencia (segun el autor): 12 GB para 2.1 bpw (contexto 32K, cache de 8 bits, ~0,5 GB de VRAM libre); 16 GB objetivo para 2.3 bpw (contexto 256K pendiente de confirmar); dos GPUs de 32 GB probadas para 4.35, 6.0 y 8.0 bpw.
- GPUs recomendadas: el autor probo 6.0 bpw con vLLM y la extension `exl3_vllm` sobre dos Radeon AI PRO R9700 con tensor parallelism, cache FP8 y contexto de 262.144 tokens; 8.0 bpw se probo en la misma configuracion de dos R9700. No se indica compatibilidad verificada con A100, H100 ni RTX 4090.
- GPU de consumo: la variante de 2.1 bpw cabe en tarjetas de 12 GB; el ajuste de 4.35 bpw en una sola tarjeta de 24 GB no esta verificado por el autor.
- Opciones de despliegue: ExLlamaV3 1.7.2 o superior (obligatorio para 2.1, 2.3 y 4.35 bpw), builds compatibles de TabbyAPI, vLLM con extension `exl3_vllm` (6.0 bpw), y un fork de ExLlamaV3 1.6.2 para 8.0 bpw. Para 8.0 bpw el autor advierte de comprobar el soporte de `Qwen4ExpForConditionalGeneration`, EXL3 y la tabla BF16 en CPU antes de descargar.
- RAM del sistema: unos 10 GiB para la tabla de n-gramas de 4 bits en las variantes de 2.1 a 4.35 bpw, mas margen para el runtime; 41 GB para la tabla BF16 de 8.0 bpw.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA Diamond | RealWorldQA | Licencia | Formato |
|---|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B EXL3 4.35 | 35B totales / ~3B activos | 256K | 82,83% | 83,92% | Apache 2.0 | EXL3 (safetensors) |
| ThinkingCap-Qwen4-35B-A3B GGUF Q4_K_M | 35B totales / ~3B activos | no disponible | 86,36% | 83,53% | Apache 2.0 | GGUF |
| ThinkingCap-Qwen4-35B-A3B GGUF IQ4_XS | 35B totales / ~3B activos | no disponible | 82,58% | 83,14% | Apache 2.0 | GGUF |
| ThinkingCap-Qwen4-35B-A3B EXL3 6.0 | 35B totales / ~3B activos | 256K | 85,61% | 83,01% | Apache 2.0 | EXL3 (safetensors) |

La comparativa se limita a las cuantizaciones del mismo modelo base publicadas por el autor. No se dispone de datos de modelos alternativos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La variante de 2.1 bpw tiene un contexto efectivo de 32K y el autor advierte de que las respuestas largas pueden agotarlo; su GPQA Diamond (77,02%) es el mas bajo del conjunto.
- El limite de contexto de 2.3 bpw (256K objetivo) no esta confirmado para los ficheros actuales, y sus puntuaciones de benchmark no pudieron verificarse.
- El ajuste de 4.35 bpw en una sola GPU de 24 GB no esta verificado; las configuraciones de 4.35, 6.0 y 8.0 bpw se probaron en dos GPUs de 32 GB.
- La variante de 8.0 bpw no mostro una ganancia clara de precision frente a 4.35 bpw y el autor desaconseja su uso diario; ademas requiere un fork especifico de ExLlamaV3 1.6.2 y 41 GB de RAM para la tabla BF16.
- Las puntuaciones de respuesta dependen del muestreo y del runtime, segun el propio autor; los benchmarks se ejecutaron con un numero limitado de semillas (dos en GPQA, una en RealWorldQA).
- No hay informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo cuantizado en produccion.
- Riesgo de compatibilidad: las variantes requieren versiones concretas de ExLlamaV3 o extensiones personalizadas de vLLM, lo que limita su portabilidad frente a GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MalyVitalosnik/ThinkingCap-Qwen4-35B-A3B-exl3
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- GGUF del modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF/tree/1bb8fafba00efaa3f359f4737611066bde334f61
- Indice de tamanos (meta.yaml): https://huggingface.co/MalyVitalosnik/ThinkingCap-Qwen4-35B-A3B-exl3/blob/main/meta.yaml
- Carpeta 4.35 bpw: https://huggingface.co/MalyVitalosnik/ThinkingCap-Qwen4-35B-A3B-exl3/tree/main/4.35bpw
- Carpeta 2.1 bpw: https://huggingface.co/MalyVitalosnik/ThinkingCap-Qwen4-35B-A3B-exl3/tree/main/2.1bpw
- Carpeta 2.3 bpw: https://huggingface.co/MalyVitalosnik/ThinkingCap-Qwen4-35B-A3B-exl3/tree/main/2.3bpw
- Carpeta 6.0 bpw: https://huggingface.co/MalyVitalosnik/ThinkingCap-Qwen4-35B-A3B-exl3/tree/main/6.0bpw
- Carpeta 8.0 bpw: https://huggingface.co/MalyVitalosnik/ThinkingCap-Qwen4-35B-A3B-exl3/tree/main/8.0bpw
