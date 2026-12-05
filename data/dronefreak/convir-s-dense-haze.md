# dronefreak/convir-s-dense-haze

## Resumen

ConvIR-S dense-haze es un checkpoint de restauracion de imagen especializado en deshazing (eliminacion de niebla) sobre escenas de niebla densa. Se trata de un espejo no oficial de los pesos oficiales de ConvIR desarrollados por Yuning Cui y publicados en el repositorio c-yn/ConvIR, correspondientes al paper "Revitalizing Convolutional Network for Image Restoration" (IEEE TPAMI 2024). El modelo es una red puramente convolucional de 5,53 millones de parametros, lo que lo situa en la gama ligera y permite inferencia en hardware modesto.

El checkpoint ha sido entrenado especificamente sobre el conjunto Dense-Haze de NTIRE 2019, compuesto por solo 55 pares reales de imagen con y sin niebla capturados con una maquina de niebla, reservando las imagenes 51-55 para test. El espejo anade un archivo `model.safetensors` bit-exacto, un `config.json` con procedencia y resultados, y una evaluacion independiente que reproduce las cifras oficiales (17,45 dB PSNR y 0,648 SSIM).

Su relevancia actual reside en que demuestra que una arquitectura convolucional bien disenada y de bajo coste computacional puede abordar tareas de restauracion en condiciones extremas de niebla, un escenario critico en vision para vehiculos autonomos, vigilancia y fotografia computacional. La licencia MIT facilita su uso comercial e integracion en pipelines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvIR-S (U-Net convolucional a tres escalas, multi-input multi-output) |
| Parametros totales | 5.533.097 (5,53 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y checkpoint original PyTorch (`densehaze-small.pkl`) |

## Arquitectura y entrenamiento

ConvIR-S es una red puramente convolucional con estructura de U-Net a tres escalas. La imagen de entrada se procesa simultaneamente a resolucion completa, 1/2 y 1/4, y la red predice un residuo en cada escala, devolviendo tres salidas (la ultima corresponde a resolucion completa). El ultimo bloque residual de cada etapa incorpora una capa de pooling profundo: las caracteristicas se agrupan por factores de 8, 4 y 2 y pasan por kernels multi-forma (filtros cuadrados dependientes de la entrada mas atencion en franjas horizontales y verticales) que separan contenido de baja y alta frecuencia. La variante small emplea 4 bloques residuales por etapa, frente a 8 en base y 16 en large.

El entrenamiento se realizo sobre Dense-Haze (NTIRE 2019), un conjunto de 55 pares reales de imagen con y sin niebla capturados con una maquina de niebla, con las imagenes 51-55 reservadas para evaluacion. No se documentan en la informacion disponible el numero de tokens, la composicion detallada del dataset ni el uso de RLHF/DPO (no aplicable a un modelo de restauracion de imagen). La innovacion tecnica principal es el diseno de pooling multi-forma con atencion en franjas, que captura contenido de baja y alta frecuencia sin recurrir a mecanismos de atencion global costosos.

## Capacidades

- Restauracion de imagen: eliminacion de niebla densa en imagenes RGB de escenas reales.
- Salida multi-escala: genera tres resultados (1/4, 1/2 y resolucion completa); el de resolucion completa es el resultado final.
- Procesamiento de imagenes de resolucion arbitraria, con padding reflectante a multiplos de 32 en los lados.
- Inferencia determinista en modo evaluacion (`net.eval()`), sin muestreo estocastico.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de vision puro).
- No tiene capacidades multilingues ni de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla de la restauracion de imagen.

## Casos de uso

- Deshazing en vision para vehiculos autonomos: el modelo puede preprocesar fotogramas de camaras en condiciones de niebla densa para mejorar la deteccion de peatones y senales, gracias a su bajo coste (5,53 M de parametros) que permite ejecucion en tiempo real sobre GPU embebidas.
- Vigilancia y videovigilancia: limpieza de imagenes de camaras de seguridad en entornos con niebla para facilitar la identificacion de objetos y personas, con inferencia por fotograma a resolucion completa.
- Fotografia computacional: postprocesado de imagenes capturadas en condiciones de niebla para recuperar contraste y color, integrable en aplicaciones de edicion por su licencia MIT.
- Preprocesado en pipelines de vision por computador: mejora de la entrada para modelos de deteccion, segmentacion o seguimiento que degradan su rendimiento con niebla, actuando como etapa previa en el pipeline.
- Drones y robotica aerea: restauracion de imagenes de camaras de dron en misiones con niebla, donde el peso reducido del modelo y la salida a resolucion completa son adecuados para hardware con recursos limitados.
- Investigacion en restauracion de imagen: punto de partida reproducible (pesos bit-exactos, evaluacion independiente) para comparar arquitecturas convolucionales frente a transformers en tareas de deshazing.
- Prototipado rapido en CPU/GPU consumer: al ser un modelo pequeno, permite validar ideas de deshazing en portatiles con GPU de gama media sin necesidad de infraestructura dedicada.

