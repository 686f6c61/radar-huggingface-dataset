# aikexue170/rewrite2-4b-fp8

## Resumen

Rewrite2 4B FP8 (W8A8) es un modelo de lenguaje especializado en reescritura de texto en chino, publicado por el usuario aikexue170 en Hugging Face. Se construye sobre la base de Qwen/Qwen3.5-4B mediante ajuste fino con LoRA (r = 32, alpha = 64) sobre un conjunto de datos de reescritura pura denominado V12.5, formado por 25.647 pares de texto. El modelo está diseñado exclusivamente para reescribir novelas y fragmentos narrativos conservando el significado pero produciendo una versión condensada, de aproximadamente 0,6 a 0,9 veces la longitud original.

El modelo contiene 4.539.265.536 parámetros en formato FP8 con cuantización W8A8 (pesos y activaciones en 8 bits), lo que reduce el tamaño del repositorio a 5,5 GB (5,15 GiB por archivo) frente a los 8,45 GiB de la versión BF16. Su ventana de contexto operativa está limitada a 4.096 tokens y el idioma soportado declarado es únicamente el chino mandarín (zh).

Es relevante ahora como registro histórico de una línea experimental de modelos de reescritura de bajo coste. El propio autor lo cataloga como "legacy" y recomienda para producción la versión posterior rewrite4-flash, con mayor calidad tras entrenamiento por refuerzo. Aun así, su reducida huella de memoria (unos 5,35 GiB de VRAM para inferencia) lo hace interesante para entornos con recursos limitados o para estudios comparativos de técnicas de destilación y cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador (derivada de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | FP8 W8A8 (cuantizacion con ModelOpt); el proyecto ofrece tambien BF16, NVFP4 W4A4 y GGUF Q8_0 / Q4_K_M |
| Idiomas soportados | zh (chino) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio de 5,5 GB; 5,15 GiB por archivo) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen/Qwen3.5-4B, un transformer decodificador de aproximadamente 4,5 mil millones de parámetros, y aplica sobre él un ajuste fino con LoRA (r = 32, alpha = 64) sobre un conjunto de 25.647 registros de "V12.5 纯改写数据" (datos de reescritura pura de la versión V12.5). El proceso de cuantización a FP8 W8A8 se realizó con las herramientas de ModelOpt (etiqueta `modelopt` en el Hub), lo que reduce la huella de memoria en aproximadamente un 40 % respecto a BF16.

Una particularidad de diseño es que el modelo no fue entrenado con razonamiento explícito: la plantilla de chat fija una sección de etiquetas think vacía, de modo que el modelo emite directamente el texto reescrito sin fase de deliberación. Se entrenó únicamente con mensajes de rol `user` y se le indicó que realizase compresión creativa (entre 0,6 y 0,9 veces el número de caracteres originales), no expansión ni generación libre. No se documenta el uso de RLHF ni DPO en esta versión.

## Capacidades

- Generacion de texto en chino mandarin con foco especifico en reescritura (paraphrase del mejor estilo y misma informacion).
- Compresion de textos narrativos: reduce un fragmento de 500 a 1.200 caracteres chinos a aproximadamente 60-90 % de su extensión original.
- Manejo de entrada conversacional de un solo turno, con plantilla fijada y sin modo de razonamiento.
- Compatible con la API de transformers y con endpoints compatibles con OpenAI via vLLM (`endpoints_compatible` en las etiquetas del Hub).
- No soporta tool calling, function calling ni agentes multi-paso (no documentado y no esperable por el tamano y tarea).
- No dispone de vision, audio ni capacidades multimodales declaradas.
- No admite instrucciones de expansion ni de control estilistico fino mas alla del prompt proporcionado.

## Casos de uso

