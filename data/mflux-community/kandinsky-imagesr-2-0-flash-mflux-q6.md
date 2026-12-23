# mflux-community/kandinsky-imagesr-2.0-flash-mflux-q6

## Resumen

Kandinsky ImageSR 2.0 Flash · MFlux Q6 es una conversion cuantizada a 6 bits del modelo de superresolucion de imagen Kandinsky-ImageSR-2.0-Flash, desarrollado originalmente por Kandinsky Lab y adaptado por la comunidad MFlux-Community para ejecutarse en Apple Silicon mediante MLX. El modelo resuelve la tarea de image-to-image centrada en el reescalado y mejora de calidad de imagenes (upscaling), y su relevancia radica en que permite ejecutar localmente en un Mac un modelo de superresolucion de ultima generacion sin depender de servicios en la nube.

La conversion emplea cuantizacion afina de MLX a 6 bits aplicada tanto al transformer como al VAE, lo que reduce el repositorio a 1,9 GB frente a los 4,2 GB de la version BF16. El nivel de cuantizacion queda almacenado en los pesos, de modo que no es necesario pasar ningun flag adicional al cargar el modelo. Se distribuye con licencia MIT, heredada del modelo original, y el VAE incluido procede de FLUX.1-schnell bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion image-to-image con transformer y VAE, segun la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine quantization a 6 bits (Q6); existen versiones BF16, Q8, Q5, Q4 y Q3 en el mismo espacio de nombres |
| Idiomas soportados | no disponible |
| Licencia | MIT (VAE incluido bajo Apache 2.0, procedente de black-forest-labs/FLUX.1-schnell) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo original, mas alla de indicar que la cuantizacion Q6 se aplica de forma estandar sobre el transformer y el VAE. El VAE empaquetado proviene de FLUX.1-schnell (Apache 2.0), lo que sugiere un pipeline de difusion latente con un codificador/decodificador de imagenes y un transformer como columna vertebral, aunque no se confirma explicitamente en la informacion disponible.

No se proporcionan datos sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni si hubo tecnicas de ajuste como RLHF o DPO. La unica modificacion respecto al modelo original es la conversion a MLX y la cuantizacion a 6 bits, realizada con MFlux 0.25.0 el 23 de diciembre de 2026.

## Capacidades

- Superresolucion de imagenes mediante image-to-image, con factor de reescalado configurable (el ejemplo de la model card usa `--upscale-factor 4`).
- Ejecucion local en Apple Silicon de forma nativa mediante MLX, sin necesidad de GPU NVIDIA ni servicios externos.
- Cuantizacion integrada en los pesos: el nivel Q6 se detecta automaticamente al cargar el modelo.
- Distribucion en multiples niveles de cuantizacion (BF16, Q8, Q6, Q5, Q4, Q3) para ajustar el equilibrio entre calidad y consumo de memoria.
- Generacion de texto, razonamiento, codigo, tool calling, agentes, capacidades multilingues y vision/audio: no disponibles (el modelo es exclusivamente de superresolucion de imagen).

## Casos de uso

