# MrSparkyllm/Qwen4-35B-A3B-band-GGUF

## Resumen

Qwen4-35B-A3B-band-GGUF es una cuantizacion extrema en formato GGUF de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos, publicado por el usuario MrSparkyllm. La particularidad de esta variante "band" es que los expertos enrutados de las capas 0 a 39 se recodifican a 1,5 o 2 bits, mientras que el resto de pesos se mantiene a 8 bits, lo que reduce el consumo de memoria hasta 13,6 GB en el caso de 2 bits con 32k tokens de contexto. El objetivo es ejecutar un MoE de 35B en Macs con Apple Silicon dentro de los limites de memoria unificada de macOS.

No es un modelo nuevo, sino una redistribucion cuantizada del checkpoint base de Qwen con licencia Apache 2.0. Su relevancia es practica: demuestra un metodo de compresion selectiva de expertos que permite inferencia local en equipos de consumo a costa de una perdida de calidad acotada (HumanEval de 153/164 frente a 151/164 en la variante de 1,5 bits segun el autor). Requiere un fork parcheado de llama.cpp (band-moe, carpeta mac); llama.cpp estandar, LM Studio, Ollama y MLX no pueden leer estos archivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) segun modelo base Qwen4-35B-A3B; cuantizacion selectiva de expertos por capas |
| Parametros totales | 35B (segun el identificador del modelo base; recuento no verificado en la informacion disponible) |
| Parametros activos | 3B por token (segun el identificador del modelo base; no verificado) |
| Longitud de contexto | Hasta 128k tokens evaluados en el modelo base; en la variante GGUF se miden 8k, 32k y 128k en las tablas de memoria |
| Tipos de cuantizacion | Expertos a 1,5 bits o 2 bits (re-codificados desde los pesos de 16 bits); resto de pesos de 8 bits; tabla de palabras (embeddings) de 4,5 bits del archivo UD-IQ2_XXS de unsloth |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (split en dos archivos por variante) mas un helper GGUF en bf16 |

## Arquitectura y entrenamiento

La arquitectura base es la de Qwen4-35B-A3B, un MoE de 35B con 3B activos por token y contexto nativo de hasta 128k. Esta ficha se centra en la cuantizacion. Los expertos enrutados de las capas 0 a 39 se han re-codificado a 1,5 o 2 bits usando codigo de ExLlamaV3, mientras que todos los demas pesos provienen del archivo Q8_0 de unsloth, sin la cabeza de decodificacion especulativa original. La tabla de palabras se toma sin cambios del archivo UD-IQ2_XXS de unsloth (segundo fragmento). Las dos variantes de expertos ocupan 6,04 GB (1,5 bits) y 8,06 GB (2 bits) dentro de archivos de 9,13 GB y 11,15 GB respectivamente.

Se incluye un helper de "guess-ahead" (decodificacion especulativa) en bf16 de 0,80 GB, derivado de un fine-tune de incoai sobre RadixArk, segun el autor. No se aportan detalles sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, uso de RLHF o DPO).

## Capacidades

- Generacion de texto conversacional (pipeline text-generation; etiqueta conversational).
- Razonamiento y resolucion de problemas logicos y matematicos, segun el autor del modelo base.
- Generacion de codigo: el autor publica resultados de HumanEval (164 problemas) con modo pensamiento desactivado y decodificacion greedy.
- Modo de pensamiento (thinking) del modelo base, desactivado en los benchmarks reportados; no se detalla el manejo de las etiquetas think.
- Decodificacion especulativa opcional mediante el helper de guess-ahead (acelera la escritura de codigo hasta 214 tokens/s a 1,5 bits).
- Capacidades multilingues: no disponible; la model card no las documenta.
- Vision y audio: no disponibles.
- Tool calling y agentes: no documentados en la informacion proporcionada.

## Casos de uso

- Escritura de codigo local en MacBook: con el helper de guess-ahead la variante de 2 bits genera hasta 198 tokens/s en codigo, lo que permite iterar sobre funciones y tests en un flujo de edicion asistida sin salir del portatil.
- Prototipado de asistentes conversacionales largos: con 32k tokens de contexto el modelo ocupa 13,6 GB (2 bits), suficiente para mantener conversaciones multi-turno extensas en Macs de 24 GB o mas.
- Analisis de documentos extensos: con 128k tokens de contexto la variante de 1,5 bits requiere unos 13,1 GB, por lo que cabria en equipos de 24 GB para resumir o extraer informacion de contratos, manuales o informes.
- Inferencia offline y privada: el formato GGUF mas el servidor local mac/server.sh permite ejecutar el modelo sin conexion externa, util en entornos con restricciones de privacidad.
- Evaluacion de tecnicas de cuantizacion: es un caso de estudio sobre compresion selectiva de expertos MoE (1,5-2 bits) con impacto medido en HumanEval, util para investigadores que comparan esquemas de cuantizacion extrema.
- Tests de portabilidad en Apple Silicon: el fork band-moe necesita validacion en distintas configuraciones de Mac; los usuarios pueden contribuir reportes de rendimiento y estabilidad con este modelo.
- Generacion de texto general a baja latencia: con 88-89 tokens/s de escritura sin guess-ahead incluso en modo caliente (54-65 tokens/s), es viable para respuestas cortas en aplicaciones internas.

## Benchmarks y rendimiento

Resultados reportados por el autor en un MacBook Pro M5 Max (GPU de 40 nucleos, 48 GB). Son ejecuciones unicas: 24 prompts de hasta 500 tokens, tras unos minutos de descanso y con ventiladores al maximo.

