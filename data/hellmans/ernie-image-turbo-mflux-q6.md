# hellmans/ernie-image-turbo-mflux-q6

## Resumen

Este repositorio contiene una conversión cuantizada a Q6 del modelo de generación de imágenes ERNIE-Image-Turbo de Baidu, realizada por la comunidad MFlux-Community para su ejecución local en Apple Silicon mediante MLX. No es un modelo original: es una versión derivada del checkpoint oficial `baidu/ERNIE-Image-Turbo`, modificada únicamente por conversión de formato a MLX y cuantización afín de 6 bits.

El interés práctico de esta ficha radica en que permite ejecutar un modelo text-to-image de última generación en equipos Mac con memoria unificada, sin depender de CUDA ni de GPUs dedicadas. El repositorio ocupa 9,5 GB, frente a los 23,1 GB de la versión BF16, lo que reduce de forma sustancial los requisitos de memoria a costa de una pérdida de precisión numérica.

La cuantización se aplica de forma homogénea sobre los tres componentes habituales de un pipeline de difusión: el codificador de texto, el transformer y el VAE. El nivel de cuantización queda almacenado en los propios pesos, por lo que no es necesario pasar ningún indicador adicional en tiempo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline text-to-image de difusion (codificador de texto, transformer y VAE); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6 (cuantizacion afina de MLX a 6 bits); el mismo modelo se ofrece en BF16, Q8, Q5, Q4 y Q3 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repositorio | 9,5 GB |
| Libreria de inferencia | mflux |
| Modelo base | baidu/ERNIE-Image-Turbo |
| Relacion con el modelo base | quantized |
| Fecha de conversion | 2026-08-04 |
| Hardware objetivo | Apple Silicon (MLX) |

## Arquitectura y entrenamiento

El modelo subyacente, ERNIE-Image-Turbo, es un generador de imágenes texto-a-imagen desarrollado por Baidu. La información disponible no detalla la arquitectura interna del transformer, el número de parámetros ni la composición del conjunto de datos de entrenamiento del modelo original; estos datos deben consultarse en la model card oficial de `baidu/ERNIE-Image-Turbo`.

La contribución de este repositorio es exclusivamente de conversión e infraestructura: MFlux-Community ha portado los pesos a MLX y ha aplicado cuantización afina de MLX a 6 bits sobre el codificador de texto, el transformer y el VAE. El nivel de cuantización se almacena en los pesos, de modo que la biblioteca MFlux lo detecta automáticamente. No se ha realizado ningún ajuste fino ni modificación de los datos de entrenamiento; los pesos difieren del lanzamiento original únicamente por la conversión de formato y la cuantización.

## Capacidades

- Generación de imágenes a partir de prompts textuales en formato texto-a-imagen.
- Control de dimensiones de salida mediante parámetros de ancho y alto (el ejemplo de la model card usa 1024x1024).
- Reproducibilidad mediante semilla fija (`--seed`).
- Ejecución local en Apple Silicon con MLX, sin necesidad de CUDA.
- Cuantización integrada en los pesos, sin indicadores adicionales en tiempo de inferencia.
- No se documentan capacidades de edición de imagen, inpainting, control por imagen de referencia ni otras modalidades.

## Casos de uso

