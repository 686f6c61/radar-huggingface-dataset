# ggufvault/gemma-4-E4B-i1-GGUF

## Resumen
`ggufvault/gemma-4-E4B-i1-GGUF` es una redistribucion en formato GGUF, cuantizada con el metodo iMatrix (`i1`), del modelo multimodal `google/gemma-4-E4B` (arquitectura `Gemma4ForConditionalGeneration`, 8.000 millones de parametros segun la model card). El modelo combina texto e imagen (`image-text-to-text`, etiquetado tambien como `any-to-any`) y esta pensado para ejecutarse en local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. La licencia declarada es Apache 2.0.

Los archivos publicados (IQ4_NL, IQ4_XS e IQ3_M) reducen los pesos a entre 5,56 GB y 6,05 GB, con un pico minimo de memoria de entre 6,8 GB y 7,3 GB, de modo que el modelo cabe en GPUs de consumo de 8 GB o en configuraciones parcialmente offloaded a CPU. El repositorio pesa 17,5 GB y acumula 6.216 descargas desde su creacion el 14 de diciembre de 2026.

Su relevancia practica esta en que permite desplegar un modelo base de 8B con entrada de imagen y soporte de tool calling en hardware modesto, usando cuantizaciones calibradas con importance matrix sobre un corpus mixto (chat, herramientas, codigo y cadena de pensamiento) en lugar de las K-Quants estaticas, que se distribuyen en un repositorio separado del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4ForConditionalGeneration` (multimodal imagen-texto, familia Gemma 4) |
| Parametros totales | 7.518.069.290 (metadatos de Hub); la model card indica 8,00B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los ejemplos de configuracion usan `num_ctx 8192`) |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw); las K-Quants estaticas se publican en otro repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con soporte de proyector multimodal `mmproj`) para llama.cpp |

Tamanos de archivo y memoria minima declarados por el autor:

| Cuantizacion | Archivo | Tamano | RAM/VRAM minima | Nota |
|---|---|---|---|---|
| IQ4_NL | `gemma-4-E4B.i1-IQ4_NL.gguf` | 6,05 GB | ~7,3 GB | 4 bits no lineal con iMatrix; recomendada |
| IQ4_XS | `gemma-4-E4B.i1-IQ4_XS.gguf` | 5,93 GB | ~7,2 GB | 4 bits compacta; equilibrio calidad/tamano |
| IQ3_M | `gemma-4-E4B.i1-IQ3_M.gguf` | 5,56 GB | ~6,8 GB | 3 bits con calibracion por importancia |

## Arquitectura y entrenamiento
El modelo base pertenece a la familia Gemma 4 y se instancia bajo la clase `Gemma4ForConditionalGeneration`, con pipeline de Hugging Face `image-text-to-text`, lo que implica un codificador visual acoplado al modelo de lenguaje y un proyector multimodal. El autor no detalla el numero de capas, dimensiones, mecanismo de atencion ni la composicion del entrenamiento del modelo base; toda la informacion disponible corresponde al proceso de cuantizacion, no al entrenamiento.

El proceso de cuantizacion es el elemento diferencial: se usan cuantizaciones I-Quant (IQ) construidas con llama.cpp y una importance matrix calibrada sobre el corpus `bartowski_v6`, que combina `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5` (chat multiturno), `openai/gsm8k` (matematicas con cadena de pensamiento) y `iamtarun/python_code_instructions_18k_alpaca` (codigo Python). La calibracion se ejecuta con `--chunks 40` y `--chunk 512`, es decir, unos 20.480 tokens, y el perfil se describe como tensor-protegido (`sota_protect`) para preservar los tensores mas sensibles. El proyector multimodal se maneja mediante el flujo `mmproj` de `llama-mtmd-cli`. Los valores por defecto de muestreo del modelo base son `temperature=1.0`, `top_p=0.95` y `top_k=64`; el formato de turnos de Gemma 4 usa las etiquetas `<|turn>system`, `<|turn>user` y `<|turn>model`, con tokens de parada `<turn|>` y `<eos>`.

## Capacidades
- Generacion de texto y razonamiento multimodal: entrada de imagen y texto con salida de texto (`image-text-to-text`), etiquetado tambien como `any-to-any`.
- Soporte de vision mediante el flujo `mmproj` de llama.cpp (`llama-mtmd-cli --mmproj-auto`).
- Tool calling y function calling nativo a traves de plantillas Jinja (`--jinja` en `llama-server`), con el corpus de calibracion incluyendo datos de llamadas a herramientas.
- Razonamiento de multiples pasos y cadenas de pensamiento (corpus CoT en la calibracion).
- Generacion de codigo (datos de instrucciones de codigo Python en la calibracion).
- Matematicas basicas y competencia aritmetica supervisada por calibracion con GSM8K.
- Despliegue local con API compatible con OpenAI a traves de `llama-server`, consumible desde Open WebUI o LM Studio.
- Capacidades multilingues: no disponibles (no se declaran idiomas en los metadatos ni en la model card).

## Casos de uso
- Asistente local con entrada de imagen: ejecutar `llama-mtmd-cli -hf ggufvault/gemma-4-E4B-i1-GGUF:IQ4_XS --mmproj-auto -ngl 99` en estaciones de trabajo para tareas de descripcion, lectura de capturas y analisis de imagenes con un modelo de 8B en menos de 7,5 GB de memoria.
- Automatizacion con tool calling en local: levantar `llama-server` con `--jinja` y exponer un endpoint compatible con OpenAI en `http://127.0.0.1:8080/v1` para que agentes o scripts llamen a funciones de forma determinista, sin depender de servicios en la nube.
- Prototipado de agentes multi-paso en portatiles: usar IQ3_M (5,56 GB, ~6,8 GB de memoria) en equipos con 8 GB de VRAM o con descarga parcial a CPU para desarrollar y depurar bucles de razonamiento antes de pasar a modelos mayores.
- Integracion en Docker y Self-hosted: el repositorio incluye un `Modelfile` de Ollama (`PARAMETER num_ctx 8192`, `temperature 0.7`, paradas `<turn|>` y `<eos>`) y un `config.yaml` de `llama-swap`, lo que permite arquitecturas de inferencia con un solo servidor para varios modelos.
- Asistencia de codigo y scripts: el modelo se calibro con instrucciones de Python (`python_code_instructions_18k_alpaca`), por lo que es adecuado como autocompletado o generacion de scripts en editor local, siempre que no se requieran ventanas de contexto muy grandes.
- Investigacion sobre calidad de cuantizacion: comparar IQ4_NL, IQ4_XS e IQ3_M frente a las K-Quants estaticas del repositorio hermano permite estudiar la relacion calidad/tamano con calibracion por importancia sobre una matriz de 20.480 tokens.
- Documentacion y chat interno con datos propios: el servidor local evita enviar imagenes o texto sensible a terceros, algo relevante para entornos con requisitos de privacidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

