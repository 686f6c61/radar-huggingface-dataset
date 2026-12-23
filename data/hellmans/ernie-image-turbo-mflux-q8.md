# hellmans/ernie-image-turbo-mflux-q8

## Resumen

`hellmans/ernie-image-turbo-mflux-q8` es una conversión cuantizada a 8 bits del modelo de generación de imágenes texto-a-imagen ERNIE-Image-Turbo de Baidu, adaptada para ejecutarse en Apple Silicon mediante MLX a través del framework MFlux. La conversión la firma el usuario `hellmans` y sigue el formato de la comunidad MFlux-Community, no es una publicación oficial de los autores originales del modelo.

El modelo resuelve el problema de ejecutar localmente un modelo de difusión de última generación en un Mac sin depender de servicios en la nube ni de GPUs NVIDIA. La cuantización Q8 reduce el peso del repositorio a 12,4 GB frente a los 23,1 GB de la versión BF16, lo que permite cargarlo en equipos Apple Silicon con memoria unificada moderada manteniendo una precisión cercana a la original.

Es relevante porque la cuantización se aplica de forma uniforme (MLX affine quantization de 8 bits) sobre los tres componentes del pipeline —encoder de texto, transformer y VAE— y el nivel de cuantización queda almacenado en los propios pesos, de modo que el usuario no necesita pasar flags adicionales al comando de generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion texto-a-imagen (encoder de texto + transformer + VAE), no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8 (MLX affine quantization de 8 bits); la familia MFlux ofrece tambien BF16, Q6, Q5, Q4 y Q3 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mflux |
| Tamano del repo | 12,4 GB (Q8) |
| Modelo base | baidu/ERNIE-Image-Turbo |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

La informacion disponible indica que el pipeline consta de tres componentes: encoder de texto, transformer y VAE, todos ellos cuantizados a 8 bits con cuantizacion afín de MLX. No se proporcionan detalles sobre el tipo de red del transformer, el numero de parametros, el numero de pasos de difusion ni la composicion del dataset de entrenamiento del modelo original.

El proceso de conversion se realizo el 2026-08-04 y consistio exclusivamente en transformar los pesos originales a formato MLX y aplicarles la cuantizacion; no se menciona ningun reentrenamiento, destilacion ni ajuste fino posterior. La version BF16 de referencia ocupa 23,1 GB, y las variantes Q6, Q5, Q4 y Q3 ocupan 9,5, 8,1, 6,6 y 5,2 GB respectivamente.

## Capacidades

- Generacion de imagenes a partir de prompts de texto en local sobre Apple Silicon.
- Ejecucion nativa en MLX, sin necesidad de CUDA ni de servicios externos.
- Control de dimensiones de salida (el ejemplo de uso emplea 1024x1024) y de semilla (`--seed`) para reproducibilidad.
- Cuantizacion embebida en los pesos: no requiere pasar el flag `--quantize` en tiempo de ejecucion.
- No se documentan capacidades de edicion de imagen, inpainting, control por imagen, tool calling ni modo de razonamiento.

## Casos de uso

