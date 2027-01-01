# FrugalSDCPP/Text-Encoders-INT8-INT4

## Resumen

Text-Encoders-INT8-INT4 es un repositorio de cuantizaciones de encoders de texto (text encoders) publicadas por el usuario FrugalSDCPP para su proyecto FrugalSDCPP, un fork o utilidad basada en stable-diffusion.cpp. El repositorio agrupa copias cuantizadas a 8 y 4 bits de cinco encoders distintos: Qwen3-4B, Qwen3-8B, Qwen3-VL-4B-Instruct, Qwen3-VL-8B-Instruct y T5-XXL (t5-v1_1-xxl). No se trata, por tanto, de un modelo generativo nuevo, sino de pesos comprimidos de modelos base de terceros.

El propósito es reducir el consumo de memoria de los encoders que procesan el prompt en modelos de generación de imágenes y vídeo (Z-Image Turbo, FLUX, Krea 2, Ideogram 4.6, Boogu Image, LTX-2.3, entre otros) cuando se ejecutan con stable-diffusion.cpp. Las cuantizaciones se generan directamente desde los pesos originales en bf16 o fp16, no desde copias previamente comprimidas en fp8, y usan el formato `comfy_quant` (convrot) de ComfyUI. El repositorio ocupa 55,3 GB en total.

La relevancia de esta publicación es práctica: permite ejecutar pipelines de difusión en máquinas con 16 GB de RAM o menos eligiendo las variantes int4, además de ofrecer una alternativa verificable (con checksums SHA256) a las cuantizaciones publicadas en repositorios de Comfy-Org y otros autores. La licencia es Apache 2.0, idéntica a la de los modelos originales de Qwen y Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Qwen3, Qwen3-VL y T5 v1.1), cuantizado |
| Parametros totales | Variable por fichero: 4B (Qwen3-4B y Qwen3-VL-4B), 8B (Qwen3-8B y Qwen3-VL-8B) y ~11B (T5-XXL) |
| Parametros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT8 e INT4, en formato `comfy_quant` (convrot) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con layout `comfy_quant`) |

Tamaños de fichero publicados en el repositorio:

| Modelo destino | INT8 | INT4 | Original bf16/fp16 |
|---|---|---|---|
| Z-Image Turbo (Qwen3-4B) | 4,42 GB | 2,60 GB | 8,04 GB |
| FLUX.3 Image klein, Krea 2 Turbo (Qwen3-VL-4B) | 4,84 GB | 2,81 GB | 8,88 GB |
| Ideogram 4.6, Boogu Image Turbo/Edit Turbo (Qwen3-VL-8B) | 10,43 GB | 6,88 GB | 17,53 GB |
| FLUX.2 klein 9B (Qwen3-8B) | 9,44 GB | 5,97 GB | 16,38 GB |
| FLUX.1 Kontext dev (T5-XXL) | 5,03 GB | 2,85 GB | 9,79 GB (fp16) |

## Arquitectura y entrenamiento

El repositorio no contiene modelos entrenados desde cero ni una arquitectura propia. Cada fichero es una copia cuantizada de un encoder de texto de terceros: los cuatro Qwen (Qwen3-4B, Qwen3-8B, Qwen3-VL-4B-Instruct y Qwen3-VL-8B-Instruct) y el T5-XXL de Google. La cuantizacion se aplica directamente desde los pesos originales en bf16 (Qwen) o fp16 (T5), lo que según el autor evita la degradación acumulada de partir de copias en fp8 u otras compresiones previas.

Los ficheros usan el layout `comfy_quant` (convrot) de ComfyUI, lo que facilita la carga en stable-diffusion.cpp y en herramientas compatibles con ComfyUI. El repositorio incluye un archivo `SHA256SUMS` para verificar la integridad de los pesos. No se documentan detalles de entrenamiento, ajuste fino ni datos de calibracion empleados en la cuantizacion; el autor indica únicamente que los pesos provienen de los encoders originales sin modificar el procedimiento de entrenamiento de estos.

## Capacidades