- Reescribir fragmentos de novela para reducir su extension manteniendo personajes, trama y tono: es el caso de uso canonico, empleando `INSTRUCTION_rewrite.txt` y un fragmento de 500-1.200 caracteres.
- Preprocesado de datos en pipelines de entrenamiento de modelos literarios: condensar capitulos o parrafos para reducir el corpus sin perder coherencia narrativa.
- Generacion de variantes resumidas para resúmenes automaticos de back-cover o sinopsis de capitulos.
- Limpieza de textos narrativos entrenables en lotes mediante vLLM en un servidor con una sola GPU de 8-16 GB de VRAM.
- Investigacion sobre cuantizacion (FP8 frente a BF16 o NVFP4): permite comparar degradacion de calidad de reescritura entre los distintos formatos publicados por el autor.
- Pruebas academicas de ajuste con LoRA sobre modelos Qwen3.5-4B: sirve como referencia de un entrenamiento reducido (25.647 muestras) con hyperparametros documentados (r=32, alpha=64).
- Prototipos rapidos de apps de "abrirvia" o "corta de textos" en chino en equipos de escritorio con GPU consumer, dado el reducido peso de 5,15 GiB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,35 GiB en FP8 W8A8 (según indica el propio autor). En BF16 serian unos 8,6 GiB; en NVFP4 unos 3,7 GiB; en GGUF Q4_K_M entorno a 2,7 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP8 (p. ej. RTX 4060 Ti 8 GB, RTX 3060 12 GB, RTX 4090 24 GB, L4 24 GB, L40S 48 GB, A100 40/80 GB, H100 80 GB). Para BF16 se recomienda 16 GB o más; para NVFP4 o GGUF puede caber en 6 GB.
- Si cabe en GPU consumer: si, en la mayoria con 8 GB o mas en cuantizacion FP8 o Q4_K_M; en arquetipos integrados con 4-6 GB solo en Q4_K_M o NVFP4.
- Opciones de despliegue: vLLM (con `--quantization modelopt_fp8` si no se detecta automaticamente, `--trust-remote-code` y `--max-model-len 4096`); llama.cpp u Ollama a traves de la variante GGUF (Q8_0 / Q4_K_M) publicada por el autor; transformers + cuantizacion FP8 nativa; TGI no documentado pero probablemente compatible dado el soporte transformers.
- Latencia y throughput: no disponibles. Se sugiere usar `--gpu-memory-utilization 0.40` en vLLM, lo que permite co-habitar multiples instancias en GPUs grandes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Rewrite2 4B FP8 | 4,54B | 4.096 | zh | apache-2.0 | Especializado en reescritura, archivo historico |
| Rewrite4-flash (checkpoint intermedio) | no disponible | no disponible | zh | no disponible | Sucesor recomendado por el autor, entrenado con RL |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | multilingue | apache-2.0 | Modelo generalista; Rewrite2 deriva de el |
| Rewrite2 4B BF16 / NVFP4 / GGUF | 4,54B | 4.096 | zh | apache-2.0 | Mismas capacidades, distinta cuantizacion |

El modelo no tiene un competidor directo publico equivalente en tamano y tarea; la alternativa mas cercana disponible es la propia familia Rewrite4-flash, recomendada por el autor, o bien el modelo base Qwen3.5-4B con un prompt cuidadoso. Los modelos generalistas multilingues de 4-7B (Qwen2.5-7B, Llama 3.1 8B) podrian hacer reescritura chino con calidad inferior y mayor coste de memoria.

## Limitaciones y advertencias

- El modelo solo esta entrenado en chino; cualquier uso en otros idiomas (castellano, ingles, etc.) producira resultados degradados y no documentados.
- Solo reescribe: no expande, no responde preguntas y no funciona como asistente general. Forzarlo a otras tareas generara alucinacion.
- Tendencia a la repeticion documentada por el autor: es obligatorio aplicar `repetition_penalty = 1.08` y limitar `max_tokens` a 1.200-1.600. Sin estos ajustes puede entrar en bucles de repeticion.
- Longitud de entrada recomendada: 500-1.200 caracteres chinos; para textos mayores hay que trocear. El contexto maximo es 4.096 tokens, insuficiente para novelas completas.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de licencia, pero el propio autor lo describe como archivo historico de investigacion y "no usar para fines ilegales o irregulares". No hay restriccion legal adicional documentada aparte de la licencia.
- Ancho de banda y precision: al ser FP8, la calidad puede degradarse frente a BF16 en pasajes muy creativos. No hay evaluacion cuantitativa publicada.
- Sesgos: no se han publicado analisis de sesgos del modelo, del dataset V12.5 ni del checkpoint base Qwen3.5-4B. Se recomienda auditoria de genero, nacionalidad y violencia antes de uso editorial.
- Repositorio con muy bajo uso (48 descargas, 0 likes) y de autor individual; no existe validacion externa ni comunidad que reporte problemas. Para produccion el propio autor recomienda rewrite4-flash.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aikexue170/rewrite2-4b-fp8
- Variante BF16: https://huggingface.co/beileng/rewrite2-4b-bf16
- Variante FP8: https://huggingface.co/beileng/rewrite2-4b-fp8
- Variante NVFP4 W4A4: https://huggingface.co/beileng/rewrite2-4b-nvfp4
- Variante GGUF (Q8_0 / Q4_K_M): https://huggingface.co/beileng/rewrite2-4b-gguf
- coleccion Rewrite2: https://huggingface.co/collections/beileng/rewrite2-6addc8ba5cf87498190c1ed5
- Coleccion recomendada Rewrite4-flash (checkpoint intermedio): https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
