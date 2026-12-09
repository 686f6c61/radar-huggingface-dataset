# mxxm-t/Qwen4-35B-A3B-DFlash2-GGUF

## Resumen

Qwen4-35B-A3B-DFlash2-GGUF es una conversion a formato GGUF del modelo borrador (drafter) DFlash2 publicado por RadixArk para acelerar la decodificacion especulativa del modelo objetivo Qwen4-35B-A3B de Qwen. No es un modelo autonomo: se trata de un cabezal auxiliar que propone bloques de tokens a partir de los estados ocultos del modelo objetivo, y este ultimo verifica cada token, de modo que la salida greedy es identica a la del modelo objetivo sin borrador. La conversion la firma el usuario mxxm-t y esta pensada para usarse con su motor de inferencia llmx.

El interes practico esta en el ahorro de latencia sin perdida de calidad: en las mediciones del autor, el borrador acelera la decodificacion entre 1,3x y 1,46x en generacion de codigo, mientras que en chat y prosa abierta se queda practicamente a la par de la decodificacion plana. Es, por tanto, una pieza de infraestructura mas que un modelo generativo de proposito general.

El repositorio es muy ligero (1,2 GB) y contiene dos ficheros GGUF, uno en Q8_0 (411 MiB) y otro en BF16 (764 MiB). La licencia es Apache-2.0, heredada del checkpoint original de RadixArk, y el modelo objetivo Qwen4-35B-A3B queda sujeto a su propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa DFlash2 sobre transformer del objetivo: 5 capas de atencion causal con ventana deslizante de 2048 y anchura 2048, mas convolucion DFlash2 (kernel 2, grupos de 16) y selector de rango 256 sobre los 16 candidatos principales |
| Parametros totales | 395.158.784 (dato real de safetensors del repo); el nombre del modelo hace referencia al objetivo Qwen4-35B-A3B, no al borrador |
| Parametros activos | no disponible (el borrador no es MoE; el objetivo Qwen4-35B-A3B si es MoE segun su denominacion A3B, pero no se aportan cifras en la informacion disponible) |
| Longitud de contexto | ventana deslizante de 2048 tokens por capa de atencion; contexto efectivo del objetivo no disponible |
| Tipos de cuantizacion | Q8_0 (lineales en Q8_0, normas en F32) y BF16 (lineales en BF16, normas en F32) |
| Idiomas soportados | no disponible (hereda el tokenizador del objetivo, pre-tokenizer `qwen4`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: Q8_0 y BF16) |

## Arquitectura y entrenamiento

El borrador es un modulo de decodificacion especulativa que lee los estados ocultos de las capas 20, 24, 28, 32 y 36 del modelo objetivo Qwen4-35B-A3B y propone bloques de 8 tokens utilizando el token de mascara 248077. Incorpora la convolucion propia de DFlash2 (kernel 2, grupos de 16) y un selector de rango 256 sobre los 16 candidatos principales. No dispone de embedding ni de cabeza de salida propios: reutiliza los del modelo objetivo, y su tokenizador es el del objetivo (pre-tokenizer `qwen4`), requisito que llmx exige para emparejar ambos ficheros.

La conversion se realizo con `convert_hf_to_gguf.py` de llama.cpp en el commit `1352b6e50fec1ad22dbeb400da6966e391ca7d4e`, usando el checkpoint de Qwen4-35B-A3B como directorio de tokenizador y con un parche menor (`llama.cpp-qwen4-dflash2-vocab.patch`) para que el conversor aceptara el tokenizador del objetivo. No se reentrenaron, ajustaron ni alteraron pesos: los pesos y la configuracion del checkpoint son identicos entre el commit `cb9d9b21` (primera release) y `162f0a55` (solo cambios de licencia y model card). Los 81 tensores del fichero Q8_0 son byte a byte identicos a una conversion Q8_0 anterior de la comunidad sobre los mismos pesos; solo cambian las claves de nombre, licencia y modelo base en la cabecera. No se dispone de informacion sobre el dataset de entrenamiento del borrador ni sobre el uso de RLHF o DPO.

## Capacidades

- Decodificacion especulativa: propone bloques de hasta 8 tokens que el modelo objetivo verifica, garantizando que la salida greedy coincide con la decodificacion plana.
- Aceleracion de generacion de codigo: principal escenario donde el borrador aporta ganancia medible (hasta 1,46x con `--draft-max 15`).
- Emparejamiento con el objetivo Qwen4-35B-A3B mediante tokenizador compartido (`qwen4`).
- Integracion con el motor llmx mediante el flag `--drafter` y el parametro `--draft-max`, que limita los borradores por ronda y ajusta la profundidad segun los tiempos medidos por ronda.
- Soporte de despliegue en GPUs AMD MI50 con ROCm y reparto tensorial (`--tensor-width 2`).
- No es un modelo autonomo: no genera texto por si mismo, no soporta tool calling, agentes, vision ni audio, y sus capacidades multilingues dependen exclusivamente del modelo objetivo.

## Casos de uso

