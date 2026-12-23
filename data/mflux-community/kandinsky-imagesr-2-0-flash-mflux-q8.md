# mflux-community/kandinsky-imagesr-2.0-flash-mflux-q8

## Resumen

Kandinsky ImageSR 2.0 Flash · MFlux Q8 es una conversión comunitaria cuantizada a 8 bits del modelo de superresolución de imágenes Kandinsky-ImageSR-2.0-Flash, desarrollado por Kandinsky Lab. La conversión la mantiene MFlux-Community y está empaquetada para MFlux, la implementación en MLX nativo que permite ejecutar modelos generativos de imagen en Apple Silicon (Macs con chips M1/M2/M3/M4) sin dependencias de CUDA.

El modelo resuelve la tarea de image-to-image de reescalado (upscaling) de imágenes: recibe una imagen de entrada y produce una versión ampliada, típicamente con factor 4x, reconstruyendo detalle fino. Esta variante Q8 aplica cuantización afín de MLX de 8 bits sobre el transformer y el VAE, reduciendo el repositorio a 2,4 GB frente a los 4,2 GB de la versión BF16, lo que facilita su ejecución en equipos Apple con memoria unificada moderada.

Es relevante porque demuestra el ecosistema creciente de conversiones cuantizadas para hardware Apple, con licencia MIT heredada del modelo original y un VAE procedente de FLUX.1-schnell (Apache 2.0). No es una versión oficial de los autores originales, sino una conversión de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de difusion para superresolucion; transformer + VAE) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | Q8 (MLX affine quantization, 8 bits) sobre transformer y VAE; versiones BF16, Q6, Q5, Q4 y Q3 disponibles en otros repos |
| Idiomas soportados | No disponible (modelo de imagen) |
| Licencia | MIT (modelo original); VAE bajo Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repo | 2,4 GB |
| Pipeline | image-to-image |
| Libreria | mflux (MLX, Apple Silicon) |
| Modelo base | kandinskylab/Kandinsky-ImageSR-2.0-Flash |
| Conversion | MFlux 0.25.0, 2026-12-23 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original más allá de que se trata de un modelo de difusión para superresolución de imágenes compuesto por un transformer y un VAE. El VAE incluido en este repositorio procede de black-forest-labs/FLUX.1-schnell y está licenciado bajo Apache 2.0. La conversión a MLX y la cuantización Q8 se realizaron con MFlux 0.25.0; la cuantización afín de 8 bits se aplica tanto al transformer como al VAE y el nivel de cuantización queda almacenado en los propios pesos, por lo que no se requiere el flag `--quantize` en la inferencia.

No se dispone de información sobre el número de tokens o pasos de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF/DPO o similares. Tampoco se documentan innovaciones técnicas específicas más allá de la propia cuantización MLX y el soporte nativo en Apple Silicon.

## Capacidades

- Superresolución de imágenes (upscaling) mediante pipeline image-to-image, con factor de ampliación configurable (el ejemplo oficial usa `--upscale-factor 4`).
- Reconstrucción de detalle fino a partir de imágenes de baja resolución.
- Ejecución local en Apple Silicon mediante MLX nativo, sin CUDA.
- Cuantización Q8 integrada en los pesos, sin necesidad de flags adicionales.
- Compatibilidad con el ecosistema MFlux (instalación vía `uv tool install --upgrade mflux`).
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo, al ser un modelo exclusivamente de imagen.

## Casos de uso

- Restauración y ampliación de fotografías antiguas o de baja resolución: el modelo recibe la imagen original y genera una versión 4x con detalle reconstruido, adecuado para archivo personal en un Mac.
- Preparación de assets para impresión o pantallas de alta densidad: ampliar imágenes de producto o ilustraciones antes de exportarlas a formatos de mayor resolución.
- Mejora de miniaturas y capturas en flujos de diseño: integrable en un pipeline local de MFlux para procesar lotes de imágenes antes de subirlas a una web.
- Postprocesado de imágenes generadas por otros modelos: ampliar salidas de modelos de difusión de menor resolución para obtener versiones finales más nítidas.
- Procesamiento por lotes en equipos Apple: al pesar 2,4 GB en Q8, cabe en Macs con memoria unificada moderada (16 GB o más) y permite ejecutar el upscaling sin depender de servicios en la nube.
- Prototipado e investigación en superresolución: servir como baseline cuantizado para comparar calidad frente a las variantes BF16, Q6, Q5, Q4 y Q3 del mismo modelo.
- Flujos de privacidad local: al ejecutarse íntegramente en el Mac, permite ampliar imágenes sensibles sin enviarlas a servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio Q8 ocupa 2,4 GB en disco; en inferencia se requiere memoria adicional para activaciones y buffers, por lo que se recomienda al menos 8-16 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No es compatible con GPUs NVIDIA ni AMD, ya que usa MLX.
- Cabe en equipos consumer: sí, en Macs con Apple Silicon; no está pensado para GPUs consumer de otras plataformas.
- Opciones de despliegue: MFlux (comando `mflux-upscale-kandinsky-imagesr`), con descarga automática desde Hugging Face o copia local mediante `hf download`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de texto y este es un modelo de imagen).
- Latencia y throughput: no disponibles en la información proporcionada.
- Alternativas de cuantización para ajustar memoria: BF16 (4,2 GB), Q6 (1,9 GB), Q5 (1,6 GB), Q4 (1,4 GB) y Q3 (1,1 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Tamano |
|---|---|---|---|---|---|
| kandinsky-imagesr-2.0-flash-mflux-q8 (este) | No disponible | No aplica | MIT | Apple Silicon (MLX) | 2,4 GB |
| kandinsky-imagesr-2.0-flash-mflux-bf16 | No disponible | No aplica | MIT | Apple Silicon (MLX) | 4,2 GB |
| kandinsky-imagesr-2.0-flash-mflux-q4 | No disponible | No aplica | MIT | Apple Silicon (MLX) | 1,4 GB |
| Kandinsky-ImageSR-2.0-Flash (original) | No disponible | No aplica | MIT | Multiplataforma (segun model card original) | No disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión comunitaria de MFlux-Community, no una versión oficial de Kandinsky Lab; los pesos solo se han modificado mediante conversión a MLX y cuantización.
- La cuantización Q8 puede introducir pérdida de calidad frente a la versión BF16; para máxima fidelidad conviene usar BF16 si la memoria lo permite.
- Exclusivo para Apple Silicon (MLX); no funciona en GPUs NVIDIA, AMD ni en CPU de forma práctica.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos, pero al ser un modelo de difusión para imágenes puede generar artefactos o detalles inventados en zonas de bajo contraste.
- La licencia MIT del modelo original aplica sin cambios; el VAE incluido procede de FLUX.1-schnell bajo Apache 2.0, por lo que conviene revisar ambas licencias antes de uso comercial.
- No hay información sobre idiomas ni sobre restricciones de contenido más allá de las del modelo original; consultar la model card original para términos completos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversión reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-flash-mflux-q8
- Modelo original: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash
- MFlux (GitHub): https://github.com/filipstrand/mflux
- Organización MFlux-Community: https://huggingface.co/mflux-community
- Variante BF16: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-flash-mflux-bf16
- Variante Q6: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-flash-mflux-q6
- Variante Q5: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-flash-mflux-q5
- Variante Q4: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-flash-mflux-q4
- Variante Q3: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-flash-mflux-q3
- VAE de origen (FLUX.1-schnell): https://huggingface.co/black-forest-labs/FLUX.1-schnell
