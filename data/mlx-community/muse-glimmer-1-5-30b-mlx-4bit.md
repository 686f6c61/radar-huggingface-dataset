# mlx-community/Muse-Glimmer-1.5-30B-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-MLX-4bit es una conversion cuantizada a 4 bits en formato MLX del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por la comunidad `mlx-community`. El modelo original es un modelo de imagen-texto-a-texto (image-text-to-text) de 30.000 millones de parametros orientado a tareas conversacionales con entrada de imagen, y esta variante lo adapta para su ejecucion en hardware Apple Silicon mediante el framework MLX.

La relevancia de esta publicacion radica en que reduce el modelo original a 4 bits con cuantizacion afin por grupos de 64 en las capas del modelo de lenguaje, manteniendo las capas de vision en bf16 sin cuantizar, lo que da una media de 5,243 bits por peso y un pico de memoria aproximado de 20 GB para un prompt de texto corto. El repositorio ocupa 19,5 GB.

La ficha se centra en la informacion disponible de la conversion; los detalles de arquitectura, entrenamiento y benchmarks del modelo original no se incluyen en la model card de esta variante y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal image-text-to-text con capas de vision y modelo de lenguaje; arquitectura concreta no especificada) |
| Parametros totales | 30.000 millones (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit afin (group size 64) en el modelo de lenguaje; capas de vision en bf16 sin cuantizar; media de 5,243 bits por peso |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`, cuantizacion 4-bit) |

## Arquitectura y entrenamiento

La informacion disponible corresponde a la conversion, no al entrenamiento del modelo base. El modelo original `meta-models/Muse-Glimmer-1.5-30B` es un modelo multimodal de tipo image-text-to-text que combina un modelo de lenguaje con capas de vision. En esta variante MLX, el modelo de lenguaje se cuantiza a 4 bits con cuantizacion afin y tamano de grupo 64, mientras que las capas de vision se mantienen en bf16 sin cuantizar. El resultado es una media de 5,243 bits por peso.

Un detalle tecnico destacable es que el modelo original activa el parametro `use_ij_pos_encoding`, que la version 0.8.5 de `mlx-vlm` ignora para esta arquitectura. Como consecuencia, las imagenes no cuadradas reciben embeddings posicionales incorrectos sin producir ningun error; el repositorio incluye el parche `mlx-vlm-muse-glimmer-1.5.patch` que corrige este comportamiento. La entrada de video no esta soportada por `mlx-vlm` 0.8.5 para este modelo.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con entrada de imagen (pipeline image-text-to-text).
- Razonamiento previo a la respuesta: el modelo razona antes de contestar, por lo que un limite bajo de `--max-tokens` puede cortar la respuesta antes de que se genere.
- Procesamiento de imagenes cuadradas correctamente; las imagenes no cuadradas requieren aplicar el parche incluido en el repositorio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Entrada de video: no soportada por `mlx-vlm` 0.8.5 para este modelo.

## Casos de uso

- Descripcion y analisis de imagenes en local en equipos Apple Silicon: el modelo puede recibir una imagen y un prompt de texto y generar una descripcion, aprovechando la conversion MLX 4-bit para ejecutarse con un pico de memoria de unos 20 GB en un prompt de texto corto.
- Asistentes conversacionales multimodales en macOS: integracion en aplicaciones de escritorio mediante `mlx-vlm`, gestionando turnos de conversacion con imagenes como entrada.
- Prototipado de pipelines de vision-lenguaje en investigacion: permite experimentar con un modelo de 30.000 millones de parametros en hardware de consumo Apple sin necesidad de GPU dedicada.
- Evaluacion de cuantizacion 4-bit frente al modelo original: util para medir el impacto de la cuantizacion afin (group size 64) en tareas de imagen-texto antes de desplegar en produccion.
- Generacion de texto asistida por imagen en entornos sin conexion: al ejecutarse en local con MLX, no requiere acceso a la red ni a APIs externas.
- Procesamiento por lotes de imagenes cuadradas con prompts de descripcion: usando el parche de posicion para garantizar embeddings correctos en imagenes no cuadradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 20 GB de pico de memoria para un prompt de texto corto, segun la model card.
- Tamano del repositorio: 19,5 GB.
- Hardware objetivo: Apple Silicon con MLX (la libreria declarada es `mlx`); no se especifican modelos de chip concretos.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato es MLX para Apple Silicon; no hay datos de despliegue en GPU CUDA.
- Opciones de despliegue: `mlx-vlm` 0.8.5 con Python 3.12 (entorno gestionado con `uv`), comando `mlx_vlm.generate`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento para establecer una comparativa.

## Limitaciones y advertencias

- Las imagenes no cuadradas producen embeddings posicionales incorrectos sin error en `mlx-vlm` 0.8.5; es obligatorio aplicar `mlx-vlm-muse-glimmer-1.5.patch` hasta que la libreria soporte `use_ij_pos_encoding`.
- La entrada de video no esta soportada por `mlx-vlm` 0.8.5 para este modelo.
- El modelo razona antes de responder; con un `--max-tokens` bajo la respuesta puede truncarse antes de generar la contestacion final.
- La cuantizacion a 4 bits puede degradar la calidad respecto al modelo original en bf16; no hay benchmarks publicados que cuantifiquen esta perdida.
- El recuento de parametros (30.000 millones) procede del nombre del modelo y no esta verificado.
- Licencia Apache 2.0: permite uso comercial, pero la model card remite a `USAGE_POLICY.md` del modelo original, que debe revisarse antes de desplegar.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Muse-Glimmer-1.5-30B-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