## Benchmarks y rendimiento

Evaluacion sobre las imagenes 51-55 de Dense-Haze (5 pares, resolucion completa):

| Metrica | Reportado en README oficial | Medido para este espejo |
|---|---|---|
| PSNR (dB) | 17,45 | 17,45 |
| SSIM | 0,648 | 0,648 |

Comparativa de los espejos de ConvIR-S publicados por el mismo autor:

| Repositorio | Entrenado en | Tarea | Parametros | Test set | PSNR / SSIM |
|---|---|---|---|---|---|
| convir-s-reside-its | RESIDE-ITS | deshazing | 5,53 M | SOTS indoor | 41,53 / 0,996 |
| convir-s-csd | CSD | desnowing | 5,53 M | CSD test | 38,43 / 0,988 |
| convir-s-dense-haze (este repo) | Dense-Haze | deshazing | 5,53 M | Dense-Haze | 17,45 / 0,648 |
| convir-s-nh-haze | NH-Haze | deshazing | 5,53 M | NH-Haze | 20,65 / 0,806 |
| convir-s-i-haze | I-Haze | deshazing | 5,53 M | I-Haze | 21,95 / 0,888 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 5,53 M de parametros en FP32 el modelo ocupa aproximadamente 22 MB de pesos, y la memoria adicional depende de la resolucion de la imagen de entrada y del padding a multiplos de 32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se puede usar A100, H100, RTX 4090, RTX 3090, RTX 3060 o incluso GPUs integradas para imagenes de resolucion moderada.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para imagenes de tamano tipico.
- Opciones de despliegue: el codigo oficial es PyTorch puro (repositorio c-yn/ConvIR); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de imagen). El despliegue tipico es un script de inferencia con `torch` y `safetensors`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos a decenas de milisegundos por imagen en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvIR-S dense-haze (este) | 5,53 M | imagen RGB de resolucion arbitraria | 17,45 dB PSNR / 0,648 SSIM en Dense-Haze | MIT | Hugging Face (espejo) y GitHub oficial |
| ConvIR-S nh-haze | 5,53 M | imagen RGB de resolucion arbitraria | 20,65 dB PSNR / 0,806 SSIM en NH-Haze | MIT | Hugging Face (espejo) |
| ConvIR-S i-haze | 5,53 M | imagen RGB de resolucion arbitraria | 21,95 dB PSNR / 0,888 SSIM en I-Haze | MIT | Hugging Face (espejo) |
| ConvIR-S reside-its | 5,53 M | imagen RGB de resolucion arbitraria | 41,53 dB PSNR / 0,996 SSIM en SOTS indoor | MIT | Hugging Face (espejo) |

No se dispone de datos de modelos comparables de otros autores (por ejemplo, variantes transformer de deshazing) en la informacion proporcionada; los unicos comparables documentados son los demas checkpoints de la misma familia ConvIR-S.

## Limitaciones y advertencias

- Generalizacion limitada: Dense-Haze contiene solo 55 pares de una unica configuracion de maquina de niebla, por lo que el modelo puede rendir peor ante otros tipos de niebla (natural, nocturna, de humo o de diferentes densidades).
- PSNR bajo en terminos absolutos (17,45 dB): la tarea de niebla densa es extrema y la calidad de salida puede ser insuficiente para aplicaciones que exijan fidelidad fotografica.
- Riesgo de artefactos y alucinacion visual: al ser un modelo de restauracion, puede inventar texturas o colores en regiones totalmente ocultas por la niebla.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con un dataset muy pequeno y de una sola configuracion, puede presentar sesgo hacia las condiciones de captura de Dense-Haze.
- Limitaciones de contexto o idioma: no aplica procesamiento de lenguaje; el modelo solo acepta imagenes RGB.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion; conviene conservar el aviso de copyright original.
- Caveat para produccion: es un espejo no oficial; los pesos son bit-exactos respecto al original, pero el mantenimiento y las actualizaciones dependen del autor del espejo. Requiere clonar el repositorio oficial para obtener el codigo del modelo.
- Requiere padding reflectante a multiplos de 32 en los lados y recorte posterior de la salida a resolucion completa.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/convir-s-dense-haze
- Repositorio oficial de codigo: https://github.com/c-yn/ConvIR
- Paper (IEEE TPAMI 2024): https://ieeexplore.ieee.org/abstract/document/10571568
- Dataset Dense-Haze (espejo): https://huggingface.co/datasets/dronefreak/NTIRE-Haze
- Espejo ConvIR-S RESIDE-ITS: https://huggingface.co/dronefreak/convir-s-reside-its
- Espejo ConvIR-S CSD: https://huggingface.co/dronefreak/convir-s-csd
- Espejo ConvIR-S NH-Haze: https://huggingface.co/dronefreak/convir-s-nh-haze
- Espejo ConvIR-S I-Haze: https://huggingface.co/dronefreak/convir-s-i-haze
- Libreria SSIM usada en evaluacion: https://github.com/VainF/pytorch-msssim
