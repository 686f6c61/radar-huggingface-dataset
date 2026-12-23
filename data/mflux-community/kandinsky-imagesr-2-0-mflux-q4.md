# mflux-community/kandinsky-imagesr-2.0-mflux-q4

## Resumen

`mflux-community/kandinsky-imagesr-2.0-mflux-q4` es una conversión comunitaria cuantizada en 4 bits (Q4) del modelo de superresolución de imagen **Kandinsky-ImageSR-2.0**, desarrollado por kandinskylab. El modelo original realiza tareas de *image-to-image* orientadas al reescalado y mejora de detalle de imágenes (upscaling), y esta versión lo adapta al formato nativo **MLX** para ejecutarse localmente en Macs con Apple Silicon a través de la herramienta MFlux.

La relevancia de esta variante radica en su huella reducida: el repositorio ocupa 2,4 GB (frente a los 8,1 GB de la versión BF16), lo que permite ejecutar un modelo de superresolución de última generación en equipos de consumo con memoria unificada limitada. La cuantización es de tipo afín de MLX a 4 bits aplicada sobre el transformer y el VAE, y el nivel de cuantización queda almacenado en los propios pesos.

Es importante señalar que se trata de una conversión no oficial de la comunidad MFlux-Community, no de un lanzamiento de los autores originales. La licencia heredada es MIT, con la salvedad de que el VAE incluido proviene de FLUX.1-schnell y está sujeto a Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para image-to-image; el repo menciona transformer y VAE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | MLX affine 4-bit (Q4); existen variantes BF16, Q8, Q6, Q5 y Q3 |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT (VAE incluido bajo Apache 2.0, procedente de FLUX.1-schnell) |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 2,4 GB |
| Libreria | mflux (MLX) |
| Pipeline | image-to-image |
| Modelo base | kandinskylab/Kandinsky-ImageSR-2.0 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original: la model card de esta conversión únicamente indica que la cuantización Q4 se aplica mediante cuantización afín de MLX sobre dos componentes, el **transformer** y el **VAE**. El VAE procede de black-forest-labs/FLUX.1-schnell (licencia Apache 2.0), lo que sugiere una arquitectura de difusión latente con un codificador/decodificador VAE y un transformer como denoiser, patrón habitual en los modelos de generación de imagen contemporáneos.

No se dispone de datos sobre el número de tokens o imágenes de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO (poco habituales en modelos de imagen). La conversión se realizó con MFlux 0.25.0 el 23 de diciembre de 2026, y las únicas modificaciones respecto al modelo original son la conversión a MLX y la cuantización; no se realizó ningún reentrenamiento.

## Capacidades

- Superresolución de imágenes (*upscaling*) con factor configurable; el ejemplo de uso muestra un factor de 4x.
- Tarea *image-to-image*: toma una imagen de entrada y produce una versión mejorada o reescalada.
- Ejecución local en Apple Silicon mediante MLX, sin necesidad de GPU NVIDIA ni de servicios en la nube.
- Cuantización integrada en los pesos: no requiere pasar un flag `--quantize` en tiempo de inferencia.
- No se documentan capacidades de generación de texto, razonamiento, código, visión comprensiva, tool calling ni agentes; es un modelo puramente de procesamiento de imagen.
- No se documenta soporte multilingüe ni modo de razonamiento (etiquetas think).

## Casos de uso

