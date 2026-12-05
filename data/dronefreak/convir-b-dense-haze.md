# dronefreak/convir-b-dense-haze

## Resumen

ConvIR-B dense-haze es un checkpoint de la arquitectura ConvIR (Convolutional Image Restoration) especializado en deshazing de imagenes individuales, es decir, la eliminacion de niebla o bruma en fotografias. Lo desarrolla Yuning Cui y su equipo, y este repositorio concreto es un espejo no oficial mantenido por el usuario dronefreak que replica de forma bit-exacta los pesos originales publicados en el repositorio oficial c-yn/ConvIR. El modelo resuelve el problema de restaurar escenas capturadas con niebla densa, un caso especialmente dificil porque la visibilidad es muy reducida y la informacion de color y textura se pierde de forma severa.

La relevancia de este checkpoint es doble: por un lado, aplica una arquitectura puramente convolucional (sin transformers ni atencion global) que resulta muy ligera, con solo 8,63 millones de parametros y un repositorio de 0,1 GB, lo que permite desplegarla en hardware modesto; por otro, esta entrenado especificamente sobre Dense-Haze (NTIRE 2019), un conjunto de 55 pares reales de imagenes con y sin niebla capturadas con una maquina de niebla, lo que lo hace representativo de condiciones reales de niebla densa y no de sintetica.

El modelo se enmarca en la familia ConvIR, publicada en IEEE TPAMI en 2024, que propone revitalizar las redes convolucionales para restauracion de imagenes mediante una U-Net de tres escalas con multiples entradas y salidas y un mecanismo de pooling profundo con kernels de forma variable. Este espejo anade un archivo `model.safetensors`, un `config.json` con procedencia y una evaluacion independiente que reproduce los numeros oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvIR-B (U-Net convolucional de tres escalas, multi-input multi-output) |
| Parametros totales | 8.633.257 (8,63 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y pkl; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y checkpoint original PyTorch (`densehaze-base.pkl`) |

## Arquitectura y entrenamiento

ConvIR-B es una red puramente convolucional con estructura de U-Net de tres escalas. La imagen de entrada se procesa simultaneamente a resolucion completa, a 1/2 y a 1/4 de resolucion, y la red predice un residuo en cada escala, devolviendo tres salidas (la ultima es la de resolucion completa). El ultimo bloque residual de cada etapa incorpora una capa de pooling profundo: las caracteristicas se agrupan por factores de 8, 4 y 2 y pasan por kernels de forma multiple (filtros cuadrados dependientes de la entrada mas atencion en franjas horizontales y verticales) que separan contenido de baja y alta frecuencia. La variante base usa 8 bloques residuales por etapa, frente a 4 de la small y 16 de la large.

El entrenamiento se realizo sobre Dense-Haze (NTIRE 2019), un conjunto de 55 pares reales de imagenes con y sin niebla capturadas con una maquina de niebla, reservando las imagenes 51 a 55 como conjunto de test. No se documenta en la informacion disponible el numero de tokens ni la composicion exacta del dataset mas alla de esa descripcion, ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de restauracion de imagen). La innovacion tecnica destacable es el diseno multi-escala con pooling de forma variable, que permite capturar tanto estructuras globales como detalles finos sin recurrir a atencion global.

## Capacidades

- Restauracion de imagenes con niebla densa (deshazing) en color RGB.
- Eliminacion de artefactos de dispersion atmosferica y recuperacion de contraste y color.
- Salida a tres resoluciones (1/4, 1/2 y completa), lo que permite elegir el nivel de detalle.
- Procesamiento de imagenes de resolucion arbitraria, siempre que los lados se rellenen a multiplos de 32.
- Inferencia puramente convolucional, sin necesidad de tokenizador ni de texto.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (no es un modelo de lenguaje).
- No tiene capacidades multilingues ni de vision general: es un modelo especializado en una unica tarea de image-to-image.
- No dispone de modo thinking ni de extensiones multimodales.

## Casos de uso

- Restauracion de imagenes de vigilancia en exteriores: el modelo puede limpiar fotogramas capturados con niebla densa para mejorar la identificacion de personas y vehiculos; su tamano reducido (8,63 M de parametros) permite ejecutarlo en tiempo casi real sobre GPUs de gama media.
- Preprocesado para sistemas de vision artificial en vehiculos: antes de pasar la imagen a un detector de objetos o a un modulo de segmentacion, ConvIR-B puede recuperar visibilidad en condiciones de niebla, mejorando la tasa de deteccion en escenarios adversos.
- Restauracion de imagenes de dron en misiones de reconocimiento: las capturas aereas con bruma se pueden procesar por lotes con el checkpoint, que soporta resoluciones altas mediante padding a multiplos de 32.
- Mejora de imagenes para fotografia de paisaje: un fotografo puede aplicar el modelo a fotografias con niebla para recuperar detalle y color, usando la salida a resolucion completa y comparando con las salidas intermedias.
- Investigacion en restauracion de imagen: sirve como linea base reproducible (PSNR 16,86 y SSIM 0,621 en Dense-Haze) para comparar nuevas tecnicas de deshazing sobre el mismo conjunto de test.
- Integracion en pipelines de preprocesado de datasets: el modelo puede aplicarse de forma masiva a conjuntos de imagenes con niebla para generar versiones limpias de entrenamiento o para aumentar la robustez de otros modelos.
- Despliegue en dispositivos con recursos limitados: al ser una CNN de 8,63 M de parametros y 0,1 GB de pesos, cabe en GPUs de consumo como una RTX 3060 o incluso en CPU para procesamiento por lotes no interactivo.

