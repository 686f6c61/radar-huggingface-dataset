# hanzoai/zen-asr-0.6b

## Resumen
Zen ASR 0.6B es un modelo de reconocimiento automatico del habla (ASR) de pesos abiertos y tamano compacto, desarrollado conjuntamente por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation dentro de la suite Zen LM. La variante publicada en este repositorio, `hanzoai/zen-asr-0.6b`, es la edicion de empresa y distribucion agentica ("Hanzo Edition") derivada por fine-tuning del modelo canonico `zenlm/zen-asr-0.6b`, pensada para Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`. Su proposito es la transcripcion multilingue de baja latencia en entornos de borde (edge) y agentes de voz, disenada para despliegue ligero.

El modelo se distribuye en formato `safetensors` bajo la libreria `transformers` con el tipo de arquitectura `qwen3_asr`, e incluye 938.008.576 parametros segun los metadatos del Hub. Soporta los idiomas ingles (`en`) y chino (`zh`), y se libera bajo licencia Apache-2.0, lo que permite uso comercial sin royalties. Su relevancia actual radica en ocupar el segmento sub-1B de ASR, donde el coste de inferencia y la latencia importan para transcripcion en tiempo real.

La model card es breve y no detalla datos de entrenamiento, composicion del dataset ni resultados de evaluacion; esta ficha marca explicitamente como "no disponible" cualquier dato ausente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_asr` (familia Qwen3, pipeline automatic-speech-recognition) |
| Parametros totales | 938.008.576 (≈0,94B, segun metadatos del Hub) |
| Parametros activos | no aplica (modelo denso; no se indica MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se listan variantes cuantizadas en el repositorio) |
| Idiomas soportados | ingles (`en`), chino (`zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |
| Tamano del repositorio | 1,9 GB |
| Modelo base | `zenlm/zen-asr-0.6b` (relacion: finetune) |

## Arquitectura y entrenamiento
El modelo se etiqueta con la arquitectura `qwen3_asr`, lo que indica un backbone de tipo transformer adaptado a reconocimiento automatico del habla, tipico de codificadores de audio acoplados a un decodificador de texto. Con 938 millones de parametros y un repositorio de 1,9 GB, el peso de los parametros en precision alta (probablemente bf16/fp16) domina el tamano del repositorio, sin variantes cuantizadas incluidas.

No se proporcionan en la informacion disponible el numero de tokens de audio o texto empleados durante el entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otros ajustes por preferencia. Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). Lo unico documentado es que esta variante es un fine-tune de `zenlm/zen-asr-0.6b` orientada a la distribucion empresarial de Hanzo AI.

## Capacidades
- Reconocimiento automatico del habla (transcripcion de audio a texto) en ingles y chino.
- Disenado para baja latencia y despliegue en el borde segun las etiquetas `low-latency` y `edge`.
- Compatible con el ecosistema `transformers` y con endpoints compatibles (`endpoints_compatible` en las etiquetas del Hub).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta capacidad multilingue mas alla de ingles y chino.
- No se documentan capacidades de vision, audio a audio ni "thinking mode"; el modelo es exclusivamente ASR.

## Casos de uso
- Transcripcion en tiempo real para agentes de voz: el modelo, con menos de 1.000 millones de parametros, puede ejecutarse con baja latencia en el borde para convertir la entrada de voz en texto antes de pasarla a un LLM de razonamiento, reduciendo el coste computacional del reconocimiento.
- Subtitulado y transcripcion de reuniones en ingles y chino: adecuado para flujos donde el audio proviene de dos idiomas concretos y se requiere un modelo ligero que quepa en recursos modestos.
- Asistentes de voz para atencion al cliente: integrable en pipelines con endpoints compatibles para transcribir conversaciones multi-turno, con la salvedad de que no se documenta una ventana de contexto concreta.
- Dictado y notas de voz en dispositivos: al estar marcado como `edge`, permite incorporar transcripcion en hardware con VRAM limitada, evitando enviar audio a la nube.
- Procesamiento por lotes de archivos de audio en pipelines de datos: al ser un modelo de ~1B, se pueden procesar grandes volumenes de audio en una sola GPU para generar transcripciones de entrenamiento o indexado.
- Transcripcion en aplicaciones de analisis de contenido audiovisual: combinado con modelos de NLP posteriores, permite extraer texto de videos y almacenarlo para busqueda o resumen.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: con 938 millones de parametros, en precision bf16 se requieren aproximadamente 2 GB solo para los pesos, mas memoria para activaciones y cache; en la practica se recomienda al menos 4 GB de VRAM. En cuantizacion int8 o int4 (no distribuidas en el repositorio) el requisito seria menor, pero no hay datos oficiales.
- GPU recomendadas: no disponibles de forma especifica; por tamano, cabria en GPUs consumer como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o superiores, y en GPUs de datacenter como A10G, L4 o A100/H100 con amplio margen.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM (no confirmado por el autor).
- Opciones de despliegue: la libreria declarada es `transformers`; el modelo esta marcado como `endpoints_compatible`, lo que sugiere despliegue via endpoints gestionados. No se documentan soportes explicitos para vLLM, llama.cpp, Ollama o TGI (las etiquetas no mencionan GGUF), por lo que esta informacion debe considerarse no disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `hanzoai/zen-asr-0.6b` | 0,94B | no disponible | en, zh | Apache-2.0 | Edicion empresarial de `zenlm/zen-asr-0.6b` |
| `zenlm/zen-asr-0.6b` | 0,6B (slug) / no disponible | no disponible | no disponible | no disponible | Modelo canonico base del fine-tune |
| Alternativas de ASR sub-1B (p. ej. Whisper small/medium) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | No se han aportado datos comparativos |

No se dispone de una comparativa detallada con modelos de la misma categoria porque la informacion proporcionada no incluye resultados ni especificaciones de terceros. Los datos de rendimiento frente a alternativas no estan disponibles.

## Limitaciones y advertencias
- La informacion publicada no detalla sesgos conocidos; al tratarse de un modelo ajustado en ingles y chino, es esperable un rendimiento inferior en otros idiomas, aunque no hay evaluaciones que lo confirmen.
- Riesgo de alucinacion en transcripciones: como cualquier modelo ASR, puede generar texto incorrecto en audio con ruido o acentos no representados; no hay estudios de tasas de error disponibles.
- Contexto: la longitud de contexto no esta documentada, lo que dificulta planificar tareas de audio muy largo sin fragmentacion previa.
- Licencia: Apache-2.0 permite uso comercial, pero debe revisarse el archivo `NOTICE` del repositorio por si incluye atribuciones adicionales.
- Estado del repositorio: el ID `hanzoai/zen-asr-0.6b` es una edicion derivada de Hanzo AI; conviene verificar que el modelo canonico y esta variante se mantengan sincronizados y que los endpoints compatibles funcionen como se espera.
- No hay benchmarks ni documentacion de entrenamiento, por lo que la calidad debe validarse de forma empirica en el caso de uso concreto antes de llevarlo a produccion.

## Enlaces
- Hugging Face: https://huggingface.co/hanzoai/zen-asr-0.6b
- Modelo canonico: https://huggingface.co/zenlm/zen-asr-0.6b
- Coleccion Zen ASR: https://huggingface.co/collections/zenlm/zen-3-asr-transcription-and-alignment
- Zen ASR relacionado: https://huggingface.co/zenlm/zen-asr
- Zen Aligner: https://huggingface.co/zenlm/zen-aligner
- Web de Zen LM: https://zenlm.io
- Documentacion: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
