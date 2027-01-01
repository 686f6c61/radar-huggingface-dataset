# flintglass/PrismAwk-4B

## Resumen

PrismAwk-4B es un adaptador LoRA (PEFT) desarrollado por flintglass que especializa el modelo base Qwen/Qwen3.5-4B en la generacion y depuracion de scripts de procesamiento de flujos Unix, concretamente `awk` y `sed`, orientados a tareas de DevOps, administracion de sistemas y tratamiento de logs. El adaptador se entrena sobre un corpus sintetico propio, PrismAwk-Hard-Corpus, en el que cada script se ejecuta en vivo dentro de directorios temporales aislados contra ficheros de entrada visibles y conjuntos ocultos adversariales, lo que permite verificar la correccion funcional y no solo la forma del codigo generado.

El modelo resuelve un problema concreto: los LLM generalistas de 4B suelen fallar en la sintaxis particular de `awk` y `sed` (espacios de retencion, ramificacion, rangos con estado, normalizacion de CSV/TSV), y el adaptador eleva la tasa de exito Pass@1 en el conjunto `hard_test` (n=500) del 51,60 % al 75,60 %, un incremento de 24,00 puntos, manteniendo el numero medio de tokens de salida en 394,2 frente a 363,6 del base. Su relevancia actual radica en que un modelo de 4B con licencia Apache-2.0 y despliegue en una sola GPU de consumo iguala o supera en esa tarea especifica a modelos de 27B, 31B, 35B-A3B y 120B evaluados en las mismas condiciones.

El repositorio de Hugging Face (0,2 GB) contiene unicamente el adaptador PEFT, no los pesos completos; para `llama.cpp` u Ollama existe una version GGUF independiente `Q4_K_M` de 2,55 GB publicada por el mismo autor. La model card no documenta la arquitectura interna del base ni su ventana de contexto, por lo que esos datos figuran como no disponibles en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B; detalles internos del base no disponibles |
| Parametros totales | 4B (heredados del base Qwen/Qwen3.5-4B); tamano del adaptador no disponible (repo de 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No indicados en el adaptador; la version GGUF publicada usa Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT LoRA); GGUF Q4_K_M en `flintglass/PrismAwk-4B-GGUF` |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA de bajo rango acoplado a Qwen/Qwen3.5-4B, un modelo base de 4.000 millones de parametros del que no se detallan en la informacion disponible ni la configuracion de capas, ni el mecanismo de atencion, ni la ventana de contexto. El entrenamiento se realizo exclusivamente sobre el dataset sintetico flintglass/PrismAwk-Hard-Corpus, generado con profesores Apache-2.0 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) y verificado mediante ejecucion real de GNU `awk` y `sed` sobre dos conjuntos de ficheros: uno visible y otro oculto adversarial. La seleccion de checkpoint se limito estrictamente a validacion, escogiendo `best_epoch=2`.

La innovacion tecnica principal es el bucle de verificacion por ejecucion: cada script no interactivo de Bash + `awk`/`sed` se ejecuta en directorios temporales aislados y se valida contra casos adversariales ocultos (agregacion de logs, joins entre multiples ficheros, extraccion de rangos con estado, normalizacion de CSV/TSV, transformaciones con expresiones regulares, uso del espacio de retencion y de ramificacion de `sed`, reordenacion de columnas, deduplicacion y estadistica en streaming). No se documenta el uso de RLHF o DPO; el refuerzo proviene de la señal de ejecucion aplicada en la construccion del corpus.

## Capacidades

- Generacion de scripts no interactivos de Bash combinados con `awk` y `sed` para procesamiento de flujos y logs.
- Agregacion y resumen de logs sobre multiples ficheros de entrada.
- Joins entre varios ficheros y extraccion de rangos con estado entre lineas.
- Normalizacion de formatos tabulares CSV/TSV y reordenacion de columnas.
- Transformaciones mediante expresiones regulares, incluyendo el uso del espacio de retencion y ramificacion de `sed`.
- Deduplicacion de lineas y calculo de estadisticas en streaming.
- Salidas orientadas a ficheros visibles y a ficheros ocultos adversariales, es decir, generalizacion a entradas no mostradas en el enunciado.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso con agentes, modo thinking, vision ni audio.

