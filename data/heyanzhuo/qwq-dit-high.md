# heyanzhuo/qwq-dit-high

## Resumen

Legit-DiT es una familia de modelos de difusión para generación de imágenes desarrollada por el usuario heyanzhuo, publicada en Hugging Face bajo la variante qwq-dit-high. El modelo genera retratos de 192 × 288 píxeles condicionados por atributos de prendas de vestir, calcetería, calzado y pose, y permite guiar la postura mediante una silueta en escala de grises. Se distribuye como un conjunto de checkpoints con arquitectura DiT (Diffusion Transformer) y pesos en formato safetensors, integrable con la librería diffusers.

La familia incluye cuatro variantes principales: Willow (126,7 M de parámetros, 12,30 GMACs por forward), Oleander (182,1 M de parámetros, 20,41 GMACs), Aspen (61,1 M de parámetros, 6,45 GMACs) y Vinca (76,8 M de parámetros, 8,06 GMACs). Oleander y Willow actúan como profesores de 24 pasos, mientras que Aspen y Vinca son estudiantes densos destilados para 8 y 4 pasos. El modelo utiliza el VAE FLUX.2 Klein y bloques DiT a dos resoluciones latentes (18 × 12 y 9 × 6) en el caso de Oleander.

Su relevancia radica en la destilación agresiva de pasos (de 24 a 4-8) manteniendo una calidad cercana a la referencia, lo que reduce drásticamente el coste de inferencia. Está pensado para aplicaciones de moda, comercio electrónico y previsualización de prendas, con un demo WebGPU en FP32 disponible públicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con VAE FLUX.2 Klein; Oleander usa bloques DiT a 18 × 12 y 9 × 6 latentes |
| Parametros totales | Willow: 126,7 M; Oleander: 182,1 M; Aspen: 61,1 M; Vinca: 76,8 M |
| Parametros activos | no disponible (modelos densos, no MoE) |
| Longitud de contexto | no disponible (modelo de difusión, no de texto) |
| Tipos de cuantizacion | no disponible (demo WebGPU en FP32; pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (EMA inference weights) |

## Arquitectura y entrenamiento

Legit-DiT emplea una arquitectura de Diffusion Transformer (DiT) con un VAE FLUX.2 Klein compartido entre todas las variantes. Oleander incorpora bloques DiT a dos resoluciones latentes (18 × 12 y 9 × 6), lo que incrementa su coste computacional (20,41 GMACs por forward) frente a Willow (12,30 GMACs). Los modelos se entrenan sobre el dataset High (heyanzhuo/Legit-DiT-High), con 1.185.168 imágenes repartidas en ocho subconjuntos High.

El pipeline de entrenamiento combina un profesor de 24 pasos con destilación a estudiantes densos. Willow EMA corresponde a la actualización 87.853, tras diez pasadas adicionales sobre 1.185.168 imágenes. Aspen se obtiene por poda basada en importancia desde Willow, se recupera durante 3 épocas completas con EMA y se destila sobre 65.536 trayectorias de Willow. Oleander EMA es la actualización 116.600, y Vinca se poda desde este, se recupera 3 épocas con EMA y se destila sobre 65.536 trayectorias de Oleander, generando variantes de 8 y 4 pasos. Vinca incorpora CFG de atributos 3.0 y guía de pose 1.5 fijadas en los pesos; Oleander usa 24 pasos Heun por defecto y acepta `--guidance` y `--pose-guidance`.

## Capacidades

- Generación de retratos de 192 × 288 píxeles condicionados por atributos de prendas, calcetería, calzado y pose.
- Guía de pose mediante silueta en escala de grises (máscara con bordes ligeramente difuminados, incluso dibujada a mano).
- Modos de muestreo con distintos números de pasos: 24 pasos (profesores Willow/Oleander), 8 y 4 pasos (estudiantes Aspen/Vinca).
- Control de guía ajustable en Willow (guidance configurable) y en Oleander (`--guidance`, `--pose-guidance`).
- Generación a partir únicamente de atributos, sin máscara de pose (muestra Aspen 4 desde atributos).
- Inferencia en FP32 vía demo WebGPU LiteRT.
- Integración con la librería diffusers y pesos en safetensors.
- Punto de entrada `qwq_high.sample` que soporta ambas arquitecturas (Willow/Aspen y Oleander/Vinca) con config y caché de atributos correspondientes.

## Casos de uso

- Previsualización de moda: generar retratos con prendas, calcetería y calzado concretos a partir de atributos, útil para catálogos y fichas de producto antes de una sesión fotográfica real.
- Prueba virtual de pose: usar una silueta en escala de grises para fijar la postura del retrato y evaluar cómo cae una prenda en distintas poses.
- Comercio electrónico: generar variaciones de un mismo producto (distintos colores, tejidos o combinaciones) con el estudiante de 4 pasos para minimizar latencia en producción.
- Prototipado rápido de diseño: iterar sobre atributos y pose con Aspen 4 u 8 pasos para explorar conceptos de vestuario con bajo coste computacional.
- Edición guiada por máscara: partir de un boceto dibujado a mano con bordes difuminados (Mask Refine) para obtener un retrato coherente con la silueta.
- Demos interactivas en navegador: desplegar el demo WebGPU LiteRT en FP32 para que usuarios finales generen retratos sin infraestructura de GPU dedicada.
- Investigación en destilación de difusión: reutilizar los checkpoints profesor/estudiante y las métricas de MSE latente para estudiar técnicas de poda y destilación de pasos.

## Benchmarks y rendimiento

Los datos publicados son de MSE latente en el endpoint sobre 768 condiciones fijas, no benchmarks estándar de generación de imágenes.

| Modelo | Pasos | MSE latente endpoint | Referencia |
|---|---|---|---|
| Aspen | 8 | 0,09880 | Willow EMA 24 pasos |
| Aspen | 4 | 0,10380 | Willow EMA 24 pasos |
| Vinca | 8 | 0,10468 (EMA actual) / 0,19580 (EMA previa) | Oleander EMA 24 pasos |
| Vinca | 4 | 0,10988 (EMA actual) / 0,19473 (EMA previa) | Oleander EMA 24 pasos |

| Modelo | Parámetros | GMACs teóricos por forward |
|---|---|---|
| Willow | 126,7 M | 12,30 |
| Oleander | 182,1 M | 20,41 |
| Aspen | 61,1 M | 6,45 |
| Vinca | 76,8 M | 8,06 |

No se han publicado resultados de benchmarks estándar (FID, CLIP score, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño de los checkpoints (repo de 9,2 GB) y los parámetros (61-182 M), la inferencia cabe holgadamente en GPUs de consumo, aunque el VAE FLUX.2 Klein y los pesos en FP32 condicionan el consumo real.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, una RTX 4090 o superior es suficiente, y probablemente GPUs de gama media también.
- Cabe en GPU de consumo: sí, por el rango de parámetros (decenas de millones), aunque no se especifican requisitos exactos.
- Opciones de despliegue: script `python -m qwq_high.sample` con config, checkpoint y caché; integración con diffusers; demo WebGPU LiteRT en FP32.
- Latencia y throughput: no disponibles de forma numérica; dependen del número de pasos (24, 8 o 4), de la guía y del VAE.

## Comparativa con modelos similares

| Modelo | Parámetros | Pasos | MSE latente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Legit-DiT Willow | 126,7 M | 24 | referencia | no disponible | Hugging Face |
| Legit-DiT Oleander | 182,1 M | 24 | referencia | no disponible | Hugging Face |
| Legit-DiT Aspen | 61,1 M | 8 / 4 | 0,09880 / 0,10380 | no disponible | Hugging Face |
| Legit-DiT Vinca | 76,8 M | 8 / 4 | 0,10468 / 0,10988 | no disponible | Hugging Face |

No se dispone de información sobre modelos comparables de terceros en la documentación proporcionada; la comparativa se limita a las variantes internas de la propia familia.

## Limitaciones y advertencias

- Modelo especializado en retratos de 192 × 288 píxeles con atributos de moda; no es un modelo de propósito general.
- La licencia no está especificada, lo que impide confirmar el uso comercial sin consultar al autor.
- No se documentan sesgos conocidos ni composición demográfica del dataset de entrenamiento (1.185.168 imágenes en ocho subconjuntos High).
- Riesgo de alucinación visual: al ser un modelo de difusión, puede generar detalles inconsistentes en prendas, costuras o calzado, especialmente en los estudiantes de 4 pasos.
- La calidad de Aspen y Vinca se mide contra sus profesores (MSE latente), pero no hay métricas perceptuales publicadas (FID, CLIP) que permitan evaluar fidelidad semántica.
- Los estudiantes de 4 pasos tienen mayor error que los de 8 pasos; usar 4 pasos solo cuando la latencia sea crítica.
- El condicionamiento por pose requiere máscaras con bordes difuminados; máscaras duras o mal alineadas pueden degradar el resultado.
- No se especifican idiomas soportados ni capacidades de texto; el modelo no procesa lenguaje natural de forma nativa.
- El repositorio pesa 9,2 GB, lo que puede complicar el despliegue en entornos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heyanzhuo/qwq-dit-high
- Dataset de entrenamiento: https://huggingface.co/datasets/heyanzhuo/Legit-DiT-High
- Demo WebGPU LiteRT: https://legit-dit-litert.f-heyan-zhuo.workers.dev/
- Release anterior de Legit-DiT: https://huggingface.co/heyanzhuo/Legit-DiT/tree/801288cc14e089047d42eb5b723f692bf609b63b
