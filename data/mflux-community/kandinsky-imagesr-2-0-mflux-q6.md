# mflux-community/kandinsky-imagesr-2.0-mflux-q6

## Resumen

Kandinsky ImageSR 2.0 · MFlux Q6 es una conversion comunitaria cuantizada a 6 bits del modelo de superresolucion de imagenes Kandinsky-ImageSR-2.0, desarrollado originalmente por Kandinsky Lab. La conversion la mantiene MFlux-Community y esta pensada para ejecutar el modelo localmente en Macs con Apple Silicon mediante MLX, la libreria de aprendizaje automatico nativa de Apple. El pipeline es image-to-image: recibe una imagen de entrada y la reescala a una resolucion mayor (el ejemplo oficial usa un factor de 4x).

El modelo original es un sistema de superresolucion basado en difusion, y esta version Q6 aplica cuantizacion afin de MLX (6 bits) tanto al transformer como al VAE, reduciendo el peso del repositorio a 3,4 GB frente a los 8,1 GB de la version BF16. La cuantizacion esta almacenada en los propios pesos, por lo que no hace falta pasar ningun flag adicional al ejecutar la inferencia.

Es relevante ahora porque permite hacer upscaling de imagenes de alta calidad sin conexion y sin GPU dedicada, aprovechando la memoria unificada de los chips Apple. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y se publico el 23 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion (transformer + VAE), segun la model card; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | Q6 (MLX affine quantization, 6 bits) en transformer y VAE; el repo ofrece tambien BF16, Q8, Q5, Q4 y Q3 |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT (el VAE incluido proviene de black-forest-labs/FLUX.1-schnell, Apache 2.0) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La model card describe el modelo como un sistema de difusion para superresolucion de imagenes (image-to-image), con un transformer y un VAE como componentes principales. El VAE incluido en el paquete procede de black-forest-labs/FLUX.1-schnell y esta licenciado bajo Apache 2.0. La conversion a MLX y la cuantizacion se realizaron con MFlux 0.25.0 el 23 de diciembre de 2026, modificando los pesos originales unicamente por conversion de formato y cuantizacion.

No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. Tampoco se detallan innovaciones tecnicas del modelo original (mecanismos de atencion, decodificacion, etc.) en la informacion proporcionada, mas alla de la propia arquitectura de difusion y del uso de cuantizacion afin de MLX para reducir el tamano en disco y memoria.

## Capacidades

- Superresolucion de imagenes (upscaling) mediante pipeline image-to-image.
- Factor de escala configurable; el ejemplo oficial usa `--upscale-factor 4`.
- Ejecucion local en Apple Silicon mediante MLX, sin necesidad de GPU dedicada.
- Cuantizacion integrada en los pesos: no requiere flag `--quantize` en tiempo de inferencia.
- Distribucion en multiples niveles de cuantizacion (BF16, Q8, Q6, Q5, Q4, Q3) para ajustar calidad y consumo de memoria.
- Soporte de descarga local del repositorio con `hf download` para uso sin conexion.
- No se documentan capacidades de generacion de texto, codigo, tool calling, agentes, vision multimodal ni audio.

## Casos de uso

