# ikatkov/Qwen3.8-27B-OCR-r4-LoRA

## Resumen
Qwen3.8-27B-OCR-r4-LoRA es un adaptador LoRA de bajo rango (rank 16, alpha 32) entrenado sobre el modelo vision-language Qwen/Qwen3.8-27B para especializarlo en OCR de texto plano de documentos tecnicos: revistas escaneadas, manuales de electronica, hojas de datos, tablas y esquematicos de circuitos. Lo desarrolla el usuario de Hugging Face ikatkov y se publica bajo licencia Apache 2.0. El adaptador ocupa 446 MB y requiere el modelo base completo (52 GB en BF16) para funcionar.

El problema que aborda es concreto: los modelos vision-language genericos tienden a entrar en bucles de repeticion infinita con dot leaders, anuncios clasificados o lineas de rejilla, e inventan listas secuenciales falsas de componentes (R1, R2 ... R1000) al leer esquematicos. Este adaptador reduce esos fallos: en un conjunto de 36 paginas dificiles que disparan bucles en el modelo base, el 72% se completan limpiamente en una sola lectura completa frente al 22% del Qwen3.8-27B-FP8 de stock, mas de 3 veces mas paginas sin bucle. Ademas elimina la inyeccion de Markdown no deseado (cabeceras, negritas, bloques de codigo, subindices LaTeX rotos) y transcribe columna a columna en orden de lectura.

Es relevante ahora porque la digitalizacion de fondos tecnicos historicos (material en ingles, ruso y polaco desde los anos 20 hasta los 2020) sigue siendo un cuello de botella, y este adaptador ofrece una via de bajo coste (un LoRA de 446 MB sobre un base publico) para reconstruir el checkpoint completo en BF16 de 52 GB, FP8, GGUF o MLX sin GPU, usando unos 5 GB de RAM en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer vision-language Qwen3.8-27B (clase Qwen3_5ForConditionalGeneration) |
| Parametros totales | No disponible (adaptador de 446 MB; modelo base 27B) |
| Parametros activos | No disponible (no es MoE segun la informacion) |
| Longitud de contexto | 32.768 tokens (configurado en vLLM con --max-model-len 32768) |
| Tipos de cuantizacion | BF16 (52 GB), Block-FP8 128x128 (30.9 GB), GGUF (30.0 GB), MLX 8-bit (29.5 GB), LoRA rank 16 / alpha 32 |
| Idiomas soportados | Ingles, ruso y polaco (probados); otros no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); variantes derivadas en FP8, GGUF y MLX |

## Arquitectura y entrenamiento
El adaptador se aplica sobre Qwen3.8-27B, un modelo vision-language de la familia Qwen3.5 con cabeza de prediccion multi-token (MTP, Multi-Token Prediction) para decodificacion especulativa, que vive fuera de la clase base Qwen3_5ForConditionalGeneration y por tanto se pierde con el save_pretrained estandar de transformers. El LoRA tiene 496 pares de matrices (rank 16, alpha 32) y se entrena para una tarea de image-text-to-text con un prompt fijo que pide transcripcion literal, en orden de lectura, columna a columna, conservando el idioma original y convirtiendo dot leaders y campos en blanco en un unico espacio. El material de entrenamiento y prueba incluye revistas escaneadas, libros de electronica, hojas de datos, tablas y esquematicos de circuitos de 1920 a 2020 en ingles, ruso y polaco.

