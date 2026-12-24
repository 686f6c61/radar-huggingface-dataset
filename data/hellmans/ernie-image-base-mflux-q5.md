# hellmans/ernie-image-base-mflux-q5

## Resumen

`hellmans/ernie-image-base-mflux-q5` es una conversion cuantizada a 5 bits del modelo de generacion de imagenes ERNIE-Image Base de Baidu, empaquetada para su ejecucion local en Apple Silicon mediante MFlux, la implementacion en MLX de los modelos de difusion generativos. El repositorio lo publica el usuario `hellmans` como conversión comunitaria del proyecto MFlux-Community, no como lanzamiento oficial de los autores originales del modelo.

El problema que resuelve es el de ejecutar un modelo texto-a-imagen de ultima generacion en un Mac sin depender de servicios en la nube ni de GPUs NVIDIA. La cuantizacion affine de 5 bits aplicada de forma uniforme al text encoder, al transformer y al VAE reduce el peso del repositorio a 8,1 GB, frente a los 23,1 GB de la version BF16, lo que permite cargarlo en equipos con menos memoria unificada.

Es relevante en el contexto actual de inferencia local en Apple Silicon: la libreria MFlux permite usar la aceleracion nativa de MLX sobre los chips M-series, y el nivel de cuantizacion queda almacenado en los propios pesos, de modo que no hace falta pasar ningun flag de cuantizacion al generar. La licencia heredada del modelo base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen (text encoder + transformer + VAE) segun la descripcion de la conversion; detalles internos del modelo base no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de generacion de imagenes, no de texto) |
| Tipos de cuantizacion | MLX affine quantization de 5 bits (Q5) aplicada a text encoder, transformer y VAE |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de `baidu/ERNIE-Image`) |
| Formato de pesos | Safetensors en formato MLX (libreria `mflux`) |
| Tamano del repositorio | 8,1 GB |
| Modelo base | `baidu/ERNIE-Image` |
| Fecha de conversion | 2026-08-21 |

## Arquitectura y entrenamiento

La informacion disponible describe la conversion, no el diseno interno del modelo original. El repositorio indica que la arquitectura consta de tres componentes cuantizados de forma independiente: text encoder, transformer y VAE, lo que confirma un pipeline de difusion con codificador de texto y decodificador latente. No se proporcionan datos sobre el numero de parametros, la profundidad del transformer, el tipo de atencion, la resolucion nativa de entrenamiento ni el numero de pasos de muestreo.

Tampoco hay informacion sobre el dataset de entrenamiento del modelo base, la composicion de los datos, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La unica innovacion tecnica documentada en esta ficha es la propia cuantizacion: MFlux aplica cuantizacion affine de 5 bits (Q5) a los tres componentes y almacena el nivel de cuantizacion dentro de los pesos, por lo que el flujo de generacion no requiere indicar `--quantize`. La conversion se realizo el 21 de agosto de 2026 por MFlux-Community.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (pipeline `text-to-image`), con control de resolucion mediante los parametros `--width` y `--height` (el ejemplo de la model card usa 1024x1024).
- Reproducibilidad mediante semilla fija (`--seed`), lo que permite repetir exactamente una generacion.
- Ejecucion local en Apple Silicon mediante MLX nativo, sin dependencias de servicios en la nube.
- Cuantizacion integrada en los pesos: la carga del modelo aplica el nivel Q5 sin configuracion adicional.
- Descarga automatica de pesos en el primer uso o uso de copia local mediante `hf download` y el flag `--model`.
- Edicion de imagenes, image-to-image, inpainting o soporte de tool calling: no disponibles en la informacion proporcionada.
- Capacidades multilingues en los prompts: no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado de ilustraciones en local para desarrolladores que trabajan en Mac: el modelo se ejecuta con `mflux-generate-ernie-image` sobre MLX y permite iterar sobre prompts y semillas sin coste de API ni envio de datos a terceros.
- Generacion de recursos visuales para proyectos personales o internos: con 8,1 GB de pesos, cabe en la memoria unificada de un Mac con 16 GB o mas, lo que facilita crear banners, fondos o iconos en el propio equipo.
- Evaluacion de modelos texto-a-imagen en investigacion: la disponibilidad de variantes Q3 a BF16 en el mismo proyecto permite comparar el impacto de la cuantizacion en la calidad de salida con un solo cambio de repositorio.
- Demostraciones y talleres sobre inferencia local: el flujo de instalacion con `uv tool install --upgrade mflux` y un unico comando de generacion reduce la barrera de entrada para mostrar modelos generativos en equipos Apple.
- Integracion en pipelines de contenido automatizado en macOS: la generacion con semilla fija y resolucion configurable permite producir imagenes deterministas para pruebas, documentacion o entornos de staging.
- Pruebas de concepto de producto basadas en imagen generativa: al estar bajo Apache 2.0, el modelo puede incorporarse a prototipos comerciales con la misma licencia del modelo base, siempre que se respeten los terminos originales.
- Creacion artistica con control de composicion por prompt y resolucion: util para exploracion visual rapida donde no se requiere un modelo de mayor fidelidad como BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas como FID, CLIP score, MMLU, HumanEval ni comparativas cuantitativas con otros modelos; solo se documenta el tamano de los pesos en cada nivel de cuantizacion (BF16 23,1 GB, Q8 12,4 GB, Q6 9,5 GB, Q5 8,1 GB, Q4 6,6 GB, Q3 5,2 GB). Tampoco se informa de latencia ni de throughput.

