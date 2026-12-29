# INF01/RINFD

## Resumen

RINFD (Reference-Informed Few-Step Diffusion Distillation) es una tecnica de destilacion de modelos de difusion que permite generar imagenes en 4 pasos sin necesidad de un modelo critico adicional. El repositorio publicado en Hugging Face bajo el ID INF01/RINFD contiene checkpoints LoRA oficiales de 4 pasos (fichero `ckpt_model_swa5.pth`) para tres modelos base: Stable Diffusion XL 1.0, Stable Diffusion 3.5 Large y FLUX.1-dev.

El problema que resuelve es el coste computacional de la inferencia en difusion: los modelos base requieren decenas de pasos de denoising, mientras que RINFD reduce la generacion a 4 pasos mediante destilacion con flow matching y datos reales de referencia, sin entrenar una red critica separada. Esto es relevante para despliegues en produccion donde la latencia y el coste por imagen son factores criticos.

Los artefactos son adaptadores LoRA compatibles con la libreria PEFT que se aplican sobre los modelos base originales, por lo que no redistribuyen los pesos completos y el usuario debe disponer de SDXL, SD 3.5 Large o FLUX.1-dev segun corresponda. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelos de difusion con flow matching (SDXL, SD 3.5 Large, FLUX.1-dev) |
| Parametros totales | no disponible (depende del modelo base y del rango LoRA; no se especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (checkpoint `ckpt_model_swa5.pth`), libreria PEFT |

Checkpoints incluidos en el repositorio:

| Directorio | Modelo base |
|---|---|
| `sdxl_rinfd/` | Stable Diffusion XL 1.0 |
| `sd35l_rinfd/` | Stable Diffusion 3.5 Large |
| `flux_rinfd/` | FLUX.1-dev |

## Arquitectura y entrenamiento

RINFD es un metodo de destilacion few-step para modelos de difusion basados en flow matching. La tecnica propuesta, "No Critic, Real Data: Reference-Informed Few-Step Diffusion Distillation", prescinde de una red critica (critic) y utiliza datos reales de referencia para guiar la destilacion, lo que simplifica el pipeline de entrenamiento respecto a enfoques como Distribution Matching Distillation, que requieren entrenar y mantener un modelo critico congelado o actualizado.

El resultado son adaptadores LoRA que permiten al modelo base generar imagenes en 4 pasos de inferencia en lugar de los 20-50 habituales. Los checkpoints publicados corresponden al fichero `ckpt_model_swa5.pth`, cuya nomenclatura sugiere el uso de weight averaging (SWA). No se proporcionan en la informacion disponible detalles sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, el rango de los LoRA ni si se empleo RLHF u otra tecnica de alineacion.

## Capacidades

- Generacion de texto a imagen (text-to-image) en 4 pasos de inferencia.
- Compatibilidad con tres modelos base: SDXL 1.0, SD 3.5 Large y FLUX.1-dev.
- Aceleracion de la inferencia por reduccion drastica de pasos de denoising (4 pasos frente a decenas).
- Distribucion como adaptadores LoRA independientes que se cargan sobre los pesos base.
- Entrenamiento sin red critica, orientado a simplificar la replicabilidad del metodo.
- No se documentan capacidades de edicion de imagen, inpainting, vision, tool calling ni agentes.

## Casos de uso

- Generacion de imagenes en produccion con baja latencia: con 4 pasos de inferencia, el modelo reduce el tiempo por imagen frente al modelo base sin destilar, lo que permite servir peticiones en时间来实时 en aplicaciones interactivas.
- Aplicaciones creativas en tiempo real: interfaces de generacion de imagenes con previsualizacion inmediata donde la espera de decenas de pasos resulta inaceptable para el usuario.
- Prototipado de pipelines de difusion: validar estilos o prompts sobre SDXL, SD 3.5 o FLUX sin pagar el coste de un muestreo completo, cargando el LoRA correspondiente.
- Despliegue en infraestructura con GPU limitada: al reducir el numero de evaluaciones del UNet/DiT, se reduce el pico de computo por generacion, lo que facilita servir imagenes en GPUs de gama media.
- Investigacion en destilacion de difusion: el repositorio sirve como referencia para reproducir el metodo RINFD y compararlo con otras tecnicas few-step (LCM, DMD, etc.) sobre los mismos modelos base.
- Generacion de lotes (batch) a gran escala: el menor coste por muestra hace viable generar conjuntos amplios de imagenes para datasets sinteticos o evaluacion manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible de forma especifica para los LoRA; la memoria necesaria vendra determinada por el modelo base y la precision de carga (por ejemplo, FLUX.1-dev exige sustancialmente mas VRAM que SDXL 1.0, y los adaptadores LoRA anaden solo una fraccion pequena).
- GPU recomendadas: no disponibles en la model card; segun el modelo base elegido, SDXL tiende a funcionar en GPUs de consumo de gama alta, mientras que SD 3.5 Large y FLUX.1-dev requieren GPUs de mayor capacidad o tecnicas de offloading/cuantizacion.
- Opciones de despliegue: la libreria declarada es PEFT, lo que implica integracion con `diffusers`/`peft`; no se documentan soportes especificos para vLLM, llama.cpp, Ollama ni TGI (no aplicables directamente a modelos de difusion).
- Latencia y throughput: no disponible; la mejora esperada es la reduccion a 4 pasos de muestreo frente a los pasos habituales del modelo base, pero no se publican mediciones concretas.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos de inferencia | Modelo base | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RINFD (este repositorio) | LoRA de destilacion few-step | 4 | SDXL 1.0, SD 3.5 Large, FLUX.1-dev | Apache 2.0 | Hugging Face (INF01/RINFD) |
| LCM (Latent Consistency Models) | LoRA de destilacion few-step | 4-8 | SDXL y otros | no disponible en esta informacion | Ampliamente disponible en Hugging Face |
| DMD / DMD2 (Distribution Matching Distillation) | Destilacion few-step con critico | 1-4 | SDXL, SD 1.5 | no disponible en esta informacion | Repositorios de investigacion publicos |
| Modelo base sin destilar (SDXL 1.0 / FLUX.1-dev) | Difusion estandar | 20-50 | - | SDXL: licencia CreativeML OpenRAIL++-M; FLUX.1-dev: licencia no comercial | Disponible en Hugging Face |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; al heredar el comportamiento de los modelos base, los sesgos de estos se trasladan al LoRA.
- Riesgo de alucinacion o artefactos visuales: la destilacion a 4 pasos puede degradar la fidelidad al prompt respecto a un muestreo completo; no se publican metricas (FID, CLIP score, etc.) que lo cuantifiquen.
- La licencia del adaptador es Apache 2.0, pero el uso comercial dependera tambien de la licencia del modelo base elegido: SDXL (OpenRAIL++-M) y, especialmente, FLUX.1-dev (licencia no comercial para el checkpoint original) imponen restricciones adicionales.
- El repositorio no incluye los pesos base; el usuario debe obtenerlos por separado y respetar sus terminos.
- No hay informacion sobre idiomas soportados, cuantizacion ni requisitos de hardware medidos.
- Modelo publicado recientemente sin descargas ni likes registrados (0 descargas, 0 likes en el momento de la ficha): no existe validacion comunitaria publica.
- No se han publicado benchmarks; cualquier comparacion de rendimiento frente a otras tecnicas few-step carece de datos verificables.

## Enlaces

- Hugging Face: https://huggingface.co/INF01/RINFD
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos.
