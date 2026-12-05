# dronefreak/convir-b-csd

## Resumen

ConvIR-B entrenado sobre CSD es un modelo convolucional para la eliminación de nieve en imágenes individuales (single image desnowing). Lo desarrolla Yuning Cui como parte del proyecto ConvIR, publicado en IEEE TPAMI 2024 con el título "Revitalizing Convolutional Network for Image Restoration". Este repositorio concreto es un espejo no oficial creado por el usuario dronefreak que redistribuye los pesos originales sin modificarlos, anadiendo un archivo safetensors, un config.json y una evaluacion independiente.

El modelo resuelve la tarea de image-to-image: recibe una fotografía con nieve y devuelve la misma escena sin nieve. Frente a las aproximaciones basadas en transformers, ConvIR apuesta por una red puramente convolucional con una U-Net de tres escalas y un bloque de pooling profundo con kernels de formas multiples, lo que reduce el coste computacional manteniendo calidad de restauración.

Con 8,63 millones de parámetros y un peso de repositorio de 0,1 GB, es un modelo muy ligero, adecuado para despliegue en entornos con recursos limitados. La relevancia actual reside en que demuestra que arquitecturas convolucionales bien disenadas siguen siendo competitivas frente a los transformers en restauración de imagen, con una licencia MIT permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvIR-B (CNN, U-Net de tres escalas con pooling profundo multi-forma) |
| Parametros totales | 8.633.257 (8,63 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (solo pesos FP32 en safetensors y checkpoint PyTorch original) |
| Idiomas soportados | no aplica (procesamiento de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y checkpoint PyTorch (`csd-base.pkl`) |

## Arquitectura y entrenamiento

ConvIR es una red puramente convolucional con estructura de U-Net de tres escalas en estilo multi-input, multi-output. La imagen entra simultáneamente a resolución completa, a 1/2 y a 1/4, y la red predice un residuo en cada escala, devolviendo tres salidas (la última es el resultado a resolución completa). El último bloque residual de cada etapa incorpora una capa de pooling profundo: las características se agrupan con factores 8, 4 y 2 y pasan por kernels de formas multiples (filtros cuadrados dependientes de la entrada más atención en franjas horizontal y vertical) que separan contenido de baja y alta frecuencia. La variante base usa 8 bloques residuales por etapa (frente a 4 en small y 16 en large).

El entrenamiento se realizó sobre el split de entrenamiento de CSD, con 8.000 pares sintéticos de imagen con nieve e imagen limpia. No se dispone de información sobre el número de tokens, composición detallada del dataset ni sobre uso de RLHF/DPO, ya que no aplica a un modelo de restauración de imagen. La innovación técnica destacable es el bloque de pooling profundo con kernels multi-forma que sustituye a la atención global de los transformers manteniendo un coste lineal con la resolución.

## Capacidades

- Eliminación de nieve en imágenes individuales (single image desnowing), devolviendo la escena limpia.
- Restauración de imagen a resolución completa con salidas intermedias a 1/4 y 1/2 de resolución.
- Procesamiento de imágenes RGB de cualquier resolución (con padding reflectante a múltiplos de 32 en los lados).
- Inferencia puramente convolucional, sin mecanismos de atención global ni dependencia de secuencias.
- No soporta tool calling, function calling ni agentes.
- No dispone de capacidades multilingües, de texto, visión general, audio ni modo de razonamiento.
- No es un modelo generativo de texto ni un modelo multimodal; su única función es image-to-image para desnowing.

## Casos de uso

- Preprocesado en pipelines de visión por computador en exteriores: eliminar la nieve de las imágenes antes de pasarlas a un detector o segmentador, de modo que los modelos posteriores no se vean penalizados por oclusiones blancas.
- Vigilancia y videovigilancia en entornos nevados: limpiar fotogramas de cámaras IP antes del análisis, aprovechando la ligereza del modelo (8,63 M de parámetros) para procesar en tiempo real en hardware modesto.
- Automoción y sistemas ADAS: preprocesar imágenes de cámaras de vehículos en condiciones de nieve para mejorar la percepción, con la ventaja de un coste computacional bajo que permite integrarlo a bordo.
- Drones y fotografía aérea: el dataset CSD y el ecosistema del autor (dronefreak) apuntan a escenarios de captura aérea; el modelo limpia tomas cenitales nevadas para cartografía o inspección.
- Restauración fotográfica y postproducción: recuperar fotografías de paisaje tomadas con nieve para su uso editorial o de archivo, con una calidad medida de 39,10 dB de PSNR en el test de CSD.
- Investigación en restauración de imagen: servir como baseline convolucional ligero para comparar frente a métodos basados en transformers en tareas de desnowing.
- Despliegue en dispositivos de borde: al ocupar 0,1 GB y requerir solo operaciones convolucionales, es viable en GPUs de consumo e incluso en CPU para lotes pequenos.

## Benchmarks y rendimiento

Resultados sobre el test de CSD (2.000 pares), medidos por el autor del espejo con el código oficial de evaluación:

| Metrica | Reportado en README oficial | Medido para este espejo |
|---|---|---|
| PSNR (dB) | 39,10 | 39,10 |
| SSIM | 0,99 | 0,990 |

La evaluación usa padding reflectante a múltiplos de 32, recorte de la salida a resolución completa, PSNR como `10 * log10(1 / MSE)` sobre la salida recortada a [0,1] y SSIM con pytorch-msssim sobre imágenes con average pooling de `round(min(H, W) / 256)`.

Comparativa dentro de la familia de espejos del mismo autor (PSNR / SSIM medidos con el código de los autores en el test de cada checkpoint):

| Repositorio | Modelo | Entrenado en | Tarea | Parametros | Test | PSNR / SSIM |
|---|---|---|---|---|---|---|
| convir-s-csd | ConvIR-S | CSD | desnowing | 5,53 M | CSD test | 38,43 / 0,988 |
| convir-b-csd (este) | ConvIR-B | CSD | desnowing | 8,63 M | CSD test | 39,10 / 0,990 |
| convir-b-reside-its | ConvIR-B | RESIDE-ITS | dehazing | 8,63 M | SOTS indoor | 42,72 / 0,997 |
| convir-s-reside-its | ConvIR-S | RESIDE-ITS | dehazing | 5,53 M | SOTS indoor | 41,53 / 0,996 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para imágenes de resolución moderada en FP32; el modelo pesa 8,63 M de parámetros (unos 35 MB en FP32).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 sin problema.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo (código oficial en el repositorio c-yn/ConvIR); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje. La integración se hace cargando el state_dict con `build_net('base')`.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser puramente convolucional y de 8,63 M de parámetros, se espera latencia de milisegundos por imagen en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | PSNR / SSIM (CSD test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ConvIR-B (este) | 8,63 M | no aplica | desnowing | 39,10 / 0,990 | MIT | Hugging Face (espejo) |
| ConvIR-S | 5,53 M | no aplica | desnowing | 38,43 / 0,988 | MIT | Hugging Face (espejo) |
| ConvIR-L | no disponible | no aplica | desnowing | no disponible | MIT | Repositorio oficial |

No se dispone de datos de benchmarks de otros modelos de desnowing (por ejemplo, arquitecturas basadas en transformers) en la información proporcionada, por lo que la comparativa se limita a las variantes de la propia familia ConvIR.

## Limitaciones y advertencias

- Entrenado sobre datos sintéticos (CSD, 8.000 pares); el propio autor advierte que los modelos entrenados con datos sintéticos pueden no transferir bien a fotografías reales.
- Riesgo de artefactos o alucinación visual en regiones con nieve densa o texturas complejas, ya que la red predice residuos y puede introducir detalles inexistentes.
- No es un modelo de propósito general: solo realiza desnowing; no sirve para texto, código, razonamiento ni otras tareas de restauración (dehazing, deraining) salvo que se use el checkpoint correspondiente.
- Limitación de resolución: requiere padding a múltiplos de 32 en los lados; imágenes muy grandes pueden consumir más memoria de la estimada.
- Licencia MIT permisiva para uso comercial, pero al ser un espejo no oficial conviene verificar la procedencia y citar el paper original.
- Sesgos conocidos: no documentados en la información disponible; al ser un modelo de imagen, los sesgos se refieren al dominio del dataset (escenas nevadas sintéticas), no a sesgos sociales.
- No hay garantía de mantenimiento del espejo ni de soporte del autor original para esta copia concreta.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/convir-b-csd
- Dataset CSD (espejo): https://huggingface.co/datasets/dronefreak/CSD
- Codigo oficial: https://github.com/c-yn/ConvIR
- Paper: https://ieeexplore.ieee.org/abstract/document/10571568
- Espejo ConvIR-S CSD: https://huggingface.co/dronefreak/convir-s-csd
- Espejo ConvIR-B RESIDE-ITS: https://huggingface.co/dronefreak/convir-b-reside-its
- Espejo ConvIR-S RESIDE-ITS: https://huggingface.co/dronefreak/convir-s-reside-its
- pytorch-msssim: https://github.com/VainF/pytorch-msssim
