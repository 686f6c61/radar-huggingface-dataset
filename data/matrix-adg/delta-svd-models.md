# Matrix-ADG/delta-svd-models

## Resumen

Delta-SVD es un conjunto de pesos y adaptadores comprimidos para modelos de generación de texto a imagen personalizados, publicado por Matrix-ADG como material suplementario del artículo *Delta-SVD: Efficient Compression for Personalized Text-to-Image Models* (ACML 2026). El método parte de un checkpoint DreamBooth ya entrenado, resta el modelo base y conserva una SVD truncada del cambio de pesos de cada capa, sin necesidad de imágenes de entrenamiento ni de reentrenar.

El repositorio cubre cuatro familias base: Stable Diffusion 1.5, SDXL, SD 3.5 Medium y FLUX.1-dev. Incluye tanto los UNet completos de DreamBooth (SD 1.5, FP32) como los adaptadores Delta-SVD derivados, además de líneas base LoRA y SVDiff para comparación experimental. Con 550,2 GB de tamaño total, es un artefacto de investigación reproducible más que un modelo listo para producción.

Su relevancia radica en que propone una alternativa de compresión posentrenamiento que no requiere PEFT ni fine-tuning adicional, y en que publica manifiestos SHA-256 y scripts de reconstrucción para verificar cada tensor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusión (SD 1.5, SDXL, SD 3.5 Medium, FLUX.1-dev) con adaptadores de rango bajo obtenidos por SVD del delta de pesos |
| Parametros totales | No disponible (depende del modelo base y del sujeto; el repo pesa 550,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusión texto-imagen) |
| Tipos de cuantizacion | FP32 (UNet SD 1.5 y LoRA SDXL), BF16 (LoRA FLUX.1-dev), adaptadores de rango fijo (rank 4, 6, 16), umbrales τ de 0,01 a 0,9 y presupuesto adaptativo de 13 MiB |
| Idiomas soportados | No disponible (prompts en inglés en los ejemplos de la model card) |
| Licencia | `other` / `mixed-base-model-licenses` (ver NOTICE y carpeta `licenses/`; FLUX.1-dev restringido a uso no comercial) |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

Delta-SVD no entrena un modelo nuevo: opera sobre checkpoints DreamBooth ya ajustados. Para cada capa calcula la diferencia entre el peso ajustado y el peso base, y aproxima esa matriz de cambio mediante una SVD truncada, almacenando los factores `down` y `up`. La reconstrucción consiste en sumar `down @ up` (reformateado a la forma del peso) al peso base; los tensores de bias sustituyen directamente al bias original.

El repositorio documenta varios ejes experimentales: 30 sujetos DreamBooth en SD 1.5 (tablas 1-3 y 8), 84 sujetos de CustomConcept101 con rangos 4 y 16 y τ=0,5 (tabla 5, reejecución de diciembre de 2026), 6 de 12 sujetos en SD 3.5 Medium con τ de 0,01 a 0,9 (tabla 6), y LoRA de SDXL (rank 64 y barrido de ranks 1 a 32) y FLUX.1-dev (rank 256, BF16) con sus Delta-SVD correspondientes (tabla 7). También incluye líneas base SVDiff de Han et al. (2023) y barridos de learning rate de LoRA.

Un detalle técnico relevante: los Delta-SVD no son ficheros PEFT LoRA y `load_lora_weights` no puede leerlos. Además, la model card advierte de que el redondeo a FP16 supone entre el 3 % y el 18 % de la norma del cambio de pesos en las capas muestreadas, por lo que recomienda mantener los UNet en FP32 al recalcular deltas; al reproducir adaptadores publicados conviene cargar ambos UNet en FP16, como en las ejecuciones originales en GPU.

## Capacidades

- Generación de texto a imagen personalizada sobre sujetos concretos (DreamBooth) en SD 1.5, SDXL, SD 3.5 Medium y FLUX.1-dev.
- Compresión posentrenamiento de checkpoints personalizados sin imágenes de entrenamiento ni reentrenamiento.
- Control del compromiso tamaño-fidelidad mediante rango fijo (rank 4, 6, 16) o umbral τ sobre la suma acumulada de valores singulares.
- Asignación adaptativa de rango bajo un presupuesto de 13 MiB.
- Reconstrucción determinista y verificable: `models_manifest.csv` incluye SHA-256 y tamaño en bytes de cada fichero de pesos.
- Compatibilidad con el ecosistema diffusers para cargar UNet y pipelines.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de texto; es un artefacto de difusión.

## Casos de uso

