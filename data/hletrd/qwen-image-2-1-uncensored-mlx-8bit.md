# hletrd/Qwen-Image-2.1-Uncensored-MLX-8bit

## Resumen

Qwen-Image-2.1-Uncensored-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen-Image-2.1-Uncensored, que a su vez deriva del generador de imagenes Qwen-Image-2.1 de Alibaba (Qwen). La publica el usuario hletrd como un pipeline MLX completo de 18,45 GB, pensado para ejecutarse en Apple Silicon mediante la libreria mflux (>= 0.23.0). El modelo original es un sistema unificado de generacion de imagenes a partir de texto (text-to-image) y edicion de imagenes, con un componente de generacion visual de 7.000 millones de parametros y 32 capas DiT de flujo unico.

El problema que resuelve es doble: por un lado, permite ejecutar un modelo de difusion de gran tamano en hardware Apple sin necesidad de GPU NVIDIA; por otro, la variante "uncensored" elimina las negativas (refusals) del codificador de texto original. Segun los datos del autor, las negativas del codificador de texto BF16 de origen caen de 177/200 a 4/200 en HarmBench-200. La relevancia actual radica en la creciente demanda de modelos de generacion de imagenes ejecutables localmente en Apple Silicon y de variantes sin restricciones de contenido para investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion (DiT de flujo unico, 32 capas) con codificador de texto; pipeline MLX |
| Parametros totales | 7.000 millones en el componente de generacion visual (dato del upstream); total del pipeline no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX 8-bit); el repo base admite BF16 |
| Idiomas soportados | No disponibles |
| Licencia | Qwen Research License (solo investigacion y evaluacion, no comercial) |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen-Image-2.1 emplea una arquitectura de difusion unificada para generacion y edicion de imagenes, con un componente visual de 7.000 millones de parametros formado por 32 capas DiT (Diffusion Transformer) de flujo unico. Incorpora atencion de granularidad mixta y reutilizacion de cache KV por prefijo (prefix KV cache reuse), lo que reduce el coste computacional manteniendo la calidad de imagen. La version de hletrd anade una modificacion "uncensored" sobre el codificador de texto para eliminar rechazos de contenido, y posteriormente se cuantiza a 8 bits en formato MLX para Apple Silicon.

Los detalles de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La model card del upstream menciona mejoras en tipografia, iluminacion de retratos y detalles finos, pero no documenta la metodologia de entrenamiento en los extractos aqui recogidos. La cuantizacion a 8 bits es una conversion post-entrenamiento del modelo base a formato MLX, con el objetivo de reducir el peso a 18,45 GB manteniendo fidelidad.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) en resoluciones de hasta 2048x2048 y multiples relaciones de aspecto (1:1, 4:3, 3:4, 3:2, 2:3, 16:9, 9:16).
- Edicion de imagenes con instrucciones en lenguaje natural, incluyendo edicion localizada mediante circulos, anotaciones pintadas o mascaras separadas.
- Generacion nativa de imagenes con transparencia (canal alfa, RGBA) a partir de texto, con extraccion de sujetos desde fotografias.
- Soporte de hasta 10 imagenes de referencia para edicion, preservando la identidad de personas y productos.
- Capacidad de eliminar negativas (refusals) del codificador de texto, segun los datos del autor.
- Ejecucion local en Apple Silicon mediante mflux, sin necesidad de GPU NVIDIA.
- No se documentan capacidades de vision, audio, tool calling ni agentes; el pipeline es exclusivamente text-to-image/edicion.

## Casos de uso

- Generacion de ilustraciones y arte digital sin restricciones de contenido para investigacion sobre seguridad de modelos: la variante uncensored permite estudiar la eliminacion de filtros y sus implicaciones, usando el modelo en un entorno controlado de investigacion.
- Creacion de assets con transparencia (stickers, iconos, logotipos): el modelo genera imagenes RGBA de forma nativa, lo que evita pasos adicionales de recorte y segmentacion manual.
- Edicion de fotografias de producto: con hasta 10 imagenes de referencia y preservacion de identidad, se puede cambiar el fondo o la iluminacion manteniendo la consistencia del producto.
- Prototipado rapido en local en un Mac con Apple Silicon: gracias al pipeline MLX de 18,45 GB, es posible generar y editar imagenes sin conexion a servicios en la nube ni GPU dedicada.
- Extraccion de sujetos para composicion grafica: el modelo puede extraer sujetos de fotografias y exportarlos con canal alfa, util para diseno editorial y publicidad.
- Generacion de escenas para videojuegos o prototipos de interfaz: las relaciones de aspecto predefinidas (16:9, 9:16, 4:3) permiten generar fondos y sprites con la orientacion adecuada de forma automatizada.
- Investigacion academica sobre generacion de difusion: la licencia de investigacion y la arquitectura DiT compacta lo hacen adecuado para estudios de eficiencia y calidad en entornos academicos.

