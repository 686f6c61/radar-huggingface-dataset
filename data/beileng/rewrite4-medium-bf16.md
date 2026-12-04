# beileng/rewrite4-medium-bf16

## Resumen

rewrite4-medium es un modelo de lenguaje especializado en la reescritura de novelas web en chino, desarrollado por el usuario beileng. Se trata de un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.8-27B, un transformer denso de 27.000 millones de parametros, orientado a una tarea muy concreta: reescribir texto de ficcion serializada en chino para eliminar el llamado "sabor a IA" (去 AI 味), preservando el estilo, el formato de la interfaz y las restricciones narrativas del original. Forma parte de la cuarta generacion de la familia rewrite, cuyo nombre hace referencia a un pipeline de puntuacion denominado JEV que guia la reescritura.

El modelo no es un asistente generalista: su proposito es recibir un texto de novela ya marcado con puntuaciones por frase (generadas por un modelo auxiliar, jevnovel3 0.8B) junto con un prompt de instrucciones muy especifico (`INSTRUCTION.txt`) y devolver una reescritura que respete el contenido original. Entre sus rasgos diferenciales declarados estan la especializacion en contenido NSFW, el mantenimiento de formatos de front-end y la consistencia multilingue, ademas de una cabeza de decodificacion especulativa MTP reentrenada para acelerar la inferencia.

