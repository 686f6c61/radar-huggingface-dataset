# kingsidharth/CaptionGemma-4-E2B-GGUF

## Resumen

CaptionGemma-4-E2B es un ajuste fino del modelo multimodal google/gemma-4-E2B-it, desarrollado por el usuario kingsidharth, especializado en la generación de descripciones estructuradas de imagenes (image captioning). El modelo parte del checkpoint base de Google Gemma 4 de 4.647 millones de parametros y se ha entrenado mediante LoRA (r=64) incluyendo el proyector de vision embed_vision, lo que permite adaptar tanto el decodificador de texto como la proyeccion de caracteristicas visuales al dominio de las descripciones detalladas.

El resultado se distribuye en formato GGUF para su uso con llama.cpp y LM Studio, con cuantizaciones BF16, Q8_0 y Q4_K_M, ademas del proyector de vision mmproj en BF16 que es obligatorio para el procesamiento de imagenes. El modelo esta disenado para producir captions estructuradas en pseudo-YAML de 11 campos (global, subject, people, foreground, background, text, lighting, colour_mode, style, viewpoint y simple), lo que lo hace util para pipelines de generacion de imagenes, etiquetado de datasets y analisis de contenido visual.

La relevancia de este lanzamiento reside en que ofrece una alternativa compacta y ejecutable en hardware de consumo para tareas de captioning estructurado, con un formato de salida disenado explicitamente para servir como prompt de generacion de imagenes. La evaluacion publicada por el autor muestra una mejora de 3,63 puntos porcentuales en precision sobre el modelo base en una sonda de VQA, manteniendo el reconocimiento de objetos COCO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto + proyector de vision), basado en google/gemma-4-E2B-it |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa -c 8192) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (texto) + mmproj GGUF (proyector de vision); safetensors bf16 en el repo del checkpoint fusionado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de google/gemma-4-E2B-it, un transformer multimodal con un proyector de vision que mapea caracteristicas de imagen al espacio de embeddings del decodificador de texto. El ajuste fino se realizo mediante LoRA con rango 64 sobre el checkpoint unsloth/gemma-4-E2B-it, empleando las librerias Unsloth (2026.11.12), Transformers (5.5.0), PEFT (0.21.2) y TRL (1.19.0). A diferencia de un LoRA convencional, el entrenamiento incluyo el modulo embed_vision, de modo que la adaptacion afecta tambien a la proyeccion visual y no solo al decodificador.

El checkpoint resultante se fusiono en bf16 y se verifico bit a bit antes de la conversion a GGUF con llama.cpp b12853. La model card no especifica el volumen de tokens de entrenamiento ni la composicion exacta del dataset, aunque el objetivo declarado es el captioning estructurado en pseudo-YAML de 11 campos. Los registros de entrenamiento estan disponibles en un run de W&B y en un fichero de metricas JSON en el repositorio de LoRA.

## Capacidades

- Generacion de descripciones de imagenes en formato estructurado pseudo-YAML de 11 campos, con claves adaptativas opcionales (panels, grid, ui, layers).
- Comprension de imagenes y respuesta a preguntas visuales (pipeline image-text-to-text).
- Generacion de texto conversacional heredada del modelo base Gemma 4.
- Modo thinking desactivable mediante chat_template_kwargs con enable_thinking false; la model card recomienda desactivarlo para captioning.
- Soporte de peticiones compatibles con la API de OpenAI a traves de llama-server (endpoints_compatible).
- Manejo de texto visible en la imagen, citado literalmente entre comillas dobles en el campo text.
- Deteccion y descripcion explicita de contenido sensible, con una regla especifica de aviso CSAM cuando se representa a menores en contexto sexual.

## Casos de uso

- Generacion de prompts para modelos texto-a-imagen: el caption estructurado en pseudo-YAML puede alimentar directamente un generador de imagenes para producir una replica cercana de la escena original, ya que el formato separa sujeto, fondo, iluminacion, estilo y punto de vista.
- Etiquetado automatico de datasets visuales: el modelo produce campos normalizados (people, foreground, background, text, colour_mode) que facilitan la indexacion y el filtrado de grandes colecciones de imagenes.
- Moderacion y analisis de contenido: la regla explicita sobre desnudos y contenido sexual, incluido el aviso CSAM, permite usar el modelo como primer filtro en pipelines de revision de imagenes generadas por usuarios.
- Accesibilidad: generacion de descripciones detalladas de imagenes para lectores de pantalla o catalogos, con un campo simple de una o dos frases apto para alt-text.
- Analisis de documentos y capturas de pantalla: el campo text extrae literalmente el texto legible y las claves adaptativas ui y panels cubren interfaces y maquetas.
- Despliegue local en estaciones de trabajo: con la cuantizacion Q4_K_M (3,43 GB) mas el mmproj BF16 (0,99 GB) el modelo cabe en GPUs de consumo y permite procesar imagenes sin enviar datos a la nube.
- Investigacion en vision-lenguaje: la disponibilidad de LoRA, logs de entrenamiento y evaluaciones permite reproducir y extender el ajuste sobre el modelo base.