## Benchmarks y rendimiento

Resultados medidos sobre las imagenes 51-55 de Dense-Haze (5 pares, resolucion completa):

| Metrica | Valor reportado en el README oficial | Valor medido para este espejo |
|---|---|---|
| PSNR (dB) | 16,86 | 16,86 |
| SSIM | 0,621 | 0,621 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros), ya que no aplican a un modelo de restauracion de imagen. Tampoco se proporcionan comparaciones numericas con otros metodos de deshazing en la informacion facilitada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para imagenes de tamano moderado; el modelo tiene 8,63 M de parametros en precision FP32 (unos 35 MB de pesos), por lo que el cuello de botella es la resolucion de la imagen, no el modelo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior permite procesar imagenes de alta resolucion con comodidad. En entornos de servidor, A100 o H100 no aportan ventaja significativa frente a GPUs de consumo por el reducido tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU para procesamiento por lotes no interactivo.
- Opciones de despliegue: el codigo oficial esta en PyTorch y se carga con `build_net` del repositorio c-yn/ConvIR; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de imagen). Se puede exportar a TorchScript o ONNX para produccion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen fuertemente de la resolucion de entrada y del hardware.

## Comparativa con modelos similares

Comparativa con otros checkpoints de la misma familia ConvIR, segun los datos del propio espejo:

| Modelo | Entrenado en | Tarea | Parametros | Test set | PSNR / SSIM |
|---|---|---|---|---|---|
| ConvIR-B (este) | Dense-Haze | deshazing | 8,63 M | Dense-Haze | 16,86 / 0,621 |
| ConvIR-S dense-haze | Dense-Haze | deshazing | 5,53 M | Dense-Haze | 17,45 / 0,648 |
| ConvIR-S reside-its | RESIDE-ITS | deshazing | 5,53 M | SOTS indoor | 41,53 / 0,996 |
| ConvIR-S nh-haze | NH-Haze | deshazing | 5,53 M | NH-Haze | 20,65 / 0,806 |
| ConvIR-S i-haze | I-Haze | deshazing | 5,53 M | I-Haze | 21,95 / 0,888 |

No se dispone en la informacion proporcionada de comparaciones con arquitecturas de deshazing de otros autores (por ejemplo, DehazeFormer, FFA-Net o AECR-Net), por lo que no se incluyen datos numericos de esos modelos.

## Limitaciones y advertencias

- Dense-Haze contiene solo 55 pares de imagenes capturadas con una unica configuracion de maquina de niebla, por lo que se espera una generalizacion limitada a otros tipos de niebla (sintetica, nocturna, con diferentes longitudes de onda o densidades).
- El PSNR de 16,86 dB es bajo en terminos absolutos, lo que refleja la dificultad extrema de Dense-Haze; no debe interpretarse como un fallo del modelo sino como una caracteristica del conjunto de test.
- Riesgo de artefactos y alucinacion de texturas: al ser un modelo generativo de restauracion, puede inventar detalles inexistentes en zonas con informacion totalmente perdida por la niebla.
- No procesa texto ni tiene capacidades linguisticas, por lo que no es adecuado para tareas de NLP.
- La licencia MIT permite uso comercial, pero el autor del espejo advierte de que los pesos son una copia no oficial; para produccion se recomienda verificar la procedencia contra el repositorio oficial.
- Requiere que los lados de la imagen se rellenen a multiplos de 32 (padding reflectante) y recortar la salida, un paso que debe implementarse correctamente para evitar bordes artificiales.
- No se documentan sesgos demograficos ni sociales porque el modelo no procesa personas ni texto, pero puede amplificar sesgos presentes en los datos de entrenamiento en terminos de color y textura.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dronefreak/convir-b-dense-haze
- Codigo oficial: https://github.com/c-yn/ConvIR
- Paper (IEEE TPAMI 2024): https://ieeexplore.ieee.org/abstract/document/10571568
- Dataset Dense-Haze (espejo en el Hub): https://huggingface.co/datasets/dronefreak/NTIRE-Haze
- Espejo ConvIR-S dense-haze: https://huggingface.co/dronefreak/convir-s-dense-haze
- Espejo ConvIR-S reside-its: https://huggingface.co/dronefreak/convir-s-reside-its
- Espejo ConvIR-S nh-haze: https://huggingface.co/dronefreak/convir-s-nh-haze
- Espejo ConvIR-S i-haze: https://huggingface.co/dronefreak/convir-s-i-haze
- Libreria pytorch-msssim (usada en la evaluacion): https://github.com/VainF/pytorch-msssim
