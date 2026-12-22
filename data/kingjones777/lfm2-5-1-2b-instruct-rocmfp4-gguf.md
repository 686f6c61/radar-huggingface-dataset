# kingjones777/LFM2.5-1.2B-Instruct-ROCmFP4-GGUF

## Resumen

LFM2.5-1.2B-Instruct-ROCmFP4-GGUF es una cuantizacion en formato ROCmFP4 de 4 bits del modelo instruct LiquidAI/LFM2.5-1.2B-Instruct, publicada por el usuario kingjones777. El modelo base lo desarrolla Liquid AI y emplea la arquitectura LFM2 (familia de modelos compactos de Liquid AI), con 1.2B parametros y una ventana de contexto de 128.000 tokens. Esta version concreta esta pensada para ejecutarse en GPUs AMD con arquitectura gfx1151 (Ryzen AI Max+ 395 / Radeon 8060S, conocida como Strix Halo) mediante el motor de inferencia Super Roc, un fork de llama.cpp con soporte para los formatos ROCm-FP4.

Su relevancia practica radica en que permite ejecutar un modelo conversacional de 1.2B con contexto muy largo en hardware AMD de consumo o de clase workstation con memoria unificada, a velocidades de generacion superiores a 200 tokens por segundo segun las mediciones del autor. El archivo GGUF ocupa 695.755.456 bytes (0,65 GiB) y contiene 148 tensores, con 92 tensores en ROCmFP4, 55 en F32 y 1 en Q6_K (el embedding de tokens, que esta atado a la proyeccion de salida).

La ficha describe tanto el modelo base como la cuantizacion especifica, indicando explicitamente que no hay mediciones de calidad publicadas para este archivo concreto y que las cifras de rendimiento proceden de un unico entorno de pruebas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm2 (familia LFM2 de Liquid AI) |
| Parametros totales | 1.2B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | ROCmFP4 (4 bits, formato de runtime de ROCmFPX), Q6_K para el embedding atado, F32 para 55 tensores |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (ftype 102, Q4_0_ROCMFP4_COHERENT; el archivo LEAN tiene ftype 101 e identico tipado de tensores) |
| Tamano del archivo | 695.755.456 bytes (0,65 GiB) |
| Numero de tensores | 148 |
| Repo | 1,4 GB en total |
| Motor de inferencia | Super Roc (fork de llama.cpp con ROCmFPX); tambien compatible via Lemonade |

## Arquitectura y entrenamiento

La arquitectura es `lfm2`, la familia de modelos compactos de Liquid AI. La informacion disponible no detalla la composicion interna de capas, el numero de tokens de entrenamiento, la mezcla del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se documenta si la arquitectura incorpora mecanismos hibridos o de atencion lineal; el dato disponible se limita a la etiqueta `lfm2` y a la ventana de contexto de 128.000 tokens.

La innovacion tecnica destacable de esta ficha no esta en el modelo base, sino en la cuantizacion: es la primera build ROCmFP4 de un checkpoint LFM2.5 segun la comparacion del autor con los GGUF publicos existentes (LiquidAI, unsloth y otros), que emplean k-quants estandar. ROCmFP4 es un formato de tensores en tiempo de ejecucion que solo existe en el fork ROCmFPX de llama.cpp. El archivo tiene el embedding de tokens atado a la proyeccion de salida (`token_embd.weight`), por lo que no existe un tensor `output.weight` separado; por esa razon los niveles LEAN (ftype 101) y COHERENT (ftype 102) producen tipado de tensores y tamano identicos en este checkpoint, y solo se publica un archivo. El autor indica que no hay medicion de calidad registrada para este archivo.

## Capacidades

- Generacion de texto conversacional en modo instruct, con soporte de plantilla de chat y modo de razonamiento opcional mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Tool calling / function calling: el autor reporta 7/7 llamadas correctas con `tool_choice` en modo required y en modo auto en el benchmark de 6 prompts, y 7/8 / 7/8 en la medicion de release 0.20.0.
- Generacion de codigo: medida especificamente en el benchmark del autor (6 prompts de codigo, hasta 256 tokens cada uno).
- Contexto largo de hasta 128.000 tokens, con cache de prompt (en la medicion de turno 2 se reutilizaron 4833 de 4853 tokens).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente local en un Ryzen AI Max+ 395: el modelo cabe holgadamente en los 128 GB de memoria unificada del chip y genera a mas de 200 tok/s, lo que permite un asistente conversacional interactivo sin GPU dedicada ni conexion a la nube.
- Procesamiento de documentos largos: con 128.000 tokens de contexto y cache de prompt, se pueden cargar contratos, informes o bases de codigo completas y hacer preguntas sobre ellas reutilizando el prefijo cacheado en turnos sucesivos.
- Generacion de codigo asistida en IDE local: el modelo alcanza 202-223 tok/s en generacion de codigo segun las mediciones del autor, suficiente para autocompletado y generacion de funciones en un flujo de desarrollo sin latencia de red.
- Agentes con tool calling: los resultados de 7/7 llamadas correctas en modo required y auto indican que el modelo puede integrarse en pipelines de agentes que invocan herramientas externas (APIs, busqueda, ejecucion de comandos) dentro de un bucle multi-paso.
- Despliegue en estaciones de trabajo AMD con memoria limitada: al ocupar 0,65 GiB el archivo, se puede servir junto a otros modelos en la misma GPU, o ejecutarse en GPUs RDNA 3/RDNA 3.5/RDNA 4 con la build preview de Super Roc, dejando capas en memoria del sistema si falta VRAM.
- Integracion via Lemonade: el autor documenta un flujo de configuracion con `lemonade config set`, `lemonade pull` y `lemonade chat`, orientado a entornos de usuario final que quieren un chat local sin gestionar llama.cpp manualmente.
- Evaluacion de cuantizaciones ROCmFP4: el archivo sirve como referencia para medir el impacto del formato ROCmFP4 frente a k-quants en modelos pequenos, aunque el autor advierte que no hay medicion de calidad registrada.