La innovacion tecnica destacable no esta en el entrenamiento sino en el tooling de publicacion: el repositorio incluye merge_lora.py y quantize_block_fp8.py para reconstruir de forma determinista el checkpoint completo de 52 GB en BF16 y sus derivados (Block-FP8, MLX, GGUF) en CPU con unos 5 GB de RAM, fusionando un shard safetensors a la vez en float32 (W' = W + (alpha/r)·(B @ A)) y escribiendo bfloat16 en unos 2 minutos. merge_lora.py preserva los 18 shards, los pesos mtp.* y los pesos de vision, algo que merge_and_unload() de PEFT no hace. No se especifican en la informacion el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades
- OCR de texto plano de alta precision sobre documentos tecnicos escaneados (revistas, manuales de servicio, hojas de datos, libros de electronica).
- Lectura de esquematicos de circuitos y layouts de PCB: captura designadores de componente (R12, C5, DD1, U3), valores (4.7k, 100nF) y numeros de pin de CI pequenos sin inventar listas secuenciales falsas.
- Transcripcion de tablas y texto de formularios, incluyendo leyendas y etiquetas.
- Salida en texto plano limpio, sin cabeceras Markdown, negritas, bloques de codigo ni subindices LaTeX rotos.
- Transcripcion columna a columna en orden de lectura, manteniendo el idioma original sin traducir ni resumir.
- Reduccion drastica de bucles de repeticion infinita en paginas con dot leaders, anuncios clasificados o lineas de rejilla.
- Capacidad multilingue limitada a los idiomas probados (ingles, ruso, polaco).
- No se documentan en la informacion capacidades de tool calling, function calling ni razonamiento multi-paso orientado a agentes; el modelo esta especializado en una unica tarea.

## Casos de uso
- Digitalizacion de fondos de revistas tecnicas historicas: el modelo transcribe paginas completas a 300 DPI columna a columna en orden de lectura, lo que permite reconstruir el texto de publicaciones de los anos 20 a los 2020 sin intervencion manual por columna.
- Extraccion de texto de manuales de servicio de electronica: al capturar designadores, valores y numeros de pin sin inventar listas falsas, se puede alimentar una base de datos de componentes y valores a partir de esquematicos escaneados.
- Procesamiento de hojas de datos (datasheets) en pipelines de ingenieria: la salida en texto plano limpio sin Markdown facilita el parseo posterior y la indexacion en buscadores tecnicos.
- Conversion de tablas y formularios escaneados: los dot leaders y campos en blanco se colapsan en un unico espacio, lo que simplifica la extraccion de filas y columnas en documentos administrativos o tecnicos.
- Digitalizacion multilingue de material en ruso y polaco: el modelo mantiene el idioma original sin traducir, util para bibliotecas y archivos que conservan fondos en esos idiomas.
- Despliegue en produccion con vLLM sobre GPUs de 48-80 GB usando la variante FP8 pre-fusionada, con un throughput declarado de aproximadamente 2.730 paginas por hora en una sola H100.
- Procesamiento en escritorio con LM Studio o llama.cpp en macOS, Windows y Linux usando la variante GGUF, con unos 28-30 tok/s en un M1 Max.
- Uso en Apple Silicon mediante mlx-vlm con la variante MLX 8-bit (unos 12 tok/s en M1 Max, sin MTP).

## Benchmarks y rendimiento
La informacion proporcionada incluye una unica metrica comparativa frente al modelo base de stock, medida sobre un conjunto dedicado de 36 paginas dificiles que disparan bucles de repeticion en el modelo base:

| Metrica | Qwen3.8-27B-OCR-r4-LoRA | Qwen3.8-27B-FP8 (stock) |
|---|---|---|
| Paginas completadas sin bucle (36 paginas dificiles) | 72% | 22% |

Ademas se declaran cifras de rendimiento de las variantes derivadas, no del adaptador en si:

| Variante | Tamano | Memoria GPU/RAM | Rendimiento declarado |
|---|---|---|---|
| FP8 (recomendada servidor) | 30.9 GB | ~32 GB de pesos (GPUs de 48-80 GB) | 2.2x-2.4x mas rapida que BF16 con MTP; ~2.730 paginas/hora en una H100 |
| GGUF (recomendada escritorio) | 30.0 GB | ~31 GB RAM/VRAM | ~28-30 tok/s en M1 Max con MTP |
| MLX 8-bit | 29.5 GB | ~30 GB RAM unificada (Mac de 48-64 GB+) | ~12 tok/s en M1 Max, sin MTP |
| LoRA | 446 MB | Modelo base + 0.5 GB | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 32 GB de pesos en FP8 (variante recomendada para servidor); aproximadamente 31 GB de RAM/VRAM en GGUF; aproximadamente 30 GB de RAM unificada en MLX 8-bit; 52 GB en BF16.
- GPU recomendadas: H100 (declarada para produccion con vLLM, ~2.730 paginas/hora), GPUs de 48-80 GB para la variante FP8; el modelo base en BF16 requiere GPUs de 80 GB.
- Cabe en GPU de consumo: no en GPUs de 24 GB o menos; si en Macs con 48-64 GB o mas de memoria unificada mediante MLX o GGUF, y en equipos con ~31 GB de RAM para la variante GGUF.
- Opciones de despliegue: vLLM con --enable-lora y --max-lora-rank 16 (adaptador en runtime) o con la variante FP8 pre-fusionada; llama.cpp y LM Studio (GGUF); mlx-vlm (MLX 8-bit); el adaptador tambien puede fusionarse a BF16 en CPU con merge_lora.py usando unos 5 GB de RAM.
- Latencia y throughput: 2.2x-2.4x mas rapido que BF16 con MTP en FP8; ~28-30 tok/s en M1 Max con GGUF; ~12 tok/s en M1 Max con MLX 8-bit. No se documenta latencia por pagina en el adaptador LoRA sin fusionar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-OCR-r4-LoRA | 27B (base) + LoRA 446 MB | 32.768 tokens | 72% de paginas sin bucle en 36 paginas dificiles | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen3.8-27B-FP8 (stock) | 27B | No disponible | 22% de paginas sin bucle en el mismo conjunto | No disponible | Hugging Face (modelo base) |
| Alternativas OCR especializadas de mismo tamano | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion de datos de otros modelos OCR comparables (por ejemplo, variantes de OCR de la familia Qwen-VL, Donut o similares) para establecer una comparativa cuantitativa adicional.

## Limitaciones y advertencias
- El adaptador no es un modelo autonomo: requiere descargar y ejecutar Qwen/Qwen3.8-27B (52 GB en BF16) o una de sus variantes fusionadas.
- El entrenamiento y las pruebas se limitan a ingles, ruso y polaco; el comportamiento en otros idiomas no esta documentado.
- Es una tarea unica de transcripcion: no se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni generacion general de texto.
- El prompt de entrenamiento es fijo y muy especifico; desviarse de el puede degradar la calidad de la transcripcion.
- Riesgo de alucinacion persistente en esquematicos y tablas muy densos, aunque el adaptador reduce la invencion de listas secuenciales de componentes frente al modelo base.
- La fusion estandar con merge_and_unload() de PEFT elimina los tensores mtp.* y desactiva la decodificacion especulativa de vLLM; es necesario usar merge_lora.py para conservarlos.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B por separado.
- El repositorio tiene 53 descargas y 0 likes en el momento de la consulta, lo que indica validacion comunitaria muy limitada.
- No se han publicado resultados de benchmarks estandar ni evaluaciones independientes de calidad OCR (CER/WER) en la informacion disponible.

## Enlaces
- Hugging Face (adaptador LoRA): https://huggingface.co/ikatkov/Qwen3.8-27B-OCR-r4-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante FP8 (servidor): https://huggingface.co/ikatkov/Qwen3.8-27B-OCR-r4-FP8
- Variante GGUF (escritorio): https://huggingface.co/ikatkov/Qwen3.8-27B-OCR-r4-GGUF
- Variante MLX 8-bit: https://huggingface.co/ikatkov/Qwen3.8-27B-OCR-r4-MLX-8bit
- Repositorio del autor en Hugging Face: https://huggingface.co/ikatkov
