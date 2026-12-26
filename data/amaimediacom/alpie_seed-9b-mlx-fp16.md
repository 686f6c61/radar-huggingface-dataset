# AMAImediacom/Alpie_seed-9B-MLX-fp16

## Resumen

Alpie_seed-9B-MLX-fp16 es un paquete de pesos en formato MLX y precision FP16 del modelo Alpie_seed (9B parametros), publicado por el usuario AMAImediacom como parte de la plataforma NOESIS Professional Multilingual Dubbing Automation Platform. Se trata de un derivado (finetune) del modelo original 169Pi/Alpie_seed, empaquetado especificamente para su ejecucion en macOS sobre Apple Silicon (M1 y posteriores) mediante MLX y Metal.

El modelo esta etiquetado con la arquitectura qwen3_5 en los metadatos del Hub y cuenta con 9.409.813.744 parametros en pesos completos. Incluye ficheros como preprocessor_config.json, processor_config.json y video_preprocessor_config.json, lo que sugiere capacidades multimodales (procesamiento de video/imagen), aunque la model card no detalla la arquitectura interna ni el pipeline.

Su relevancia radica en que ofrece una version lista para usar en Mac con chips de la serie M sin necesidad de cuantizacion ni de conversion adicional: se carga directamente con `mlx_lm` o los loaders correspondientes de `mlx_audio`. Es un modelo reciente (creado el 22 de diciembre de 2026) con muy poca traccion (33 descargas, 0 likes), por lo que la documentacion tecnica disponible es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (segun tags del Hub); detalles internos no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (sin cuantizacion; no usa grupos afines de 4 bits ni dequantizacion al vuelo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (heredada del repositorio original; ver LICENSE si existe) |
| Formato de pesos | safetensors en 4 shards (model-00001..00004-of-00004.safetensors); dtypes F16=736 tensores, BF16=24 tensores |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo deriva de 169Pi/Alpie_seed, publicado originalmente el 23 de octubre de 2026. Los metadatos lo etiquetan con la arquitectura qwen3_5 y como finetune del modelo base. No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

El paquete MLX es una conversion directa a FP16 para Apple Silicon: segun la model card, el config.json declara `float16` y el header de los safetensors muestra 736 tensores F16 y 24 BF16, sin conversion silenciosa de dtype ni recuantizacion. Los ficheros auxiliares (`preprocessor_config.json`, `processor_config.json`, `video_preprocessor_config.json`) apuntan a un modelo con componentes de procesamiento de video/imagen, aunque no se especifica la naturaleza exacta de la fusion multimodal.

## Capacidades

- Generacion de texto (capacidad base de un modelo de 9B parametros, aunque no se documentan tareas concretas)
- Procesamiento multimodal potencial: la presencia de configuraciones de preprocesador de imagen y video sugiere soporte para entradas visuales y de video, pese a que la model card no lo confirma explicitamente
- Ejecucion nativa en macOS Apple Silicon via MLX/Metal
- Compatibilidad con los loaders de `mlx_lm` y, segun la model card, con `mlx_audio` para arquitecturas de voz/TTS
- Capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas, codigo o multilingue: no disponibles en la informacion proporcionada

## Casos de uso

- Doblaje automatico multilingue: el modelo se publica como parte de la plataforma NOESIS Professional Multilingual Dubbing Automation Platform, por lo que su uso previsto es como pieza en pipelines de doblaje y automatizacion con voz.
- Desarrollo local en Mac: investigadores que trabajan en equipos con chips M1/M2/M3/M4 pueden cargar el modelo directamente con MLX sin GPU dedicada ni cuantizacion adicional, aprovechando la memoria unificada.
- Prototipado de pipelines con video: la presencia de `video_preprocessor_config.json` permite hipotetizar uso en tareas que requieran procesar video (subtitulado, analisis de escenas), aunque esta capacidad no esta documentada.
- Inferencia en entornos sin CUDA: al estar orientado a Metal, sirve para entornos macOS donde no hay soporte nativo de CUDA ni de frameworks como vLLM.
- Investigacion sobre formatos MLX: util como caso practico para estudiar empaquetado FP16 en MLX y verificar precision frente al modelo original BF16.
- Evaluacion comparativa de cuantizaciones: la model card menciona que el autor publica tambien cuantizaciones GGUF o MoE; este paquete FP16 puede servir como referencia de calidad frente a dichas cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 18,8 GB (17,554 GiB); se necesita memoria unificada suficiente para cargar los pesos FP16 completos (en torno a 18-19 GB) mas el overhead del contexto.
- GPU recomendadas: Apple Silicon M1 Max o superior segun la model card; los modelos de 9B en FP16 requieren equipos con al menos 32 GB de memoria unificada de forma realista.
- Cabe en consumer: si, en Mac con chip M-series y memoria unificada adecuada; no esta pensado para GPU NVIDIA/AMD ni CUDA.
- Opciones de despliegue: MLX (mlx_lm.load/generate), mlx_audio para arquitecturas de voz/TTS; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en esta version.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alpie_seed-9B-MLX-fp16 | 9,4B | no disponible | MLX FP16 (safetensors) | no disponible | Hugging Face (AMAImediacom) |
| 169Pi/Alpie_seed (base) | no disponible | no disponible | safetensors | heredada (ver LICENSE) | Hugging Face (169Pi) |
| Otras cuantizaciones del mismo autor (GGUF/MoE) | no disponible | no disponible | GGUF | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos suficientes para comparar con modelos externos de la misma categoria.

## Limitaciones y advertencias

- La licencia no esta indicada en los metadatos del Hub; la model card remite al LICENSE del repositorio original 169Pi/Alpie_seed. Antes de uso comercial hay que verificar dicho fichero.
- No se documentan los idiomas soportados, lo que representa un riesgo en aplicaciones multilingues pese al nombre de la plataforma.
- Al ser un paquete FP16 de 18,8 GB, no cabe en muchos equipos portatiles con menos de 32 GB de memoria unificada.
- La model card incluye bastante contenido promocional (donaciones, enlaces a plataformas de pago) que no aporta informacion tecnica; no hay evaluaciones de calidad, benchmarks ni analisis de sesgos.
- El modelo tiene muy poca traccion (33 descargas, 0 likes) y no hay documentacion sobre alucinaciones, seguridad o rendimiento en produccion.
- El repositorio es el resultado de un empaquetado de un finetune de terceros; la responsabilidad sobre sesgos y calidad recae en el modelo original 169Pi/Alpie_seed.
- La presencia de ficheros como `.DS_Store` y `*.mhtml` en el repositorio sugiere un empaquetado manual poco depurado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AMAImediacom/Alpie_seed-9B-MLX-fp16
- Repositorio original (modelo base): https://huggingface.co/169Pi/Alpie_seed
- Organizacion: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn (fundador): https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
- Paginas de donacion mencionadas en la model card: https://boosty.to/amaimediacom, https://donatex.gg/widgets/donation-goal/89bc59e8-b69c-467a-9aa0-5e1c3f8842d6, https://www.donationalerts.com/r/djbionicl