- Restauracion y mejora de fotografias antiguas o de baja resolucion: el modelo puede aplicar un factor de reescalado de 4x sobre imagenes de entrada para recuperar detalle en archivos historicos o escaneos, ejecutandose localmente en un Mac sin subir material sensible a la nube.
- Preparacion de imagenes para impresion: ampliacion de imagenes de producto o ilustraciones a resoluciones de impresion manteniendo coherencia visual, aprovechando que la cuantizacion Q6 reduce el peso a 1,9 GB y permite iterar rapidamente en equipos de escritorio.
- Mejora de miniaturas y assets web: generacion de versiones de alta resolucion a partir de imagenes pequenas para catalogo de e-commerce o fondos de pantalla, con un flujo de linea de comandos integrable en scripts de build.
- Prototipado en investigacion de vision por computador: uso del modelo como baseline local para experimentos de superresolucion sin coste de API, comparando resultados entre los distintos niveles de cuantizacion (BF16, Q8, Q6, Q5, Q4, Q3) disponibles en el mismo espacio de nombres.
- Pipeline de restauracion de video fotograma a fotograma: aplicacion del upscaler sobre secuencias de imagenes extraidas de video para reescalar contenido de archivo, ejecutandose en local con MLX en Apple Silicon.
- Flujos creativos de diseno grafico: ampliacion de bocetos o renders de baja resolucion antes de retoques finales en herramientas de edicion, manteniendo el proceso íntegramente en el equipo del disenador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio Q6 ocupa 1,9 GB en disco; la memoria en tiempo de ejecucion sera algo superior al cargar el modelo y procesar imagenes, aunque no se especifica una cifra concreta en la model card.
- GPU recomendadas: Apple Silicon exclusivamente, ya que el modelo usa MLX y la libreria MFlux; no se mencionan GPU NVIDIA, AMD ni CPU como plataformas soportadas.
- Cabe en equipos consumer: si, en cualquier Mac con chip Apple Silicon, dado el tamano reducido de la cuantizacion Q6 (1,9 GB). Para comparar, la version BF16 ocupa 4,2 GB y la Q3 1,1 GB.
- Opciones de despliegue: MFlux (libreria oficial para ejecutar el modelo), instalable con `uv tool install --upgrade mflux`; el comando `mflux-upscale-kandinsky-imagesr` ejecuta el upscaling, y `hf download` permite descargar los pesos en local. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kandinsky ImageSR 2.0 Flash · MFlux Q6 (este) | no disponible | no disponible | MIT (VAE Apache 2.0) | Hugging Face, MFlux | Conversion cuantizada a 6 bits para Apple Silicon, 1,9 GB |
| Kandinsky-ImageSR-2.0-Flash (original) | no disponible | no disponible | MIT | Hugging Face | Modelo base sin cuantizar ni convertir a MLX |
| Versiones MFlux BF16 / Q8 / Q5 / Q4 / Q3 | no disponible | no disponible | MIT | Hugging Face | Mismo modelo con otros niveles de cuantizacion (4,2 / 2,4 / 1,6 / 1,4 / 1,1 GB) |

No se dispone de datos de rendimiento ni de comparativas con otros modelos de superresolucion en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion comunitaria: no es un lanzamiento oficial de los autores del modelo original; cualquier problema de calidad derivado de la cuantizacion o de la conversion a MLX debe atribuirse a la adaptacion comunitaria.
- La cuantizacion a 6 bits puede introducir perdida de calidad frente a la version BF16; se recomienda validar resultados en el caso de uso concreto antes de llevarlo a produccion.
- Plataforma restringida: solo funciona en Apple Silicon mediante MLX y MFlux; no es portable a GPU NVIDIA ni a otros entornos sin reconversion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma, ya que el modelo es de imagen y la model card no los documenta.
- Restricciones de licencia: la licencia MIT del modelo original se hereda sin cambios, pero el VAE incluido procede de FLUX.1-schnell bajo Apache 2.0; conviene revisar la model card original para terminos y restricciones de uso adicionales.
- Los pesos solo han sido modificados respecto al lanzamiento original mediante conversion a MLX y cuantizacion; no se han aplicado ajustes adicionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-flash-mflux-q6
- Modelo original: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash
- Repositorio MFlux: https://github.com/filipstrand/mflux
- Comunidad MFlux-Community: https://huggingface.co/mflux-community
- Version BF16: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-flash-mflux-bf16
- Version Q8: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-flash-mflux-q8
- Version Q5: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-flash-mflux-q5
- Version Q4: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-flash-mflux-q4
- Version Q3: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-flash-mflux-q3
- VAE de origen (FLUX.1-schnell): https://huggingface.co/black-forest-labs/FLUX.1-schnell