- Aceleracion de asistentes de codigo en produccion: con `--draft-max 15` sobre el fichero Q8_0 se obtienen 192,5 tok/s frente a 131,6 tok/s en decodificacion plana (1,46x), lo que reduce la latencia percibida en autocompletado y generacion de funciones.
- Servidores de generacion de codigo con llmx: el borrador se carga junto al GGUF del objetivo Qwen4-35B-A3B mediante `--drafter`, sin cambiar el pipeline de inferencia existente.
- Despliegue en hardware AMD de gama alta usada: las mediciones se realizaron en dos MI50 con ROCm e `--dtype int8`, un escenario de coste contenido para equipos con GPUs AMD de generacion anterior.
- Ajuste fino de la profundidad de borrado por carga de trabajo: `--draft-max 3` es el mejor ajuste unico para las tres tareas medidas, mientras que `--draft-max 15` conviene cuando el trafico es predominantemente de codigo.
- Evaluacion de decodificacion especulativa en investigacion: el repositorio incluye las tablas de tokens aceptados por ronda (media de 5,00 en codigo con `--draft-max 15`), utiles para estudiar la relacion entre tasa de aceptacion y ganancia de throughput.
- Reproducibilidad de conversiones GGUF: el parche de tokenizador y los hashes sha256 de ambos ficheros permiten replicar la conversion y verificar la integridad de los pesos.

## Benchmarks y rendimiento

Mediciones del autor con llmx generate sobre dos MI50, ROCm, `--tensor-width 2`, `--dtype int8`, objetivo Qwen4-35B-A3B Q8_0, decoding greedy, 384 tokens, dos rondas y mediana de tok/s. La salida generada coincide con la decodificacion plana en todas las ejecuciones.

Codigo (plano: 131,6 tok/s):

| Fichero | --draft-max | tok/s | x plano | Media aceptados |
|---|---|---|---|---|
| Q8_0 | 3 | 186,4 | 1,42 | 3,44 |
| Q8_0 | 7 | 184,1 | 1,40 | 4,97 |
| Q8_0 | 15 | 192,5 | 1,46 | 5,00 |
| BF16 | 3 | 166,9 | 1,27 | 3,45 |
| BF16 | 7 | 172,4 | 1,31 | 5,04 |
| BF16 | 15 | 172,2 | 1,31 | 5,04 |

Chat (plano: 131,7 tok/s):

| Fichero | --draft-max | tok/s | x plano | Media aceptados |
|---|---|---|---|---|
| Q8_0 | 3 | 140,3 | 1,07 | 2,46 |
| Q8_0 | 7 | 131,9 | 1,00 | 3,18 |
| Q8_0 | 15 | 131,0 | 0,99 | 3,00 |
| BF16 | 3 | 132,5 | 1,01 | 2,47 |
| BF16 | 7 | 132,7 | 1,01 | 3,70 |
| BF16 | 15 | 133,5 | 1,01 | 3,70 |

Prosa (plano: 131,2 tok/s):

| Fichero | --draft-max | tok/s | x plano | Media aceptados |
|---|---|---|---|---|
| Q8_0 | 3 | 131,0 | 1,00 | 2,00 |
| Q8_0 | 7 | 129,8 | 0,99 | 2,60 |
| Q8_0 | 15 | 129,8 | 0,99 | 2,60 |
| BF16 | 3 | 129,8 | 0,99 | 2,00 |
| BF16 | 7 | 129,5 | 0,99 | 2,70 |
| BF16 | 15 | 129,4 | 0,99 | 2,70 |

Conclusiones del autor: el borrador compensa en codigo (1,3x a 1,46x) y queda a la par de la decodificacion plana en chat y prosa abierta, donde se aceptan menos borradores. `--draft-max 3` es el mejor ajuste unico para las tres tareas y `--draft-max 15` el mejor en codigo. El fichero Q8_0 es mas rapido que el BF16 y borra igual de bien, por lo que es el recomendado. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 0,4 GiB con el fichero Q8_0 y 0,75 GiB con el BF16, adicionales a la memoria del modelo objetivo.
- GPU empleadas en las mediciones: dos AMD MI50 con ROCm, `--tensor-width 2` y `--dtype int8` para el objetivo.
- GPU recomendadas: no hay datos para otras GPUs; el borrador es lo bastante pequeno para caber en cualquier GPU consumer, pero el requisito real lo marca el objetivo Qwen4-35B-A3B.
- Cabe en GPU consumer: si, el borrador por si solo; el conjunto objetivo mas borrador depende de la cuantizacion del objetivo, no disponible en la informacion proporcionada.
- Opciones de despliegue: llmx (unico motor documentado, con `--drafter` y `--draft-max`); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 131,6 tok/s en plano y hasta 192,5 tok/s con borrador en codigo sobre el hardware medido; ganancia nula en chat y prosa.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye otros borradores de decodificacion especulativa comparables ni datos de modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo Qwen4-35B-A3B no genera nada; requiere el tokenizador `qwen4` del objetivo para emparejarse.
- Ganancia dependiente de la tarea: en chat y prosa abierta el rendimiento es igual o ligeramente inferior al de la decodificacion plana (ratios de 0,99 a 1,07), por lo que no conviene activarlo de forma indiscriminada.
- Dependencia de un unico motor: solo se documenta su uso con llmx; no hay soporte verificado en otros runners GGUF.
- Fichero BF16 mas lento que Q8_0 en todas las mediciones, sin ventaja de calidad practica al ser el borrador verificado por el objetivo.
- Sesgos conocidos y riesgo de alucinacion: no aplicables directamente al borrador, ya que la salida final la produce y verifica el modelo objetivo; los sesgos del objetivo dependen de su propia model card.
- Idiomas soportados: no disponibles en la informacion proporcionada; dependen del objetivo.
- Licencia Apache-2.0 para el borrador, pero el modelo objetivo Qwen4-35B-A3B esta sujeto a su propia licencia, que debe revisarse antes de un uso comercial.
- Repositorio sin descargas ni likes en el momento de la consulta y creado en diciembre de 2026: ecosistema muy reciente, con pocas validaciones externas independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mxxm-t/Qwen4-35B-A3B-DFlash2-GGUF
- Checkpoint original del borrador: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor llmx: https://github.com/mxxm-t/llmx