- Generación de ilustraciones y conceptos artísticos en local: un desarrollador en Mac puede generar imágenes de 1024x1024 con `mflux-generate-ernie-image-turbo`, usando la semilla para reproducir resultados y evitando enviar prompts a servicios en la nube.
- Prototipado rápido de recursos visuales para interfaces: generación de placeholders, fondos y elementos gráficos durante el desarrollo de una aplicación, con la ventaja de que los pesos quedan en disco local y no hay coste por llamada.
- Automatización de pipelines de contenido en estaciones de trabajo Mac: integración del comando de MFlux en scripts que generan lotes de imágenes a partir de una lista de prompts, con control de tamaño y semilla por ejecución.
- Evaluación comparativa de cuantizaciones: al existir versiones BF16, Q8, Q6, Q5, Q4 y Q3 del mismo modelo, este repositorio sirve para medir el compromiso entre calidad visual y memoria en un Mac concreto.
- Investigación en eficiencia de inferencia: uso de la versión Q6 como punto intermedio para estudiar el impacto de la cuantización afina de 6 bits sobre la fidelidad de la imagen generada frente a BF16.
- Despliegue en entornos con memoria unificada limitada: con 9,5 GB de pesos, el modelo cabe en Macs de gama alta con 16 GB o más de memoria unificada, algo inviable con la versión BF16 de 23,1 GB.
- Uso educativo y demostraciones offline: ejecución de un generador texto-a-imagen sin conexión a internet una vez descargados los pesos con `hf download`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de calidad de imagen (FID, CLIP score u otras) ni comparaciones cuantitativas entre los distintos niveles de cuantización.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: los pesos Q6 ocupan 9,5 GB; hay que sumar el espacio de trabajo del pipeline (activaciones, latentes y buffers del VAE), por lo que se recomienda al menos 16 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon con MLX (series M1, M2, M3 y M4). No está diseñado para GPUs NVIDIA ni para CUDA.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada suficiente; la versión Q4 (6,6 GB) y Q3 (5,2 GB) reducen aún más el requisito para equipos con menos memoria.
- Opciones de despliegue: MFlux mediante el comando `mflux-generate-ernie-image-turbo`, instalable con `uv tool install --upgrade mflux`. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, al tratarse de un modelo de difusión en formato MLX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hellmans/ernie-image-turbo-mflux-q6 | no disponible | no disponible | safetensors (MLX, Q6) | apache-2.0 | Hugging Face, 9,5 GB |
| mflux-community/ernie-image-turbo-mflux-bf16 | no disponible | no disponible | safetensors (MLX, BF16) | apache-2.0 | Hugging Face, 23,1 GB |
| mflux-community/ernie-image-turbo-mflux-q4 | no disponible | no disponible | safetensors (MLX, Q4) | apache-2.0 | Hugging Face, 6,6 GB |
| baidu/ERNIE-Image-Turbo | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face (modelo original) |

Las alternativas mostradas son variantes de cuantización del mismo modelo base, no modelos distintos. No se dispone de datos de rendimiento que permitan comparar la calidad de imagen entre ellas.

## Limitaciones y advertencias

- Es una conversión comunitaria, no un lanzamiento oficial de Baidu; la model card lo indica de forma explícita.
- La cuantización a 6 bits introduce pérdida de precisión numérica respecto a BF16, con posible degradación de la calidad visual; no se publican métricas que cuantifiquen esa pérdida.
- No se documentan sesgos conocidos, aunque todo modelo texto-a-imagen hereda los sesgos de su corpus de entrenamiento, no disponible en esta ficha.
- Riesgo de alucinación visual: los modelos de difusión pueden generar contenido incoherente o no solicitado; no hay datos específicos para este checkpoint.
- No se documentan limitaciones de idioma ni de longitud de prompt.
- Restricciones de licencia: el repositorio hereda apache-2.0 del modelo original; deben consultarse los términos completos en la model card de `baidu/ERNIE-Image-Turbo`, que puede incluir restricciones de uso adicionales.
- Dependencia exclusiva de Apple Silicon y MLX: no es utilizable en GPUs NVIDIA ni en entornos CUDA sin reconversión.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversión reciente y poco validada por la comunidad.
- El identificador del repositorio en la información de Hugging Face es `hellmans/ernie-image-turbo-mflux-q6`, mientras que la model card se refiere a `mflux-community/ernie-image-turbo-mflux-q6`; conviene verificar cuál es la ruta canónica antes de automatizar descargas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hellmans/ernie-image-turbo-mflux-q6
- Modelo original: https://huggingface.co/baidu/ERNIE-Image-Turbo
- MFlux (implementación MLX): https://github.com/filipstrand/mflux
- MFlux-Community: https://huggingface.co/mflux-community
- Versión BF16: https://huggingface.co/mflux-community/ernie-image-turbo-mflux-bf16
- Versión Q8: https://huggingface.co/mflux-community/ernie-image-turbo-mflux-q8
- Versión Q5: https://huggingface.co/mflux-community/ernie-image-turbo-mflux-q5
- Versión Q4: https://huggingface.co/mflux-community/ernie-image-turbo-mflux-q4
- Versión Q3: https://huggingface.co/mflux-community/ernie-image-turbo-mflux-q3
