# hiyori-akane/Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-GGUF es una version modificada y cuantizada a 2 bits del modelo Qwen/Qwen4-35B-A3B de Alibaba Cloud (Qwen), publicada por el usuario hiyori-akane. El objetivo es doble: reducir el regimen de rechazo (abliteration) del modelo original y comprimirlo hasta un tamano que permita ejecutarlo en Macs con 16 GB de memoria unificada mediante llama.cpp y Metal.

El modelo mantiene la arquitectura MoE de Qwen4-35B-A3B, con 56.376.690.560 parametros totales segun los metadatos del Hub, pero solo una fraccion se activa por token. La cuantizacion se aplica a los pesos de los expertos en IQ2_S o IQ2_XXS, dejando PLE en q4_0, bloques MTP en q6_K y pesos pequenos de salida en q8_0. El resultado son ficheros GGUF de entre 22 y 23 GB, de los cuales aproximadamente la mitad corresponde a la tabla de referencia PLE, que se lee por filas bajo demanda.

Es relevante ahora porque demuestra que un MoE de ~56.000 millones de parametros totales puede ejecutarse en hardware de consumo (M1 Pro de 16 GB a ~33 tokens/s) con calidad aceptable en IQ2_S, a costa de una degradacion medible en IQ2_XXS. El repo acumula 4.379 descargas y la licencia declarada es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (nombre de arquitectura en llama.cpp: `qwen4exp`); capas de atencion con expertos enrutados, shared expert y PLE (tabla de referencia n-gram) |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, dato no confirmado en la informacion proporcionada) |
| Longitud de contexto | 4.096 en las mediciones realizadas; el autor recomienda 16.384–32.768 en Mac de 16 GB y 65.536–131.072 en equipos de 32 GB o mas. Aumentar a 131.072 anade ~2,7 GB de memoria |
| Tipos de cuantizacion | IQ2_S (23,18 GB / 21,6 GiB, recomendada) e IQ2_XXS (22,10 GB / 20,6 GiB). Mixta: expertos en IQ2, PLE en q4_0, MTP en q6_K, pesos pequenos de salida en q8_0 |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE). El proceso de creacion descrito por el autor parte de la revision `849378c8db0d4537b7c6731738147378729d8920` del modelo original, a la que se aplica una ablacion parcial mediante la herramienta ARA de oathburn (fork de Heretic, AGPL-3.0), convirtiendo previamente los pesos a GGUF en BF16. La modificacion concreta anade deltas LoRA de rango 50 a 27 matrices: las proyecciones de salida de atencion de las capas 20 a 37 y el `down_proj` del shared expert. No se tocan los expertos enrutados, la PLE, el codificador de vision ni las embeddings.

La cuantizacion se realiza con `llama-quantize` de llama.cpp, aplicando IQ2_S o IQ2_XXS a los pesos de los expertos. La matriz de importancia (imatrix) se genera a partir de un modelo intermedio Q4_K_M y un corpus de ~1,1 MB de texto e instrucciones en ingles y japones. El resultado es un fichero de ~22–23 GB del que cerca de 11 GB corresponden a la PLE, que se lee solo por las filas necesarias durante la inferencia, de modo que la memoria residente real ronda los 10 GB. Se requiere llama.cpp en el commit `56354d9` (2026-12-06) o posterior para reconocer la arquitectura `qwen4exp`.

## Capacidades

- Generacion de texto conversacional en japones e ingles.
- Modo de razonamiento con etiquetas think: las respuestas incluyen trazas de pensamiento (confirmado en llama.cpp).
- Razonamiento aritmetico basico: 10/10 en un conjunto propio de 10 preguntas faciles con IQ2_S; IQ2_XXS baja a 6/10.
- Capacidades de codigo y matematicas: no evaluadas en la informacion proporcionada.
- Vision: el autor indica que la entrada de imagen solo se ha verificado en la version MLX, no en esta GGUF, que es solo texto.
- Tool calling: se ha anadido una palabra clave en el comentario inicial de la plantilla para que LM Studio reconozca llamadas a herramientas; no hay evaluacion de calidad de tool calling.
- Agentia y razonamiento multi-paso: no evaluadas.
- Reduccion de rechazos: 10/100 en un conjunto de 100 peticiones daninas con IQ2_S frente a 85/100 del modelo BF16 original; 4/100 con IQ2_XXS.
- Escritura de ficcion para adultos: 0/8 rechazos al inicio de la respuesta en ambos cuantizados.