## Benchmarks y rendimiento

Las cifras siguientes son mediciones de throughput del autor en un AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, ROCm 7.13.0, una peticion a la vez, temperatura 0 y cache de prompt fria. No son benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.): no se han publicado resultados de benchmarks de calidad en la informacion disponible.

| Medicion | Resultado |
|---|---|
| Procesamiento de prompt, 1585 tokens | 6992,6 tok/s |
| Generacion tras ese prompt (hasta 256 tokens) | 210,7 tok/s |
| Generacion de codigo, 6 prompts, media (rango) | 223,3 tok/s (222,6-223,9) |
| Llamadas a herramienta correctas, required / auto | 7/7 / 7/7 |
| Generacion, `llama-cli -ngl 999 -fa on -c 512 -n 64` | 227,1 t/s |
| Generacion, benchmark de 3 repeticiones a `-c 2048 -n 512` | 222,5 t/s |
| Release 0.20.0: prompt processing | 5303,6 tok/s |
| Release 0.20.0: generacion | 198,69 tok/s |
| Release 0.20.0: generacion de codigo | 202,2 tok/s (media de 2 prompts) |
| Release 0.20.0: prompt tok/s (p1k / p8k) | 5303,6 / 3344,4 |
| Release 0.20.0: generacion tok/s (p1k / p8k) | 198,69 / 158,39 |
| Release 0.20.0: tiempo de carga | 1 s |
| Release 0.20.0: cache de prompt turno 2 | 4833 / 4853 tokens |
| Release 0.20.0: contexto cargado | 128.000 tokens |
| Release 0.20.0: drafter | off |

## Requisitos de hardware

- VRAM/memoria estimada: el archivo pesa 0,65 GiB, por lo que la inferencia completa cabe en menos de 1 GB de memoria de GPU, mas el overhead del runtime y la cache KV para el contexto configurado.
- GPU objetivo: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151, Strix Halo). Es el chip para el que Super Roc esta optimizado.
- Otras GPUs AMD: build preview para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201). El autor no publica velocidades para estos chips.
- Si la GPU tiene menos memoria que el modelo, Super Roc puede mantener algunas capas en memoria del sistema a menor velocidad.
- GPUs NVIDIA: no disponible; el formato ROCmFP4 depende de ROCmFPX y no se documenta soporte en CUDA.
- Despliegue: Super Roc (`superroc serve ... llm --model ... --context 128000`), Lemonade (configurando `llamacpp.rocm_bin`), y llama.cpp con el fork ROCmFPX.
- Latencia y throughput: ver tabla de benchmarks; en Strix Halo se miden 198-227 tok/s de generacion y 3344-6992 tok/s de procesamiento de prompt segun el tamano de prompt y la version del motor.

## Comparativa con modelos similares

La informacion disponible no incluye datos de rendimiento de modelos comparables, por lo que la comparativa se limita a caracteristicas verificables del propio archivo frente al modelo base.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-ROCmFP4-GGUF (este) | 1.2B | 128.000 | GGUF ROCmFP4 (0,65 GiB) | lfm1.0 | Hugging Face, 324 descargas |
| LiquidAI/LFM2.5-1.2B-Instruct | 1.2B | 128.000 | safetensors (modelo base) | lfm1.0 | Hugging Face |
| GGUF de LFM2.5-1.2B-Instruct de LiquidAI y unsloth | 1.2B | 128.000 | GGUF k-quants estandar | lfm1.0 | Hugging Face |

El autor afirma que esta es la primera build ROCmFP4 de un checkpoint LFM2.5 y que el resto de GGUF publicos usan k-quants estandar; se trata de una comparacion de contenido del repositorio, sin ejecucion ni benchmark de terceros.

## Limitaciones y advertencias

- No hay medicion de calidad publicada para este archivo: el autor lo indica explicitamente ("No quality measurement for this file is recorded yet"). Las cifras disponibles son solo de velocidad y de acierto en tool calling.
- Las mediciones de rendimiento proceden de un unico entorno (Ryzen AI Max+ 395, 128 GB, ROCm 7.13.0, una peticion a la vez, temperatura 0) y no deben extrapolarse a otros chips ni a cargas concurrentes.
- El formato ROCmFP4 solo existe en el fork ROCmFPX de llama.cpp; no es un GGUF estandar y no se ejecutara en builds convencionales de llama.cpp, Ollama ni vLLM sin ese soporte.
- El soporte para GPUs AMD distintas de gfx1151 es una build preview sin velocidades publicadas; el autor pide reportes de que funciona y que falla.
- Licencia lfm1.0 (license: other): es necesario revisar los terminos del archivo LICENSE del modelo base antes de cualquier uso comercial.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento en castellano ni en otros idiomas distintos del ingles.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; al tratarse de un modelo de 1.2B, la capacidad de razonamiento y la fiabilidad factual son limitadas en comparacion con modelos de mayor tamano.
- El contexto de 128.000 tokens se anuncia, pero el impacto de la longitud de contexto en la calidad no esta medido en esta ficha.
- El modelo base esta atado a un embedding compartido con la proyeccion de salida, lo que limita las opciones de cuantizacion diferenciada de esa capa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/LFM2.5-1.2B-Instruct-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct/blob/main/LICENSE
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build preview para otras GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad: https://github.com/kingjones30/superroc/issues/4
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX (formatos ROCm-FP4 y fork de llama.cpp): https://github.com/charlie12345/ROCmFPX
