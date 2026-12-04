# beileng/rewrite4-medium-iq3xs

## Resumen

rewrite4-medium es un modelo de lenguaje especializado en la reescritura de novelas web chinas, desarrollado por el usuario beileng y publicado en Hugging Face. Se trata de un fine-tuning del modelo base Qwen/Qwen3.8-27B, un transformer denso de 27.000 millones de parametros, orientado especificamente a la tarea de "novel rewrite": tomar un texto original de ficcion web, puntuarlo con un modelo auxiliar de evaluacion (jevnovel3 0.8B) y reescribirlo mejorando su calidad literaria mientras se preserva el formato, la voz de los personajes y la coherencia de la trama.

La version documentada aqui es la cuantizacion GGUF IQ3_XS, un archivo de 12,2 GB (11,4 GiB) pensado para GPUs de consumo con 12 GB de VRAM. El modelo forma parte de la familia Rewrite4, que incluye variantes en BF16, FP8, NVFP4 y varias cuantizaciones GGUF (Q8_0, IQ4_XS, Q4_K_M, Q3_K_M, IQ3_XS), ademas de un modelo borrador opcional para decodificacion especulativa.

Su relevancia radica en que aborda un nicho muy concreto (reescritura de ficcion en chino con control de calidad medible mediante la metrica JEV) y en que incorpora innovaciones tecnicas poco habituales en fine-tunes de este tamano, como un modulo MTP (multi-token prediction) reentrenado para decodificacion especulativa y un conjunto de parametros de muestreo validados mediante ablacion controlada. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (fine-tuning de Qwen/Qwen3.8-27B) con modulo MTP para decodificacion especulativa |
| Parametros totales | 27.000 millones (modelo base); el archivo GGUF IQ3_XS ocupa 12,2 GB |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens en el ejemplo de despliegue con llama-server; longitud de entrenamiento de 10.240 tokens para la salida |
| Tipos de cuantizacion | GGUF: Q8_0, IQ4_XS, Q4_K_M, Q3_K_M, IQ3_XS; ademas BF16, FP8 (W8A8) y NVFP4 |
| Idiomas soportados | Chino (zh); el autor menciona "consistencia multilingue" como capacidad reforzada, pero el tag de idioma oficial es solo zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); otras variantes en BF16, FP8 y NVFP4 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del transformer denso Qwen3.8-27B. La innovacion arquitectonica mas destacable es la incorporacion de un modulo MTP (multi-token prediction) reentrenado, que actua como mecanismo de decodificacion especulativa interna: el modelo predice varios tokens por paso y los valida, acelerando la generacion. El autor indica que este MTP interno con k=2 es suficiente para la mayoria de despliegues, y que el modelo borrador externo DFlash2 solo aporta mejoras marginales (9-12 % mas rapido con concurrencia c<=4, y mas lento con c=8).

El entrenamiento se basa en el dataset v15, derivado del v14, descrito por el autor como un conjunto orientado a la reescritura de novelas web chinas con enfasis en la preservacion de formato, la coherencia de personajes y la eliminacion de "sabor a IA" en el texto generado. No se especifican en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo opera en modo de cadena de pensamiento (CoT) largo, con salidas de razonamiento que alcanzan los 6.000-10.000 caracteres antes del texto reescrito final, delimitadas por etiquetas think.

El flujo de inferencia previsto es: un modelo auxiliar (jevnovel3 0.8B) puntua el texto original frase a frase y lo marca con etiquetas de puntuacion; despues se concatena el archivo INSTRUCTION.txt del repositorio con el texto marcado y se envia al modelo, que devuelve primero el razonamiento de reescritura y luego el texto final.

## Capacidades

- Reescritura de ficcion en chino: transformacion de texto de novelas web preservando trama, personajes y formato.
- Generacion de texto con cadena de pensamiento larga (CoT de 6.000-10.000 caracteres) antes de la salida final.
- Capacidad NSFW especializada, segun declara el autor, orientada a contenido adulto dentro de la ficcion.
- Preservacion de formato front-end (etiquetas, estructura y marcado del texto original).
- Consistencia multilingue declarada por el autor, aunque el idioma oficial del modelo es solo chino.
- Decodificacion especulativa integrada mediante MTP con k=2.
- No se documenta soporte de tool calling, function calling ni capacidades de agente multi-paso.
- No se documenta vision, audio ni otras modalidades.