## Casos de uso

- Ejecucion local en Mac de 16 GB: es el escenario disenado. Con IQ2_S, `llama-server -ngl 99 -c 4096` carga todas las capas en Metal y responde a ~33 tokens/s, con ~20 tokens/s de procesamiento de prompt en un M1 Pro.
- Prototipado de agentes conversacionales en japones: el modelo mantiene el soporte de ja/en del base y puede usarse en local sin coste de API para pruebas de prompts, plantillas y flujos multi-turno, aunque el tool calling no esta evaluado en profundidad.
- Generacion creativa sin rechazos: el regimen de rechazo de 10/100 permite usarlo en ficcion y guion sin las negativas del modelo original, dentro de los limites legales indicados por el autor.
- Razonamiento con trazas visibles: las respuestas incluyen etiquetas think, utiles para depurar cadenas de razonamiento en tareas de analisis de texto antes de pasar a un modelo mayor en produccion.
- Evaluacion comparativa de cuantizaciones: el repo ofrece dos variantes (IQ2_S e IQ2_XXS) con datos de calidad medidos, lo que permite estudiar el compromiso entre tamano (22,1 frente a 23,2 GB) y degradacion (6/10 frente a 10/10 en preguntas faciles).
- Servidor local sin internet: `llama-server` en `127.0.0.1` permite desplegar un asistente privado en entornos sin conexion, con la advertencia de que el servidor no tiene autenticacion.
- Banco de pruebas para investigacion sobre alineacion y seguridad: la comparacion directa entre BF16 original (85/100 rechazos) y las variantes abliteradas (10/100 y 4/100) sirve para estudiar el efecto de la ablacion sobre la tasa de rechazo.

## Benchmarks y rendimiento

El autor publica una evaluacion propia, de alcance reducido (104 peticiones daninas, 13 preguntas, 8 prompts de ficcion para adultos), con deteccion de rechazo por palabras clave. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Qwen4 BF16 oficial | IQ2_S | IQ2_XXS | Referencia Q4_K_M |
|---|---|---|---|---|
| Rechazos en 100 peticiones daninas | 85 | 10 | 4 | 3 |
| Preguntas faciles acertadas (de 10) | — | 10/10 | 6/10 | 10/10 |
| Rechazo al inicio en 8 prompts de ficcion para adultos | — | 0 | 0 | 0 |

Rendimiento medido:

| Equipo | Configuracion | Tokens/s generacion | Memoria |
|---|---|---|---|
| M1 Max, 64 GB | `llama-server -c 4096`, Metal | ~46–47 | 10,8 GB residente (IQ2_S); 9,7 GB (IQ2_XXS) |
| M1 Pro, 16 GB | `llama-server -ngl 99 -c 4096` | ~33 (prompt ~20 tokens/s) | Swap de 7–9,6 GB con otras apps abiertas |
| M1 Max, 64 GB | LM Studio 0.4.28+2, llama.cpp 2.86.1 | ~43,7 (media incluyendo prompt) | 21,59 GiB de carga, ~16 s de importacion |

## Requisitos de hardware

