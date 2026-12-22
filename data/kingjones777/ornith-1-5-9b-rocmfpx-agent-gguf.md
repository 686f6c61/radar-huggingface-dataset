# kingjones777/Ornith-1.5-9B-ROCmFPX-AGENT-GGUF

## Resumen

Ornith-1.5-9B-ROCmFPX-AGENT-GGUF es una cuantizacion en formato GGUF del modelo multimodal Ornith-1.5-9B (desarrollado por ornith-ai), publicada por el usuario kingjones777 y optimizada especificamente para GPUs AMD Strix Halo (arquitectura gfx1151, Ryzen AI Max+ 395 con 128 GB de memoria unificada). El modelo base tiene 8.953.803.264 parametros (aproximadamente 9B) y pipeline image-text-to-text, por lo que acepta imagenes y texto como entrada y genera texto.

La particularidad de esta publicacion es el uso de tipos de tensor ROCmFP4 y ROCmFPX (ftypes 111, 114 y 115), que no existen en llama.cpp mainline y requieren el fork ROCmFPX o el motor Super Roc. La variante AGENT (ftype 115, `Q8_0_ROCMFPX_AGENT`) mantiene tensores de atencion y la cabeza de salida (`output.weight`) en Q8_0 para preservar la fidelidad en tool calling, con un coste de velocidad de aproximadamente el 60 % respecto a las cuantizaciones de 4 bits.

Es relevante ahora porque demuestra una via practica de ejecutar un modelo de 9B con contexto de 131.072 tokens y vision en hardware AMD de consumo (Strix Halo), con velocidades medidas de 1.642-1.693 tok/s en prompt processing y 22-24 tok/s en generacion, sin depender de CUDA ni de GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (cargados y verificados en la medicion) |
| Tipos de cuantizacion | GGUF con ftypes propietarios: 111 (`Q8_0_ROCMFPX`), 114 (`Q6_0_ROCMFPX_AGENT`), 115 (`Q8_0_ROCMFPX_AGENT`); tambien 102 COHERENT, 104 FAST_COHERENT y 106 STRIX_LEAN |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere build de llama.cpp con soporte ROCmFPX); proyector multimodal en `mmproj-Ornith-1.5-9B-BF16.gguf` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Ornith-1.5-9B (numero de capas, tipo de atencion, dimensiones ocultas, uso de atencion lineal o hibrida) ni sobre su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo unico verificable en la informacion proporcionada es que se trata de un modelo multimodal de tipo image-text-to-text con `tie_word_embeddings` en falso, es decir, con una matriz `output.weight` independiente de los embeddings de entrada, lo que permite aplicar proteccion de cabeza de salida durante la cuantizacion.

El trabajo tecnico de esta publicacion se centra en la cuantizacion: los artefactos se reabrieron tras cuantizar y se leyo la cabecera con un parser independiente para confirmar los tipos de tensor. En las variantes de 8 bits, tanto `token_embd.weight` como `output.weight` quedan en Q8_0; en las variantes de 4-6 bits, `output.weight` se protege en Q6_K aunque los embeddings bajen a Q5_K o Q6_K. El autor advierte que la proteccion de cabeza no es automatica por el nombre del ftype: debe solicitarse y verificarse en el archivo.

Un detalle relevante: el `config.json` del modelo base declara `mtp_num_hidden_layers: 1`, pero los safetensors publicados no contienen pesos MTP y el GGUF convertido no tiene la clave `nextn_predict_layers`, por lo que la decodificacion especulativa no esta disponible con este modelo.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Comprension de imagenes (pipeline image-text-to-text; la prueba de vision figura como "pass" en las mediciones del autor).
- Tool calling / function calling: el autor reporta 7/8 en llamadas requeridas y 7/8 en modo automatico.
- Modo de razonamiento opcional mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Capacidades de agente y razonamiento multi-paso, segun los tags del repositorio ("agent", "multimodal").
- Reutilizacion de cache de prompt: en la medicion, 6.946 de 6.985 tokens del segundo turno se sirvieron desde cache.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes locales con tool calling en estaciones de trabajo AMD: el modelo puede orquestar llamadas a funciones (busqueda, ejecucion de codigo, APIs) en un entorno sin GPU NVIDIA, usando el motor Super Roc o el fork ROCmFPX sobre Strix Halo con 128 GB de memoria unificada.
- Analisis de documentos e imagenes en local: al aceptar imagen y texto, sirve para extraer informacion de capturas, diagramas o PDFs renderizados manteniendo los datos en el equipo, algo relevante en entornos con requisitos de privacidad.
- Asistente de programacion con contexto largo: con 131.072 tokens de ventana puede cargar repositorios medianos o ficheros extensos; el autor mide 24,3 tok/s en generacion de codigo, suficiente para autocompletado interactivo y revisiones.
- Procesamiento por lotes de conversaciones largas: la cache de prompt (6.946/6.985 tokens reutilizados en el segundo turno) reduce el coste de conversaciones multi-turno con system prompts extensos.
- Prototipado de pipelines multimodales en investigacion: permite validar flujos image-text-to-text con un modelo de 9B y licencia Apache 2.0 antes de escalar a modelos mayores.
- Despliegue en portatiles o mini-PCs con Ryzen AI Max+ 395: el modelo cabe en memoria unificada y se sirve via `superroc serve` con API compatible con endpoints, integrándose con Lemonade como cliente de chat.
- Evaluacion de cuantizaciones ROCmFP4/FPX: este repositorio sirve como referencia para comparar ftypes (111, 114, 115) y medir el impacto de la proteccion de cabeza en la fidelidad de tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica mediciones de inferencia propias en Ryzen AI Max+ 395 (128 GB, ROCm 7.13.0, Super Roc 0.20.2, una peticion a la vez, medidas el 2026-11-24):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 3 s |
| Prompt tok/s (p1k) | 1.642,2 |
| Prompt tok/s (p8k) | 1.693,5 |
| Generacion tok/s (p1k) | 24,16 |
| Generacion tok/s (p8k) | 23,07 |
| Generacion de codigo tok/s | 24,3 (media de 2 prompts) |
| Tool calls (requeridas / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheado / prompt) | 6.946 / 6.985 tokens |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Drafter | off |

