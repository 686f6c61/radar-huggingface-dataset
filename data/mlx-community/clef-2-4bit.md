# mlx-community/clef-2-4bit

## Resumen

Clef-2 es un modelo de decisión estructurada desarrollado por Cloudflare, publicado en Hugging Face como `Cloudflare/clef-2`. A diferencia de un modelo conversacional, Clef-2 recibe un estado (texto, JSON, imágenes o vídeo) junto con un esquema de preguntas tipadas, y devuelve en una sola pasada hacia delante una probabilidad para cada opción permitida. Está pensado para tareas de clasificación, puntuación y decisión estructurada (zero-shot classification, structured output) en lugar de generación libre de texto.

La ficha que nos ocupa, `mlx-community/clef-2-4bit`, es la conversión a 4 bits en formato MLX del modelo original, optimizada para Apple Silicon. El modelo base se construye sobre Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) con aproximadamente 3.000 millones de parámetros activos por token. El repositorio ocupa 32,4 GB y requiere un Mac con al menos 64 GB de RAM unificada (48 GB si los prompts no superan unos 4.000 tokens).

Su relevancia radica en que permite ejecutar localmente en un Mac un modelo de decisión multimodal con salida estructurada y probabilidades calibradas, sin necesidad de infraestructura en la nube ni de torch. No obstante, no es un modelo de chat: las herramientas de generación estándar (mlx_lm.generate, mlx_vlm.generate, LM Studio, Ollama) cargan el backbone pero producen texto sin sentido, por lo que es imprescindible usar el cargador incluido `clef_mlx.py`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Qwen4-35B-A3B, con cabeza conjunta de esquema (joint schema head) para decisión estructurada |
| Parametros totales | No disponible de forma verificada (el recuento de parámetros no está verificado; no se infiere del tamaño de los pesos) |
| Parametros activos | Aproximadamente 3.000 millones por token (según la model card, sobre Qwen4-35B-A3B) |
| Longitud de contexto | 16.384 tokens (el cargador trunca por defecto para que el prompt completo quepa en 16.384 tokens) |
| Tipos de cuantizacion | 4 bits (esta variante); existe también una variante de 8 bits en el mismo espacio de nombres |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), con código personalizado (`clef_mlx.py`) |

## Arquitectura y entrenamiento

Clef-2 se apoya en Qwen4-35B-A3B, un transformer de mezcla de expertos con unos 3.000 millones de parámetros activos por token. Sobre ese backbone, Cloudflare añade una cabeza conjunta de esquema que, dada una definición de preguntas tipadas (choice, score, noul, etc.), emite una distribución de probabilidad sobre las opciones permitidas en una única pasada hacia delante. El modelo admite entradas multimodales: texto, JSON, imágenes (PIL) y vídeo (arrays de frames), aunque no imágenes y vídeo simultáneamente en un mismo registro.

La model card de esta conversión no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esos datos corresponden al modelo original `Cloudflare/clef-2` y no están disponibles en la información proporcionada. La innovación técnica destacable de esta ficha es la cuantización a 4 bits en MLX para Apple Silicon, que reduce el repositorio a 32,4 GB y permite ejecutar el modelo en Macs de 64 GB de RAM unificada con latencias de 0,37 s (1k tokens), 1,89 s (4k) y 10,12 s (16k) medidas en un Apple M5 Max de 128 GB.

## Capacidades

- Clasificación zero-shot con probabilidades por opción en una sola pasada.
- Salida estructurada mediante esquemas de preguntas tipadas (choice, score, noul y otras definidas en el modelo original).
- Puntuación ordinal (score) con criterios definidos por el usuario.
- Decisión booleana (noul) con instrucciones en lenguaje natural.
- Procesamiento multimodal: texto, JSON, imágenes y vídeo como estado de entrada.
- Soporte de imágenes múltiples o vídeos múltiples por registro (no ambos a la vez).
- Servidor local compatible con la API SystemOne (`POST /v1/systemone`), con endpoints `GET /health` y `GET /v1/models`.
- No es un modelo de chat ni de generación libre de texto; no soporta tool calling ni razonamiento multi-paso conversacional.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket como estado y un esquema con preguntas de tipo choice (departamento) y score (urgencia), devolviendo probabilidades por opción en una sola pasada. Es adecuado porque evita generar texto y produce decisiones calibradas directamente consumibles por un sistema de enrutamiento.
- Moderación de contenido estructurada: se define un esquema con preguntas booleanas (noul) sobre categorías de riesgo y el modelo devuelve la probabilidad de cada una, lo que permite fijar umbrales por política sin post-procesar texto libre.
- Revisión documental con imágenes: el modelo acepta una imagen (por ejemplo, un recibo o una factura) junto con preguntas tipadas como "¿es legible el total?", lo que lo hace útil en pipelines de verificación documental donde no se necesita OCR completo sino decisiones concretas.
- Enrutamiento de incidencias en operaciones: con estados en JSON que describen el estado de un servicio, el modelo puede clasificar severidad y equipo responsable, integrándose en sistemas de alertas que consumen probabilidades en lugar de texto.
- Análisis de vídeo para control de calidad: al aceptar arrays de frames como entrada, puede responder preguntas booleanas o de elección sobre el contenido de un clip (por ejemplo, si una línea de producción muestra un defecto), sin requerir un pipeline de visión separado.
- Servidor local de decisiones para prototipado: el modo `serve` expone una API compatible con SystemOne en `127.0.0.1:8000`, lo que permite a clientes existentes apuntar a un Mac local para pruebas y desarrollo sin cambiar el contrato de la API.
- Clasificación zero-shot multilingüe en exploración: aunque los idiomas soportados no están declarados, el pipeline declarado es zero-shot-classification, por lo que puede emplearse para etiquetar textos en distintos idiomas siempre que se validen los resultados en el idioma objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la model card original de `Cloudflare/clef-2` para los resultados de benchmarks de Cloudflare, pero no incluye cifras en esta ficha.