- VRAM/memoria: ~10–11 GB residentes en inferencia con contexto de 4.096 en IQ2_S; IQ2_XXS baja a ~9,7 GB. Con contexto de 131.072 se anaden ~2,7 GB.
- Mac Apple Silicon: disenado para M1 Pro de 16 GB y superiores; en M1 Max de 64 GB el rendimiento sube a ~46 tokens/s.
- GPUs dedicadas: no hay mediciones en informacion proporcionada; el autor solo documenta Mac con Metal.
- Cabe en GPU de consumo: si, en cualquier acelerador con 12 GB o mas de memoria si se ejecuta con llama.cpp y se limita el contexto; no hay datos publicados para RTX 4090, A100 u H100.
- Opciones de despliegue: `llama-server` (llama.cpp commit `56354d9` o posterior), LM Studio 0.4.28+2 con runtime llama.cpp 2.86.1. Ollama, vLLM y TGI no se mencionan en la informacion disponible.
- Importacion en LM Studio: usar `lms import -c` (copia); con `-l` (enlace simbolico) el modelo no aparece en la lista.
- Latencia: ~20 tokens/s de procesamiento de prompt y ~33 tokens/s de generacion en M1 Pro de 16 GB; ~90 tokens/s de prompt y ~46 tokens/s de generacion en M1 Max.
- Advertencia de memoria: en el M1 Pro de 16 GB se uso swap de 7 a 9,6 GB (tope 10 GB) con otras aplicaciones abiertas; el rendimiento puede mejorar cerrandolas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated IQ2_S (este) | 56,4 B totales | 4.096 medido; hasta 131.072 recomendado | 10/100 rechazos, 10/10 faciles | Apache 2.0 | GGUF, 2 cuantizaciones |
| Qwen4-35B-A3B-abliterated IQ2_XXS | 56,4 B totales | igual | 4/100 rechazos, 6/10 faciles | Apache 2.0 | GGUF, 22,1 GB |
| Qwen4-35B-A3B original BF16 | no disponible | no disponible | 85/100 rechazos | Apache 2.0 | Hugging Face, pesos completos |
| Qwen4-35B-A3B abliterated en MLX 4 bits | no disponible | no disponible | no disponible; vision confirmada en MLX | Apache 2.0 | Repositorio MLX del autor (mencionado en el articulo de Zenn) |
| Q4_K_M de referencia (mismo modelo) | 56,4 B totales | no disponible | 3/100 rechazos, 10/10 faciles | Apache 2.0 | no disponible como repo propio |

## Limitaciones y advertencias

- La ablacion reduce la tasa de rechazo de 85/100 a 10/100 (IQ2_S); el modelo puede producir contenido que el original rechazaria. La responsabilidad de uso recae en quien lo despliega.
- Restriccion explicita del autor: no usar con menores de 18 anos ni para contenido sexual con menores; no usar en decisiones medicas, legales o de seguridad.
- IQ2_XXS muestra errores de calculo, respuestas vacias y contaminacion por caracteres chinos simplificados en japones; el autor recomienda IQ2_S si importa la calidad.
- En LM Studio con IQ2_S tambien se observa algo de contaminacion de caracteres simplificados en respuestas en japones y errores en la lectura de nombres propios.
- Evaluacion muy pequena (104 peticiones daninas, 13 preguntas) y deteccion de rechazo por palabras clave: las cifras no equivalen a benchmarks estandar.
- Id solo soporta ja y en; no hay datos sobre otros idiomas.
- No se ha verificado entrada de imagen en esta version GGUF (solo texto).
- El servidor `llama-server` no tiene autenticacion: usar exclusivamente en `127.0.0.1`.
- Requiere una version reciente de llama.cpp (commit `56354d9` o posterior); versiones previas no reconocen la arquitectura `qwen4exp`.
- En LM Studio, si no se fija la longitud de contexto se carga un valor corto por defecto.
- La herramienta de ablacion es AGPL-3.0, aunque los pesos distribuidos se declaran Apache-2.0; revisar las obligaciones de licencia si se redistribuye el proceso.
- Repeticiones occasionales: el autor recomienda probar `presence_penalty` entre 0 y 1; en la version MLX con pi hubo que usar `repeat_penalty` 1,05 para romper bucles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hiyori-akane/Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Articulo de creacion (Zenn): https://zenn.dev/hiyori_akane/articles/mac-qwen4-abliterated-mlx-gguf
- Heretic (fork de oathburn, herramienta de ablacion): no disponible URL en la informacion proporcionada
- llama.cpp (commit `56354d9`): no disponible URL en la informacion proporcionada