La relevancia actual del modelo es acotada pero clara: cubre un nicho de escritura creativa local en chino con requisitos de calidad estilistica dificiles de satisfacer con modelos generalistas, e incluye un ecosistema de cuantizaciones (FP8, NVFP4, GGUF en varios niveles) pensado para que el modelo corra en GPUs de consumo desde 12 GB de VRAM. La licencia es Apache 2.0 y el modelo se distribuye en formato safetensors bajo la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5-text) con cabeza MTP de decodificacion especulativa |
| Parametros totales | 27.000 millones (heredados del modelo base Qwen3.8-27B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens segun la configuracion de servicio recomendada; longitud de entrenamiento no disponible |
| Tipos de cuantizacion | BF16, FP8 (W8A8), NVFP4, GGUF Q8_0, Q4_K_M, Q3_K_M, IQ4_XS, IQ3_XS |
| Idiomas soportados | Chino (zh); el autor menciona consistencia multilingue pero solo declara zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF para las variantes cuantizadas |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.8-27B, un transformer denso de 27.000 millones de parametros con arquitectura de la familia qwen3_5_text. Sobre esa base, el autor ha realizado un ajuste fino supervisado orientado a la tarea de reescritura de novelas web, guiado por un esquema de puntuacion JEV por frase. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO; esa informacion no esta disponible.

La innovacion tecnica mas destacable es la inclusion de una cabeza MTP (multi-token prediction) reentrenada para decodificacion especulativa, que se activa en vLLM mediante `--speculative-config '{"method":"qwen3_5_mtp","num_speculative_tokens":2}'`. El autor tambien publica un modelo borrador externo opcional (DFlash2) que solo mejora entre un 9 % y un 12 % la velocidad con concurrencia baja (c <= 4) y empeora con concurrencia alta, por lo que recomienda usar el MTP interno. El modelo es de razonamiento largo: genera cadenas de pensamiento (CoT) de entre 6.000 y 10.000 caracteres que citan repetidamente el texto original, segun las pruebas del autor.

## Capacidades

- Reescritura de ficcion en chino: transforma texto de novela web respetando trama, personajes y restricciones explicitas del prompt.
- Eliminacion de "sabor a IA": el objetivo declarado del ajuste es producir prosa con menos marcas estilisticas tipicas de modelos generativos.
- Especializacion en contenido NSFW: el autor declara capacidad reforzada en este dominio.
- Preservacion de formato de front-end: mantiene marcado y estructura del texto de entrada.
- Razonamiento en cadena larga: genera CoT extenso antes de la respuesta, separado por etiquetas think.
- Consistencia multilingue: declarada por el autor, aunque el unico idioma listado oficialmente es el chino.
- Decodificacion especulativa integrada (MTP) para acelerar la generacion.
- No se documentan capacidades de tool calling, uso de agentes, vision ni audio.

## Casos de uso

- Reescritura editorial de novelas web: el modelo recibe el texto marcado con puntuaciones JEV y el `INSTRUCTION.txt` y devuelve una version reescrita que conserva la trama; es su proposito principal y para el que fue entrenado.
- Publicacion serializada en plataformas chinas: permite procesar capitulos de 2.500 a 3.000 caracteres sin truncamiento configurando `max_tokens` a 10.240, alineado con la longitud de entrenamiento.
- Humanizacion de texto generado por IA: util para autores que producen borradores con modelos generalistas y necesitan una segunda pasada que reduzca patrones repetitivos y "voz de IA".
- Localizacion estilistica dentro del mismo idioma: adaptar el registro de un texto a las convenciones de una plataforma concreta manteniendo el contenido factual.
- Despliegue local en estaciones de trabajo: con la variante IQ4_XS (14,4 GB) funciona en GPUs de 16 GB, lo que permite flujos de escritura sin depender de servicios en la nube.
- Servicio de inferencia en produccion: la variante FP8 (30,4 GB) es la que el autor usa en linea, pensada para GPUs de 48 GB o 72 GB con vLLM y decodificacion especulativa.
- Investigacion sobre estilos de escritura: el pipeline JEV por frase permite estudiar como un modelo denso de 27B responde a senales de puntuacion granular en tareas creativas.

## Benchmarks y rendimiento

El autor no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Si presenta una ablation de parametros de muestreo medida con la metrica JEV sobre cuatro textos reales de alta dificultad (1.259 a 2.997 caracteres), con 72 generaciones controladas:

| Grupo de muestreo | Parametros | Tasa de truncado | JEV medio (menor es mejor; original 0,1662) | Proporcion >= 0,3 (original 21,1 %) |
|---|---|---|---|---|
| Linea base antigua | t=0,90, p=0,95, rp=1,05 | 0/12 | 0,0659 | 3,3 % |
| Sin penalizacion | t=0,90, p=0,95, rp=1,00 | 3/12 | 0,0860 | 6,1 % |
| Penalizacion ligera | t=0,85, p=0,90, k=20, rp=1,02 | 1/12 | 0,1033 | 9,2 % |
| Baja temperatura | t=0,80, p=0,85, k=20, rp=1,00 | 3/12 | 0,1304 | 15,0 % |
| Recomendado | t=0,85, p=0,90, k=20, rp=1,00 | 0/12 | 0,1010 | 8,7 % |

La configuracion recomendada es la unica con cero truncados y el mejor equilibrio declarado entre eliminacion de "sabor a IA" y estabilidad de personajes y restricciones. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- BF16 (pesos de 54,7 GB): requiere al menos 64 GB de VRAM o descarga por capas; no cabe en GPUs de consumo.
- FP8 W8A8 (30,4 GB): recomendado para GPUs de 48 GB o 72 GB (A100 80GB, H100, L40S); es la variante usada en produccion por el autor.
- NVFP4 (19,7 GB): exclusiva de GPUs Blackwell con vLLM.
- GGUF IQ4_XS (14,4 GB): la recomendacion del autor para la mayoria de usuarios; funciona en GPUs de 16 GB (RTX 4060 Ti 16GB, RTX 4080, RTX 4090 con margen).
- GGUF Q4_K_M (17,0 GB): para GPUs de 24 GB (RTX 3090, RTX 4090); con 16 GB el autor sugiere IQ4_XS.
- GGUF Q3_K_M (13,7 GB) e IQ3_XS (12,2 GB): opciones para 12-16 GB con mayor margen de contexto.
- GGUF Q8_0 (29,0 GB): para 32 GB o mas de VRAM o gran cantidad de memoria RAM.
- Despliegue: vLLM con `--max-model-len 16384 --max-num-seqs 32 --kv-cache-dtype fp8` y MTP `num_speculative_tokens=2`; llama.cpp u Ollama para las variantes GGUF.
- Rendimiento: el autor no publica throughput absoluto; solo indica que el borrador externo DFlash2 mejora un 9-12 % con concurrencia <= 4 y empeora con concurrencia 8 frente al MTP interno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-medium (este) | 27B denso | 16.384 (config. recomendada) | Reescritura de novela web en chino, NSFW | Apache 2.0 | Hugging Face, varias cuantizaciones |
| Qwen3.8-27B (base) | 27B denso | no disponible en la informacion | Proposito general, multilingue | no disponible en la informacion | Hugging Face |
| rewrite3 (generacion anterior del mismo autor) | no disponible | no disponible | Reescritura de novela web | no disponible en la informacion | Hugging Face |
| Modelos generalistas de ~27B-30B | ~27-30B | variable | Proposito general | variable | Hugging Face |

La comparacion cuantitativa con alternativas no esta disponible: el autor no publica resultados frente a otros modelos en benchmarks estandar, y la evaluacion se limita a la metrica propietaria JEV.

## Limitaciones y advertencias

- Modelo de nicho: solo declarado para chino y para reescritura de ficcion; su rendimiento en otras tareas o idiomas no esta documentado.
- Dependencia estricta del prompt: el autor advierte que usar el `INSTRUCTION.txt` de rewrite3 o prescindir de el degrada notablemente la eliminacion del "sabor a IA".
- Sensibilidad a `repetition_penalty`: incluso valores de 1,02 provocan perdida de palabras, sustituciones extranas y confusion de pronombres y sujetos; debe mantenerse en 1,0.
- Riesgo de alucinacion y de "reescritura agresiva": en la ablation, configuraciones con penalizacion alta muestran perdida de contenido y alteracion de hechos; conviene validar la fidelidad al original.
- Contenido NSFW: el modelo esta disenado para generarlo; requiere controles de acceso y moderacion en cualquier despliegue expuesto.
- Cadena de pensamiento larga: CoT de 6.000 a 10.000 caracteres incrementa el coste por peticion y exige `max_tokens` alto (10.240) para evitar truncados en textos de 2.500-3.000 caracteres.
- Restriccion de backend: con MTP en vLLM no se admite `min_p` (error 400); hay que usar `top_k` y `top_p`.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara el modelo como herramienta de investigacion y prohibe usos ilegales o contrarios a la normativa.
- Sin adopcion verificable: 0 descargas y 0 "likes" en el momento de la consulta; no hay evaluacion independiente de calidad.

## Enlaces

- Hugging Face (BF16): https://huggingface.co/beileng/rewrite4-medium-bf16
- FP8: https://huggingface.co/beileng/rewrite4-medium-fp8
- NVFP4: https://huggingface.co/beileng/rewrite4-medium-nvfp4
- GGUF Q8_0: https://huggingface.co/beileng/rewrite4-medium-q8_0
- GGUF IQ4_XS: https://huggingface.co/beileng/rewrite4-medium-iq4xs
- GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-medium-q4km
- GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-medium-q3km
- GGUF IQ3_XS: https://huggingface.co/beileng/rewrite4-medium-iq3xs
- Borrador DFlash2: https://huggingface.co/beileng/rewrite4-medium-dflash2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