Los únicos datos de rendimiento disponibles son las latencias y el uso de memoria medidos en un Apple M5 Max (128 GB) con entrada de texto:

| Metrica | 1k tokens | 4k tokens | 16k tokens |
|---|---|---|---|
| Memoria pico (4-bit) | 33,5 GB | 33,9 GB | 37,3 GB |
| Latencia (4-bit) | 0,37 s | 1,89 s | 10,12 s |
| Memoria pico (8-bit) | 61,2 GB | 61,7 GB | 65,1 GB |
| Latencia (8-bit) | 0,38 s | 1,93 s | 8,04 s |

## Requisitos de hardware

- VRAM/RAM unificada estimada: 33,5 GB de pico para prompts de 1k tokens, 33,9 GB para 4k y 37,3 GB para 16k (variante 4-bit, medida en Apple M5 Max).
- RAM mínima recomendada: 64 GB en Mac (48 GB si los prompts no superan unos 4.000 tokens), porque macOS permite a la GPU usar solo entre el 70 y el 75 % de la RAM por defecto.
- GPU recomendadas: Apple Silicon de gama alta (M5 Max de 128 GB es la referencia medida). No hay datos para GPU NVIDIA; la variante es específica de MLX.
- Cabe en GPU de consumo: sí, en Macs con Apple Silicon y al menos 48-64 GB de RAM unificada. No está pensada para GPUs de consumo con VRAM dedicada (por ejemplo, RTX 4090 de 24 GB), ya que el pico de memoria supera esa cifra.
- Opciones de despliegue: cargador propio `clef_mlx.py` (modo `predict` y modo `serve` con API SystemOne); requiere `mlx-vlm>=0.8.4,<0.9`, `tiktoken` y `huggingface_hub`, sin torch. No funciona con `mlx_lm.generate`, `mlx_vlm.generate`, LM Studio ni Ollama.
- Latencia y throughput: 0,37 s / 1,89 s / 10,12 s para 1k / 4k / 16k tokens en M5 Max. El servidor procesa una petición a la vez, sin batching. En chips M-series base los prompts largos son varias veces más lentos.
- Alternativas para Macs con menos memoria: `clef-4bit` (32 GB) o `clef-flash-4bit` (16 GB), basadas en la primera release de Clef.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria pico (4-bit) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-2-4bit (esta ficha) | MoE Qwen4-35B-A3B, ~3B activos | 16.384 tokens | 33,5-37,3 GB | Apache 2.0 | Hugging Face, MLX |
| clef-2-8bit | MoE Qwen4-35B-A3B, ~3B activos | 16.384 tokens | 61,2-65,1 GB | Apache 2.0 | Hugging Face, MLX |
| clef-4bit | No disponible | No disponible | ~32 GB | Apache 2.0 | Hugging Face, MLX |
| clef-flash-4bit | No disponible | No disponible | ~16 GB | Apache 2.0 | Hugging Face, MLX |

No se dispone de datos de benchmarks ni de contexto para las variantes clef-4bit y clef-flash-4bit en la información proporcionada; solo se indica que están construidas sobre la primera release de Clef y que tienen requisitos de memoria menores.

## Limitaciones y advertencias

- No es un modelo de chat: las herramientas de generación de texto estándar cargan el backbone pero producen salida sin sentido. Solo `clef_mlx.py` ejecuta la cabeza de decisión.
- Las entradas largas se truncan por defecto para que el prompt completo quepa en 16.384 tokens. Para obtener un error `ContextTooLong` en lugar de truncamiento, hay que pasar `truncate=False` o aumentar `max_length`.
- Un registro por llamada: no hay batching y las peticiones se procesan de forma secuencial.
- No se pueden mezclar imágenes y vídeo en un mismo registro (sí varias imágenes o varios vídeos por separado).
- La velocidad depende del chip; las latencias publicadas son de un Apple M5 Max y en chips M-series base los prompts largos son varias veces más lentos.
- El servidor local no tiene autenticación y escucha solo en `127.0.0.1` por defecto; no debe exponerse sin un proxy delante.
- El servidor no acepta vídeos; las imágenes se pasan como data URLs, base64 o URLs http(s).
- Los idiomas soportados no están declarados, por lo que el rendimiento multilingüe no está garantizado.
- Riesgo de alucinación y sesgos: no hay información publicada en la model card sobre sesgos conocidos ni sobre tasas de error en las tareas de decisión; conviene validar con datos propios antes de usar en producción.
- Licencia Apache 2.0: permite uso comercial, pero al ser una conversión de un modelo base hay que respetar también las condiciones del modelo original `Cloudflare/clef-2`.
- Requiere versiones concretas de dependencias (`mlx-vlm>=0.8.4,<0.9`, mlx 0.32.5, transformers 5.27.1); el cargador avisa si se usa con una versión menor de mlx-vlm no probada.

## Enlaces

- Repositorio Hugging Face de esta ficha: https://huggingface.co/mlx-community/clef-2-4bit
- Modelo base original: https://huggingface.co/Cloudflare/clef-2
- Variante de 8 bits: https://huggingface.co/mlx-community/clef-2-8bit
- Variante clef-4bit: https://huggingface.co/mlx-community/clef-4bit
- Variante clef-flash-4bit: https://huggingface.co/mlx-community/clef-flash-4bit
