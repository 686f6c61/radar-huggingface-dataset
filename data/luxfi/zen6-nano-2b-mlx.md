# luxfi/zen6-nano-2b-mlx

## Resumen

Zen 6 Nano 2B MLX 4-bit es una distribucion cuantizada para Apple Silicon del modelo Zen 6 Nano 2B, un modelo de lenguaje denso de 2.000 millones de parametros de la familia Zen 6 desarrollada por Hanzo AI y la Zoo Labs Foundation. Esta variante, publicada bajo el identificador `luxfi/zen6-nano-2b-mlx`, es una "Lux Network Edition" derivada del checkpoint canonico `zenlm/zen6-nano-2b-mlx` y orientada a nodos L0/L1 de Lux Network, atestacion post-cuantica e inferencia verificable on-chain.

El modelo emplea una arquitectura hibrida Gated DeltaNet con soporte multimodal (texto e imagen), 24 capas, tamano oculto de 2.048 y una ventana de contexto de hasta 262.144 tokens. El checkpoint se distribuye en formato MLX affine 4-bit con `group_size=64`, ocupando 1,84 GB en un unico fichero safetensors, lo que lo hace apto para ejecucion local en equipos con memoria unificada de gama media.

Su relevancia radica en combinar un contexto muy largo (262K tokens) con un peso inferior a 2 GB, algo poco habitual en modelos densos de este tamano, y en ofrecer una licencia Apache 2.0 permisiva para uso comercial. La model card no documenta resultados de benchmarks ni detalles del proceso de entrenamiento mas alla de la cuantizacion desde el checkpoint BF16 canonico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zen 6 Nano 2B Multimodal Hybrid Gated DeltaNet Transformer |
| Parametros totales | 2B denso (texto + vision) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 262.144 tokens |
| Tipos de cuantizacion | MLX affine 4-bit (group_size=64); pesos ternarios GGUF disponibles en la variante Zen 6 Mini 2B |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX, 1 fichero, 1,84 GB) |

Otros datos de arquitectura: 24 capas y tamano oculto de 2.048. Tamano del repositorio en Hugging Face: 1,9 GB.

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura hibrida Gated DeltaNet con capacidad multimodal (texto y vision), organizada en 24 capas con un tamano oculto de 2.048 y un total de 2.000 millones de parametros densos. La Gated DeltaNet es una variante de atencion con estado recurrente que busca reducir el coste computacional de la atencion clasica manteniendo capacidad de modelado de dependencias largas, lo que explicaria la ventana de contexto de hasta 262.144 tokens anunciada en la model card.

El checkpoint publicado es una cuantizacion directa desde el checkpoint canonico BF16 de 16 bits a MLX affine 4-bit con `group_size=64`, sin que la informacion disponible indique un reentrenamiento posterior. No se documentan en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otra alineacion. La model card tampoco detalla innovaciones adicionales como decodificacion especulativa o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional y continuacion de texto en ingles, chino y otros idiomas (etiqueta `multilingual`).
- Procesamiento multimodal de texto e imagen, segun la especificacion "multimodal text + vision" de la model card.
- Ventana de contexto de hasta 262.144 tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Ejecucion en Apple Silicon mediante MLX (`mlx-lm`) y mediante el motor `hanzo-engine`.
- Inferencia verificable on-chain y atestacion post-cuantica en el contexto de los nodos L0/L1 de Lux Network (capacidad descrita por el autor, no verificable con la informacion disponible).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, uso de agentes, modo de razonamiento extendido ni procesamiento de audio.

## Casos de uso

