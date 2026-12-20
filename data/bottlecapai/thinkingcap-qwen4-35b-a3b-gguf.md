# bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF

## Resumen

ThinkingCap-Qwen4-35B-A3B-GGUF es la version cuantizada en formato GGUF del modelo ThinkingCap-Qwen4-35B-A3B, un finetune de Qwen4-35B-A3B (Qwen Team, 2026) desarrollado por BottleCap AI. El objetivo del modelo es reducir el coste de generacion en modelos con modo de razonamiento: segun la model card, recorta el numero de tokens de salida un 29 % de media manteniendo una precision media del 76,7 % frente al 77,9 % del modelo base (ambas medidas sobre la version bf16).

El modelo emplea una arquitectura MoE (mixture of experts) con 56.376.690.560 parametros totales segun los metadatos del Hub, y el sufijo A3B indica aproximadamente 3.000 millones de parametros activos por token. Es multimodal: el pipeline declarado es image-text-to-text, por lo que acepta imagenes y texto como entrada. La relevancia practica de esta publicacion es que ofrece 22 cuantizaciones GGUF distintas, desde IQ1_S (21,3 GB) hasta Q6_K_XL (52,2 GB), lo que permite ejecutar un modelo MoE de 56.000 millones de parametros totales en hardware de consumo o en servidores modestos mediante llama.cpp, Ollama o LM Studio.

La cuantizacion esta calibrada con la importance matrix que Unsloth publico para el modelo base, y los tipos por tensor replican los de los quants dinamicos de Unsloth para Qwen4-35B-A3B. El modelo se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), tag `qwen4_moe`; transformer multimodal image-text-to-text |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub) |
| Parametros activos | ~3.000 millones (indicado por el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 22 variantes GGUF: BF16, Q8_0, Q6_K_XL, Q6_K, Q5_K, Q4_K_M, IQ4_XS, IQ1_S y 15 tamanos adicionales con tipos por tensor de los quants dinamicos UD de Unsloth |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, build `0a06981`); el modelo base tambien esta en bf16, FP8, NVFP4, MLX 4-bit/8-bit y Basalt |
| Tamano de los ficheros | De 21,3 GB (IQ1_S) a 52,2 GB (Q6_K_XL); BF16 ocupa 112,8 GB en total y 70,1 GB solo el modelo de lenguaje |
| Cabezal MTP | Incluido (`blk.40`), version actualizada de Qwen del 2026-12-07, con tipo fijado por fichero (BF16 en BF16, Q8_0 en Q8_0, Q6_K en Q6_K, Q5_K en Q4_K_M e IQ4_XS) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B: un transformer con mezcla de expertos (`qwen4_moe`) de 56.376 millones de parametros totales y aproximadamente 3.000 millones activos por token. Al ser un MoE disperso, el coste computacional por token se aproxima al de un modelo denso de ~3B, mientras que la capacidad representacional corresponde a un modelo de 56B. El checkpoint incluye un cabezal MTP (multi-token prediction) que, segun la model card, mejora la velocidad de generacion; los ficheros GGUF lo conservan con un tipo de cuantizacion fijado explicitamente.