- Investigación en compresión de modelos generativos: reproducir las tablas 2, 3, 5, 6 y 7 del artículo cargando los checkpoints y adaptadores publicados y comparando fidelidad frente a tamaño.
- Evaluación de métodos de personalización: usar los 30 sujetos DreamBooth de SD 1.5 como banco de pruebas para comparar Delta-SVD con LoRA (ranks 4, 8, 16) y SVDiff bajo las mismas condiciones.
- Despliegue de sujetos personalizados con huella reducida: los adaptadores de SDXL y FLUX.1-dev ocupan 3,9 GB frente a los 11,2 GB del LoRA SDXL rank 64 o los 8,6 GB del LoRA FLUX.1-dev rank 256, lo que facilita servir varios sujetos en una misma GPU.
- Reconstrucción de checkpoints eliminados: a partir de los UNet SD 1.5 en FP32 y los scripts del proyecto se pueden regenerar los deltas cuantizados densos (`qdelta_*`) que solo conservan metadatos.
- Auditoría de reproducibilidad: verificar con `models_manifest.csv` que los pesos descargados coinciden bit a bit con los publicados antes de incluirlos en un experimento.
- Estudio de cuantización de deltas: el repositorio documenta comparativas entre reconstrucción en CPU y GPU para 1 bit, int8 e int4, útil para analizar sensibilidad de la cuantización en adaptadores de difusión.
- Integración en pipelines de generación personalizada: cargar el UNet DreamBooth con `UNet2DConditionModel.from_pretrained` y combinarlo con el pipeline base de SD 1.5 para generar imágenes de un sujeto concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las tablas del artículo (tablas 1-3 y 8 para DreamBooth SD 1.5, tabla 4 para el barrido de learning rate, tabla 5 para CustomConcept101, tabla 6 para SD 3.5 Medium y tabla 7 para SDXL y FLUX.1-dev), pero no incluye los valores numéricos.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explícita. Como referencia, los UNet SD 1.5 en FP32 requieren del orden de varios GB; los adaptadores Delta-SVD de SDXL y FLUX.1-dev suman 3,9 GB en disco.
- GPU recomendadas: no disponibles en la documentación. El proyecto se ejecutó en GPU (la model card menciona "original GPU runs") sin especificar modelo.
- Cabe en GPU de consumo: no confirmado. SD 1.5 en FP16 es viable en GPUs de consumo; FLUX.1-dev y SD 3.5 Medium, no en configuraciones básicas.
- Opciones de despliegue: diffusers (carga de UNet y pipelines); los scripts del proyecto en `https://github.com/zty0510/delta-svd`; `scripts/data/restore_checkpoint_layout.py` para enlazar componentes del modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Delta-SVD (este repo) | Adaptadores SVD de deltas DreamBooth | No disponible (550,2 GB totales) | No aplica | No disponible | Mixta de modelos base | Hugging Face, 0 descargas |
| LoRA (PEFT) | Adaptadores de rango bajo entrenados | Rank 4-256 segun variante | No aplica | No disponible | Segun modelo base | Ecosistema estándar |
| SVDiff (Han et al., 2023) | Adaptadores por SVD del delta | No disponible | No aplica | No disponible | Segun modelo base | Incluido como línea base (`svdiff_han`) |
| DreamBooth completo | Checkpoint completo ajustado | UNet SD 1.5 FP32 | No aplica | No disponible | Segun modelo base | Incluido (103,1 GB, 30 sujetos) |

## Limitaciones y advertencias

- Los ficheros Delta-SVD no son LoRA PEFT: `load_lora_weights` falla y hay que reconstruir manualmente con `down @ up`.
- El redondeo a FP16 introduce entre el 3 % y el 18 % de error en la norma del delta en las capas muestreadas; recalcular en FP32 cambia el resultado respecto a las ejecuciones publicadas.
- En SD 3.5 solo sobreviven adaptadores para 6 de los 12 sujetos de la tabla 6 (backpack, can, candle, cat, dog, teapot); los otros seis tienen solo metadatos.
- Los checkpoints completos de CustomConcept101 se eliminaron tras la compresión; los adaptadores provienen de la reejecución de diciembre de 2026.
- Los deltas cuantizados densos (`qdelta_*`) no están incluidos: solo hay metadatos y deben reconstruirse con `batch_quantize_deltas.py --mode delta`.
- Los UNet SDXL fusionados no están incluidos; se reconstruyen con el UNet base más el LoRA rank 64 con un paso de redondeo FP16 de error.
- Licencia mixta: los derivados de FLUX.1-dev son solo para uso no comercial; los de SD 3.5 conservan su licencia propia. Es obligatorio revisar NOTICE y `licenses/` antes de cualquier uso comercial.
- Los checkpoints SD 1.5 contienen únicamente el UNet; el codificador de texto y el VAE deben tomarse del modelo base.
- El repositorio tiene 0 descargas y 0 likes, y no hay evidencia de validación independiente.
- No se documentan sesgos, tasas de alucinación ni evaluación multilingüe.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Matrix-ADG/delta-svd-models
- Página del proyecto: https://github.com/zty0510/delta-svd
- Imágenes generadas: https://huggingface.co/datasets/Matrix-ADG/delta-svd-images
- Licencia y avisos: https://huggingface.co/Matrix-ADG/delta-svd-models/blob/main/NOTICE
- Modelo base SD 1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Modelo base SDXL: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Modelo base SD 3.5 Medium: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium
- Modelo base FLUX.1-dev: https://huggingface.co/black-forest-labs/FLUX.1-dev
