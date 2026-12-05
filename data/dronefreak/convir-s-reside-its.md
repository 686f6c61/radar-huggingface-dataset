# dronefreak/convir-s-reside-its

## Resumen

ConvIR-S trained on RESIDE-ITS es un checkpoint de restauracion de imagen especializado en eliminacion de niebla (dehazing) de una sola imagen. Se trata de un espejo no oficial de los pesos oficiales del modelo ConvIR desarrollado por Yuning Cui y publicado en IEEE TPAMI 2024 bajo el articulo "Revitalizing Convolutional Network for Image Restoration". El checkpoint ha sido entrenado sobre el conjunto de datos ITS de RESIDE-Standard (13.990 pares de imagenes con y sin niebla procedentes de 1.399 escenas de interior) y resuelve el problema de recuperar una imagen limpia a partir de una entrada con niebla sintetica.

La relevancia de este checkpoint radica en su tamano extremadamente reducido: 5,53 millones de parametros, lo que lo hace apto para despliegue en entornos con recursos limitados (dispositivos embebidos, CPU, GPUs de gama baja). A pesar de su pequeno tamano, alcanza 41,53 dB de PSNR y 0,996 de SSIM en el conjunto de test SOTS indoor, igualando las cifras reportadas por los autores originales. La arquitectura es puramente convolucional, sin componentes de atencion transformer, lo que simplifica su despliegue.

Este repositorio es un espejo comunitario que anade un `model.safetensors` bit-exacto, un `config.json` con procedencia verificable (incluye el SHA-256 del fichero original) y una evaluacion independiente reproducible. No modifica los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvIR-S (U-Net convolucional a tres escalas, multi-input multi-output) |
| Parametros totales | 5.533.097 (5,53 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de imagen, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y pickle original (`its-small.pkl`) |

## Arquitectura y entrenamiento

ConvIR-S es una red puramente convolucional con estructura de U-Net a tres escalas en estilo multi-input multi-output. La imagen de entrada se procesa simultaneamente a resolucion completa, a 1/2 y a 1/4 de resolucion, y la red predice un residuo en cada escala, devolviendo tres salidas (la ultima es la de resolucion completa). El ultimo bloque residual de cada etapa incorpora una capa de pooling profundo: las caracteristicas se agrupan con factores 8, 4 y 2 y pasan por kernels de forma multiple (filtros cuadrados dependientes de la entrada mas atencion en franjas horizontales y verticales) que separan contenido de baja y alta frecuencia. La variante small usa 4 bloques residuales por etapa, frente a 8 en base y 16 en large.

El entrenamiento se realizo sobre el conjunto ITS de RESIDE-Standard: 13.990 pares de imagenes con niebla y limpias generadas a partir de 1.399 escenas de interior. No se documenta en la informacion disponible el numero exacto de iteraciones, la composicion detallada del dataset ni si se aplicaron tecnicas de refinamiento posteriores como RLHF o DPO (no aplicables a un modelo de restauracion de imagen). La innovacion tecnica principal es la combinacion de pooling profundo con kernels multi-forma para separar frecuencias, junto con el esquema multi-escala que permite supervisar la reconstruccion a distintas resoluciones.

## Capacidades

- Eliminacion de niebla (dehazing) en imagenes de una sola entrada, devolviendo una imagen limpia a resolucion completa.
- Restauracion de imagen en color RGB con salida en rango [0, 1] tras clamp.
- Procesamiento a tres escalas con salidas intermedias a 1/4, 1/2 y resolucion completa (la ultima es la recomendada).
- Manejo de imagenes de cualquier resolucion, siempre que se aplique padding reflectante a multiplos de 32 en los lados.
- Inferencia puramente convolucional, sin mecanismos de atencion global ni dependencias de contexto largo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo thinking, vision general, audio ni otras modalidades distintas de la restauracion de imagen.

## Casos de uso

- Preprocesado en pipelines de vision por computador: eliminar la niebla de imagenes de entrada antes de alimentar detectores de objetos o segmentadores, mejorando la precision en escenarios de conduccion autonoma o vigilancia con condiciones atmosfericas adversas. El modelo es lo bastante ligero (5,53 M de parametros) para ejecutarse en tiempo casi real en GPU modesta.
- Restauracion de fotografias aereas y de dron: las imagenes capturadas en exterior con niebla o calima pueden limpiarse antes de tareas de fotogrametria, mapeo o inspeccion de infraestructuras. Su bajo coste computacional permite procesar lotes grandes en CPU.
- Mejora de imagenes para sistemas de reconocimiento facial o de matricula en entornos de interior con niebla sintetica o real moderada, como tuneles, parkings o naves industriales.
- Despliegue en dispositivos embebidos: al tener solo 5,53 M de parametros y ser puramente convolucional, puede integrarse en sistemas con recursos limitados (Raspberry Pi, Jetson Nano) para limpiar flujos de video en el borde.
- Generacion de datasets sinteticos aumentados: usar el modelo como paso de limpieza en la creacion de pares imagen con niebla / imagen limpia para entrenar otros modelos de restauracion o para aumentar la diversidad de conjuntos de datos.
- Investigacion y reproduccion de resultados: el repositorio incluye un `config.json` con el SHA-256 del fichero original y una evaluacion independiente reproducible, lo que lo hace util como referencia para validar implementaciones de ConvIR o para comparar tecnicas de dehazing en SOTS indoor.

## Benchmarks y rendimiento

Resultados en SOTS indoor (500 pares), segun la model card:

| Metrica | Reportado en README oficial | Medido en este espejo |
|---|---|---|
| PSNR (dB) | 41,53 | 41,53 |
| SSIM | 0,996 | 0,996 |

La evaluacion se realizo con el codigo oficial: padding reflectante a multiplos de 32, recorte de la salida a resolucion completa, PSNR calculado como `10 * log10(1 / MSE)` sobre la salida con clamp y SSIM con `pytorch-msssim` sobre imagenes con average pooling de factor `round(min(H, W) / 256)`. No se han publicado en la informacion disponible resultados comparativos con otros modelos de dehazing en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para imagenes de hasta 1024x1024 en fp32, dado el reducido numero de parametros (5,53 M) y la ausencia de mecanismos de atencion global.
- GPU recomendadas: cualquier GPU moderna es suficiente; se puede ejecutar en RTX 3060, RTX 4090, A100 o H100 sin problemas. Tambien funciona en CPU con latencia aceptable para lotes pequenos.
- Cabe en cualquier GPU consumer, incluida GTX 1650 o inferiores; tambien en iGPU y en dispositivos embebidos tipo Jetson.
- Opciones de despliegue: al ser un modelo de vision con codigo oficial en PyTorch, se puede exportar a TorchScript u ONNX para inferencia optimizada; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a modelos de imagen). El uso recomendado es mediante el codigo oficial de ConvIR clonado desde GitHub.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano, se espera latencia de milisegundos por imagen en GPU moderna y de decenas a cientos de milisegundos en CPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks comparativos con otros modelos de dehazing. La model card unicamente incluye una tabla de otros espejos del mismo autor (ConvIR-S entrenado en CSD, Dense-Haze, NH-Haze, I-Haze, O-Haze, y ConvIR-B en RESIDE-ITS), que comparten arquitectura y numero de parametros pero difieren en el conjunto de entrenamiento y la tarea. Se indica a continuacion lo que si se conoce de esos espejos:

