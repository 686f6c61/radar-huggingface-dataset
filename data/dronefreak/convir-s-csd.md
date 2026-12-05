# dronefreak/convir-s-csd

## Resumen

ConvIR-S entrenado sobre CSD es un modelo convolucional de restauración de imagen especializado en la eliminación de nieve (*desnowing*) en imágenes individuales. Lo desarrolla Yuning Cui (repositorio oficial `c-yn/ConvIR`) y esta ficha corresponde a un espejo no oficial publicado por el usuario `dronefreak`, que preserva los pesos originales sin modificar y anade una copia en `safetensors`, un `config.json` y una evaluacion independiente.

El modelo resuelve un problema concreto: dada una fotografia con nieve (copos, acumulacion o velo atmosferico), devuelve una version limpia de la escena. Se apoya en la arquitectura ConvIR, una U-Net convolucional pura de tres escalas con salidas residuales multiples, publicada en IEEE TPAMI 2024. La variante S (small) tiene 5,53 millones de parametros, lo que la hace extremadamente ligera y apta para inferencia en CPU o GPU de gama baja.

Su relevancia actual es practica: demuestra que una red convolucional bien disenada, sin atencion global ni transformers, puede alcanzar 38,43 dB de PSNR y 0,988 de SSIM en el conjunto de test CSD, con un coste computacional minimo. Es util como referencia para pipelines de vision en vehiculos, vigilancia o fotografia computacional donde el presupuesto de latencia y memoria es ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvIR-S (U-Net convolucional de tres escalas, multi-entrada y multi-salida) |
| Parametros totales | 5.533.097 (5,53 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, entrada de resolucion arbitraria multiple de 32) |
| Tipos de cuantizacion | no disponible (pesos en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de imagen, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y checkpoint PyTorch original (`csd-small.pkl`, dict con clave `model`) |

## Arquitectura y entrenamiento

ConvIR es una red puramente convolucional con estructura de U-Net de tres escalas. La imagen de entrada se procesa simultaneamente a resolucion completa, 1/2 y 1/4, y la red predice un residuo en cada escala, devolviendo tres salidas (la ultima es la de resolucion completa). El ultimo bloque residual de cada etapa incorpora una capa de *deep pooling*: las caracteristicas se agrupan por factores 8, 4 y 2 y pasan por kernels de forma multiple (filtros cuadrados dependientes de la entrada mas atencion en franjas horizontal y vertical) que separan contenido de baja y alta frecuencia. La variante S usa 4 bloques residuales por etapa, frente a 8 en la base y 16 en la large.

El entrenamiento se realizo sobre el split de entrenamiento de CSD, con 8.000 pares sinteticos de imagen nevada y limpia. No se documentan en la informacion disponible el numero de tokens (no aplica), la composicion detallada del dataset ni el uso de RLHF o DPO (tecnicas no aplicables a un modelo de restauracion de imagen). La innovacion tecnica destacable es el diseno de *deep pooling* con kernels multi-forma, que sustituye a la atencion global manteniendo un coste lineal con la resolucion.

## Capacidades

- Eliminacion de nieve en imagenes individuales (*single image desnowing*), devolviendo una estimacion de la escena limpia.
- Restauracion de imagen a resolucion completa con salidas intermedias a 1/4 y 1/2 de escala.
- Procesamiento de entradas de cualquier resolucion, siempre que los lados se rellenen a un multiplo de 32.
- Inferencia puramente convolucional, sin mecanismos de atencion global, lo que permite ejecucion determinista y reproducible.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo de razonamiento (*thinking mode*), vision general, audio ni otras modalidades.

## Casos de uso

- **Preprocesado en pipelines de vision para vehiculos autonimos**: el modelo limpia fotogramas nevados antes de pasarlos a detectores o segmentadores, reduciendo falsos negativos en condiciones invernales. Su tamano de 5,53 M permite ejecutarlo en tiempo real en GPUs embebidas.
- **Vigilancia y videovigilancia en exteriores**: en camaras expuestas a nieve, el modelo puede aplicarse por fotograma para mejorar la legibilidad de matriculas o rostros antes de los modulos de reconocimiento.
- **Fotografia computacional en movil**: al ser una red convolucional ligera, cabe en un telefono de gama media y puede integrarse en la app de camara para limpiar capturas nevadas en postprocesado.
- **Restauracion de archivo fotografico**: digitalizacion de colecciones de imagenes tomadas con nieve, donde el modelo recupera detalle y color bajo el velo atmosferico.
- **Generacion de datos sinteticos aumentados**: el modelo puede usarse como referencia para evaluar tecnicas de *desnowing* o para construir pares nevado/limpio en experimentos de aumento de datos.
- **Investigacion en restauracion de imagen**: sirve como linea base convolucional frente a arquitecturas transformer en benchmarks de *desnowing*, con la ventaja de su bajo coste y su licencia MIT.
- **Despliegue en dispositivos de borde**: por su reducido numero de parametros y su naturaleza puramente convolucional, es apto para FPGA, NPU o CPUs sin GPU dedicada.

## Benchmarks y rendimiento

Resultados en el conjunto de test de CSD (2.000 pares), segun la model card:

| Metrica | Reportado en README oficial | Medido en este espejo |
|---|---|---|
| PSNR (dB) | 38,43 | 38,43 |
| SSIM | 0,99 | 0,988 |

La evaluacion se realizo con el codigo oficial: relleno reflectante a multiplo de 32, recorte de la salida a resolucion completa, PSNR como `10 * log10(1 / MSE)` sobre la salida recortada y SSIM con `pytorch-msssim` sobre imagenes promediadas por `round(min(H, W) / 256)`. No se han publicado en la informacion disponible comparaciones con otros modelos de *desnowing*.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para resoluciones tipicas (el modelo tiene 5,53 M de parametros, unos 22 MB en FP32).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 4090, A100, H100 y tambien en GPUs de gama baja como GTX 1650 o integradas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna e incluso en CPU.
- Opciones de despliegue: PyTorch nativo (unica opcion documentada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de imagen.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos en GPU moderna, pero no se aportan cifras medidas.

## Comparativa con modelos similares

La informacion proporcionada incluye otros espejos de ConvIR del mismo autor, lo que permite comparar variantes del mismo modelo en distintas tareas:

| Repositorio | Modelo | Entrenado en | Tarea | Parametros | Test | PSNR / SSIM |
|---|---|---|---|---|---|---|
| convir-s-csd (este) | ConvIR-S | CSD | desnowing | 5,53 M | CSD test | 38,43 / 0,988 |
| convir-s-reside-its | ConvIR-S | RESIDE-ITS | dehazing | 5,53 M | SOTS indoor | 41,53 / 0,996 |
| convir-b-reside-its | ConvIR-B | RESIDE-ITS | dehazing | 8,63 M | SOTS indoor | 42,72 / 0,997 |
| convir-s-dense-haze | ConvIR-S | Dense-Haze | dehazing | 5,53 M | Dense-Haze | 17,45 / 0,648 |

No se dispone en la informacion proporcionada de comparaciones con modelos de *desnowing* de otras familias (por ejemplo, arquitecturas transformer o diffusion), por lo que no se puede establecer una comparativa externa fiable.

## Limitaciones y advertencias

- El modelo se entrena con datos sinteticos (CSD), por lo que puede no transferir bien a fotografias reales con nieve, como advierte el propio autor.
- Riesgo de artefactos y alucinacion visual: la red puede inventar texturas o suavizar detalles en regiones donde la nieve oculta informacion.
- No es un modelo de lenguaje ni de proposito general; no admite prompts, tool calling ni razonamiento.
- La entrada debe rellenarse a un multiplo de 32 en ambos lados; resoluciones no multiplas requieren preprocesado.
- No se documentan sesgos demograficos ni culturales, pero al ser un modelo de imagen pueden aparecer sesgos derivados del dataset sintetico de entrenamiento.
- Licencia MIT: permite uso comercial y modificacion, pero el espejo no es oficial y el autor original es Yuning Cui; conviene citar el paper y el repositorio original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- No se documentan cuantizaciones ni formatos optimizados (ONNX, TensorRT), lo que limita el despliegue en algunos entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/convir-s-csd
- Dataset CSD (espejo): https://huggingface.co/datasets/dronefreak/CSD
- Repositorio oficial de codigo: https://github.com/c-yn/ConvIR
- Paper (IEEE TPAMI 2024): https://ieeexplore.ieee.org/abstract/document/10571568
- Espejo ConvIR-S RESIDE-ITS: https://huggingface.co/dronefreak/convir-s-reside-its
- Espejo ConvIR-S Dense-Haze: https://huggingface.co/dronefreak/convir-s-dense-haze
- Espejo ConvIR-S NH-Haze: https://huggingface.co/dronefreak/convir-s-nh-haze
- Espejo ConvIR-S I-Haze: https://huggingface.co/dronefreak/convir-s-i-haze
- Espejo ConvIR-S O-Haze: https://huggingface.co/dronefreak/convir-s-o-haze
- Espejo ConvIR-B RESIDE-ITS: https://huggingface.co/dronefreak/convir-b-reside-its
- Libreria de metricas SSIM: https://github.com/VainF/pytorch-msssim
