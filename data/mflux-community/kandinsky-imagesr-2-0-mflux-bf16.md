# mflux-community/kandinsky-imagesr-2.0-mflux-bf16

## Resumen

Kandinsky ImageSR 2.0 MFlux BF16 es la conversion a formato MLX en precision BF16 del modelo de superresolucion de imagen Kandinsky-ImageSR-2.0, desarrollado originalmente por Kandinsky Lab y adaptado por la comunidad MFlux-Community. Se trata de un modelo de image-to-image especializado en upscaling de imagenes: recibe una imagen de entrada y genera una version de mayor resolucion, con un factor de escalado configurable (por ejemplo, 4x).

La relevancia de esta version concreta radica en que permite ejecutar el modelo de forma local y nativa en Apple Silicon mediante MFlux, una implementacion en MLX de los principales modelos generativos de imagen. Al estar en BF16 sin cuantizar, el repositorio ocupa 8,1 GB y sirve como referencia de maxima fidelidad, con la posibilidad de cuantizar al vuelo o elegir variantes Q8, Q6, Q5, Q4 y Q3 publicadas por la misma comunidad.

El modelo hereda la licencia MIT del modelo original y el VAE incluido proviene de FLUX.1-schnell bajo Apache 2.0. No es una release oficial de los autores originales, sino una conversion comunitaria de los pesos a MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para superresolucion de imagen, segun el pipeline image-to-image) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | BF16 (este repo); variantes Q8, Q6, Q5, Q4 y Q3 publicadas por mflux-community; cuantizacion al vuelo con `--quantize` |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | MIT (modelo original); VAE incluido bajo Apache 2.0 (FLUX.1-schnell) |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repositorio | 8,1 GB (BF16) |
| Libreria | mflux |
| Pipeline | image-to-image |
| Modelo base | kandinskylab/Kandinsky-ImageSR-2.0 |
| Plataforma objetivo | Apple Silicon (MLX) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo original Kandinsky-ImageSR-2.0 ni sus datos de entrenamiento. Por el pipeline declarado (`image-to-image`) y la naturaleza de la tarea (superresolucion con factor de escalado configurable, como `--upscale-factor 4`), se trata de un modelo de difusion orientado a upscaling de imagenes. El VAE incluido en el paquete procede de black-forest-labs/FLUX.1-schnell y esta licenciado bajo Apache 2.0.

Esta version concreta no ha sido reentrenada: los pesos se modificaron unicamente mediante conversion a MLX con MFlux 0.25.0 el 23 de diciembre de 2026. La build BF16 es la de precision completa, sin cuantizacion, pensada como referencia de maxima fidelidad. No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Superresolucion de imagenes (upscaling) mediante pipeline image-to-image, con factor de escalado configurable (por ejemplo, 4x).
- Ejecucion local nativa en Apple Silicon mediante MLX a traves de la herramienta de linea de comandos `mflux-upscale-kandinsky-imagesr`.
- Cuantizacion al vuelo con la opcion `--quantize`, ademas de variantes pre-cuantizadas Q8 a Q3.
- Descarga automatica de pesos en el primer uso o uso de copia local mediante `hf download`.
- No es un modelo de texto: no dispone de generacion de lenguaje, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.
- No se ha documentado soporte de vision mas alla de la propia tarea de reconstruccion y escalado de imagen.

## Casos de uso

- Restauracion y ampliacion de fotografias de baja resolucion: el modelo recibe la imagen original y genera una version de mayor resolucion con un factor configurable, util para archivos historicos o material escaneado.
- Preparacion de imagenes para impresion: ampliar ilustraciones o capturas hasta resoluciones adecuadas para impresion sin salir del equipo local.
- Mejora de miniaturas y assets web: generar versiones de alta resolucion de imagenes de producto o banners para distintos tamanos de pantalla en un flujo por lotes.
- Flujos de trabajo en Mac sin conexion: al ejecutarse en MLX sobre Apple Silicon, permite procesar imagenes de forma privada y sin depender de servicios en la nube.
- Integracion en pipelines de diseno grafico: usando la CLI `mflux-upscale-kandinsky-imagesr` con `--image-path` y `--output`, se puede encadenar el upscaling dentro de scripts de procesamiento por lotes.
- Recuperacion de detalle en imagenes generadas por IA: aplicar el modelo como paso posterior de upscaling sobre salidas de modelos generativos de menor resolucion.
- Prototipado e investigacion en superresolucion: la build BF16 sirve como referencia de maxima fidelidad para comparar frente a las variantes cuantizadas Q8-Q3 en terminos de calidad y consumo de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Plataforma objetivo: Apple Silicon con MLX (requisito de la libreria mflux); no se documenta soporte para GPU NVIDIA ni CPU generica.
- Memoria para la build BF16: el repositorio ocupa 8,1 GB en disco; la memoria unificada necesaria para inferencia sera al menos del orden de ese tamano, aunque no se proporciona una cifra oficial.
- Variantes cuantizadas para reducir requisitos: Q8 (4,4 GB), Q6 (3,4 GB), Q5 (2,9 GB), Q4 (2,4 GB) y Q3 (2,0 GB), publicadas por mflux-community.
- Opcion de cuantizacion al vuelo mediante `--quantize` sobre la build BF16.
- Despliegue: herramienta CLI de MFlux (`mflux-upscale-kandinsky-imagesr`); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia dentro del mismo ecosistema, las variantes cuantizadas del propio modelo (Q8 a Q3) ofrecen el mismo pipeline con menor huella de disco y memoria:

| Variante | Tamano (GB) | Repositorio |
|---|---|---|
| BF16 | 8,1 | este repo |
| Q8 | 4,4 | mflux-community/kandinsky-imagesr-2.0-mflux-q8 |
| Q6 | 3,4 | mflux-community/kandinsky-imagesr-2.0-mflux-q6 |
| Q5 | 2,9 | mflux-community/kandinsky-imagesr-2.0-mflux-q5 |
| Q4 | 2,4 | mflux-community/kandinsky-imagesr-2.0-mflux-q4 |
| Q3 | 2,0 | mflux-community/kandinsky-imagesr-2.0-mflux-q3 |

## Limitaciones y advertencias

- Conversion comunitaria: no es una release oficial de los autores originales de Kandinsky-ImageSR-2.0; los pesos solo se han convertido a MLX.
- Dependencia de plataforma: requiere Apple Silicon y MLX; no es utilizable directamente en GPUs NVIDIA ni en entornos Linux con CUDA.
- La build BF16 no esta cuantizada y ocupa 8,1 GB, lo que puede ser excesivo en equipos con memoria unificada limitada; en esos casos conviene usar las variantes Q8-Q3.
- Licencia: MIT para el modelo original, pero el VAE incluido proviene de FLUX.1-schnell bajo Apache 2.0; deben respetarse ambas condiciones y consultar la model card original para posibles restricciones adicionales de uso.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion visual (artefactos en la reconstruccion) ni limites de resolucion de entrada o salida.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso ni validacion extensiva.
- No apto para tareas de texto, razonamiento, codigo o agentes: es exclusivamente un modelo de imagen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-mflux-bf16
- Modelo original: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- MFlux (repositorio): https://github.com/filipstrand/mflux
- Comunidad MFlux: https://huggingface.co/mflux-community
- Variante Q8: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-mflux-q8
- Variante Q6: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-mflux-q6
- Variante Q5: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-mflux-q5
- Variante Q4: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-mflux-q4
- Variante Q3: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-mflux-q3
- VAE de origen (FLUX.1-schnell): https://huggingface.co/black-forest-labs/FLUX.1-schnell
