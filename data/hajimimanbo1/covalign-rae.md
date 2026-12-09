# HAJIMIMANBO1/CovAlign-RAE

## Resumen

CovAlign-RAE es un conjunto de checkpoints preentrenados y estadísticas latentes publicado por el usuario HAJIMIMANBO1 en Hugging Face, asociado al artículo "Decoupling Preconditioning from Prioritization: Covariance-Aligned Flow Matching for Representation Autoencoders", aceptado en el main track de AAAI-27. No se trata de un modelo de lenguaje, sino de un modelo generativo de imágenes basado en flow matching sobre un representation autoencoder (RAE), con arquitectura DiT (Diffusion Transformer) y evaluación sobre ImageNet.

El repositorio contiene 38 checkpoints completos de entrenamiento y 9 ficheros de estadísticas latentes y configuración. La contribución central es CovAlign, una variante de flow matching que alinea la precondición de covarianza del proceso de entrenamiento con la métrica de priorización, desacoplando ambos aspectos. Según la model card, esto mejora sustancialmente el FID-50k frente al baseline de MSE igualado: 20.22 (mejor CFG 9.73) para CovAlign frente a 42.53 (mejor CFG 17.15) para Equal MSE en el par principal de 400k pasos en fp32 con DiT-B.

El modelo es relevante para investigadores en generación de imágenes que trabajen con representation autoencoders y flow matching, ya que publica no solo los pesos finales sino toda la matriz de ablaciones (factorial 2x2, barridos de dosis espectral, controles de mecanismo, cruces con SD-VAE y MAE-B) junto con las transformaciones de blanqueamiento y momentos latentes necesarios para reproducir los experimentos. La licencia es MIT y el repositorio ocupa 80 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) sobre Representation Autoencoder (RAE), flow matching |
| Parametros totales | no disponible (variante DiT-B; cifra exacta no publicada en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo generativo de imagenes) |
| Tipos de cuantizacion | no disponible (checkpoints publicados en fp32 y bf16) |
| Idiomas soportados | no aplica (generacion de imagenes) |
| Licencia | MIT |
| Formato de pesos | `.pt` (checkpoints PyTorch completos, ~2.10 GB cada uno: `model`, `ema`, `opt` AdamW, `step`, `config`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura DiT (Diffusion Transformer) de escala B que opera en el espacio latente de un representation autoencoder (RAE). El entrenamiento se basa en flow matching, un marco de modelos generativos continuos alternativo a la difusión clásica. La innovación principal, CovAlign, consiste en alinear la precondición de covarianza del objetivo de entrenamiento con la métrica utilizada para priorizar las muestras o los pasos de ruido, desacoplando explícitamente ambos componentes (precondicionamiento y priorización).

El repositorio incluye un conjunto exhaustivo de configuraciones de entrenamiento: el par principal de 400k pasos en fp32, ejecuciones emparejadas en bf16 (Equal MSE a 60k, CovAlign a 110k y CovAlign semilla 1 a 60k), un factorial 2x2 completo de coordenada y métrica (30k bf16 y 100k fp32), ablaciones de mecanismo (converse-swap con Sigma^(1/4), control annealed con gamma de 1 a 0, control de base aleatoria), un barrido de dosis del exponente espectral (gamma en {-1.0, -0.75, -0.5, -0.25, +0.5, +1.5}), controles de tasa de aprendizaje, muestreo lognormal de t, composición Min-SNR-5, cruce con SD-VAE y un segundo RAE con MAE-B, además de checkpoints de estabilidad y semillas. Todas las evaluaciones del artículo usan los pesos `ema`. El dataset de entrenamiento es ImageNet, según las etiquetas del repositorio. No se especifica en la información disponible el número de tokens de imagen ni la composición detallada del dataset más allá de ImageNet.

## Capacidades

- Generación de imágenes condicionada por clase sobre ImageNet, mediante muestreo por flow matching en el espacio latente del RAE.
- Evaluación con classifier-free guidance (CFG), con valores óptimos reportados por checkpoint (por ejemplo, CFG 9.73 para CovAlign y 17.15 para Equal MSE en el par principal).
- Soporte de múltiples representation autoencoders: DINOv2, SD-VAE y MAE-B, con configuraciones de decodificador archivadas en `stats/`.
- Estadísticas latentes publicadas: momentos latentes y transformaciones de blanqueamiento para reproducir el precondicionamiento.
- Reproducibilidad de ablaciones: 38 checkpoints con configuraciones y métricas por checkpoint.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Investigación en flow matching: usar los checkpoints CovAlign y Equal MSE emparejados para estudiar el efecto del precondicionamiento de covarianza sobre la calidad de generación, comparando FID-50k con idéntico presupuesto de entrenamiento.
- Reproducción de resultados de AAAI-27: descargar los 38 checkpoints y las estadísticas latentes para replicar las tablas del artículo, incluyendo el factorial 2x2 y el barrido de dosis espectral.
- Ablaciones controladas de mecanismo: emplear los checkpoints de converse-swap, annealed control y random-basis para aislar qué parte de la mejora proviene del alineamiento de covarianza frente a otros factores.
- Sustitución de autoencoders: usar los checkpoints de cruce con SD-VAE y el segundo RAE con MAE-B para evaluar la generalidad del método CovAlign a distintos espacios latentes.
- Estudio de estabilidad de entrenamiento: aprovechar los checkpoints de semillas y de cambio de pérdida en mismo estado (50k a 60k y 66k) para analizar la varianza entre ejecuciones.
- Base para fine-tuning en dominios específicos: partir de los pesos `ema` de DiT-B con licencia MIT para adaptar la generación a otros datasets manteniendo el esquema de flow matching con precondicionamiento alineado.
- Docencia y divulgación: utilizar la matriz completa de ablaciones como ejemplo didáctico de diseño experimental factorial en modelos generativos.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden a FID-50k sobre ImageNet para el par principal de 400k pasos en fp32 con DiT-B:

| Configuracion | FID-50k | Mejor CFG |
|---|---|---|
| Equal MSE (baseline) | 42.53 | 17.15 |
| CovAlign | 20.22 | 9.73 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, al no ser un modelo de lenguaje. Tampoco se detallan métricas de los 38 checkpoints restantes en la model card, que remite al README de GitHub para la tabla completa.

## Requisitos de hardware

- VRAM estimada para inferencia: cada checkpoint pesa ~2.10 GB en fp32 (incluye modelo, EMA, optimizador y estado); solo los pesos del modelo y su EMA son necesarios para inferencia, por lo que la huella en VRAM es notablemente menor que el tamaño del fichero. La cifra exacta de parámetros de DiT-B no se publica en la información disponible.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño de DiT-B, es plausible que quepa en GPU de consumo, pero no se confirma en la model card.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: los checkpoints son ficheros `.pt` de PyTorch; el código de inferencia y la guía completa están en el repositorio de GitHub del autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de imágenes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FID-50k (ImageNet) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CovAlign-RAE (DiT-B, 400k fp32) | DiT-B (cifra no disponible) | no aplica | 20.22 (mejor CFG 9.73) | MIT | Hugging Face + GitHub |
| Equal MSE baseline (mismo repo) | DiT-B | no aplica | 42.53 (mejor CFG 17.15) | MIT | Hugging Face + GitHub |
| DiT original (referencia externa) | DiT-B / DiT-XL | no aplica | no disponible en la informacion | no disponible | no disponible |
| SD-VAE crossover (mismo repo) | DiT-B sobre SD-VAE | no aplica | no disponible en la informacion | MIT | Hugging Face + GitHub |

La comparación más directa y fiable es interna al repositorio: CovAlign reduce el FID-50k de 42.53 a 20.22 frente al baseline Equal MSE con el mismo presupuesto de 400k pasos. No se dispone en la información proporcionada de cifras comparables de DiT original u otros modelos de la misma categoría para establecer una comparativa externa rigurosa.

## Limitaciones y advertencias

- Modelo de investigación: no es un modelo de propósito general ni un modelo de lenguaje; solo genera imágenes condicionadas por clase en el dominio ImageNet.
- Sesgos: al entrenarse sobre ImageNet, hereda los sesgos de representación de dicho dataset (categorías, distribución geográfica y cultural de las clases).
- Riesgo de alucinación visual: como todo modelo generativo, puede producir imágenes plausibles pero incorrectas respecto a la clase solicitada; no se han publicado métricas de fidelidad semántica más allá del FID.
- Contexto e idioma: no aplica; no hay soporte multilingüe ni ventana de contexto textual.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo se distribuye "tal cual" y el autor no ofrece garantías; conviene revisar la licencia de los datos de entrenamiento (ImageNet) para usos comerciales.
- Caveat de producción: los checkpoints incluyen estado de optimizador y EMA; para inferencia hay que usar los pesos `ema`, y el fichero completo pesa ~2.10 GB por checkpoint, lo que complica el despliegue ligero.
- Reproducibilidad: las métricas por checkpoint no están en la model card, sino en el README de GitHub; la información disponible no permite verificar directamente los 38 checkpoints.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso comunitario ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/HAJIMIMANBO1/CovAlign-RAE
- GitHub (código y guía de checkpoints): https://github.com/zhuyifeiabcd1/Decoupling_Preconditioning_from_Prioritization
- README de GitHub con tabla de checkpoints: https://github.com/zhuyifeiabcd1/Decoupling_Preconditioning_from_Prioritization#pretrained-checkpoints
- Paper: no disponible como enlace directo en la información proporcionada (referencia AAAI-27 Main Track)
- Demo: no disponible