## Casos de uso

- Enriquecimiento de pipelines de observabilidad: el modelo puede generar el eslabon `awk`/`sed` que agrega ingresos o errores desde varios ficheros de log antes de enviarlos a un colector, tarea donde su Pass@1 en ficheros ocultos alcanza el 75,6 % y no requiere infraestructura de GPU dedicada.
- Normalizacion de exportaciones tabulares en scripts de ETL ligeros: convierte CSV/TSV mal delimitado o con columnas desordenadas a un esquema fijo mediante `awk` con separadores explicitos, evitando dependencias de Python o pandas en contenedores minimos.
- Purga y deduplicacion en operaciones de mantenimiento: genera `sed`/`awk` para eliminar lineas duplicadas, filtrar por rangos con estado o quitar cabeceras repetidas de ficheros que crecen de forma continua.
- Asistente de codigo embebido en herramientas de terminal: el adaptador puede servir de backend en un plugin de edicion que propone un one-liner de `awk`/`sed` a partir de una descripcion en lenguaje natural, con 393-394 tokens de salida medios por respuesta, adecuado para completados cortos.
- Generacion automatizada de tests de regresion de scripts: como los scripts se entrenaron contra ficheros visibles y ocultos, el modelo puede producir variantes de entrada adversariales (delimitadores inesperados, campos vacios, caracteres de control) para validar un script antes de desplegarlo.
- Reparacion de scripts fallidos en CI/CD: dado un `awk`/`sed` que falla en un runner, el modelo propone una correccion compatible con la ejecucion real medida en el corpus; el tamaño de 4B y la version GGUF Q4_K_M de 2,55 GB permiten ejecutarlo en el mismo nodo de CI.
- Formacion y documentacion: ejemplo practico para explicar diferencias entre espacio de patrones, espacio de retencion y flujo `sed`, con scripts verificados por ejecucion como material de referencia.

## Benchmarks y rendimiento

Resultados verificados en `hard_test` (n=500, comparativa identica base frente a entrenado), segun la model card del autor:

| Modelo | All-Awk Pass@1 | Higiene | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Qwen3.8-27B (`qwen/qwen3.8-27b`) | 79,40 % | 92,2 % | 80,8 % | 79,4 % | 396,9 |
| Gemma-4-31B-IT (`google/gemma-4-31b-it`) | 76,80 % | 95,4 % | 78,2 % | 76,8 % | 374,2 |
| **flintglass/PrismAwk-4B (4B edge)** | **75,60 %** | 93,8 % | 76,8 % | 75,6 % | 394,2 |
| Qwen3.6-35B-A3B (`qwen/qwen3.6-35b-a3b`) | 72,80 % | 89,4 % | 74,2 % | 72,8 % | 446,9 |
| DeepSeek-V3.2 (`deepseek/deepseek-v3.2`) | 71,20 % | 96,2 % | 73,6 % | 71,2 % | 360,0 |
| GPT-OSS-120B (`openai/gpt-oss-120b`) | 61,80 % | 91,4 % | 63,6 % | 61,8 % | 557,9 |
| Base identico (`Qwen/Qwen3.5-4B`) | 51,60 % | 89,2 % | 52,2 % | 51,6 % | 363,6 |

Mejora del adaptador sobre el base: +24,00 puntos de Pass@1 total, +24,6 puntos en ficheros visibles y +24,0 puntos en ficheros ocultos. La reduccion de tokens indicada por el autor es del 8,4 % en "Average Output Tokens" (de 363,6 a 394,2), dato que la model card presenta como reduccion pero que aritmeticamente corresponde a un aumento; se traslada tal cual aparece publicado. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de ningun benchmark generalista en la informacion disponible.

## Requisitos de hardware