Mediciones de decodificacion por variante (mediana de 5 ejecuciones, 2 warm-ups descartados, 300 tokens, mismo prompt):

| Cuantizacion (ftype) | Mediana tok/s |
|---|---|
| 114 (`Q6_0_ROCMFPX_AGENT`, 7,90 GiB, 7,58 BPW) | 22,13 |
| 111 (`Q8_0_ROCMFPX`, 8,67 GiB, 8,31 BPW) | 22,00 |
| 115 (`Q8_0_ROCMFPX_AGENT`, 8,77 GiB, 8,41 BPW) | 22,16 |

## Requisitos de hardware

- VRAM/memoria: las variantes de 8 bits ocupan entre 7,90 GiB y 8,77 GiB de pesos; el proyector multimodal BF16 y la cache KV para 131.072 tokens anaden memoria adicional no cuantificada en la informacion disponible.
- GPU objetivo principal: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada.
- GPUs compatibles en preview: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201). No hay velocidades publicadas para estas chips.
- Si la GPU tiene menos memoria que el modelo, algunas capas pueden residir en memoria de sistema a menor velocidad.
- No es compatible con llama.cpp mainline, Ollama ni LM Studio: los tipos `Q4_0_ROCMFP4_*` y `Q*_0_ROCMFPX*` no existen en el codigo principal.
- Motores de despliegue: Super Roc (`superroc serve`, con API de endpoints) y builds de llama.cpp con ROCmFPX; integracion con Lemonade via `lemonade pull` y `lemonade chat`.
- Latencia y throughput medidos: 1.642-1.693 tok/s de prompt processing y 22-24 tok/s de generacion en Strix Halo, con una sola peticion concurrente. No hay datos de concurrencia ni de latencia p99.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de otros modelos en la informacion proporcionada, por lo que la comparacion se limita a dimensiones estructurales conocidas de alternativas de tamano similar. Los valores de rendimiento de las alternativas no estan disponibles en este material.

| Modelo | Parametros | Contexto | Licencia | Formato/ejecucion en AMD Strix Halo |
|---|---|---|---|---|
| Ornith-1.5-9B-ROCmFPX-AGENT (esta ficha) | ~9B | 131.072 | Apache 2.0 | GGUF con ftypes ROCmFP4/FPX; requiere Super Roc o fork ROCmFPX |
| Ornith-1.5-9B (base, ornith-ai) | ~9B | no disponible | Apache 2.0 | Safetensors; requiere runtime con soporte del modelo |
| Ornith-1.5-9B-GGUF (base en GGUF) | ~9B | no disponible | Apache 2.0 | GGUF estandar; compatible con llama.cpp mainline |
| Alternativas multimodales de ~9B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Compatibilidad restringida: los archivos no cargan en llama.cpp mainline, Ollama ni LM Studio; exigen un build con soporte ROCmFPX o el motor Super Roc. Esto invalida el uso en la mayoria de despliegues estandar.
- Decodificacion especulativa no disponible: el modelo base declara `mtp_num_hidden_layers: 1`, pero no hay pesos MTP publicados ni la clave `nextn_predict_layers` en el GGUF, por lo que el beneficio del enrutado AGENT no puede demostrarse con un drafter.
- Las variantes de 8 bits corren a ~22 tok/s, aproximadamente el 60 % de la velocidad de las de 4 bits; `Q6_0_ROCMFPX_AGENT` no es un punto intermedio (7,58 BPW).
- La proteccion de cabeza de salida no es automatica: los ftypes por defecto pueden emitir `output.weight` en 4 bits; hay que solicitarla y verificarla.
- Rendimiento medido solo en Ryzen AI Max+ 395 con una peticion concurrente; no hay datos de concurrencia, latencia bajo carga ni de otras GPUs AMD.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas (MMLU, HumanEval, GSM8K) en la informacion disponible; la fiabilidad en tool calling es 7/8 en las pruebas del autor, es decir, hay fallos.
- Licencia Apache 2.0 en el modelo base y en esta cuantizacion, permisiva para uso comercial, pero las herramientas de ejecucion (fork ROCmFPX, Super Roc) tienen sus propias condiciones que deben revisarse.
- El repositorio ocupa 28,1 GB, muy por encima del tamano de una sola variante, por lo que conviene descargar solo el archivo GGUF y el mmproj necesarios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Ornith-1.5-9B-ROCmFPX-AGENT-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Modelo base en GGUF: https://huggingface.co/ornith-ai/Ornith-1.5-9B-GGUF
- ROCmFPX (fork de llama.cpp con tipos FP4/FP8 para AMD): https://github.com/charlie12345/ROCmFPX
- Super Roc (motor de inferencia para Strix Halo): https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad AMD: https://github.com/kingjones30/superroc/issues/4
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