## Benchmarks y rendimiento

La model card publica resultados de una sonda de grounding VQA (vqa-probe-v1, 744 preguntas) y del benchmark POPE, comparando el modelo base con el ajustado mediante desactivacion del adaptador sobre los mismos pesos:

| Benchmark | Preguntas | Base Acc / F1 | CaptionGemma-4-E2B Acc / F1 | Cambio en yes_rate |
|---|---:|---:|---:|---:|
| vqa-probe-v1 (alucinaciones in-domain, no vistas) | 744 | 82,12% / 0,8825 | 85,75% / 0,9001 (+3,63 pp) | 77,0% → 71,9% |
| POPE (reconocimiento de objetos COCO) | no disponible en el extracto | no disponible | no disponible | no disponible |

El extracto de la model card se interrumpe en la fila de POPE, por lo que no se dispone del resultado completo de ese benchmark. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5 GB con Q4_K_M (3,43 GB) mas mmproj BF16 (0,99 GB); aproximadamente 6 GB con Q8_0 (4,95 GB) mas mmproj; aproximadamente 10,5 GB con BF16 (9,31 GB) mas mmproj.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q8_0; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son adecuadas segun la cuantizacion.
- Cabe en GPU de consumo: si, con Q4_K_M o Q8_0 en tarjetas de 6-8 GB o superiores.
- Opciones de despliegue: llama.cpp (llama-server, version b12853 o superior), LM Studio, vLLM y vllm-jax para el checkpoint safetensors, mlx-vlm para Apple Silicon.
- Parametros de muestreo recomendados: temperature 1.0, top_p 0.95, top_k 64, eos_token_id [1, 106, 50], enable_thinking false.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| CaptionGemma-4-E2B | 4.647 millones | no disponible | GGUF + mmproj | Gemma Terms of Use | Captioning estructurado pseudo-YAML |
| google/gemma-4-E2B-it | no disponible | no disponible | safetensors | Gemma Terms of Use | VLM generalista conversacional |
| Modelos de captioning especializados (p. ej. BLIP-2, LLaVA de 7B) | no disponible | no disponible | safetensors | variable | Captioning y VQA general |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada; los datos de rendimiento de terceros no se han verificado en esta ficha.

## Limitaciones y advertencias

- El modelo esta especializado en captioning estructurado; su uso como asistente conversacional general puede degradarse respecto al modelo base.
- Riesgo de alucinacion en detalles finos: la propia prompt de entrenamiento insiste en no adivinar recuentos, genero, pose, especie o marcas, lo que indica que el modelo tiende a inventar estos datos si no se le instruye lo contrario.
- El rendimiento en idiomas distintos del ingles no esta documentado; la prompt de referencia esta en ingles.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribucion; debe revisarse antes de un despliegue en produccion.
- El proyector de vision mmproj es obligatorio para el procesamiento de imagenes; sin el, el modelo solo procesa texto.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026, por lo que no cuenta con validacion de la comunidad.
- La model card contiene instrucciones sobre como tratar contenido sexual y CSAM; su aplicacion en produccion requiere revision legal y de cumplimiento.
- No se dispone de datos de contexto maximo, idiomas soportados ni latencia, lo que limita la planificacion de capacidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-GGUF
- Checkpoint fusionado bf16: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B
- LoRA, evaluaciones y logs: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-LoRA
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Base de entrenamiento: https://huggingface.co/unsloth/gemma-4-E2B-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- llama.cpp b12853: https://github.com/ggml-org/llama.cpp/releases/tag/b12853
- Unsloth: https://github.com/unslothai/unsloth
- Transformers: https://github.com/huggingface/transformers
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
- vLLM: https://github.com/vllm-project/vllm
- vllm-jax: https://github.com/vllm-project/vllm-jax
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Run de entrenamiento en W&B: https://wandb.ai/gs-test/deed-captioner/runs/nxq0kdn3
- Metricas de entrenamiento: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-LoRA/blob/main/logs/training_metrics.json
- Resumen de evaluacion externa: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-LoRA/blob/main/eval/external_2judge_summary.json
- Dataset POPE: https://huggingface.co/datasets/lmms-lab/POPE