- Inferencia del adaptador sobre Qwen3.5-4B: carga en precision BF16 del base, aproximadamente 8-9 GB de VRAM para pesos, mas KV cache; la cifra exacta no la aporta la ficha del autor y depende de la ventana de contexto, que no se documenta.
- Version cuantizada GGUF Q4_K_M de 2,55 GB: cabe en GPU de consumo de 6-8 GB (RTX 3060, RTX 4060, RTX 3070, RTX 4070) y en RTX 4090 con holgura amplia.
- GPU recomendadas para despliegue de baja latencia: A100 o H100 para servir en paralelo; en una RTX 4090 la carga en BF16 es factible si el contexto es moderado, y en Q4_K_M es trivial.
- Opciones de despliegue: `llama.cpp` y Ollama mediante el GGUF Q4_K_M publicado en `flintglass/PrismAwk-4B-GGUF`; vLLM o TGI para el adaptador LoRA cargado sobre el modelo base (requiere soporte de adaptadores PEFT en el servidor, no confirmado en la informacion disponible).
- Latencia y throughput: no disponibles. La unica metrica de coste publicada es la longitud media de respuesta, 394,2 tokens frente a 363,6 del base en el conjunto de evaluacion.

## Comparativa con modelos similares

No hay familias de adaptadores LoRA abiertos con el mismo dominio (`awk`/`sed` verificado por ejecucion) en la informacion disponible. La comparativa realista es con los modelos generalistas frente a los que se evaluo el adaptador en `hard_test`:

| Modelo | Parametros | Contexto | Pass@1 `hard_test` | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| flintglass/PrismAwk-4B | 4B (adapter LoRA) | No disponible | 75,60 % | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen3.5-4B (base identico) | 4B | No disponible | 51,60 % | No disponible en esta ficha | Hugging Face |
| Gemma-4-31B-IT (`google/gemma-4-31b-it`) | 31B | No disponible | 76,80 % | No disponible en esta ficha | Hugging Face |
| Qwen3.8-27B (`qwen/qwen3.8-27b`) | 27B | No disponible | 79,40 % | No disponible en esta ficha | Hugging Face |
| Qwen3.6-35B-A3B (`qwen/qwen3.6-35b-a3b`) | 35B (MoE, A3B) | No disponible | 72,80 % | No disponible en esta ficha | Hugging Face |
| GPT-OSS-120B (`openai/gpt-oss-120b`) | 120B | No disponible | 61,80 % | No disponible en esta ficha | Hugging Face |

Patron observado en los datos del autor: el adaptador de 4B supera a tres de los cinco modelos generalistas evaluados (35B-A3B, 120B y el base) y queda a 1,2 puntos de Gemma-4-31B-IT y a 3,8 puntos de Qwen3.8-27B, con un coste de parametros entre 7 y 30 veces menor.

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador LoRA; sin el modelo base Qwen/Qwen3.5-4B no es utilizable, y sin el GGUF publicado no se puede cargar directamente en `llama.cpp` u Ollama.
- Dominio estrecho: el ajuste se centra en scripts no interactivos de Bash + `awk`/`sed`; no se han documentado capacidades de codigo general, razonamiento amplio, matematicas ni conversacion.
- Los benchmarks son autoinformados y sinteticos, con fixtures de texto y log locales en directorios temporales, sin E/S de red ni dependencias de terminal interactivo; las cifras no son directamente extrapolables a entornos de produccion con hardware, locales o permisos reales.
- El idioma de entrenamiento y soporte no se declara; la evaluacion se realiza sobre conjuntos de prueba propios del autor, por lo que la comparacion con modelos externos depende de la misma suite y no de benchmarks estandar.
- Riesgo de alucinacion en opciones de linea de comandos, versiones de GNU `awk`/`sed` y utilidades perifericas no cubiertas por el corpus; se recomienda validar todo script generado con ejecucion real antes de aplicarlo.
- Sesgos, tasas de toxicidad y comportamiento fuera del dominio no se han evaluado ni publicado.
- La licencia Apache-2.0 permite uso comercial del artefacto, pero la ficha no detalla condiciones del modelo base Qwen ni de los profesores utilizados en la sintesis del corpus; conviene revisar las licencias de esos componentes antes de redistribuir derivados.
- La reduccion de tokens anunciada (de 363,6 a 394,2) es inconsistente con los valores mostrados y no debe usarse como argumento de menor coste.
- No hay documentacion sobre cuantizaciones distintas de Q4_K_M, ni sobre soporte de tool calling o agentes.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/flintglass/PrismAwk-4B
- Version GGUF Q4_K_M (2,55 GB) para `llama.cpp` y Ollama: https://huggingface.co/flintglass/PrismAwk-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismAwk-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