- Cuantizacion de encoders de texto orientados a generación de imágenes y vídeo, no a generación de texto conversacional.
- Procesamiento de prompts (tokenizacion y embeddings) para los modelos de difusión indicados.
- Dos niveles de compresion: int8 (mas fiel al original) e int4 (menor consumo de memoria; segun el autor, la imagen resultante es igual de limpia pero con detalles ligeramente distintos).
- Compatibilidad cruzada: las variantes int8 e int4 funcionan con modelos de imagen cuantizados tanto a int8 como a int4.
- Deteccion automatica por parte de FrugalSDCPP: basta colocar el archivo en `models/text_encoders` y la herramienta selecciona el encoder correcto.
- Integridad verificable mediante `SHA256SUMS`.
- No se documentan capacidades multilingues, de tool calling, de agentes ni modos de razonamiento especificos; estas dependen de los modelos base y no estan detalladas en la informacion disponible.

## Casos de uso

- Generacion local de imagenes con FLUX.2 klein 9B en equipos con 16 GB de VRAM: usar `qwen_3_8b_fsdcpp_int4.safetensors` (5,97 GB) en lugar del encoder bf16 (16,38 GB) reduce a la mitad el peso del text encoder y deja espacio para el modelo de difusion y los buffers de activacion.
- Ejecucion de Z-Image Turbo en portatiles con 16 GB de RAM o menos: el archivo `qwen_3_4b_fsdcpp_int4.safetensors` (2,60 GB) permite montar el pipeline completo en memoria, escenario que no es viable con el encoder original de 8,04 GB.
- Flujos de edicion de imagen con FLUX.1 Kontext dev: el encoder T5-XXL INT4 (2,85 GB) sustituye al fp16 (9,79 GB) en maquinas de consumo; el autor recuerda que este pipeline tambien necesita `clip_l.safetensors`.
- Produccion con Ideogram 4.6 o Boogu Image: las variantes INT8 de Qwen3-VL-8B (10,43 GB) y INT4 (6,88 GB) permiten servir el encoder en tarjetas de 24 GB (RTX 4090, L4, A5000) sin recurrir a fp8 precomprimido.
- Generacion de video con LTX-2.3: el repositorio enlaza a una pagina separada para Gemma 3 12B (INT8 13,50 GB, INT4 8,05 GB) con una licencia distinta, necesaria para ese pipeline.
- Despliegue en estudios o prototipos donde se quiere auditar la procedencia de los pesos: los ficheros se generan desde los bf16/fp16 originales y el repositorio incluye `NOTICE` describing los cambios y `SHA256SUMS` para verificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no aporta metricas de calidad de imagen (FID, CLIP score, etc.) comparando las versiones INT8, INT4 y bf16; solo una afirmacion cualitativa de que int8 es mas fiel al original e int4 produce imagenes "igual de limpias pero con detalles ligeramente distintos".

## Requisitos de hardware

- VRAM/RAM necesaria segun fichero (solo pesos del text encoder, sin contar el modelo de difusion ni activaciones): entre 2,60 GB (Qwen3-4B INT4) y 10,43 GB (Qwen3-VL-8B INT8).
- GPU recomendadas para el encoder Qwen3-VL-8B (INT8): tarjetas de 24 GB como RTX 4090, RTX 3090, L4 o A5000. Para la variante INT4 (6,88 GB) cabe en tarjetas de 12 GB como RTX 3060 12 GB o RTX 4070, siempre que el modelo de difusion se cargue en otra fase o con offload.
- GPU recomendadas para Qwen3-4B y Qwen3-VL-4B: las versiones INT4 (2,60-2,81 GB) caben en tarjetas de 8 GB (RTX 3070, RTX 4060) y en GPUs integradas con 16 GB de RAM compartida.
- Restriccion indicada por el autor: elegir INT4 cuando el equipo tenga 16 GB de RAM o menos.
- Opciones de despliegue: stable-diffusion.cpp a traves de FrugalSDCPP; el formato `comfy_quant` (convrot) es compatible con ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que estos no son encoders de difusion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Alternativa | Formato | Tamano aproximado | Licencia | Uso previsto |
|---|---|---|---|---|
| Encoder bf16 de Qwen3-4B (8,04 GB) | safetensors bf16 | 8,04 GB | Apache 2.0 | Z-Image Turbo, reference de calidad |
| Encoder bf16 de Qwen3-8B (16,38 GB) | safetensors bf16 | 16,38 GB | Apache 2.0 | FLUX.2 klein 9B, reference de calidad |
| Encoder fp16 de T5-XXL (9,79 GB) | safetensors fp16 | 9,79 GB | Apache 2.0 | FLUX.1 Kontext, reference de calidad |
| Qwen3-4B INT4 de este repo (2,60 GB) | safetensors comfy_quant | 2,60 GB | Apache 2.0 | Z-Image Turbo en 16 GB RAM o menos |
| Qwen3-VL-4B INT4 de este repo (2,81 GB) | safetensors comfy_quant | 2,81 GB | Apache 2.0 | FLUX.3 klein / Krea 2 en equipos modestos |
| Qwen3-VL-8B INT8 de este repo (10,43 GB) | safetensors comfy_quant | 10,43 GB | Apache 2.0 | Ideogram 4.6 o Boogu en 24 GB VRAM |

