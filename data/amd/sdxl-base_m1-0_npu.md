# amd/sdxl-base_m1.0_npu

## Resumen

`amd/sdxl-base_m1.0_npu` es una exportación en formato ONNX del modelo Stable Diffusion XL (SDXL) Base, publicada por AMD y optimizada específicamente para su ejecución sobre aceleradores NPU (unidades de procesamiento neuronal) de la compañía. Se trata de un modelo de difusión texto-a-imagen, no de un modelo de lenguaje, por lo que su función es generar imágenes a partir de descripciones textuales en inglés.

La relevancia de esta ficha radica en que AMD distribuye una versión empaquetada en ONNX con flujos de ejecución orientados a NPU, lo que permite desplegar generación de imágenes en hardware AMD (por ejemplo, plataformas Ryzen AI o aceleradores Instinct con soporte NPU) sin depender del stack de CUDA de NVIDIA. El repositorio ocupa 26,4 GB y su acceso está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

No se dispone de información detallada sobre el proceso de exportación, las optimizaciones concretas aplicadas ni los requisitos exactos de las NPU compatibles, más allá de lo indicado en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión latente (UNet + VAE + codificadores de texto CLIP), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen; ventana de prompt limitada por los codificadores CLIP de SDXL, no detallada en la información) |
| Tipos de cuantizacion | no disponible (formato ONNX; no se especifican variantes cuantizadas) |
| Idiomas soportados | inglés (en) |
| Licencia | openrail++ |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo subyacente es Stable Diffusion XL Base, un modelo de difusión latente compuesto por un UNet, un autoencoder variacional (VAE) y dos codificadores de texto basados en CLIP (uno para el prompt principal y otro para el prompt negativo o de refuerzo). La generación se realiza en el espacio latente y se decodifica a imagen mediante el VAE.

La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO (poco habituales en modelos de difusión). Tampoco se documentan innovaciones técnicas específicas de esta exportación más allá del propio empaquetado en ONNX orientado a NPU de AMD. Se desconoce si el repositorio incluye grafos optimizados, operadores fusionados o particiones específicas para el compilador de NPU.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) en inglés.
- Soporte de prompts negativos, habitual en la pipeline de SDXL.
- Resolución nativa asociada a SDXL Base (no confirmada en los metadatos).
- Ejecución sobre NPU de AMD mediante formato ONNX.
- No se documentan capacidades de edición de imagen, inpainting, control de estructura (ControlNet) ni tool calling.
- No es un modelo de lenguaje: no genera texto, código ni razonamiento.

## Casos de uso

- Generación de ilustraciones y conceptos visuales en estaciones de trabajo con NPU AMD: el modelo permite crear imágenes a partir de prompts en inglés aprovechando la aceleración NPU, útil en equipos sin GPU NVIDIA.
- Prototipado de assets para diseño y marketing: generación rápida de bocetos y variaciones visuales antes de pasar a producción gráfica.
- Creación de contenido para aplicaciones web o móviles en local: al ejecutarse sobre hardware AMD con NPU, facilita despliegues en entornos controlados sin depender de servicios en la nube.
- Exploración artística y generación de variaciones: uso de prompts negativos y ajuste de parámetros de muestreo para iterar sobre estilos.
- Integración en pipelines de automatización de contenido: generación por lotes de imágenes para catálogos, banners o fondos, siempre que el hardware NPU esté disponible.
- Investigación y benchmarking de inferencia ONNX sobre NPU: el repositorio sirve como referencia para medir rendimiento y comparar con ejecuciones en GPU o CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible en la información proporcionada; el repositorio ocupa 26,4 GB, lo que da una idea del espacio en disco necesario.
- Hardware objetivo: NPU de AMD (plataformas compatibles no detalladas en los metadatos).
- Compatibilidad con GPU consumer: no confirmada; el formato ONNX puede ejecutarse en otros backends, pero no se documenta en el repositorio.
- Opciones de despliegue: inferencia ONNX Runtime (con backend NPU de AMD); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| amd/sdxl-base_m1.0_npu | Difusión texto-a-imagen (ONNX, NPU AMD) | no disponible | no aplica | openrail++ | ONNX | Gated en Hugging Face |
| stabilityai/stable-diffusion-xl-base-1.0 | Difusión texto-a-imagen | no disponible en esta ficha | no aplica | openrail++ | safetensors | Público en Hugging Face |
| SDXL Turbo | Difusión texto-a-imagen (destilado) | no disponible en esta ficha | no aplica | openrail++ (según versión) | safetensors | Público en Hugging Face |

La comparativa se limita a señalar que esta variante de AMD se diferencia principalmente por el empaquetado ONNX y la orientación a NPU, no por cambios en el modelo base.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de la descarga.
- Solo admite prompts en inglés; no se documenta soporte multilingüe.
- Riesgo de sesgos y contenido inapropiado inherente a los modelos de difusión entrenados con datos web; la licencia openrail++ impone restricciones de uso responsable.
- Restricciones comerciales: openrail++ permite uso comercial con condiciones; es necesario revisar los términos completos antes de desplegar en producción.
- No es un modelo de lenguaje: no debe emplearse para tareas de texto, código o razonamiento.
- Requiere hardware NPU AMD compatible; no se detallan los modelos de NPU soportados ni los requisitos mínimos de memoria.
- No se documentan métricas de calidad, latencia ni rendimiento en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/amd/sdxl-base_m1.0_npu
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