| Metrica | 1,5 bits | 2 bits |
|---|---|---|
| Escritura, tokens/s | 89 | 88 |
| Escritura con guess-ahead: codigo / prosa / mixto (tokens/s) | 214 / 92 / 136 | 198 / 91 / 135 |
| Lectura de prompt de 4.000 tokens (tokens/s) | 1.450 | 1.350 |
| HumanEval, 164 problemas, thinking off, greedy, guess-ahead on | 151/164 | 153/164 |
| Subset de 40 problemas, guess-ahead on / off | 37 / 36 | 39 / 39 |

El autor advierte de que un MacBook caliente es mucho mas lento: tras horas de trabajo continuo cayeron a 65 tokens/s (1,5 bits) y 54 tokens/s (2 bits) sin guess-ahead, recuperandose tras unos minutos de descanso. No se publican MMLU, GSM8K ú otros benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria necesaria (medida en Mac con 48 GB; equipos menores no probados):

| Memoria (GB) para conversacion de hasta | 8k tokens | 32k tokens | 128k tokens |
|---|---|---|---|
| 1,5 bits, sin guess-ahead | 10,0 | 10,6 | 13,1 |
| 1,5 bits | 10,9 | 11,5 | 14,1 |
| 2 bits, sin guess-ahead | 12,0 | 12,6 | 15,2 |
| 2 bits | 12,9 | 13,6 | 16,1 |

- Descarga total: 23,5 GB (2 bits) o 21,5 GB (1,5 bits), contando pesos, segundo fragmento y helper.
- Recomendacion del autor: 24 GB o mas, 2 bits; 16 GB solo con 1,5 bits y cerrando otros programas, arrancando con `GUESS=off CONTEXT=8192 ./mac/server.sh model-mac`. Con 48 GB o mas, un GGUF de 4 bits normal tambien es una opcion.
- GPU recomendadas: Apple Silicon (M5 Max probado); no se especifican GPUs NVIDIA/AMD para esta variante GGUF.
- Cabe en GPU de consumo: si, en Macs de 24 GB de memoria unificada (2 bits) y potencialmente en 16 GB (1,5 bits, muy ajustado).
- Opciones de despliegue: exclusivamente el fork parcheado de llama.cpp de Mrsparky-lab (carpeta mac) con `mac/install.sh`, `mac/server.sh` y `mac/chat.py`. No compatible con llama.cpp estandar, LM Studio, Ollama ni MLX.
- Latencia y throughput: segun las cifras del apartado de benchmarks (89 tokens/s de escritura, 1.450 tokens/s de lectura de prompt en 1,5 bits).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Acceso |
|---|---|---|---|---|---|
| MrSparkyllm/Qwen4-35B-A3B-band-GGUF (este) | 35B totales / 3B activos (segun base) | hasta 128k | HumanEval 153/164 (2 bits), 88-89 tokens/s en M5 Max | Apache 2.0 | Fork de llama.cpp macOS |
| MrSparkyllm/Qwen4-35B-A3B-band | 35B totales / 3B activos (segun base) | no disponible | No especificado en la informacion disponible; el autor remite a este para resultados de calidad | Apache 2.0 | Entorno NVIDIA/EXL3 |
| unsloth/Qwen4-35B-A3B-GGUF (Q8_0, UD-IQ2_XXS) | 35B totales / 3B activos (segun base) | no disponible | No disponible | Apache 2.0 | llama.cpp estandar |
| incoai/Qwen4-35B-A3B-DFlash2 | 35B totales / 3B activos (segun base) | no disponible | Helper de decodificacion especulativa; no disponible como modelo completo | no disponible | no disponible |

## Limitaciones y advertencias

- Solo compatible con el fork parcheado band-moe (carpeta mac): llama.cpp estandar, LM Studio, Ollama y MLX no pueden leer los GGUF.
- Es un proyecto amateur: el autor indica que el trabajo se realiza con asistencia de Claude y que solo dispone de un Mac para pruebas; las Macs menores de 48 GB estan sin validar.
- Perdida de calidad en 1,5 bits: el autor recomienda 2 bits si cabe; las mediciones de HumanEval muestran 151/164 (1,5 bits) frente a 153/164 (2 bits).
- Riesgo de alucinacion: no se aporta evaluacion de alucinacion ni datos de sesgos del modelo base.
- Idiomas y detalles de entrenamiento no documentados en la model card.
- Requiere macOS y memoria unificada; en 16 GB el sistema solo cede dos tercios o tres cuartos de la memoria a la GPU, por lo que el ajuste es muy estrecho.
- Las cifras de rendimiento son ejecuciones unicas y dependen del estado termico: el propio autor documenta caidas fino a 54-65 tokens/s con el equipo caliente.
- Licencia Apache 2.0 permite uso comercial, pero el archivo LICENSE corresponde a Qwen y se modifican los pesos del modelo base; conviene verificar los terminos del modelo base antes de despliegues comerciales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MrSparkyllm/Qwen4-35B-A3B-band-GGUF
- Variante "band" para otros entornos (con resultados del modelo): https://huggingface.co/MrSparkyllm/Qwen4-35B-A3B-band
- Modelo base: Qwen/Qwen4-35B-A3B
- Fork de llama.cpp: https://github.com/Mrsparky-lab/band-moe
- Instrucciones para Mac: https://github.com/Mrsparky-lab/band-moe/blob/main/mac/README.md
- Guia de contribucion: https://github.com/Mrsparky-lab/band-moe/blob/main/CONTRIBUTING.md
- GGUF de unsloth (Q8_0 y UD-IQ2_XXS): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Helper de decodificacion especulativa (incoai): https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Helper original (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
