# master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit

## Resumen

Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit es una cuantizacion en formato MLX de 6 bits (6,577 bits por peso) del modelo Prompt-Omni-Qwen4-35B-A3B-Uncensored, un modelo multimodal de tipo image-text-to-text derivado de la familia Qwen4 y especializado en la generacion de prompts para text-to-image (T2I) y direccion de storyboards. Lo publica el usuario master-is-six y esta pensado para ejecutarse de forma nativa en Apple Silicon mediante la libreria MLX, con un tamano en disco de 42,85 GiB que requiere 64 GB o mas de memoria unificada en equipos Mac Studio.

El modelo parte de una arquitectura MoE (mixture of experts) con 35B parametros nominales y 3B activos por token, aunque el recuento real de parametros en los safetensors asciende a 55.964.637.075, lo que sugiere que la etiqueta "35B-A3B" no refleja el total efectivo de pesos. Esta version concreta ha sido sometida a un proceso de abliteration y post-entrenamiento sin censura, orientado a eliminar rechazos y restricciones de contenido, y conserva capacidades de vision para entrada de imagen junto con texto.

Su relevancia actual radica en dos factores: por un lado, ofrece una via de despliegue local en Mac para un modelo multimodal de gran tamano, algo poco habitual con cuantizaciones de 6 bits casi sin perdida; por otro, su enfoque en ingenieria de prompts para generacion de imagenes lo posiciona como herramienta especializada para estudios de diseno, ilustracion y produccion audiovisual que necesitan traducir ideas a prompts detallados. La licencia Apache-2.0 facilita su adopcion comercial, aunque la ausencia de benchmarks publicados y de trazas de evaluacion en esta ficha limita la comparacion objetiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), familia Qwen4, multimodal image-text-to-text |
| Parametros totales | 55.964.637.075 (segun safetensors); etiqueta comercial 35B |
| Parametros activos | 3B (segun la denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit (6,577 bpw); existen variantes GGUF, MLX 4-bit, NVFP4, W4A16+FP8 PLE, FP8 y BF16 en la misma familia |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura transformer con mezcla de expertos (MoE) heredada de la familia Qwen4, con un total nominal de 35B parametros y 3B activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamano. La variante aqui descrita es una cuantizacion MLX de 6 bits (6,577 bpw) generada a partir de los pesos BF16 del modelo base Prompt-Omni-Qwen4-35B-A3B-Uncensored, sin reentrenamiento adicional segun la model card. El pipeline declarado es image-text-to-text, por lo que conserva el codificador y las proyecciones multimodales para aceptar imagenes como entrada.

El modelo base ha sido sometido a un proceso de abliteration y post-entrenamiento orientado a eliminar comportamientos de rechazo y restricciones de contenido, y esta especializado en la generacion de prompts para T2I y direccion de storyboards. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifican innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La cuantizacion MLX 6-bit se presenta como "casi sin perdida" respecto al BF16, con verificacion de humo mediante mlx_vlm.

## Capacidades

- Generacion de texto conversacional y multimodal image-text-to-text.
- Generacion y refinamiento de prompts para text-to-image (T2I), con enfasis en descripciones cinematograficas y direccion de storyboards.
- Entrada de imagen junto con texto (vision), segun el pipeline image-text-to-text declarado.
- Capacidades de razonamiento y codigo: no confirmadas explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a ingles y chino (en, zh).
- Modo "uncensored" / abliterated: el modelo ha sido post-entrenado para reducir rechazos y restricciones de contenido.
- Integracion con LM Studio y servidor CLI mediante mlx_lm.server.

## Casos de uso

- Direccion de prompts para generacion de imagenes: el modelo traduce una idea o un guion breve a un prompt T2I detallado, con encuadre, iluminacion, estilo y composicion, aprovechando su especializacion declarada en esta tarea.
- Storyboarding para produccion audiovisual: a partir de una sinopsis, genera descripciones de plano consecutivas que pueden alimentar herramientas de generacion de imagenes o servir de guion visual para equipos de arte.
- Asistencia a ilustradores y disenadores graficos en Mac: al ejecutarse de forma nativa en Apple Silicon con MLX, permite iterar prompts localmente sin enviar material creativo a servicios en la nube.
- Analisis de imagenes de referencia con salida textual: dado que acepta entrada de imagen y texto, puede describir una referencia visual y proponer variaciones de prompt coherentes con su estilo.
- Prototipado rapido de campanas creativas: un equipo de marketing puede generar lotes de prompts para distintas lineas creativas y evaluar variedad antes de producir imagenes finales.
- Investigacion sobre modelos sin censura: util para estudiar el efecto de la abliteration en la calidad de generacion y en la diversidad de respuestas, en un entorno controlado y local.
- Despliegue en estaciones de trabajo Mac Studio de 64 GB o mas: integrable via LM Studio o servidor mlx_lm para uso individual o en pequenos equipos creativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las trazas y benchmarks del modelo base (master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored), pero no se incluyen cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM / memoria unificada estimada: 64 GB o mas en Apple Silicon para la variante MLX 6-bit, segun la model card (tamano en disco de 42,85 GiB).
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (Mac Studio, MacBook Pro de gama alta). No aplica a GPU NVIDIA para esta variante concreta.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 64 GB o mas de memoria unificada. Para GPUs NVIDIA de consumo existen variantes GGUF, NVFP4 y W4A16 de la misma familia.
- Opciones de despliegue: LM Studio (busqueda nativa del repo MLX), servidor CLI mediante `python -m mlx_lm.server`, y librerias `mlx-lm` y `mlx-vlm`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Variantes alternativas de la familia para otros hardware: GGUF (8-64 GB GPU), MLX 4-bit (30,0 GiB, para 32-48 GB), NVFP4 Basalt v2 (32,02 GiB, RTX 5090), W4A16+FP8 PLE (42,59 GiB, vLLM/SGLang), FP8 block-128 (75,12 GiB, H100/H200) y BF16 safetensors para fine-tuning.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit | 55,96B totales (3B activos) | no disponible | MLX 6-bit, Apple Silicon 64 GB+ | Apache-2.0 | Hugging Face |
| Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit | no disponible | no disponible | MLX 4-bit, Apple Silicon 32-48 GB | Apache-2.0 | Hugging Face |
| Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF | no disponible | no disponible | GGUF, GPU 8-64 GB | Apache-2.0 | Hugging Face |
| Prompt-Omni-Qwen4-35B-A3B-Uncensored-FP8 | no disponible | no disponible | FP8 block-128, H100/H200 | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento ni de benchmarks para establecer una comparacion cuantitativa con modelos de otras familias. Las alternativas listadas pertenecen a la misma familia y solo difieren en formato y cuantizacion.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Modelo "uncensored" / abliterated: puede generar contenido sensible, ofensivo o inapropiado sin filtros; requiere supervision y politicas de uso en produccion.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Ausencia de benchmarks publicados en esta ficha: no es posible verificar la calidad frente a alternativas.
- Longitud de contexto no especificada: limita la planificacion de casos de uso con documentos largos.
- La etiqueta "35B-A3B" no coincide con el recuento real de parametros (55,96B), lo que puede inducir a error en el dimensionamiento de hardware.
- Cuantizacion de 6 bits: aunque se presenta como casi sin perdida, existe degradacion potencial frente al BF16 en tareas sensibles.
- Requiere 64 GB o mas de memoria unificada en Apple Silicon; no es desplegable en GPUs NVIDIA en este formato.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo sin censura debe evaluarse conforme a la legislacion aplicable y a las politicas de la organizacion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit
- Variante NVFP4 Basalt: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Variante W4A16 + FP8 PLE: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE
- Variante FP8: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-FP8
- Modelo hermano Jumping-Omni-35B-MLX-6bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit
- Checksums: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit/blob/main/SHA256SUMS.txt
- Manifiesto del modelo: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit/blob/main/MODEL_MANIFEST.json
