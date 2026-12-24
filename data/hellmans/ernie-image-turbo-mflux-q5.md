# hellmans/ernie-image-turbo-mflux-q5

## Resumen

ERNIE-Image Turbo · MFlux Q5 es una conversion comunitaria cuantizada a 5 bits del modelo de generacion de imagenes Baidu ERNIE-Image-Turbo, empaquetada para ejecutarse en Apple Silicon mediante MLX a traves de la libreria MFlux. El repositorio, publicado por el usuario hellmans bajo el paraguas de MFlux-Community, no es una release oficial de Baidu: los pesos originales se han convertido a formato MLX y cuantizado con cuantizacion afin de 5 bits en el codificador de texto, el transformer y el VAE.

El resultado ocupa 8,1 GB frente a los 23,1 GB de la version BF16, lo que permite ejecutar generacion text-to-image de forma local en Macs con memoria unificada moderada, sin depender de servicios en la nube. La cuantizacion esta almacenada en los propios pesos, por lo que no hace falta pasar ningun flag de cuantizacion en tiempo de inferencia.

Es relevante para desarrolladores e investigadores que quieran evaluar modelos generativos de imagen de ultima generacion en hardware Apple con un compromiso razonable entre calidad y huella de memoria, y que necesiten una licencia permisiva (Apache 2.0) para integrarlo en flujos de trabajo propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion text-to-image con codificador de texto, transformer y VAE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine quantization de 5 bits (Q5); el repo ofrece variantes BF16, Q8, Q6, Q5, Q4 y Q3 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo original ni los datos de entrenamiento. Lo que si se indica es que el pipeline es text-to-image y que la conversion afecta a tres componentes diferenciados: el codificador de texto, el transformer y el VAE, todos ellos cuantizados con cuantizacion afin de 5 bits de MLX. El nivel de cuantizacion queda grabado en los pesos, de modo que la inferencia no requiere especificarlo.

La innovacion tecnica relevante de este repositorio es la propia conversion a MLX y la cuantizacion: permite ejecutar un modelo de generacion de imagen de gran tamano en Apple Silicon con memoria unificada, usando MFlux como runtime nativo. La model card indica que la conversion se realizo el 21 de agosto de 2026 y que los pesos solo se han modificado mediante conversion a MLX y cuantizacion, sin cambios en el modelo subyacente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con resoluciones configurables, por ejemplo 1024x1024.
- Control de semilla para reproducibilidad de resultados (`--seed`).
- Control de dimensiones de salida (`--width`, `--height`).
- Ejecucion local en Apple Silicon mediante MLX, sin dependencia de la nube.
- Inferencia con pesos cuantizados a 5 bits sin necesidad de aplicar cuantizacion en tiempo de ejecucion.
- Descarga automatica de pesos desde Hugging Face en el primer uso, o uso de copia local.
- No se documentan capacidades de edicion de imagen, inpainting, control por imagen, tool calling ni agentes.

## Casos de uso

