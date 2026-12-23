# mflux-community/kandinsky-imagesr-2.0-flash-mflux-q3

## Resumen

Kandinsky ImageSR 2.0 Flash MFlux Q3 es una version cuantizada a 3 bits del modelo de superresolucion de imagen Kandinsky-ImageSR-2.0-Flash, convertida por la comunidad MFlux-Community para ejecutarse en Apple Silicon mediante MLX. El modelo original lo desarrolla Kandinsky Lab y resuelve la tarea de image-to-image centrada en el reescalado (upscaling) de imagenes con un factor configurable, por ejemplo 4x.

La relevancia de esta variante concreta es practica: reduce el peso del repositorio a 1,1 GB frente a los 4,2 GB de la version BF16, lo que permite ejecutar el pipeline de superresolucion de forma local en equipos Mac con memoria unificada limitada, sin depender de servicios en la nube. La cuantizacion se aplica con el esquema de cuantizacion afin de MLX (3 bits) sobre el transformer y el VAE, y el nivel de cuantizacion queda almacenado en los propios pesos.

Se trata de una conversion no oficial: los pesos solo se han modificado respecto al lanzamiento original mediante la conversion a MLX y la cuantizacion, y la licencia MIT del modelo base se mantiene sin cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de difusion para image-to-image; transformer y VAE cuantizados en MLX) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | MLX affine de 3 bits (Q3) sobre transformer y VAE; el repo incluye tambien variantes BF16, Q8, Q6, Q5 y Q4 |
| Idiomas soportados | No disponible |
| Licencia | MIT (VAE incluido procedente de black-forest-labs/FLUX.1-schnell, Apache 2.0) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Kandinsky-ImageSR-2.0-Flash: la model card de esta conversion solo indica que el pipeline es image-to-image y que la cuantizacion se aplica sobre un transformer y un VAE. El VAE incluido en el repositorio procede de black-forest-labs/FLUX.1-schnell y esta licenciado bajo Apache 2.0.

No se dispone de datos sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de ajuste como RLHF o DPO. La unica innovacion tecnica documentada en esta ficha es la propia conversion: cuantizacion afin de 3 bits en MLX que almacena el nivel de cuantizacion en los pesos, de modo que no es necesario pasar el flag `--quantize` en tiempo de ejecucion. La conversion se realizo con MFlux 0.25.0 el 23 de diciembre de 2026.

## Capacidades

- Superresolucion de imagenes (upscaling) mediante pipeline image-to-image, con factor de reescalado configurable (el ejemplo de uso emplea `--upscale-factor 4`).
- Ejecucion local nativa en Apple Silicon a traves de MLX y la herramienta de linea de comandos `mflux-upscale-kandinsky-imagesr`.
- Carga automatica de pesos desde Hugging Face en el primer uso, con opcion de descarga local mediante `hf download`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues, al tratarse de un modelo de imagen.
- No se documentan modos especiales como thinking, vision o audio.

## Casos de uso

- Restauracion de fotografias antiguas o de baja resolucion: el modelo recibe una imagen de entrada y genera una version reescalada (por ejemplo 4x), adecuado para digitalizaciones con detalle limitado que se quieren preparar para impresion o archivo.
- Preparacion de imagenes para impresion: ampliar capturas o imagenes de producto a resoluciones mayores antes de enviarlas a imprenta, ejecutando el proceso en local en un Mac sin subir material sensible a servicios externos.
- Mejora de miniaturas y assets web: generar versiones de mayor resolucion de imagenes de catalogo o de blog para pantallas de alta densidad, con un pipeline reproducible por linea de comandos.
- Flujos de trabajo de diseno en equipos Mac: integrar el comando `mflux-upscale-kandinsky-imagesr` en scripts de procesado por lotes para ampliar carpetas de imagenes antes de revision de diseno.
- Prototipado de pipelines de vision en investigacion: disponer de una version cuantizada de 1,1 GB facilita experimentar con superresolucion en portatiles Apple Silicon con memoria unificada limitada.
- Procesado offline con requisitos de privacidad: al descargar los pesos con `hf download` y ejecutar en local, se puede ampliar documentacion grafica o imagenes medicas o personales sin salida de datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo Q3 ocupa 1,1 GB en disco; la memoria en ejecucion sera algo superior por el VAE y los buffers intermedios, pero no se proporciona una cifra concreta.
- GPU recomendadas: exclusivamente Apple Silicon (tags `mlx` y `apple-silicon`); no hay soporte documentado para GPU NVIDIA o AMD en esta conversion.
- Cabe en equipos consumer: si, en Mac con chip de la serie M; el tamano reducido de 1,1 GB lo hace apto para configuraciones con memoria unificada modesta, aunque no se especifica el minimo.
- Opciones de despliegue: MFlux (instalacion con `uv tool install --upgrade mflux`) mediante el comando `mflux-upscale-kandinsky-imagesr`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mflux-community/kandinsky-imagesr-2.0-flash-mflux-q3 | No disponible | No aplica | Sin benchmarks publicados | MIT | Hugging Face (este repo, 1,1 GB) |
| mflux-community/kandinsky-imagesr-2.0-flash-mflux-bf16 | No disponible | No aplica | Sin benchmarks publicados | MIT | Hugging Face (4,2 GB) |
| mflux-community/kandinsky-imagesr-2.0-flash-mflux-q8 | No disponible | No aplica | Sin benchmarks publicados | MIT | Hugging Face (2,4 GB) |
| kandinskylab/Kandinsky-ImageSR-2.0-Flash | No disponible | No aplica | No disponible | MIT | Hugging Face (modelo base) |

La comparativa mas directa es con las otras cuantizaciones de la misma familia MFlux: Q3 es la variante mas pequena (1,1 GB), frente a Q4 (1,4 GB), Q5 (1,6 GB), Q6 (1,9 GB), Q8 (2,4 GB) y BF16 (4,2 GB). No se dispone de datos de calidad comparativa entre cuantizaciones ni de modelos alternativos de superresolucion en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial de la comunidad MFlux-Community, no un lanzamiento de los autores originales del modelo.
- La cuantizacion a 3 bits puede degradar la calidad de la imagen generada respecto a BF16; no se publican metricas que cuantifiquen esa perdida.
- Solo funciona en Apple Silicon con MLX; no es desplegable en GPUs NVIDIA ni en entornos Linux con CUDA segun la documentacion disponible.
- No hay informacion sobre sesgos, riesgo de alucinacion visual (artefactos o detalles inventados en el reescalado) ni limitaciones de resolucion de entrada.
- Licencia MIT para el modelo, pero el VAE procedente de FLUX.1-schnell esta bajo Apache 2.0; conviene revisar la model card del modelo original para terminos y restricciones adicionales.
- Al ser un modelo de imagen, no aplican consideraciones de contexto de texto ni de idioma.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-flash-mflux-q3
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash
- Variante BF16: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-flash-mflux-bf16
- Variante Q8: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-flash-mflux-q8
- Variante Q6: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-flash-mflux-q6
- Variante Q5: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-flash-mflux-q5
- Variante Q4: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-flash-mflux-q4
- Repositorio MFlux: https://github.com/filipstrand/mflux
- Comunidad MFlux-Community: https://huggingface.co/mflux-community
- VAE de origen (FLUX.1-schnell): https://huggingface.co/black-forest-labs/FLUX.1-schnell