## Requisitos de hardware

- VRAM equivalente: el repositorio ocupa 8,1 GB en disco; en Apple Silicon se carga en memoria unificada, por lo que se recomienda un Mac con al menos 16 GB de memoria unificada para dejar margen al sistema y al proceso de generacion.
- GPU compatibles: chips Apple M-series con soporte MLX (M1 y posteriores). No hay soporte documentado para GPUs NVIDIA, AMD ni CUDA en esta conversion.
- GPUs de referencia (A100, H100, RTX 4090): no aplican a este formato; el modelo esta empaquetado exclusivamente para MLX en Apple Silicon.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 16 GB o mas de memoria unificada; las variantes Q4 (6,6 GB) y Q3 (5,2 GB) reducen aun mas el requisito.
- Opciones de despliegue: MFlux (`mflux-generate-ernie-image`) como unica via documentada. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que ademas no estan orientados a este tipo de pipeline de difusion en MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La comparativa natural es con las demas variantes de cuantizacion del mismo modelo en el proyecto MFlux-Community, ya que no se dispone de datos de otros modelos texto-a-imagen comparables en la informacion proporcionada.

| Variante | Cuantizacion | Tamano | Repositorio |
|---|---|---|---|
| BF16 | 16 bits | 23,1 GB | `mflux-community/ernie-image-base-mflux-bf16` |
| Q8 | 8 bits | 12,4 GB | `mflux-community/ernie-image-base-mflux-q8` |
| Q6 | 6 bits | 9,5 GB | `mflux-community/ernie-image-base-mflux-q6` |
| Q5 (esta ficha) | 5 bits | 8,1 GB | `hellmans/ernie-image-base-mflux-q5` |
| Q4 | 4 bits | 6,6 GB | `mflux-community/ernie-image-base-mflux-q4` |
| Q3 | 3 bits | 5,2 GB | `mflux-community/ernie-image-base-mflux-q3` |

Todas comparten modelo base (`baidu/ERNIE-Image`), licencia Apache 2.0, formato MLX y libreria MFlux. La unica diferencia documentada es el nivel de cuantizacion y el tamano resultante; no hay datos de calidad relativa entre variantes.

## Limitaciones y advertencias

- No es una publicacion oficial de Baidu: es una conversion comunitaria de MFlux-Community subida por el usuario `hellmans`; la calidad de la conversion no esta avalada por los autores originales.
- Ausencia total de benchmarks: no hay datos publicados que cuantifiquen la perdida de calidad de la cuantizacion Q5 frente a BF16 en este modelo.
- Exclusivo de Apple Silicon: los pesos estan en formato MLX y solo funcionan con MFlux; no son utilizables en CUDA, ROCm ni en pipelines basados en PyTorch/diffusers.
- Riesgo de alucinacion visual y sesgos: al no estar documentados los datos de entrenamiento del modelo base, no se pueden conocer los sesgos demograficos, estilisticos o culturales ni la fidelidad de adherencia al prompt.
- Idiomas: no se documenta que idiomas entiende el text encoder; la model card solo muestra prompts en ingles, por lo que la respuesta a prompts en castellano no esta verificada.
- Restricciones de licencia: Apache 2.0 heredada de `baidu/ERNIE-Image`; conviene revisar la model card original por si impone condiciones adicionales al uso comercial.
- Trazabilidad de la conversion: el repositorio fue creado y actualizado el mismo dia (2026-12-24) con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de validacion por terceros.
- Sin informacion de requisitos de memoria pico en inferencia ni de tiempo de generacion en cada chip, datos criticos para planificar despliegues.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hellmans/ernie-image-base-mflux-q5
- Modelo base original: https://huggingface.co/baidu/ERNIE-Image
- Proyecto MFlux: https://github.com/filipstrand/mflux
- Organizacion MFlux-Community: https://huggingface.co/mflux-community
- Variante BF16: https://huggingface.co/mflux-community/ernie-image-base-mflux-bf16
- Variante Q8: https://huggingface.co/mflux-community/ernie-image-base-mflux-q8
- Variante Q6: https://huggingface.co/mflux-community/ernie-image-base-mflux-q6
- Variante Q4: https://huggingface.co/mflux-community/ernie-image-base-mflux-q4
- Variante Q3: https://huggingface.co/mflux-community/ernie-image-base-mflux-q3