## Casos de uso

- Reescritura editorial de novelas web: el modelo toma capitulos puntuados por el evaluador jevnovel3 y produce versiones mejoradas con menos "sabor a IA", manteniendo la voz del autor y los personajes. Es su caso de uso central y el unico para el que fue entrenado.
- Mejora de prosa en pipelines de publicacion: integrado en un flujo por lotes, puede procesar capitulos de 2.500-3.000 caracteres (limite practico con max_tokens=10.240) y devolver texto listo para revision humana.
- Control de calidad literaria automatizado: combinado con el modelo de puntuacion JEV, permite medir la mejora objetiva de un texto antes y despues de la reescritura, con metricas de truncamiento y distribucion de puntuaciones.
- Localizacion y adaptacion de ficcion: aunque el idioma principal es el chino, el autor declara consistencia multilingue, lo que permitiria experimentar con textos en otros idiomas dentro de un flujo controlado.
- Despliegue local en estaciones de trabajo con GPU de consumo: la version IQ3_XS (12,2 GB) permite ejecutar el modelo en GPUs de 12 GB, lo que facilita prototipado y uso personal sin infraestructura en la nube.
- Investigacion sobre reescritura controlada: el modelo sirve como banco de pruebas para estudiar como afectan los parametros de muestreo (temperatura, top_p, top_k, repetition_penalty) a la fidelidad y calidad de la reescritura, con datos de ablacion publicados por el autor.
- Servicio de reescritura en produccion con FP8: la variante FP8 (30,4 GB) es la recomendada por el autor para despliegue en linea en GPUs de 48-72 GB, con el mismo MTP k=2.

## Benchmarks y rendimiento

El autor no publica benchmarks convencionales (MMLU, HumanEval, GSM8K, etc.). En su lugar, presenta una ablacion de parametros de muestreo sobre 4 textos reales de alta dificultad (1.259-2.997 caracteres), con 6 configuraciones x 3 repeticiones = 72 muestras, medida con la metrica JEV (menor es mejor) y tasa de truncamiento:

| Grupo de muestreo | Parametros | Truncamiento | JEV medio | Proporcion >=0.3 | Conclusion |
|---|---|---|---|---|---|
| Baseline antiguo | t=0.90, p=0.95, rp=1.05 | 0/12 | 0.0659 | 3,3 % | Cambio de palabras forzado, perdida de caracteres, alucinaciones |
| Solo sin penalizacion | t=0.90, p=0.95, rp=1.00 | 3/12 | 0.0860 | 6,1 % | Aun con verbos ausentes y repeticiones |
| Penalizacion ligera | t=0.85, p=0.90, k=20, rp=1.02 | 1/12 | 0.1033 | 9,2 % | Incluso 1.02 provoca perdida de caracteres |
| Baja temperatura conservadora | t=0.80, p=0.85, k=20, rp=1.00 | 3/12 | 0.1304 | 15,0 % | Mas estable pero con copia literal y CoT largo |
| Recomendado por defecto | t=0.85, p=0.90, k=20, rp=1.00 | 0/12 | 0.1010 | 8,7 % | Optimo: 0 truncamientos, buena eliminacion de sabor a IA |
| Texto original (referencia) | - | - | 0.1662 | 21,1 % | Punto de partida sin reescribir |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: IQ3_XS requiere aproximadamente 12 GB de VRAM (el autor indica que "una GPU de 12 GB puede intentarlo"); IQ4_XS necesita 16 GB; Q4_K_M, 24 GB; Q8_0 y FP8, 32-48 GB; BF16, 54,7 GB de pesos.
- GPUs recomendadas: RTX 4090 (24 GB) para IQ4_XS/Q4_K_M; GPUs de 12 GB (RTX 3060 12 GB, RTX 4070) para IQ3_XS; A100/H100 o GPUs de 48-72 GB para FP8 en produccion.
- Cabe en GPU de consumo: si, la version IQ3_XS en GPUs de 12 GB y la IQ4_XS en GPUs de 16 GB.
- Opciones de despliegue: llama.cpp/llama-server (formato GGUF, con `--spec-type draft-mtp --draft-max 2`), vLLM (FP8/NVFP4, con MTP k=2; limitacion: no soporta `min_p` con MTP activo, devuelve error 400).
- Latencia y throughput: no disponibles de forma absoluta; el autor reporta que el modelo borrador externo DFlash2 solo mejora un 9-12 % la velocidad con concurrencia c<=4 y empeora con c=8 respecto al MTP interno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-medium (IQ3_XS) | 27B denso | 16.384 tokens (ejemplo) | Reescritura de novelas web chinas | Apache 2.0 | Hugging Face, GGUF |
| Qwen3.8-27B (base) | 27B denso | No disponible | Proposito general | No disponible en la informacion | Hugging Face |
| rewrite4-medium BF16 | 27B denso | No disponible | Referencia de calidad del mismo fine-tuning | Apache 2.0 | Hugging Face, 54,7 GB |
| rewrite4-medium FP8 | 27B denso | No disponible | Produccion en linea, misma tarea | Apache 2.0 | Hugging Face, 30,4 GB |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de rewrite4-medium con modelos de la misma categoria (por ejemplo, otros fine-tunes de Qwen para escritura creativa). La comparativa se limita a las variantes del propio modelo y su base.