El autor unicamente declara comparativas cualitativas: IQ4_NL "supera a Q4_K_S a tamano similar", IQ3_M "supera a Q3_K_M mediante calibracion por importancia" y IQ4_XS como el mejor equilibrio entre exactitud, velocidad y memoria. No se aportan cifras de MMLU, GSM8K, HumanEval, MMMU ni perplejidad.

## Requisitos de hardware
- Memoria minima aperoximada (autor): IQ4_NL ~7,3 GB, IQ4_XS ~7,2 GB, IQ3_M ~6,8 GB.
- GPUs recomendadas: no disponible (el autor no publica listado de GPU concretas). Los requisitos de memoria indican que caben en GPUs de consumo de 8 GB, como la RTX 4060 Ti de 8 GB, la RTX 3070 de 8 GB o la RTX 4060 de 8 GB.
- Headroom limitado en 8 GB: con 7,2 GB minimos para IQ4_XS, quedan muy pocos megabytes para la cache KV y el `mmproj` en 8 GB; el autor propone `-c 8192` en sus ejemplos, configuracion que conviene validar en cada GPU.
- Offload: el comando de referencia usa `-ngl 99` (todas las capas en GPU), pensado para GPUs con la VRAM sufiente; alternativamente puede bajarse `-ngl` combinando GPU y RAM del sistema.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, `llama-server`), Ollama (via `Modelfile`), LM Studio, Jan, Open WebUI (conexion OpenAI-compatible), `llama-swap`.
- Latencia y throughput: no disponibles. No se publican mediciones de tokens por segundo.
- Descarga: `hf download ggufvault/gemma-4-E4B-i1-GGUF --include "gemma-4-E4B.i1-IQ4_XS.gguf" --local-dir ./`; si los pesos se dividen en fragmentos `00001-of-0000N.gguf`, debe pasarse solo el primero.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano en disco | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ggufvault/gemma-4-E4B-i1-GGUF (IQ4_XS) | 8,00B (model card) / 7,52B (metadatos) | GGUF iMatrix | 5,93 GB | no disponible | Apache 2.0 | Hugging Face, 6.216 descargas |
| ggufvault/gemma-4-E4B-GGUF (K-Quants) | mismos pesos base | GGUF estatico (Q4_K_M, Q5_K_M, Q6_K, Q8_0) | no disponible | no disponible | Apache 2.0 | Repositorio separado del mismo autor |
| google/gemma-4-E4B | 8,00B | safetensors (formato original) | no disponible | no disponible | Apache 2.0 | Repositorio del modelo base |

