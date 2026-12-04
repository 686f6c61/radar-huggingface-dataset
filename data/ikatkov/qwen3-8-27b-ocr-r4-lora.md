# ikatkov/Qwen3.8-27B-OCR-r4-LoRA

## Resumen

Qwen3.8-27B-OCR-r4-LoRA es un adaptador LoRA de bajo rango (rank 16, alpha 32) desarrollado por el usuario ikatkov sobre el modelo base Qwen/Qwen3.8-27B, un modelo vision-language de 27.000 millones de parametros. El adaptador especializa el modelo base para OCR de alta precision en texto plano sobre documentos tecnicos: revistas escaneadas, manuales de electronica, hojas de datos, tablas y esquemas de circuitos. El material de prueba declarado abarca contenido en ingles, ruso y polaco desde la decada de 1920 hasta la de 2020.

El problema que aborda es concreto: los modelos vision-language genericos tienden a entrar en bucles de repeticion infinita con elementos como lineas de puntos, anuncios clasificados o lineas de rejilla, e inventan listas secuenciales de componentes (R1, R2... R1000) al leer esquematicos. Segun la model card, el adaptador completa limpiamente el 72 % de un conjunto de 36 paginas dificiles que disparan bucles en el modelo base, frente al 22 % del Qwen3.8-27B-FP8 sin ajustar, lo que supone mas de tres veces mas paginas sin bucle.

El repositorio contiene unicamente el adaptador (446 MB) e incluye scripts para reconstruir el checkpoint completo en BF16 (52 GB) y sus derivados cuantizados (FP8, GGUF, MLX) en CPU con unos 5 GB de RAM. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Es relevante para equipos que digitalizan archivos tecnicos historicos y necesitan transcripcion fiel sin alucinacion de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer vision-language Qwen3.8-27B |
| Parametros totales | 27.000 millones (modelo base); adaptador de 446 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de servido recomendada en vLLM) |
| Tipos de cuantizacion | BF16 (52 GB), Block-FP8 128x128 (30,9 GB), GGUF (30,0 GB), MLX 8-bit (29,5 GB) |
| Idiomas soportados | ingles, ruso y polaco probados; el prompt admite otros idiomas sin traducir |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); derivados en GGUF y MLX |
| Rango LoRA | 16 |
| Alpha LoRA | 32 |
| Pares LoRA | 496 |
| Shards del checkpoint base | 18 |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.8-27B, un transformer vision-language con cabecera de prediccion multi-token (MTP) integrada, que el autor preserva explicitamente en su script de fusion porque `transformers.save_pretrained()` la descarta al residir fuera de la clase `Qwen3_5ForConditionalGeneration`. La MTP habilita decodificacion especulativa en vLLM mediante `--speculative-config '{"method":"mtp","num_speculative_tokens":2}'`, lo que segun la model card aporta una aceleracion de 2,2 a 2,4 veces frente a BF16 en la variante FP8 pre-fusionada.

El entrenamiento consistio en un ajuste fino LoRA de 496 pares de matrices sobre el modelo base, con rango 16 y alpha 32. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card si describe el objetivo del ajuste: ensenar al modelo a transcribir columna a columna en orden de lectura, sin inyectar encabezados Markdown, negritas, bloques de codigo ni subindices LaTeX, y a colapsar lineas de puntos o campos vacios en un unico espacio. El script `merge_lora.py` permite reconstruir el checkpoint BF16 de forma determinista en CPU con unos 5 GB de RAM, procesando un shard a la vez en float32 y escribiendo bfloat16.

## Capacidades

- Transcripcion OCR de texto plano sobre imagenes de pagina a aproximadamente 300 DPI (PNG o JPEG en escala de grises).
- Lectura de esquemas de circuitos y layouts de PCB: identificadores de componente (R12, C5, DD1, U3), valores (4,7k, 100nF) y numeros de pin de CI pequenos, sin inventar listas secuenciales falsas.
- Procesamiento de tablas, pies de figura, etiquetas y texto de formularios.
- Supresion de bucles de repeticion infinita en elementos como lineas de puntos, anuncios clasificados y lineas de rejilla.
- Salida en texto plano sin Markdown ni LaTeX, en el idioma original de la pagina (no traduce ni resume).
- Capacidades heredadas del modelo base Qwen3.8-27B: comprension imagen-texto conversacional y generacion de texto.
- Soporte de decodificacion especulativa MTP en vLLM (variantes fusionadas).
- No se documenta soporte de tool calling ni de razonamiento multi-paso especifico para este adaptador.

## Casos de uso

