# jordanwoodson/Muse-Glimmer-1.5-30B-mlx-8bit

## Resumen

Muse-Glimmer-1.5-30B-mlx-8bit es una cuantizacion en formato Apple MLX de 8 bits del modelo multimodal Muse-Glimmer-1.5-30B, desarrollado originalmente por meta-models. La conversion la firma el usuario jordanwoodson mediante la herramienta mlx-vlm (version 0.8.5) sobre mlx 0.33.0, y esta pensada para ejecutar inferencia de imagen-texto-a-texto en hardware Apple Silicon con memoria unificada.

El modelo base es un modelo multimodal de 30.000 millones de parametros (segun el nombre del repositorio) orientado a conversacion con entrada de imagen y texto. Esta variante cuantizada reduce el peso de las capas del modelo de lenguaje a 8 bits con group_size=64 y modo affine (aproximadamente 8,50 bits por peso), dejando el codificador de vision, el adaptador y las capas de proyeccion en bfloat16 nativo. El resultado son 33,44 GB de pesos repartidos en 7 shards.

Su relevancia radica en que permite desplegar un modelo multimodal de 30B en equipos Apple con 64 GB o mas de memoria unificada, algo inviable con los pesos en precision completa. La licencia heredada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | muse_glimmer (model_type); transformer multimodal con codificador de vision, adaptador y proyeccion; detalles internos no disponibles |
| Parametros totales | 30B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, group_size=64, mode=affine (~8,50 bpw); existe variante 4 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (7 shards, 33,44 GB) |

## Arquitectura y entrenamiento

La arquitectura declarada es `muse_glimmer`, un modelo multimodal de tipo image-text-to-text. La cuantizacion aplica 8 bits (group_size=64, modo affine) unicamente a las capas del modelo de lenguaje, mientras que el codificador de vision, el adaptador y las capas de proyeccion permanecen en bfloat16 nativo, lo que preserva la fidelidad de la parte visual. La configuracion incluye RoPE con rope_theta=500000.0.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas del modelo base. Todos los pesos y el entrenamiento son obra de meta-models; esta ficha corresponde solo a la conversion a MLX.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat aplicada mediante `apply_chat_template`.
- Comprension de imagenes combinadas con texto (pipeline image-text-to-text): el modelo recibe imagenes y prompts de texto y genera respuestas.
- Inferencia multimodal en Apple Silicon mediante mlx-vlm; tambien es compatible con LM Studio (oMLX) y con mlx-lm en modo solo texto.
- Capacidades de razonamiento, codigo, matematicas, tool calling o agentes: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible.

## Casos de uso

- Descripcion y analisis de imagenes en local: un desarrollador puede pasar una captura de pantalla, diagrama o fotografia junto con una pregunta en texto y obtener una respuesta generada, todo en su Mac sin enviar datos a la nube.
- Asistente visual en aplicaciones de escritorio para macOS: integrar el modelo con mlx-vlm permite construir un asistente que responde sobre el contenido de imagenes dentro de una app nativa, aprovechando la memoria unificada del chip Apple.
- Prototipado de pipelines multimodal en investigacion: al ser una cuantizacion 8 bits con el codificador de vision en bfloat16, sirve para validar flujos image-text-to-text en equipos de sobremesa antes de escalar a infraestructura mayor.
- Procesamiento de documentos escaneados o capturas: extraer informacion de imagenes de documentos y generar resumenes o respuestas estructuradas en un flujo local.
- Evaluacion comparativa de cuantizaciones: el autor publica tambien una variante 4 bits, lo que permite medir el compromiso entre calidad y memoria en el mismo modelo base.
- Chat multimodal en LM Studio: cargar el modelo en LM Studio (oMLX) para uso interactivo con imagenes sin escribir codigo, con el requisito de 64 GB o mas de memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria recomendada por el autor: 64 GB o mas de memoria unificada (Apple Silicon).
- Peso de los pesos: 33,44 GB en 7 shards, lo que deja margen para el contexto y el codificador de vision dentro de esos 64 GB.
- GPU recomendadas: chips Apple Silicon con memoria unificada de 64 GB o superior (por ejemplo, configuraciones de Mac Studio o MacBook Pro de gama alta). No aplica a GPU NVIDIA/AMD porque el formato MLX es especifico de Apple.
- Cabe en GPU de consumo: si, en equipos Apple con 64 GB o mas de memoria unificada; no cabe en GPUs de consumo con 24 GB o menos.
- Opciones de despliegue: mlx-vlm (CLI y Python), LM Studio (oMLX) y mlx-lm para uso solo texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-mlx-8bit (este) | 30B (no verificado) | no disponible | MLX 8 bits | Apache 2.0 | Codificador de vision en bfloat16 |
| Muse-Glimmer-1.5-30B-mlx-4bit | 30B (no verificado) | no disponible | MLX 4 bits | Apache 2.0 | Misma base, menor huella de memoria |
| meta-models/Muse-Glimmer-1.5-30B | 30B (no verificado) | no disponible | pesos originales | Apache 2.0 | Modelo base sin cuantizar |

No se dispone de datos de rendimiento para comparar cualitativamente con alternativas de otros fabricantes.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado y procede del nombre del repositorio; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La cuantizacion a 8 bits puede introducir degradacion de calidad frente al modelo base; no hay benchmarks publicados que lo cuantifiquen.
- El formato MLX es exclusivo de Apple Silicon; no es portable a CUDA ni a CPU generica sin reconversion.
- El modelo solo funciona en modo multimodal con mlx-vlm o LM Studio; mlx-lm solo cubre texto.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base para condiciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una conversion reciente y sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jordanwoodson/Muse-Glimmer-1.5-30B-mlx-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante 4 bits: https://huggingface.co/jordanwoodson/Muse-Glimmer-1.5-30B-mlx-4bit
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
