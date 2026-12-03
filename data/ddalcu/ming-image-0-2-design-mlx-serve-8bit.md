# ddalcu/Ming-Image-0.2-Design-MLX-Serve-8bit

## Resumen

Ming-Image-0.2-Design-MLX-Serve-8bit es una conversión cuantizada a 8 bits del modelo de generación de imágenes inclusionAI/Ming-Image-0.2-Design, realizada por el desarrollador ddalcu para su ejecución nativa en Apple Silicon mediante la librería MLX y el servidor mlx-serve. No se trata de un modelo nuevo, sino de una redistribución optimizada en memoria del modelo original de inclusionAI, que conserva la arquitectura y los pesos con cuantización afín de grupo 64 sobre los componentes principales.

El modelo resuelve el problema de ejecutar un generador texto-a-imagen de gran tamaño en hardware de consumo de Apple, reduciendo el paquete de descarga de 53 GB (bf16) a 29 GB y el uso residente tras carga a 25,4 GB, con un pico de 28,2 GB a 1024² y 36,7 GB a 2048². La arquitectura combina un MLLM Bailing-MoE de 16B-A1,4B, un conector Qwen2-1.5B y un DiT de 6B, con salida nativa en RGBA (canal alfa incluido).

Es relevante porque permite generar imágenes con transparencia, tipografía renderizada y diseños gráficos densos en texto directamente en un Mac, sin GPU dedicada, manteniendo una calidad medida de 24,8-33,2 dB de PSNR (mediana 29,9 dB) frente a la versión bf16 en seis prompts fotográficos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLLM Bailing-MoE (16B-A1,4B) + conector Qwen2-1.5B + DiT de 6B (difusión) |
| Parametros totales | 16B (MLLM) + 1,5B (conector) + 6B (DiT); total combinado no disponible |
| Parametros activos | 1,4B en el MLLM (MoE con 256 expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afín, group size 64 (MLX); el release original en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors con escalas y sesgos MLX (.scales / .biases) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de difusión texto-a-imagen compuesto por tres bloques: un MLLM Bailing-MoE de 16B con 1,4B parámetros activos y 256 expertos enrutados que procesa el prompt, un conector Qwen2-1.5B que proyecta las representaciones hacia el espacio del generador, y un DiT (Diffusion Transformer) de 6B con capas de atención y feed-forward. La salida es nativa en RGBA, de modo que cada imagen se devuelve como PNG con canal alfa.

En esta conversión se cuantizan a 8 bits la atención, densas, compartidas y los 256 expertos del MLLM, el conector completo y la atención y feed-forward del DiT. Permanecen en su precisión original los enrutadores, embeddings, LM head, normas, la torre de visión, el bloque mlp, el VAE y las capas de condicionamiento del DiT. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de imágenes texto-a-imagen con salida RGBA nativa (canal alfa incluido).
- Generación de diseños gráficos con tipografía renderizada, incluidos pósteres, borradores de UI y diseños densos en texto.
- Edición de imágenes: envío de una imagen con modo edit y una instrucción (por ejemplo, cambiar el color de una prenda o eliminar el fondo).
- Fotografía sintética: retratos de producto, bodegones y escenas fotográficas.
- Resolución configurable con ajuste al bucket de aspecto más cercano (tablas de 512, 1024 y 2048; relaciones de 1:4 a 4:1).
- Control de pasos de muestreo (por defecto 12) y de guidance_scale (por encima de 1 ejecuta dos pasadas por paso).
- Capacidad de razonamiento visual a través del MLLM y la torre de visión integrados.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Diseño de pósteres y material promocional: el modelo renderiza texto dentro de la imagen, por lo que puede generar carteles con titulares y logotipos tipografiados sin postproceso.
- Prototipado de interfaces de usuario: genera borradores de UI y mockups con transparencia para superponerlos sobre fondos en herramientas de diseño.
- Fotografía de producto para comercio electrónico: produce imágenes de producto sobre fondo transparente (RGBA) listas para catálogos y fichas de tienda.
- Edición rápida de imágenes: la función de edición permite cambiar colores o eliminar fondos mediante instrucciones en lenguaje natural, útil en flujos de retoque sin editor manual.
- Generación local en Mac para estudios pequeños: con 25,4 GB residentes y 48 GB de RAM se puede ejecutar a 1024² sin GPU dedicada, lo que encaja en equipos de diseño con Apple Silicon.
- Creación de assets para videojuegos y apps: la salida con alfa facilita sprites, iconos y elementos de interfaz directamente integrables en pipelines de build.
- Iteración rápida de conceptos visuales: 7 segundos por imagen a 1024² en M5 Ultra permite ciclos de exploración creativa con decenas de variantes por sesión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son de velocidad y fidelidad de la conversión:

| Metrica | Este paquete (8-bit) | Release bf16 |
|---|---|---|
| Descarga | 29 GB | 53 GB |
| Memoria residente tras carga | 25,4 GB | no disponible |
| Pico a 1024² | 28,2 GB | no disponible |
| Pico a 2048² | 36,7 GB | no disponible |
| 1024x1024, 12 pasos (M5 Ultra) | 7 s | 7 s |
| 2560x1440 / 1440x2560 | 33 s | 34 s |
| 2048x2048 | 40 s | 41 s |
| Edición a 1024² | ~19 s | no disponible |
| PSNR frente a bf16 (6 prompts) | 24,8-33,2 dB (mediana 29,9) | referencia |

## Requisitos de hardware

- RAM: Mac con 48 GB para generar a 1024² y 64 GB para 2048² (macOS asigna al GPU aproximadamente 3/4 de la RAM).
- Memoria residente: 25,4 GB tras la carga; pico de 28,2 GB a 1024² y 36,7 GB a 2048².
- GPU: Apple Silicon (M5 Ultra medido); no se especifican otros chips en la información disponible.
- GPU de consumo: no aplica a tarjetas NVIDIA/AMD; el paquete está pensado exclusivamente para Apple Silicon vía MLX.
- Despliegue: servidor mlx-serve con API HTTP compatible (endpoint /v1/images/generations) o la app MLX Serve en su pestaña de imagen.
- Latencia: 7 s por imagen a 1024² con 12 pasos en M5 Ultra; 40 s a 2048²; ~19 s por edición a 1024².
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resolucion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Ming-Image-0.2-Design-MLX-Serve-8bit | 16B-A1,4B + 1,5B + 6B | no disponible | hasta 2048² | MIT | Apple Silicon (MLX) |
| Ming-Image-0.2-Design (bf16) | mismos | no disponible | hasta 2048² | MIT | multiplataforma |
| Ming-Image-0.1-Design-8bit (mlx-community) | no disponible | no disponible | no disponible | no disponible | Apple Silicon (MLX) |

La comparación con generadores texto-a-imagen de otros fabricantes (por ejemplo, modelos de difusión de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El texto renderizado en la imagen es lo primero que se degrada con la cuantización: el PSNR mínimo de 24,8 dB corresponde a prompts con lettering en carteles.
- El modelo tiende a tipografiar nombres de marcas y revistas que aparezcan en el prompt; hay que omitirlos si no se desea ese texto en la imagen.
- No admite negative prompt; el control se limita a guidance_scale y al número de pasos.
- La edición mantiene el aspecto de la imagen de entrada a aproximadamente 1 MP, por lo que no sirve para ampliar resolución en el modo edición.
- Restricción de plataforma: requiere Apple Silicon y MLX; no es desplegable en GPU NVIDIA ni en entornos x86 convencionales.
- Requisito de memoria elevado para un equipo de consumo: 48 GB de RAM para 1024² y 64 GB para 2048².
- Sesgos conocidos del modelo base: no disponibles en la información proporcionada.
- Riesgo de alucinación visual y de errores en la composición: no cuantificado en la información disponible.
- La licencia MIT permite uso comercial, pero se hereda del release original de inclusionAI; conviene revisar el archivo LICENSE del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ddalcu/Ming-Image-0.2-Design-MLX-Serve-8bit
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- Licencia del modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design/blob/main/LICENSE
- Repositorio mlx-serve: https://github.com/ddalcu/mlx-serve
- Layout de referencia mlx-community: https://huggingface.co/mlx-community/Ming-Image-0.1-Design-8bit