- Restauracion y ampliacion de fotografias antiguas o de baja resolucion: el modelo recibe la imagen original y la reescala con un factor configurable, util para digitalizar archivos familiares o historicos en un Mac sin GPU externa.
- Preparacion de imagenes para impresion: ampliar capturas o fotos a resolucion de impresion (por ejemplo, con factor 4x) antes de enviarlas a una imprenta, aprovechando la cuantizacion Q6 para caber en memoria unificada de equipos Apple.
- Mejora de miniaturas y assets web: generar versiones de mayor resolucion de imagenes de producto o portadas para distintos tamanos de pantalla en un flujo de trabajo local y reproducible.
- Pipeline de edicion fotografica por lotes: integrar `mflux-upscale-kandinsky-imagesr` en scripts que procesen carpetas de imagenes, ya que la CLI acepta rutas de entrada y salida y el modelo se descarga una sola vez.
- Prototipado de superresolucion en investigacion: evaluar el comportamiento de un modelo de difusion de upscaling en hardware de consumo (Apple Silicon) antes de escalar a infraestructura con GPU, gracias a la disponibilidad de variantes Q3-Q8 y BF16 para comparar calidad.
- Uso sin conexion en entornos con privacidad estricta: descargar el repositorio con `hf download` y ejecutar el upscaling localmente sin enviar imagenes a servicios en la nube, adecuado para material sensible que no debe salir del equipo.
- Generacion de fondos o texturas de alta resolucion a partir de bocetos de baja resolucion: el pipeline image-to-image permite partir de una imagen pequena y obtener una version ampliada para usar como fondo en diseno grafico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio Q6 ocupa 3,4 GB en disco; en ejecucion hay que sumar la memoria del runtime MLX y los buffers de inferencia, por lo que se recomienda al menos 8 GB de memoria unificada en Apple Silicon (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: chips Apple Silicon (serie M) con MLX; no se mencionan GPU NVIDIA o AMD, ya que la libreria MFlux es especifica de MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; las variantes Q4 (2,4 GB) y Q3 (2,0 GB) reducen aun mas el requisito.
- Opciones de despliegue: MFlux (CLI `mflux-upscale-kandinsky-imagesr`), instalable con `uv tool install --upgrade mflux`; descarga de pesos con `hf download`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky ImageSR 2.0 MFlux Q6 (este) | no disponible | no aplica (imagen) | MIT (VAE Apache 2.0) | safetensors / MLX | Hugging Face, 3,4 GB |
| Kandinsky ImageSR 2.0 MFlux BF16 | no disponible | no aplica (imagen) | MIT (VAE Apache 2.0) | safetensors / MLX | Hugging Face, 8,1 GB |
| Kandinsky ImageSR 2.0 MFlux Q8 | no disponible | no aplica (imagen) | MIT (VAE Apache 2.0) | safetensors / MLX | Hugging Face, 4,4 GB |
| Kandinsky-ImageSR-2.0 original | no disponible | no aplica (imagen) | MIT | no disponible | Hugging Face (kandinskylab) |

La comparativa se limita a las variantes del mismo modelo y a su version original, ya que no se dispone de datos de otros modelos de superresolucion en la informacion proporcionada. La diferencia principal entre variantes es el nivel de cuantizacion y, por tanto, el tamano en disco y la memoria necesaria.

## Limitaciones y advertencias

- Es una conversion comunitaria no oficial: MFlux-Community no es el autor original del modelo, y los pesos solo se han convertido a MLX y cuantizado.
- La cuantizacion a 6 bits puede introducir perdida de calidad frente a BF16; no se han publicado metricas comparativas en la informacion disponible.
- No se dispone de informacion sobre sesgos del modelo original ni sobre el dataset de entrenamiento, por lo que no se pueden evaluar riesgos de sesgo.
- Riesgo de artefactos o alucinacion visual en superresolucion: no hay datos publicados sobre fidelidad en la informacion disponible.
- La licencia MIT del modelo debe respetarse; el VAE incluido proviene de FLUX.1-schnell y esta bajo Apache 2.0, por lo que hay que cumplir ambas condiciones.
- Dependencia de Apple Silicon y MLX: no es ejecutable directamente en GPU NVIDIA o en entornos Linux sin adaptacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- No se documentan idiomas ni capacidades de texto; el modelo es exclusivamente de imagen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-mflux-q6
- Modelo original: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Repositorio MFlux: https://github.com/filipstrand/mflux
- Organizacion MFlux-Community: https://huggingface.co/mflux-community
- Variante BF16: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-mflux-bf16
- Variante Q8: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-mflux-q8
- Variante Q5: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-mflux-q5
- Variante Q4: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-mflux-q4
- Variante Q3: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-mflux-q3
- VAE de FLUX.1-schnell: https://huggingface.co/black-forest-labs/FLUX.1-schnell