| Repositorio | Modelo | Entrenado en | Tarea | Parametros | Test set | PSNR / SSIM |
|---|---|---|---|---|---|---|
| convir-s-reside-its (este) | ConvIR-S | RESIDE-ITS | dehazing | 5,53 M | SOTS indoor | 41,53 / 0,996 |
| convir-s-csd | ConvIR-S | CSD | desnowing | 5,53 M | CSD test | 38,43 / 0,988 |
| convir-s-dense-haze | ConvIR-S | Dense-Haze | dehazing | 5,53 M | Dense-Haze | 17,45 / 0,648 |
| convir-s-nh-haze | ConvIR-S | NH-Haze | dehazing | 5,53 M | NH-Haze | 20,65 / 0,806 |
| convir-s-i-haze | ConvIR-S | I-Haze | dehazing | 5,53 M | I-Haze | 21,95 / 0,888 |
| convir-s-o-haze | ConvIR-S | O-Haze | dehazing | 5,53 M | O-Haze | 25,25 / 0,937 |

No se dispone de comparacion con alternativas de otros autores (por ejemplo, modelos transformer de restauracion o variantes de DehazeFormer) en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos de RESIDE-ITS (interiores); la propia model card advierte de que los modelos entrenados con datos sinteticos pueden no transferir bien a fotografias reales.
- El rendimiento cae drasticamente en escenarios de niebla densa o no homogenea: en Dense-Haze el mismo modelo obtiene 17,45 dB de PSNR y 0,648 de SSIM, muy por debajo de los 41,53 dB de SOTS indoor.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingues; cualquier uso en esos ambitos es inaplicable.
- Requiere aplicar padding reflectante a multiplos de 32 en los lados de la imagen antes de la inferencia; omitir este paso produce errores o artefactos.
- La salida debe recortarse a la resolucion original y aplicarse clamp a [0, 1]; no hacerlo puede generar valores fuera de rango.
- Licencia MIT permite uso comercial, pero el codigo del modelo vive en el repositorio oficial de GitHub y debe clonarse por separado; este repositorio solo distribuye pesos y configuracion.
- Riesgo de alucinacion en el sentido de generar texturas o detalles inexistentes en zonas con niebla muy densa donde la informacion original es ambigua; no hay metricas de fidelidad perceptual mas alla de PSNR y SSIM.
- No se documentan sesgos demograficos ni geograficos, pero al entrenarse solo con escenas de interior sinteticas, el rendimiento en exteriores, nocturno o con iluminacion artificial intensa no esta caracterizado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de un espejo comunitario sin validacion externa mas alla de la evaluacion del propio autor del espejo.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/convir-s-reside-its
- Dataset RESIDE-ITS (espejo): https://huggingface.co/datasets/dronefreak/RESIDE-ITS
- Codigo oficial ConvIR: https://github.com/c-yn/ConvIR
- Paper (IEEE TPAMI 2024): https://ieeexplore.ieee.org/abstract/document/10571568
- Espejo convir-s-csd: https://huggingface.co/dronefreak/convir-s-csd
- Espejo convir-s-dense-haze: https://huggingface.co/dronefreak/convir-s-dense-haze
- Espejo convir-s-nh-haze: https://huggingface.co/dronefreak/convir-s-nh-haze
- Espejo convir-s-i-haze: https://huggingface.co/dronefreak/convir-s-i-haze
- Espejo convir-s-o-haze: https://huggingface.co/dronefreak/convir-s-o-haze
- Espejo convir-b-reside-its: https://huggingface.co/dronefreak/convir-b-reside-its
- Libreria pytorch-msssim: https://github.com/VainF/pytorch-msssim
