# dronefreak/convir-b-i-haze

## Resumen

ConvIR-B es un modelo de restauración de imagen especializado en eliminación de niebla (dehazing) de una sola imagen. Forma parte de la familia ConvIR, presentada en el artículo "Revitalizing Convolutional Network for Image Restoration" (IEEE TPAMI 2024) por Yuning Cui y colaboradores, y este checkpoint concreto ha sido entrenado sobre el conjunto I-Haze del desafío NTIRE 2018. El repositorio es un espejo no oficial de los pesos originales publicados por los autores en GitHub, sin modificar los pesos, que añade una copia en formato safetensors, un archivo de configuración y una evaluación independiente.

La arquitectura es puramente convolucional, con una estructura U-Net de tres escalas en estilo multi-input multi-output: la imagen entra a resolución completa, a 1/2 y a 1/4, y la red predice un residual en cada escala, devolviendo tres salidas (la última es la de resolución completa). El modelo base (ConvIR-B) tiene 8,63 millones de parámetros, lo que lo sitúa en un rango muy ligero y apto para despliegue en hardware modesto.

El modelo resuelve un problema muy concreto: recuperar imágenes degradadas por niebla real capturada con máquina de niebla, un escenario de baja generalización por el reducido tamaño del conjunto de entrenamiento (35 pares). Es relevante como referencia reproducible para investigación en restauración de imagen y como punto de partida para fine-tuning en dominios específicos de dehazing.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvIR-B (CNN, U-Net de tres escalas, multi-input multi-output) |
| Parametros totales | 8.633.257 (8,63 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y checkpoint original PyTorch (`ihaze-base.pkl`) |

## Arquitectura y entrenamiento

ConvIR es una red convolucional pura con forma de U-Net de tres escalas. La imagen se introduce simultáneamente a resolución completa, a 1/2 y a 1/4, y la red produce un residual en cada escala, devolviendo tres salidas; la de resolución completa es la salida final. El último bloque residual de cada etapa incorpora una capa de pooling profundo: las características se agrupan por factores de 8, 4 y 2 y pasan por núcleos de forma múltiple (filtros cuadrados dependientes de la entrada y atención en franjas horizontales y verticales) que separan contenido de baja y alta frecuencia. Las variantes small, base y large usan 4, 8 y 16 bloques residuales por etapa respectivamente.

El checkpoint se ha entrenado sobre I-Haze (NTIRE 2018), un conjunto de 35 pares imagen con niebla/imagen limpia generados con una máquina de niebla real; las imágenes 31-35 se reservan como test. No se documentan en la información disponible detalles sobre número de tokens de entrenamiento (no aplica), composición del dataset más allá de los 35 pares, ni uso de RLHF/DPO (no aplica a un modelo de restauración de imagen). La innovación técnica principal es el diseño convolucional con pooling profundo multi-forma que captura tanto estructuras locales como patrones alargados, manteniendo un coste paramétrico muy bajo.

## Capacidades

- Eliminación de niebla en imágenes RGB de una sola toma (single image dehazing).
- Restauración de imagen a resolución completa con salida a tres escalas (1/4, 1/2 y completa).
- Procesamiento de imágenes de cualquier tamaño (con padding reflectante a múltiplos de 32 en los lados).
- Modelo puramente de imagen: no soporta tool calling, function calling, agentes ni razonamiento multi-step.
- Sin capacidades multilingües ni de texto (no hay componente lingüístico).
- Sin modo thinking, visión general, audio ni otras capacidades más allá de la restauración de imagen.
- Inferencia determinista y ligera, apta para CPU y GPU de gama baja.

## Casos de uso

- Restauración de fotografías aéreas o de dron capturadas con niebla: el modelo elimina la capa de niebla en imágenes de escenas exteriores, mejorando la visibilidad para inspección visual o análisis posterior, gracias a su bajo coste computacional.
- Preprocesado en pipelines de visión por computador: aplicar dehazing antes de detección de objetos o segmentación en entornos con niebla, reduciendo falsos negativos provocados por la baja visibilidad.
- Investigación reproducible en restauración de imagen: el repositorio incluye evaluación independiente que reproduce los números oficiales (PSNR 22,45 dB, SSIM 0,887 en I-Haze 31-35), lo que lo convierte en una referencia fiable para comparativas.
- Fine-tuning en dominios específicos: al ser un modelo pequeño (8,63 M parámetros) y con licencia MIT, sirve como base para reentrenar sobre conjuntos propios de niebla industrial, marítima o de interior.
- Despliegue en dispositivos de borde: su tamaño reducido permite ejecución en CPU o GPU integrada para aplicaciones de cámara en tiempo real con requisitos de latencia moderados.
- Monitorización medioambiental: procesado de imágenes de cámaras fijas en exteriores con niebla para seguimiento de visibilidad o calidad del aire en escenas concretas.
- Generación de datos sintéticos aumentados: usar el modelo para producir pares niebla/limpio en pipelines de aumento de datos para entrenar otros modelos de visión.

## Benchmarks y rendimiento

Evaluación en las imágenes 31-35 de I-Haze (5 pares, resolución completa):

| Metrica | Valor reportado (README oficial) | Valor medido en este espejo |
|---|---|---|
| PSNR (dB) | 22,44 | 22,45 |
| SSIM | 0,887 | 0,887 |

Los números medidos coinciden con los publicados. La evaluación se realizó con el código oficial (`eval.py`): padding reflectante a múltiplos de 32, salida a resolución completa recortada, PSNR calculado como `10 * log10(1 / MSE)` sobre la salida recortada a [0,1] y SSIM con pytorch-msssim sobre imágenes con average pooling de `round(min(H, W) / 256)`.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para una imagen de resolución típica en fp32; el modelo tiene solo 8,63 M parámetros (unos 35 MB en fp32).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona sin problemas en GTX 1050, RTX 3050, RTX 4090, A100 o H100 (no requiere hardware de gama alta).
- Cabe holgadamente en cualquier GPU de consumo e incluso en CPU para imágenes de tamaño moderado.
- Opciones de despliegue: PyTorch nativo con el código oficial de ConvIR; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a modelos de imagen).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos a decenas de milisegundos por imagen en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | PSNR / SSIM (I-Haze) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ConvIR-B (este) | 8,63 M | no aplica | Dehazing | 22,45 / 0,887 | MIT | Hugging Face (espejo) |
| ConvIR-S (I-Haze) | 5,53 M | no aplica | Dehazing | 21,95 / 0,888 | MIT | Hugging Face (espejo) |
| ConvIR-S (RESIDE-ITS) | 5,53 M | no aplica | Dehazing | 41,53 / 0,996 (SOTS indoor) | MIT | Hugging Face (espejo) |
| ConvIR-S (NH-Haze) | 5,53 M | no aplica | Dehazing | 20,65 / 0,806 (NH-Haze) | MIT | Hugging Face (espejo) |