ThinkingCap es un finetune de BottleCap AI sobre el modelo base de Qwen. La model card de esta cuantizacion no detalla el dataset de entrenamiento, el numero de tokens vistos ni si se emplearon tecnicas de RLHF o DPO; esa informacion, si existe, estaria en la model card del modelo principal. La innovacion tecnica declarada es el ahorro de tokens de salida: un 29 % menos de media con una perdida de precision de 1,2 puntos porcentuales (76,7 % frente a 77,9 %). Las cuantizaciones por debajo de 8 bits usan redondeo calibrado ponderado por la importance matrix de Unsloth para el modelo base, con un texto de calibracion distinto al de evaluacion. BF16 y Q8_0 son conversiones directas sin calibracion.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Razonamiento con modo de pensamiento eficiente en tokens (tags `token-efficient` y `efficient-thinking`), orientado a reducir la longitud de las cadenas de razonamiento.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`).
- Ejecucion local via llama.cpp y runtimes compatibles (Ollama, LM Studio), con tag `endpoints_compatible`.
- Decodificacion especulativa mediante el cabezal MTP incluido en los ficheros GGUF.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: con las variantes IQ4_XS o Q4_K_M el modelo cabe en GPUs de 24 GB o en configuraciones con offload parcial a CPU, gracias a que solo ~3B parametros estan activos por token.
- Servidores de inferencia con llama.cpp: la variante Q8_0 (37,3 GB solo el modelo de lenguaje) permite servir el modelo en una unica GPU de 48 GB con calidad practicamente identica a bf16.
- Aplicaciones de razonamiento con presupuesto de tokens ajustado: el recorte del 29 % en tokens de salida reduce el coste por consulta y la latencia en tareas de pensamiento extendido, con una perdida de precision de 1,2 puntos porcentuales.
- Analisis de imagenes y documentos: el pipeline image-text-to-text permite tareas como descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados y respuesta a preguntas visuales.
- Asistentes conversacionales en entornos sin conexion: los tags `conversational` y `endpoints_compatible` indican que el modelo puede integrarse en endpoints compatibles con la API de chat y ejecutarse completamente en local.
- Evaluacion e investigacion de tecnicas de ahorro de tokens: el modelo sirve como referencia para estudiar el compromiso entre longitud de razonamiento y precision, comparando directamente con el modelo base Qwen4-35B-A3B.
- Prototipado en Apple Silicon: aunque esta publicacion es GGUF, el ecosistema del modelo incluye variantes MLX 4-bit y 8-bit para equipos con chip de Apple.

## Benchmarks y rendimiento

La model card solo reporta dos cifras agregadas, medidas sobre el modelo en bf16:

| Metrica | ThinkingCap | Qwen4-35B-A3B (base) |
|---|---|---|
| Tokens de salida | -29 % de media | referencia |
| Precision media | 76,7 % | 77,9 % |

No se han publicado resultados de benchmarks individuales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (tamano del fichero GGUF): IQ1_S 21,3 GB; Q4_K_M e IQ4_XS en el rango de 24-30 GB; Q6_K_XL 52,2 GB; Q8_0 60,0 GB en total (37,3 GB solo el modelo de lenguaje); BF16 112,8 GB en total (70,1 GB el modelo de lenguaje).
- GPU recomendadas: para Q8_0, una GPU de 48 GB (A6000, L40S) o superior; para BF16, H100 80 GB o A100 80 GB; para Q4_K_M/IQ4_XS, RTX 4090 (24 GB) con posible offload parcial.
- Cabe en GPU de consumo: si, en RTX 4090 o GPUs de 24 GB con las cuantizaciones de 4 bits o inferiores, y en configuraciones con offload a CPU para las variantes mayores.
- Opciones de despliegue: llama.cpp (build `0a06981`), Ollama, LM Studio y cualquier runtime compatible con GGUF; la model card no menciona vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles. La model card indica que el cabezal MTP mejora la velocidad de generacion, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-GGUF (este) | 56,4B totales, ~3B activos | no disponible | Apache 2.0 | GGUF (22 cuantizaciones) | Finetune con -29 % de tokens de salida y 76,7 % de precision media |
| Qwen4-35B-A3B (base) | 56,4B totales, ~3B activos | no disponible | no disponible | bf16 y GGUF (Unsloth) | Precision media 77,9 %; referencia de la comparativa |
| ThinkingCap-Qwen4-35B-A3B-FP8 / NVFP4 | 56,4B totales | no disponible | Apache 2.0 | FP8, NVFP4 | Mismo finetune en formatos para GPUs de datacenter |
| ThinkingCap-Qwen4-35B-A3B-MLX-4bit / 8bit | 56,4B totales | no disponible | Apache 2.0 | MLX | Mismo finetune para Apple Silicon |

No se dispone de datos de benchmarks ni de contexto para comparar con modelos de otros fabricantes de la misma categoria.

## Limitaciones y advertencias

- Perdida de precision frente al modelo base: 76,7 % frente a 77,9 % de media; el ahorro de tokens tiene un coste medible en exactitud.
- Las cuantizaciones por debajo de 8 bits introducen error adicional de cuantizacion; IQ1_S (21,3 GB) es la variante mas agresiva y previsiblemente la mas degradada, aunque la model card no publica evaluaciones por cuantizacion.
- Riesgo de alucinacion: no hay datos especificos en la informacion proporcionada; es una advertencia general aplicable a modelos generativos.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede garantizar el rendimiento en castellano sin evaluacion propia.
- Longitud de contexto: no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B, cuya licencia no aparece en los datos proporcionados.
- La calibracion de las cuantizaciones usa un texto distinto al de evaluacion, lo que reduce el riesgo de sobreajuste de la evaluacion, pero no lo elimina.
- El repo ocupa 965,1 GB en total por incluir las 22 variantes; descargar solo el fichero de la cuantizacion deseada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF
- Modelo principal (bf16): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Variante FP8: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8
- Variante NVFP4: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-NVFP4
- Variante RCO GGUF: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-RCO-GGUF
- Variante MLX 4-bit: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-MLX-8bit
- Variante Basalt: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-Basalt
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Quants dinamicos de Unsloth del modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Especificacion GGUF: https://github.com/ggml-org/ggml/blob/master/docs/gguf.md
- Web de BottleCap AI: https://www.bottlecapai.com/