- Generacion de ilustraciones y conceptos artisticos en local: un desarrollador en un Mac con Apple Silicon puede lanzar `mflux-generate-ernie-image-turbo` con un prompt y obtener una imagen 1024x1024 sin conexion a internet ni coste por API, gracias a que los pesos Q8 caben en 12,4 GB de memoria unificada.
- Prototipado rapido de assets para interfaces: equipos de producto pueden generar variantes de iconos, fondos o mockups con semillas fijas para iterar de forma reproducible antes de encargar arte final.
- Automatizacion de contenido editorial: integracion del comando CLI en scripts que generen cabeceras o ilustraciones para articulos a partir de descripciones textuales, aprovechando la licencia Apache 2.0 para uso comercial.
- Investigacion sobre cuantizacion en modelos de difusion: el repositorio sirve como punto de partida para comparar la calidad percibida entre BF16, Q8, Q6, Q5, Q4 y Q3 sobre el mismo modelo base, todas disponibles en la misma organizacion.
- Entornos con requisitos de privacidad: al ejecutarse integramente en local, los prompts y las imagenes generadas no salen del equipo, lo que resulta adecuado para material confidencial o sujeto a normativa de proteccion de datos.
- Docencia y demostraciones sin GPU: permite mostrar un pipeline texto-a-imagen moderno en aulas o talleres con portatiles Mac, sin depender de infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 12,4 GB solo para los pesos Q8, mas el overhead del runtime MLX y del proceso de difusion; en la practica se recomienda disponer de 16 GB o mas de memoria unificada.
- GPU compatibles: exclusivamente Apple Silicon (chips M-series con MLX); no es compatible con GPUs NVIDIA ni AMD.
- Cabe en equipos consumer Apple: Mac con 16 GB o 24 GB de memoria unificada para Q8; para equipos con 8 GB convendria usar las variantes Q4 (6,6 GB) o Q3 (5,2 GB).
- Opciones de despliegue: MFlux (CLI `mflux-generate-ernie-image-turbo`), instalable con `uv tool install --upgrade mflux`; descarga previa con `hf download`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hellmans/ernie-image-turbo-mflux-q8 | no disponible | no disponible | MLX Q8 (safetensors), 12,4 GB | apache-2.0 | Hugging Face, conversion comunitaria |
| mflux-community/ernie-image-turbo-mflux-bf16 | no disponible | no disponible | MLX BF16, 23,1 GB | apache-2.0 | Hugging Face, conversion comunitaria |
| mflux-community/ernie-image-turbo-mflux-q4 | no disponible | no disponible | MLX Q4, 6,6 GB | apache-2.0 | Hugging Face, conversion comunitaria |
| baidu/ERNIE-Image-Turbo | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face, modelo original |

No se dispone de datos de rendimiento ni de parametros para comparar con otros modelos texto-a-imagen de terceros.

## Limitaciones y advertencias

- Conversion comunitaria no oficial: el repositorio lo publica el usuario `hellmans` siguiendo el formato de MFlux-Community, no los autores originales de ERNIE-Image-Turbo; conviene validar la calidad frente a la version BF16 antes de usarlo en produccion.
- La cuantizacion Q8 introduce una perdida de precision respecto a BF16 que puede manifestarse en detalles finos, texto dentro de la imagen o composiciones complejas; no se aportan metricas que cuantifiquen esa degradacion.
- Exclusividad de plataforma: requiere Apple Silicon y MLX; no es desplegable en GPUs NVIDIA ni en servidores Linux con CUDA.
- Sin datos de benchmarks, idiomas soportados, resolucion maxima ni numero de pasos de inferencia en la informacion disponible.
- Riesgo de sesgos y de contenido inapropiado inherente a los modelos de difusion entrenados con datos web; la model card no documenta filtros ni mitigaciones.
- Licencia Apache 2.0 heredada del modelo original: permite uso comercial, pero deben revisarse los terminos completos de la model card de `baidu/ERNIE-Image-Turbo` por si existen restricciones adicionales de uso.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso ni de incidencias resueltas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hellmans/ernie-image-turbo-mflux-q8
- Modelo base original: https://huggingface.co/baidu/ERNIE-Image-Turbo
- MFlux (framework MLX para generacion de imagenes): https://github.com/filipstrand/mflux
- Organizacion MFlux-Community: https://huggingface.co/mflux-community
- Version BF16: https://huggingface.co/mflux-community/ernie-image-turbo-mflux-bf16
- Version Q6: https://huggingface.co/mflux-community/ernie-image-turbo-mflux-q6
- Version Q5: https://huggingface.co/mflux-community/ernie-image-turbo-mflux-q5
- Version Q4: https://huggingface.co/mflux-community/ernie-image-turbo-mflux-q4
- Version Q3: https://huggingface.co/mflux-community/ernie-image-turbo-mflux-q3