No se dispone de datos de rendimiento comparativo entre las tres variantes ni frente a modelos de otra familia del mismo rango de parametros, por lo que la comparativa no puede cerrarse con cifras de benchmarks.

## Limitaciones y advertencias
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada; al ser cuantizaciones, los sesgos son los del modelo base, no analizados aqui.
- Alucinacion: riesgo inherente no cuantificado; no hay evaluaciones de fidelidad publicadas. Las cuantizaciones de 3 bits (IQ3_M) suelen degradar mas la factualidad que las de 4 bits, pero el autor no aporta mediciones.
- Contexto: la longitud de contexto del modelo no esta declarada; los ejemplos usan 8.192 tokens, valor que puede no ser el maximo soportado.
- Idiomas: no se declara cobertura linguistica; aunque la familia Gemma suele ser multilingue, esta ficha no puede confirmar el soporte de idiomas concretos.
- Licencia: Apache 2.0 en los metadatos y en la model card; antes de uso comercial conviene revisar la licencia del modelo base `google/gemma-4-E4B`, ya que las familias Gemma han usado historicamente terminos propios.
- Precision numerica: los IQ3_M e IQ4_XS tienen perdida de calidad no medida; para tareas sensibles se recomienda IQ4_NL o subir a las K-Quants del repositorio hermano.
- Memoria: el margen en GPUs de 8 GB es inferior a 1 GB con las cuantizaciones recomendadas, lo que puede provocar OOM al aumentar el contexto, el batch o el tamano de imagen.
- Todo el soporte multimodal depende de `mmproj` y del flujo de llama.cpp; otros runtimes pueden no implementar todas las capacidades.
- La calibracion se hizo con aproximadamente 20.480 tokens, un volumen reducido; no hay garantia de preservar el rendimiento en dominios no representados (por ejemplo, idiomas distintos del ingles o imagenes de dominio medico).

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-E4B-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Repositorio hermano con K-Quants estaticas: https://huggingface.co/ggufvault/gemma-4-E4B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Archivos GGUF directos:
  - https://huggingface.co/ggufvault/gemma-4-E4B-i1-GGUF/resolve/main/gemma-4-E4B.i1-IQ4_NL.gguf
  - https://huggingface.co/ggufvault/gemma-4-E4B-i1-GGUF/resolve/main/gemma-4-E4B.i1-IQ4_XS.gguf
  - https://huggingface.co/ggufvault/gemma-4-E4B-i1-GGUF/resolve/main/gemma-4-E4B.i1-IQ3_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Activos de marca del autor: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
- Articulos o demos adicionales: no disponible
