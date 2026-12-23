# b2z/d3.1-nano-oQ8e

## Resumen

d3.1-nano-oQ8e es una cuantizacion mixta del modelo vllm-sr/d3.1-nano-FP8, publicada por el usuario b2z en Hugging Face. El checkpoint se ha generado con la herramienta oQ (oMLX v0.8.9) y se distribuye en formato MLX, pensado para ejecucion en Apple Silicon. El modelo combina un componente de lenguaje y un componente de vision, con un total de 2.214B pesos logicos y un almacenamiento de 2.482 GiB, lo que da una media efectiva de 9.630 bits por peso.

La relevancia de esta ficha radica en que se trata de una cuantizacion de precision mixta: la mayor parte de los pesos (84.981%) esta en affine 8-bit con grupo de 64, mientras que un 14.996% se mantiene en BF16 y un 0.024% en FP32. Esa mezcla permite conservar capas sensibles en mayor precision sin disparar el tamano del checkpoint, que se queda en 2.7 GB de repositorio.

No hay informacion publicada sobre licencia, idiomas, pipeline ni resultados de benchmarks, y el repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag qwen3_5, con componente de lenguaje y componente de vision) |
| Parametros totales | 2.214B pesos logicos (1.882B en el modelo de lenguaje, 0.331B en vision, 0.001B en decision readout) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta: affine 8-bit con grupo de 64 (84.981% de los pesos), BF16 (14.996%), FP32 (0.024%); media efectiva de 9.630 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria mlx), con custom_code |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base vllm-sr/d3.1-nano-FP8. El tag qwen3_5 sugiere una base de la familia Qwen 3.5, y el desglose de almacenamiento confirma una estructura multimodal con un modulo de lenguaje (1.882B pesos logicos) y un modulo de vision (0.331B), mas un pequeno modulo de decision readout (0.001B). El checkpoint original esta en FP8; la version aqui descrita es una recuantizacion realizada con oQ (oMLX v0.8.9).

La innovacion tecnica principal de esta publicacion es precisamente el esquema de cuantizacion mixta: en lugar de aplicar 8 bits a todos los tensores, oQ selecciona que capas permanecen en BF16 o FP32 y cuales pasan a affine 8-bit con grupo de 64. El resultado son 1.862 GiB en 8-bit, 0.618 GiB en BF16 y 0.002 GiB en FP32, para un total de 2.482 GiB. No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, segun el componente de lenguaje del modelo base.
- Procesamiento de vision, dado que el checkpoint incluye un modulo de vision de 0.331B pesos.
- Capacidades multimodales de entrada imagen-texto, inferidas de la presencia del modulo de vision.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el tamano de 2.482 GiB permiten ejecutar el modelo en Macs con memoria unificada de 8 GB o superior, algo inviable con el checkpoint FP8 original en muchos equipos de escritorio.
- Prototipado de asistentes multimodales en local: la presencia de un modulo de vision de 0.331B permite experimentar con tareas de descripcion de imagenes y preguntas visuales sin depender de APIs externas.
- Evaluacion de tecnicas de cuantizacion mixta: el desglose detallado de bits por componente lo convierte en un caso de estudio util para comparar la degradacion de calidad frente al modelo FP8 base.
- Desarrollo de aplicaciones de escritorio para macOS: la libreria mlx esta integrada en el ecosistema Apple, lo que facilita empaquetar el modelo en apps nativas con inferencia en el dispositivo.
- Pruebas de pipelines de vision-lenguaje en entornos con restricciones de memoria: con 2.7 GB de repositorio, cabe en portatiles y mini-PC con GPU integrada, permitiendo validar flujos antes de escalar a modelos mayores.
- Investigacion sobre cuantizacion post-entrenamiento: el checkpoint documenta de forma transparente la distribucion de precision (84.981% en 8-bit, 14.996% en BF16), lo que sirve para reproducir y auditar el metodo oQ.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada para inferencia: aproximadamente 2.5-3.0 GB para los pesos en 8-bit/BF16, mas el overhead de activaciones y del contexto; se recomienda al menos 4-6 GB de memoria unificada.
- GPU recomendadas: no hay datos especificos; al estar en formato MLX, el objetivo principal son chips Apple Silicon (series M1, M2, M3 y M4).
- Compatibilidad con GPU consumer: el tamano del checkpoint (2.482 GiB) permite en principio ejecutarlo en GPUs con 4-6 GB de VRAM, aunque el formato MLX no es directamente compatible con CUDA.
- Opciones de despliegue: MLX (libreria nativa del checkpoint); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d3.1-nano-oQ8e (este) | 2.214B logicos (9.630 bits/peso) | no disponible | no disponible | no disponible | Hugging Face, formato MLX |
| vllm-sr/d3.1-nano-FP8 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face, formato FP8 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer comparativas con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene consultar la licencia del modelo base vllm-sr/d3.1-nano-FP8 antes de desplegarlo en produccion.
- La cuantizacion mixta a 8-bit puede introducir degradacion de calidad respecto al checkpoint FP8 original, especialmente en tareas sensibles a la precision numerica.
- El modelo esta empaquetado en formato MLX, lo que limita su uso a entornos Apple Silicon o a herramientas con soporte MLX; no es directamente portable a CUDA sin conversion.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion del modelo base.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (23 de diciembre de 2026), por lo que no existe validacion comunitaria del checkpoint.
- El recuento de parametros no esta verificado por la plataforma y no debe usarse para inferir el tamano de los pesos ni la VRAM necesaria.
- El tag custom_code implica que la carga del modelo requiere codigo personalizado, lo que anade un riesgo de seguridad y de compatibilidad con versiones futuras de la libreria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/b2z/d3.1-nano-oQ8e
- Modelo base: https://huggingface.co/vllm-sr/d3.1-nano-FP8
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
