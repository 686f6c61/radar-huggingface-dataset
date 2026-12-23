# mflux-community/kandinsky-imagesr-2.0-mflux-q5

## Resumen
Kandinsky ImageSR 2.0 · MFlux Q5 es una conversión cuantizada a 5 bits del modelo de superresolución de imágenes Kandinsky-ImageSR-2.0, desarrollado originalmente por Kandinsky Lab y convertido a formato MLX por la comunidad MFlux-Community. Se trata de un modelo de imagen a imagen (image-to-image) especializado en escalado y restauración de detalle, pensado para ejecutarse de forma local en equipos con Apple Silicon mediante la librería MFlux.

La relevancia de esta versión concreta radica en su tamaño reducido: el repositorio ocupa 2,9 GB frente a los 8,1 GB de la versión BF16, lo que permite ejecutar el pipeline de superresolución en Macs con memoria unificada modesta. La cuantización es de tipo afín MLX a 5 bits aplicada tanto al transformer como al VAE, y el nivel de cuantización queda almacenado en los propios pesos, por lo que no requiere flags adicionales en tiempo de inferencia.

El modelo hereda la licencia MIT del modelo original, aunque el VAE incluido proviene de FLUX.1-schnell y está sujeto a Apache 2.0. No es una publicación oficial de los autores originales, sino una conversión comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de difusion image-to-image con transformer y VAE) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX affine quantization a 5 bits (Q5) en transformer y VAE |
| Idiomas soportados | No disponible |
| Licencia | MIT (modelo original); VAE bajo Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
No se dispone de información detallada sobre la arquitectura interna del modelo original Kandinsky-ImageSR-2.0 en la documentación proporcionada. Por el pipeline declarado (image-to-image) y la mención explícita a un transformer y un VAE cuantizados, se trata de un modelo de difusión con componente transformer y autoencoder variacional, similar a los pipelines de generación de imagen modernos. El VAE incluido proviene de black-forest-labs/FLUX.1-schnell.

La versión Q5 fue convertida con MFlux 0.25.0 el 23 de diciembre de 2026. La cuantización se aplica de forma afín a 5 bits sobre el transformer y el VAE, y el nivel queda grabado en los pesos. No se ha publicado información sobre el conjunto de entrenamiento, número de tokens, composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades
- Superresolución de imágenes mediante escalado controlado (por ejemplo, factor 4x).
- Restauración de detalle en imágenes de entrada a través del pipeline image-to-image.
- Ejecución local en Apple Silicon mediante MLX y la herramienta de línea de comandos `mflux-upscale-kandinsky-imagesr`.
- Carga de pesos desde el repositorio de Hugging Face o desde una copia local.
- No se documentan capacidades de generación de texto, visión por lenguaje, tool calling ni agentes.

## Casos de uso
- Superresolución de fotografías para impresión: el modelo permite escalar imágenes de entrada con un factor configurable (por ejemplo, 4x) para obtener versiones de mayor resolución antes de imprimir, aprovechando su pipeline image-to-image.
- Restauración de imágenes históricas o de baja resolución: se puede usar para recuperar detalle en escaneos y fotografías antiguas ejecutando el pipeline localmente en un Mac.
- Mejora de miniaturas y assets web: integrado en un flujo de preprocesado, permite generar versiones de mayor calidad de imágenes de producto o banners antes de publicarlas.
- Preparación de datasets de visión por computador: el escalado previo con el modelo puede mejorar la calidad de imágenes de entrenamiento de baja resolución en pipelines de machine learning.
- Flujos de trabajo creativos en local: al ejecutarse íntegramente en Apple Silicon sin depender de servicios en la nube, encaja en estudios que necesitan procesar imágenes sin enviar datos a terceros.
- Prototipado de pipelines de upscaling en investigación: la versión Q5 reduce el consumo de memoria frente a BF16, lo que facilita experimentar con distintos factores de escalado en equipos de desarrollo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: el repositorio Q5 ocupa 2,9 GB en disco; se recomienda al menos 4-6 GB de memoria unificada libre para cargar pesos y buffers de inferencia.
- GPU recomendadas: equipos Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con MLX; no está pensado para GPUs NVIDIA.
- Cabe en equipos consumer con Apple Silicon de gama base, aunque el rendimiento dependerá del modelo de chip y de la memoria disponible.
- Opciones de despliegue: MFlux (`mflux-upscale-kandinsky-imagesr`) como vía principal; descarga con `hf download`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0 · MFlux Q5 (este) | No disponible | No disponible | No disponible | MIT (VAE Apache 2.0) | Hugging Face, MFlux |
| Kandinsky-ImageSR-2.0 · MFlux BF16 | No disponible | No disponible | No disponible | MIT | Hugging Face, MFlux |
| Kandinsky-ImageSR-2.0 original | No disponible | No disponible | No disponible | MIT | Hugging Face |

Las versiones Q8, Q6, Q4 y Q3 del mismo modelo también están disponibles en la comunidad MFlux, con tamaños de 4,4 GB, 3,4 GB, 2,4 GB y 2,0 GB respectivamente. No se dispone de datos de rendimiento comparativo entre cuantizaciones.

## Limitaciones y advertencias
- No es una publicación oficial de los autores originales: es una conversión comunitaria y los pesos solo se han modificado mediante conversión a MLX y cuantización.
- La cuantización a 5 bits puede introducir pérdida de calidad frente a BF16 en detalles finos; no se han publicado métricas que cuantifiquen esa degradación.
- Restricción de plataforma: el formato MLX está orientado a Apple Silicon; no es directamente utilizable en GPUs NVIDIA ni en entornos CUDA.
- El VAE incluido proviene de FLUX.1-schnell y está sujeto a Apache 2.0, por lo que conviene revisar ambas licencias antes de uso comercial.
- No se dispone de información sobre sesgos, idiomas soportados ni límites de contexto, al no ser un modelo de lenguaje.
- Riesgo de artefactos en la superresolución de imágenes muy degradadas o con contenido poco representado en el entrenamiento original; no hay datos publicados al respecto.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-mflux-q5
- Modelo original: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- MFlux (GitHub): https://github.com/filipstrand/mflux
- Comunidad MFlux: https://huggingface.co/mflux-community
- Versión BF16: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-mflux-bf16
- Versión Q8: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-mflux-q8
- Versión Q6: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-mflux-q6
- Versión Q4: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-mflux-q4
- Versión Q3: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-mflux-q3
- VAE de origen: https://huggingface.co/black-forest-labs/FLUX.1-schnell