- Digitalizacion de archivos de revistas tecnicas historicas: el modelo transcribe paginas escaneadas de las decadas de 1920 a 2020 en ingles, ruso y polaco, manteniendo el orden de lectura por columnas y preservando el idioma original sin traduccion.
- Procesamiento de manuales de servicio de electronica: lee esquemas y layouts de PCB capturando designadores y valores de componente, lo que permite extraer listas de materiales fieles sin las listas secuenciales inventadas tipicas de los modelos genericos.
- Extraccion de texto de hojas de datos (datasheets): transcribe tablas de caracteristicas y pies de figura respetando el contenido impreso, util para pipelines de indexacion y busqueda documental.
- Automatizacion de OCR por lotes en produccion: con la variante FP8 en vLLM sobre una H100 se alcanzan aproximadamente 2.730 paginas por hora, adecuado para digitalizar fondos documentales completos.
- Despliegue en escritorio con llama.cpp o LM Studio: la variante GGUF (30 GB) funciona en macOS, Windows y Linux con unos 31 GB de RAM o VRAM y MTP integrado (aproximadamente 23 tok/s en un M1 Max), lo que permite OCR local sin GPU de datacenter.
- Flujos en Apple Silicon: la variante MLX 8-bit (29,5 GB) se ejecuta con `mlx-vlm` en Macs con 48-64 GB de memoria unificada (aproximadamente 12 tok/s en M1 Max), para equipos que trabajan sin infraestructura de servidor.
- Archivado de formularios y documentos administrativos escaneados: el modelo colapsa campos vacios y lineas de puntos en un espacio unico, lo que simplifica el postprocesado y la extraccion de campos.

## Benchmarks y rendimiento

| Metrica | Qwen3.8-27B-OCR-r4 | Qwen3.8-27B-FP8 (base) |
|---|---|---|
| Paginas completadas sin bucle (36 paginas dificiles) | 72 % | 22 % |
| Throughput en produccion (FP8, H100) | ~2.730 paginas/hora | no disponible |
| Aceleracion FP8 con MTP frente a BF16 | 2,2x - 2,4x | no aplica |
| Velocidad GGUF en M1 Max | ~23 tok/s | no disponible |
| Velocidad MLX 8-bit en M1 Max | ~12 tok/s | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Adaptador LoRA: 0,5 GB adicionales sobre el modelo base completo.
- Modelo fusionado BF16: 52 GB de pesos; requiere GPU de 80 GB (H100, A100 80 GB) o inferencia en CPU con RAM suficiente.
- Variante FP8 (recomendada para servidor): 30,9 GB de pesos, encaja en GPUs de 48-80 GB; aproximadamente 32 GB de memoria para pesos.
- Variante GGUF (recomendada para escritorio): 30,0 GB, requiere unos 31 GB de RAM o VRAM; incluye MTP y `mmproj` en BF16.
- Variante MLX 8-bit: 29,5 GB, requiere 48-64 GB o mas de memoria unificada en Apple Silicon.
- No cabe en GPUs de consumo con 24 GB o menos en ninguna de las variantes publicadas.
- Opciones de despliegue: vLLM (con `--enable-lora --max-lora-rank 16` o variante FP8 pre-fusionada), llama.cpp, LM Studio, `mlx-vlm`.
- Reconstruccion del checkpoint BF16 en CPU: aproximadamente 5 GB de RAM y unos 2 minutos por shard.
- Latencia y throughput: aproximadamente 2.730 paginas/hora en una H100 con FP8 y MTP; aproximadamente 23 tok/s en M1 Max con GGUF; aproximadamente 12 tok/s en M1 Max con MLX 8-bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-OCR-r4-LoRA | 27B (base) + LoRA | 32.768 | OCR tecnico especializado | Apache 2.0 | Hugging Face (adaptador y variantes) |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | Vision-language generico | no disponible | Hugging Face |
| Qwen3.8-27B-OCR-r4-FP8 | 27B (base) | 32.768 | OCR tecnico, servidor | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-OCR-r4-GGUF | 27B (base) | 32.768 | OCR tecnico, escritorio | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos OCR especializados en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta ajustado para OCR de texto plano; su uso fuera de esa tarea puede degradar el comportamiento respecto al modelo base.
- El prompt de entrenamiento es especifico: desviarse de el (por ejemplo, pidiendo Markdown o resumen) puede reducir la fidelidad de la transcripcion.
- Los idiomas probados son ingles, ruso y polaco; el rendimiento en otros idiomas no esta documentado.
- No se detalla la composicion del dataset de entrenamiento, por lo que no puede evaluarse el sesgo hacia tipos de documento o epocas concretas.
- Riesgo de alucinacion persistente en documentos muy degradados o con tipografias inusuales, aunque el ajuste reduce los bucles de repeticion.
- La variante LoRA requiere cargar el modelo base completo; para produccion se recomienda la variante FP8 pre-fusionada.
- La preservacion de la cabecera MTP exige usar el script `merge_lora.py` incluido; la fusion estandar con `peft` la elimina y desactiva la decodificacion especulativa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B debe verificarse por separado en cuanto a sus terminos.
- No se documentan capacidades de tool calling ni de agentes para este adaptador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ikatkov/Qwen3.8-27B-OCR-r4-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante FP8: https://huggingface.co/ikatkov/Qwen3.8-27B-OCR-r4-FP8
- Variante GGUF: https://huggingface.co/ikatkov/Qwen3.8-27B-OCR-r4-GGUF
- Variante MLX 8-bit: https://huggingface.co/ikatkov/Qwen3.8-27B-OCR-r4-MLX-8bit
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