- **Mejora de fotografías antiguas o de baja resolución en local**: el modelo reescala imágenes con un factor de 4x, adecuado para digitalizar y mejorar archivos personales en un Mac sin enviar datos a la nube.
- **Preparación de assets para impresión**: ampliar imágenes de origen para impresión a mayor tamaño manteniendo detalle, ejecutando el pipeline `mflux-upscale-kandinsky-imagesr` con el factor deseado.
- **Prototipado de pipelines de imagen en Apple Silicon**: desarrolladores que trabajan en Mac pueden integrar el modelo en flujos de procesamiento por lotes usando la librería MFlux en Python.
- **Upscaling en entornos con memoria limitada**: la variante Q4 (2,4 GB) permite ejecutar el modelo en equipos con 8-16 GB de memoria unificada, donde la versión BF16 (8,1 GB) resultaría inviable.
- **Generación de miniaturas de alta calidad**: a partir de imágenes pequeñas se pueden obtener versiones de mayor resolución para catálogos, galerías web o previsualizaciones.
- **Flujos de trabajo offline y con requisitos de privacidad**: al ejecutarse íntegramente en local, es apto para material que no puede salir del dispositivo, como imágenes médicas o documentos confidenciales (siempre que la licencia y el uso previsto lo permitan).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM/memoria unificada estimada**: el repositorio pesa 2,4 GB, por lo que la inferencia Q4 requiere aproximadamente esa cantidad de memoria más el overhead de activaciones; se estima un mínimo práctico de 8 GB de memoria unificada en Apple Silicon.
- **GPU recomendadas**: exclusivamente Apple Silicon (series M1, M2, M3, M4) mediante MLX; no es compatible con GPU NVIDIA ni AMD en su forma actual.
- **Consumer GPU**: sí cabe en Macs de consumo con 8 GB o más de memoria unificada; no aplica a GPUs de consumo NVIDIA/AMD.
- **Opciones de despliegue**: MFlux (CLI `mflux-upscale-kandinsky-imagesr` y librería Python); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al ser un modelo de imagen en formato MLX.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano | Plataforma | Licencia |
|---|---|---|---|---|
| kandinsky-imagesr-2.0-mflux-q4 (este) | Q4 (MLX affine) | 2,4 GB | Apple Silicon (MLX) | MIT |
| kandinsky-imagesr-2.0-mflux-bf16 | BF16 | 8,1 GB | Apple Silicon (MLX) | MIT |
| kandinsky-imagesr-2.0-mflux-q8 | Q8 | 4,4 GB | Apple Silicon (MLX) | MIT |
| kandinskylab/Kandinsky-ImageSR-2.0 | Original (sin cuantizar) | no disponible | no disponible | MIT |

No se dispone de información sobre modelos comparables de otros autores (por ejemplo, otros upscalers de difusión) en la documentación proporcionada.

## Limitaciones y advertencias

- **Conversión no oficial**: este repositorio es una conversión comunitaria de MFlux-Community; los autores originales no lo respaldan ni lo mantienen.
- **Exclusivo de Apple Silicon**: al estar en formato MLX, no puede ejecutarse en GPUs NVIDIA, AMD ni en CPU convencional sin reconversión.
- **Pérdida de calidad por cuantización**: la cuantización Q4 introduce degradación respecto a BF16; para usos donde la fidelidad sea crítica conviene evaluar Q8 o BF16.
- **Licencia del VAE**: aunque el modelo hereda MIT, el VAE incluido proviene de FLUX.1-schnell y está bajo Apache 2.0; hay que cumplir ambas licencias.
- **Restricciones del modelo original**: la model card remite a los términos del modelo original para posibles restricciones de uso adicionales que no se detallan aquí.
- **Sin datos de rendimiento**: no hay benchmarks publicados que permitan estimar la calidad objetiva del upscaling ni compararla con alternativas.
- **Riesgo de artefactos**: como todo modelo generativo de imagen, puede introducir detalles inventados o artefactos en zonas de la imagen con poca información; no es una reconstrucción fiel garantizada.
- **Sin soporte de texto ni razonamiento**: no debe emplearse para tareas de lenguaje, código o agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-mflux-q4
- Modelo original: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Versión BF16: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-mflux-bf16
- Versión Q8: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-mflux-q8
- Versión Q6: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-mflux-q6
- Versión Q5: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-mflux-q5
- Versión Q3: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-mflux-q3
- Repositorio MFlux: https://github.com/filipstrand/mflux
- Organización MFlux-Community: https://huggingface.co/mflux-community
- VAE de origen (FLUX.1-schnell): https://huggingface.co/black-forest-labs/FLUX.1-schnell