- Generacion de ilustraciones y conceptos para prototipado de producto: el modelo permite producir imagenes 1024x1024 a partir de prompts descriptivos en local, util para iterar rapidamente sobre ideas visuales sin enviar datos a servicios externos.
- Creacion de material grafico para blogs y documentacion tecnica: con control de semilla y dimensiones, se pueden generar portadas o figuras reproducibles e integrarlas en pipelines de publicacion.
- Pruebas de concepto de aplicaciones creativas en Mac: desarrolladores que quieran integrar generacion de imagen en una app macOS pueden usar MFlux y este repo como backend ligero (8,1 GB) frente a la version BF16 (23,1 GB).
- Evaluacion comparativa de cuantizacion: investigadores pueden comparar la variante Q5 con Q8, Q6, Q4 y Q3 del mismo modelo para medir el impacto de la cuantizacion en calidad y velocidad sobre el mismo hardware.
- Generacion offline en entornos con requisitos de privacidad: al ejecutarse localmente, resulta adecuado para equipos que no pueden enviar prompts ni imagenes a APIs externas.
- Docencia y formacion en modelos generativos: el despliegue con un unico comando (`mflux-generate-ernie-image-turbo`) facilita demostraciones en aula o talleres sobre Apple Silicon.
- Experimentacion con pipelines de imagen en entornos de investigacion: la disponibilidad de multiples niveles de cuantizacion permite ajustar el consumo de memoria segun la maquina disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye metricas de calidad de imagen (FID, CLIP score, etc.), tiempos de inferencia ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo Q5 ocupa 8,1 GB en disco; la inferencia requiere cargar los pesos mas el overhead de MLX, por lo que se recomienda al menos 16 GB de memoria unificada en Apple Silicon (estimacion, no confirmada en la model card).
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX.
- No es compatible de forma nativa con GPU NVIDIA ni AMD; para esas plataformas habria que usar la version original del modelo en otro runtime.
- Opciones de despliegue: MFlux (`mflux-generate-ernie-image-turbo`), instalable con `uv tool install --upgrade mflux`. No se documentan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Descarga de pesos: automatica en el primer uso o manual con `hf download mflux-community/ernie-image-turbo-mflux-q5 --local-dir ./ernie-image-turbo-mflux-q5`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano en disco | Runtime | Licencia | Notas |
|---|---|---|---|---|---|
| ERNIE-Image-Turbo MFlux Q5 (este repo) | 5 bits MLX | 8,1 GB | MFlux / MLX | Apache 2.0 | Conversion comunitaria |
| ERNIE-Image-Turbo MFlux BF16 | 16 bits | 23,1 GB | MFlux / MLX | Apache 2.0 | Maxima fidelidad, mayor huella |
| ERNIE-Image-Turbo MFlux Q8 | 8 bits MLX | 12,4 GB | MFlux / MLX | Apache 2.0 | Mayor calidad que Q5, mas memoria |
| ERNIE-Image-Turbo MFlux Q4 | 4 bits MLX | 6,6 GB | MFlux / MLX | Apache 2.0 | Menor huella, mayor perdida de calidad |
| ERNIE-Image-Turbo MFlux Q3 | 3 bits MLX | 5,2 GB | MFlux / MLX | Apache 2.0 | Minima huella, calidad degradada |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo con alternativas de otros autores (por ejemplo, modelos de difusion de similar tamano en otros runtimes).

## Limitaciones y advertencias

- Conversion comunitaria: no es una release oficial de Baidu; los pesos han sido modificados por MFlux-Community y cualquier problema de calidad debe atribuirse a la conversion y cuantizacion, no al modelo original.
- La cuantizacion a 5 bits puede introducir perdida de calidad frente a BF16 o Q8; no se documenta el grado de degradacion.
- Riesgo de sesgos y alucinaciones visuales propio de los modelos text-to-image: la model card no detalla sesgos conocidos ni limitaciones de contenido.
- Idiomas soportados no documentados: se desconoce si el codificador de texto maneja prompts en castellano con la misma calidad que en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card remite a la model card original de Baidu para terminos completos y posibles restricciones adicionales; conviene revisarla antes de produccion.
- Dependencia de hardware Apple Silicon y del runtime MFlux: no hay soporte documentado para GPU NVIDIA, AMD ni despliegue en servidores Linux con CUDA.
- No se documentan requisitos minimos de memoria ni tiempos de generacion, por lo que el dimensionamiento en produccion debe validarse empiricamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hellmans/ernie-image-turbo-mflux-q5
- Modelo base original: https://huggingface.co/baidu/ERNIE-Image-Turbo
- MFlux (implementacion MLX): https://github.com/filipstrand/mflux
- MFlux-Community: https://huggingface.co/mflux-community
- Variante BF16: https://huggingface.co/mflux-community/ernie-image-turbo-mflux-bf16
- Variante Q8: https://huggingface.co/mflux-community/ernie-image-turbo-mflux-q8
- Variante Q6: https://huggingface.co/mflux-community/ernie-image-turbo-mflux-q6
- Variante Q4: https://huggingface.co/mflux-community/ernie-image-turbo-mflux-q4
- Variante Q3: https://huggingface.co/mflux-community/ernie-image-turbo-mflux-q3