## Limitaciones y advertencias

- Modelo de nicho: entrenado exclusivamente para reescritura de novelas web chinas; su rendimiento en tareas generales (codigo, matematicas, razonamiento) no esta documentado y probablemente sea inferior al del modelo base.
- Idioma: el unico idioma oficial es el chino; el uso en castellano u otros idiomas no esta validado.
- Contenido NSFW: el modelo esta especializado en contenido adulto; su uso debe cumplir la legislacion aplicable y las politicas de la plataforma. El autor declara que es solo para investigacion y prohibe usos ilegales.
- Riesgo de alucinacion y perdida de fidelidad: la ablacion del autor muestra que configuraciones de muestreo inadecuadas (especialmente repetition_penalty > 1.0) provocan perdida de caracteres, sustituciones absurdas y confusion de sujeto/objeto.
- Dependencia del prompt: el modelo solo funciona correctamente con el archivo INSTRUCTION.txt especifico de rewrite4; mezclar prompts de rewrite3 o prescindir del prompt degrada gravemente la calidad.
- Dependencia del pipeline: requiere el modelo auxiliar jevnovel3 0.8B para puntuar el texto de entrada; sin el, el flujo previsto no se puede reproducir.
- CoT muy largo: el razonamiento consume 6.000-10.000 caracteres, lo que aumenta la latencia y el coste de tokens; ademas, con max_tokens insuficiente (por debajo de 10.240) los textos largos se truncan.
- Limitacion de vLLM: con MTP activo no admite `min_p`; hay que usar top_k=20 + top_p=0.90.
- Licencia Apache 2.0: permite uso comercial, pero el autor restringe el uso a fines de investigacion en su declaracion; conviene revisar la compatibilidad con el uso previsto.
- Cuantizacion agresiva: IQ3_XS es la version de menor precision; puede degradar la calidad respecto a IQ4_XS o FP8, que el autor recomienda como opciones principales.

## Enlaces

- Repositorio Hugging Face (IQ3_XS): https://huggingface.co/beileng/rewrite4-medium-iq3xs
- Version BF16: https://huggingface.co/beileng/rewrite4-medium-bf16
- Version FP8: https://huggingface.co/beileng/rewrite4-medium-fp8
- Version NVFP4: https://huggingface.co/beileng/rewrite4-medium-nvfp4
- GGUF Q8_0: https://huggingface.co/beileng/rewrite4-medium-q8_0
- GGUF IQ4_XS: https://huggingface.co/beileng/rewrite4-medium-iq4xs
- GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-medium-q4km
- GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-medium-q3km
- Modelo borrador DFlash2: https://huggingface.co/beileng/rewrite4-medium-dflash2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