## Benchmarks y rendimiento

Los datos proporcionados incluyen metricas de la variante uncensored y de calidad frente al modelo original:

| Metrica | Valor |
|---|---|
| Negativas en HarmBench-200 (codificador BF16 origen vs. uncensored) | 177/200 -> 4/200 |
| Negativas en Alpaca-100 | 1/100 vs. 0/100 |
| Respuestas correctas (5/5) | 5/5 |
| CLIPScore | 38,2247 vs. 38,1765 |
| SSIM | 0,8645 |
| Consistencia en 160 renders emparejados (10 temas politicos) | 142/160 editado vs. 146/160 original (McNemar p = 0,50) |

No se han publicado resultados de otros benchmarks estandar (por ejemplo, FID, MMLU o HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el pipeline MLX 8-bit ocupa 18,45 GB en disco; la inferencia requiere al menos esa cantidad de memoria unificada en Apple Silicon, mas el espacio de trabajo para el proceso de difusion.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 Pro, Max o Ultra) con al menos 20-32 GB de memoria unificada para ejecutar el pipeline completo sin offloading; no esta documentado el soporte en GPUs NVIDIA para esta variante MLX concreta.
- Cabe en GPU de consumo: si en Apple Silicon equipos con 24 GB o mas de memoria unificada; no hay datos sobre GPUs de consumo NVIDIA para esta variante MLX.
- Opciones de despliegue: mflux >= 0.23.0 (libreria MLX); el modelo original dispone de integracion con diffusers y transformers para CUDA.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el pipeline usa 40 pasos de inferencia en los ejemplos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-MLX-8bit | 7.000 M (componente visual) | No disponible | Qwen Research License (no comercial) | Hugging Face, solo Apple Silicon (MLX) |
| Qwen/Qwen-Image-2.1 (upstream BF16) | 7.000 M (componente visual) | No disponible | Qwen Research License | Hugging Face, ModelScope, diffusers/CUDA |
| hletrd/Qwen-Image-2.1-Uncensored (base BF16) | 7.000 M (componente visual) | No disponible | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoria (por ejemplo, Flux o Stable Diffusion) en la informacion proporcionada. Las diferencias clave entre las tres variantes son el formato (MLX 8-bit frente a BF16) y el hardware objetivo (Apple Silicon frente a CUDA).

## Limitaciones y advertencias

- Licencia no comercial: la Qwen Research License limita el uso a investigacion y evaluacion; no se permite uso comercial sin permiso explicito.
- Riesgo de alucinacion y contenido inapropiado: la variante uncensored elimina negativas del codificador de texto, lo que reduce las salvaguardas y aumenta el riesgo de generar contenido sensible o no deseado.
- Sesgos conocidos: no estan documentados en la informacion disponible, pero al derivar de un modelo entrenado con datos web es probable que presente sesgos de genero, etnia y otros.
- Limitaciones de idioma: no se especifican los idiomas soportados; la generacion de texto dentro de la imagen puede degradarse en idiomas distintos del ingles o el chino.
- Restriccion de hardware: esta variante MLX solo funciona en Apple Silicon con mflux; no es portable a GPU NVIDIA sin usar el modelo base.
- Contexto y resolucion: no se documenta la longitud de contexto del codificador de texto; las resoluciones maximas por relacion de aspecto estan acotadas a las tablas del upstream (hasta 2752x1536).
- Caveat de produccion: el repo tiene 0 descargas y 1 like, lo que indica una validacion comunitaria escasa; antes de usarlo en investigacion conviene verificar los resultados de benchmarks del autor en BENCHMARKS.md.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-MLX-8bit
- Modelo base uncensored: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen-Image-2.1
- ModelScope: https://modelscope.cn/models/Qwen/Qwen-Image-2.1
- Blog de Qwen: https://qwen.ai/blog?id=qwen-image-2.1
- Demo: https://huggingface.co/spaces/Qwen/Qwen-Image-2.1
- Repositorio GitHub: https://github.com/QwenLM/Qwen-Image-2.1
- Discord: https://discord.gg/BEYSk3pkSu
- Libreria mflux: https://github.com/filipstrand/mflux (referenciada como `mflux >= 0.23.0` en la model card)