No se dispone de datos comparativos de rendimiento (latencia, calidad de imagen) frente a cuantizaciones de otros autores (por ejemplo, las de Comfy-Org). La principal diferencia declarada es la procedencia: las cuantizaciones se generan desde bf16/fp16 originales y no desde copias previas en fp8.

## Limitaciones y advertencias

- No son modelos de chat: el autor advierte explicitamente de que son encoders de modelos de imagen; usarlos como LLM produce resultados incorrectos.
- La cuantizacion int4 induce diferencias en los detalles de la imagen generada respecto al encoder original; no se cuantifica la magnitud de esa deriva.
- No es un lanzamiento oficial de Qwen ni de Google y no cuenta con su respaldo.
- La licencia Apache 2.0 cubre el repositorio, pero los modelos base de terceros y los pipelines de imagen/video pueden tener condiciones adicionales; el caso de Gemma 3 12B (LTX-2.3) se publica en pagina aparte precisamente por su licencia distinta.
- El acceso al encoder bf16 de Ideogram 4.6 requiere iniciar sesion y aceptar una licencia en el repositorio de origen; no aplicable a los ficheros INT8/INT4 de este repo, pero si relevante para comparar.
- El repositorio ocupa 55,3 GB en total; es necesario descargar solo los ficheros necesarios para evitar llenar el disco.
- No hay informacion sobre idiomas soportados, sesgos, riesgo de alucinacion en prompts o longitud maxima de contexto; estos extremos dependen del modelo base y no estan documentados en esta ficha.
- El autor del repositorio tiene 19 modelos publicados y el proyecto FrugalSDCPP es de origen comunitario; no se dispone de informes independientes de calidad sobre estas cuantizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FrugalSDCPP/Text-Encoders-INT8-INT4
- Listado de modelos de FrugalSDCPP: https://huggingface.co/FrugalSDCPP/models
- Listado por autor: https://huggingface.co/models?author=FrugalSDCPP&sort=modified
- Repositorio FrugalSDCPP (GitHub): https://github.com/Rogala/FrugalSDCPP
- Pagina del encoder Gemma 3 12B (LTX-2.3): https://huggingface.co/FrugalSDCPP/Gemma-3-12B-Text-Encoder-INT8-INT4
- Encoder bf16 de referencia para Z-Image Turbo: https://huggingface.co/Comfy-Org/Z-Image-Turbo/blob/main/split_files/text_encoders/qwen_3_4b.safetensors
- Encoder bf16 de referencia para Krea 2: https://huggingface.co/Comfy-Org/Krea-2/blob/main/text_encoders/qwen3vl_4b_bf16.safetensors
- Encoder bf16 de referencia para Ideogram 4.6: https://huggingface.co/ideogram-ai/Ideogram-4.6-dev-Comfy
- Encoder bf16 de referencia para FLUX.2 klein 9B: https://huggingface.co/Comfy-Org/Flux-2-Klein-9B/blob/main/split_files/text_encoders/qwen_3_8b.safetensors
- Encoders de texto de FLUX.1 (incluido `clip_l.safetensors`): https://huggingface.co/comfyanonymous/flux_text_encoders