- Asistente conversacional local en macOS: el modelo se ejecuta con `mlx-lm` sobre Apple Silicon con un peso de 1,84 GB, lo que permite mantener un chat privado sin conexion en un portatil con memoria unificada de 8 GB o mas.
- Analisis de documentos largos: con hasta 262.144 tokens de contexto, puede procesar contratos, informes o libros completos en una sola pasada para tareas de resumen, extraccion de entidades o preguntas y respuestas sobre el documento.
- Generacion de codigo asistida en el editor: la model card incluye un ejemplo de generacion de una funcion Python, por lo que es adecuado como autocompletado o generacion de fragmentos de codigo en flujos de desarrollo locales.
- Procesamiento de imagenes con descripcion textual: al ser multimodal texto + vision, puede emplearse para describir capturas, extraer texto de imagenes o responder preguntas sobre ellas en aplicaciones de escritorio.
- Nodos de inferencia en redes descentralizadas: la edicion Lux Network esta pensada para nodos L0/L1 con atestacion post-cuantica e inferencia verificable on-chain, de modo que el modelo puede servir como endpoint de inferencia en una red distribuida.
- Traduccion y atencion multilingue: con soporte para ingles, chino y otros idiomas, puede utilizarse en herramientas de traduccion o asistencia en entornos bilingues.
- Prototipado rapido de aplicaciones de IA en local: al caber en un unico fichero safetensors de 1,84 GB y cargarse con una sola linea de `mlx_lm.generate`, es util para validar ideas antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint 4-bit ocupa 1,84 GB en disco; en ejecucion se recomienda al menos 3-4 GB de memoria disponible para pesos, KV cache y overhead, aunque no se especifica en la model card.
- GPU recomendadas: Apple Silicon (series M1, M2, M3 y M4), al estar el checkpoint en formato MLX; no se mencionan GPU NVIDIA ni AMD en la informacion disponible.
- Compatibilidad con GPU de consumo: si, en equipos Apple Silicon con memoria unificada; no se documenta compatibilidad con GPU de consumo NVIDIA, ya que el formato es MLX.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`) y `hanzo-engine serve --model luxfi/zen6-nano-2b-mlx`, segun la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 6 Nano 2B MLX 4-bit (este) | 2B denso | 262.144 tokens | MLX 4-bit, group_size=64, 1,84 GB | Apache 2.0 | Hugging Face (`luxfi/zen6-nano-2b-mlx`) |
| Zen 6 Mini 2B | 2B (no confirmado) | No disponible | GGUF con pesos ternarios | No disponible en la informacion | Hugging Face (`zenlm/zen6-nano-2b`) |
| Zen 6 Nano 2B canonico (BF16) | 2B denso | 262.144 tokens | BF16 MLX | Apache 2.0 (lidereza del checkpoint base) | Hugging Face (`zenlm/zen6-nano-2b-mlx`) |

La comparativa se limita a las variantes de la misma familia documentadas en la model card; no se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no publica ningun resultado de benchmarks, por lo que el rendimiento real en tareas como razonamiento, codigo o matematicas no esta verificado.
- No se documentan datos del entrenamiento (tokens, composicion del dataset, alineacion), lo que impide evaluar sesgos y posibles contaminaciones.
- Se desconoce si la cuantizacion 4-bit introduce degradacion significativa respecto al checkpoint BF16 canonico.
- El soporte de idiomas solo declara ingles, chino y multilingue de forma generica; no hay evaluacion de calidad por idioma.
- El modelo es multimodal en especificacion, pero la informacion disponible no detalla la arquitectura del modulo de vision ni ejemplos de uso de imagen.
- El campo `modelscope` no se emplea; la inferencia en Apple Silicon esta limitada al ecosistema MLX y a `hanzo-engine`.
- Las afirmaciones sobre atestacion post-cuantica e inferencia verificable on-chain en nodos de Lux Network provienen de la model card del autor y no se pueden verificar con la informacion disponible.
- El repositorio presenta 0 descargas y 0 likes en la fecha de consulta, lo que indica que la variante es reciente o poco adoptada.
- Aunque la licencia es Apache 2.0, que permite uso comercial, debe revisarse el fichero NOTICE para atribuciones de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/luxfi/zen6-nano-2b-mlx
- Checkpoint canonico: https://huggingface.co/zenlm/zen6-nano-2b-mlx
- Variante ternaria GGUF: https://huggingface.co/zenlm/zen6-nano-2b
- Licencia: https://huggingface.co/zenlm/zen6-nano-2b-mlx/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen6-nano-2b-mlx/raw/main/NOTICE
- Web de Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
- Lux Network: https://lux.network
