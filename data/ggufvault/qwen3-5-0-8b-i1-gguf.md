# ggufvault/Qwen3.5-0.8B-i1-GGUF

## Resumen

Qwen3.5-0.8B-i1-GGUF es el paquete de cuantizaciones GGUF de tipo iMatrix (perfiles `IQ4_NL`, `IQ4_XS` e `IQ3_M`) generado por ggufvault a partir del modelo multimodal Qwen/Qwen3.5-0.8B, desarrollado por el equipo Qwen de Alibaba. El modelo resuelve el problema de ejecutar un modelo vision-lenguaje de menos de mil millones de parámetros en hardware de consumo, manteniendo calidad de cuantizacion mediante pesos calibrados con una matriz de importancia en lugar de una cuantizacion uniforme.

El modelo base tiene 772.845.888 parámetros según los metadatos del Hub (el autor indica 873M en su ficha), usa la arquitectura `Qwen3_5ForConditionalGeneration` y acepta entradas de imagen y texto (`image-text-to-text`). Al estar en formato GGUF con proyección multimodal `mmproj`, se puede desplegar con llama.cpp, Ollama, LM Studio, Jan u Open WebUI sin GPU dedicada. El repositorio ocupa 1,8 GB y se publica bajo licencia Apache 2.0.

La relevancia actual es practica: es una de las pocas combinaciones disponibles de un modelo multimodal de 0,8B con cuantizaciones iMatrix y plantilla de chat con soporte de razonamiento y de llamadas a herramientas, lo que permite ejecutar visión y texto en portátiles y equipos de gama media con un consumo de memoria muy bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer multimodal imagen-texto), familias de layers y detalles internos no disponibles |
| Parametros totales | 772.845.888 según metadatos del Hub (el autor declara 873M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (perfil iMatrix i1-GGUF); las variantes Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en un repositorio aparte |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivo `mmproj` para la torre de visión; el modelo base esta en safetensors |

## Arquitectura y entrenamiento

Se trata de una cuantizacion, no de un entrenamiento nuevo: los pesos provienen de Qwen/Qwen3.5-0.8B, cuyo linaje upstream es Qwen/Qwen3.5-0.8B-Base. La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, un modelo causal multimodal que procesa texto e imágenes mediante tokens especiales de visión (`vision_start`, `image_pad`, `vision_end`, y equivalentes para vídeo). La torre de visión se distribuye como proyección `mmproj`, necesaria para que llama.cpp pueda procesar imágenes.

El proceso de cuantizacion usa iMatrix ponderada con `llama.cpp`: se calcula una matriz de importancia sobre un corpus de calibracion y se protegen los tensores sensibles (`sota_protect`), con corpus de referencia `bartowski_v6` (mezcla híbrida de chat, herramientas, código y cadena de pensamiento). La composición del dataset de calibracion es `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parámetros de calibracion son `--chunks 40` y `--chunk 512`, es decir, unos 20.480 tokens. No se dispone de datos sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional con plantilla ChatML de Qwen, lista para razonamiento (etiquetas think) y para `--jinja`.
- Comprension de imágenes (image-text-to-text) y soporte de entradas de vídeo según la plantilla Jinja embebida.
- Llamada a herramientas y funciones en formato `<tool_call>` con bloque `<tools>` en el mensaje de sistema.
- Modo conversacional multi-turno con roles system, user y assistant.
- Capacidades de código y matematicas derivadas del modelo base, aunque no se publican benchmarks que las cuantifiquen.
- No se documenta soporte de audio.
- Idiomas: no disponibles.

## Casos de uso

- Asistente local de accesibilidad: el modelo puede describir imagenes capturadas por camara o portapapeles en tiempo real y responder preguntas sobre ellas, ejecutandose en un portatil sin GPU dedicada con cuantizacion IQ4_XS.
- Clasificacion y extraccion de datos de recibos o formularios: se envia la imagen y se pide un JSON estructurado; el tamaño de 0,8B permite procesar lotes en CPU con latencia baja.
- Chat de soporte integrado en escritorio: con plantilla ChatML y soporte de `<tool_call>` se pueden encadenar consultas a una base de datos o API interna desde LM Studio u Ollama.
- Automatizacion de agentes locales: el soporte de tool calling y el modo de razonamiento permiten construir cadenas multi-paso que consultan herramientas del sistema (lectura de archivos, busqueda) sin salir del equipo.
- Prototipado rapido de pipelines multimodales: los archivos GGUF con `mmproj` se cargan directamente en llama.cpp y sirven para validar flujos de visión antes de escalar a modelos mayores.
- Educacion y demos offline: sirve como modelo de ejemplo para talleres sobre cuantizacion GGUF e iMatrix, ya que el repositorio documenta el corpus de calibracion y los parametros usados.
- Filtrado previo de imagenes en pipelines de datos: etiquetado automatico de capturas y generacion de descripciones cortas antes de pasar a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor etiqueta el repositorio con `eval-results`, pero no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numericas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: con cuantizacion IQ4 de 0,8B el archivo principal ronda 0,5-0,6 GB, mas el `mmproj` (unos cientos de MB); el conjunto completo cabe en menos de 1 GB de memoria.
- GPU recomendadas: cualquier GPU con 4 GB o mas (RTX 3050, RTX 4060, RTX 4090, A100, H100); en la practica el modelo esta limitado por CPU y ancho de banda, no por computo.
- Cabe en GPU de consumo y tambien en CPU: con 2-4 GB de RAM libre es viable en portatiles; con cuantizacion IQ3_M el uso baja aun mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; para vision hay que cargar el archivo `mmproj` junto al GGUF principal.
- Latencia y throughput: no disponibles; no se publican mediciones.
- El repositorio completo ocupa 1,8 GB, pero solo se descarga la variante elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-0.8B (i1-GGUF) | 772,8M (873M declarados) | no disponible | Si (imagen y vídeo) | Apache 2.0 | GGUF + mmproj | Hugging Face (ggufvault) |
| Qwen/Qwen3.5-0.8B | 772,8M | no disponible | Si | Apache 2.0 | safetensors | Hugging Face (oficial) |
| ggufvault/Qwen3.5-0.8B-GGUF | 772,8M | no disponible | Si | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Hugging Face (ggufvault) |
| Modelos comparables de otras familias de 0,5-1B | no disponibles | no disponibles | no disponibles | no disponibles | no disponibles | no disponibles |

La diferencia principal frente al repositorio oficial es el formato ejecutable y frente al otro repositorio de ggufvault, el esquema de cuantizacion (iMatrix frente a K-quants estandar).

## Limitaciones y advertencias

- Sesgos: no hay informacion sobre sesgos del modelo base ni sobre el impacto de la cuantizacion en ellos.
- Alucinacion: con 0,8B de parametros y cuantizacion de 4 bits, la tasa de alucinacion en tareas de conocimiento factual es previsiblemente alta; conviene limitar el uso a tareas acotadas o con verificacion.
- Contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial; no obstante, las cuantizaciones derivadas deben mantener la misma licencia.
- Cuantizacion iMatrix: los archivos son de tipo IQ4 e IQ3, con perdida perceptible frente a safetensors; para tareas sensibles conviene comparar con Q8_0 del repositorio hermano.
- Vision: sin el archivo `mmproj` cargado el modelo solo procesa texto; es un error frecuente de configuracion.
- Plantilla de chat: el repositorio embebe la plantilla Jinja de Qwen3.5 (7.755 caracteres) y requiere `--jinja` en llama.cpp; cargarla mal rompe el formato de tool calling.
- Produccion: no se aportan mediciones de latencia ni de calidad tras la cuantizacion, por lo que cualquier despliegue productivo deberia validarse con una evaluacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-0.8B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base (upstream Base): https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Repositorio hermano con K-quants: https://huggingface.co/ggufvault/Qwen3.5-0.8B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets de calibracion citados:
  - https://huggingface.co/datasets/teknium/OpenHermes-2.5
  - https://huggingface.co/datasets/openai/gsm8k
  - https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