La comparativa se limita a variantes de la misma familia ConvIR, ya que no se dispone de datos de otros modelos de dehazing en la información proporcionada. ConvIR-B supera ligeramente a ConvIR-S en I-Haze (22,45 frente a 21,95 dB de PSNR) a costa de un mayor número de parámetros.

## Limitaciones y advertencias

- El conjunto I-Haze tiene solo 35 pares de una única configuración de máquina de niebla, por lo que se espera una generalización limitada a otros tipos de niebla (natural, industrial, marítima).
- Riesgo de artefactos y alucinación visual en escenas muy distintas a las de entrenamiento; el modelo puede inventar texturas o colores al eliminar la niebla.
- No es un modelo generativo de texto ni multimodal: no soporta instrucciones, tool calling ni razonamiento.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse con un conjunto muy reducido, puede heredar sesgos de las escenas concretas de I-Haze.
- Restricciones de licencia: MIT permite uso comercial, pero el espejo no es oficial y los pesos originales provienen del repositorio de los autores; conviene citar el artículo y el repositorio oficial.
- En producción, el padding reflectante a múltiplos de 32 es obligatorio; omitirlo produce errores o resultados incorrectos.
- No se documentan variantes cuantizadas ni optimizaciones para despliegue en producción más allá de PyTorch nativo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/convir-b-i-haze
- Repositorio oficial de código: https://github.com/c-yn/ConvIR
- Artículo (IEEE TPAMI 2024): https://ieeexplore.ieee.org/abstract/document/10571568
- Dataset I-Haze (espejo): https://huggingface.co/datasets/dronefreak/NTIRE-Haze
- Espejo ConvIR-S I-Haze: https://huggingface.co/dronefreak/convir-s-i-haze
- Espejo ConvIR-S RESIDE-ITS: https://huggingface.co/dronefreak/convir-s-reside-its
- Espejo ConvIR-S NH-Haze: https://huggingface.co/dronefreak/convir-s-nh-haze
- Espejo ConvIR-S Dense-Haze: https://huggingface.co/dronefreak/convir-s-dense-haze
- Espejo ConvIR-S CSD (desnowing): https://huggingface.co/dronefreak/convir-s-csd
- Espejo ConvIR-S O-Haze: https://huggingface.co/dronefreak/convir-s-o-haze
