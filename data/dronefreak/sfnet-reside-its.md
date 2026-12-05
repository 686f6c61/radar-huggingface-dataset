# dronefreak/sfnet-reside-its

## Resumen

SFNet (selective frequency network) es una red convolucional para restauracion de imagenes, en concreto para la eliminacion de niebla (dehazing) en una sola imagen. Este repositorio, `dronefreak/sfnet-reside-its`, es un espejo no oficial de los pesos oficiales del autor original (c-yn/SFNet), publicados junto al paper "Selective Frequency Network for Image Restoration" (ICLR 2023). El checkpoint ha sido entrenado sobre el subconjunto ITS de RESIDE-Standard (13.990 pares imagen con niebla / imagen limpia de 1.399 escenas interiores).

El modelo resuelve el problema de recuperar una imagen limpia a partir de una entrada con niebla sintetica, devolviendo la salida a resolucion completa tras procesar tres escalas (1/4, 1/2 y completa). Con 13,27 millones de parametros es un modelo compacto, pensado para despliegue en produccion con requisitos de VRAM muy bajos, no para generacion de texto ni tareas multimodales.

Es relevante como referencia reproducible: el espejo anade una copia `model.safetensors` bit a bit identica a los pesos originales, un `config.json` con procedencia y una evaluacion independiente que reproduce los numeros publicados (41,24 dB PSNR y 0,996 SSIM en SOTS indoor). La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SFNet (U-Net convolucional a tres escalas basada en MIMO-UNet) |
| Parametros totales | 13.274.473 (13,27 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors y en el `.pkl` original) |
| Idiomas soportados | no aplica (procesa imagenes) |
| Licencia | MIT |
| Formato de pesos | `model.safetensors` (bit a bit) y `SOTS_Indoor.pkl` (checkpoint original con estado del optimizador) |

## Arquitectura y entrenamiento

SFNet es una U-Net convolucional de tres escalas construida sobre MIMO-UNet. La red produce tres salidas, a 1/4, 1/2 y resolucion completa; la ultima es el resultado final. Su modulo de frecuencia selectiva dinamica multirrama separa las caracteristicas en componentes de baja y alta frecuencia mediante filtros paso bajo aprendidos y dependientes de la entrada (3x3 y 5x5), y repondera las partes con atencion por canal. Un modulo de desacoplamiento y modulacion amplia el campo receptivo con pooling promedio global y por ventanas.

El entrenamiento se realizo sobre el subconjunto ITS de RESIDE-Standard: 13.990 pares de imagenes con niebla y limpias, generadas a partir de 1.399 escenas interiores. La model card no detalla el numero de tokens ni la composicion completa del dataset, ni menciona fases de RLHF o DPO (no aplicables a una tarea de restauracion de imagen). La evaluacion oficial aplica padding reflectante en los lados derecho e inferior hasta un multiplo de 8, recorta la salida a resolucion completa y calcula PSNR con scikit-image sobre la salida recortada y SSIM con pytorch-msssim sobre imagenes reducidas por average pooling con factor `round(min(H, W) / 256)`.

## Capacidades

- Eliminacion de niebla en una sola imagen (single image dehazing) sobre entradas de interior con niebla sintetica.
- Restauracion de imagen a resolucion completa con salidas intermedias a 1/4 y 1/2 de escala.
- Procesamiento de imagenes de cualquier tamano que sea multiplo de 8 en ambos lados (con padding reflectante si es necesario).
- Inferencia determinista en CPU o GPU con PyTorch (no requiere GPU para una sola imagen).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues, de texto, vision general, audio ni modo thinking.
- No es un modelo de agentes; es un modelo de vision por imagen a imagen.

## Casos de uso

- Deshazing en pipelines de vision por computador: preprocesar imagenes de camaras de trafico o vigilancia antes de pasarlas a un detector de objetos, reduciendo la perdida de rendimiento en dias con niebla.
- Restauracion de fotografia de interior: limpiar imagenes con niebla sintetica o atmosferica en escenas interiores para fotografia o documentacion.
- Preprocesado para modelos de segmentacion semantica: aplicar SFNet como etapa previa en datasets de conduccion autonoma o drones, donde la niebla degrada las mascaras.
- Investigacion academica en restauracion de imagen: usar el checkpoint como baseline reproducible (PSNR 41,24 dB en SOTS indoor) para comparar con nuevas arquitecturas de dehazing.
- Prototipado rapido en local: al tener 13,27 M de parametros, se puede ejecutar en una CPU o en una GPU de consumo para validar la viabilidad de un pipeline de dehazing antes de invertir en modelos mayores.
- Generacion de pares de datos aumentados: aplicar el modelo a imagenes limpias con niebla sintetica para crear conjuntos de entrenamiento de otros modelos de restauracion.
- Integracion en herramientas de edicion de imagen por lotes: procesar carpetas de imagenes con un script de PyTorch y guardar las salidas, dado el bajo coste computacional.

## Benchmarks y rendimiento

| Modelo | Entrenado en | Conjunto de prueba | PSNR (dB) | SSIM |
|---|---|---|---|---|
| SFNet (este espejo) | RESIDE-ITS | SOTS indoor (500 pares) | 41,24 | 0,996 |
| SFNet (README oficial) | RESIDE-ITS | SOTS indoor (500 pares) | 41,24 | 0,996 |
| ConvIR-S | RESIDE-ITS | SOTS indoor | 41,53 | 0,996 |
| ConvIR-S | CSD | CSD test (desnowing) | 38,43 | 0,988 |
| ConvIR-S | Dense-Haze | Dense-Haze | 17,45 | 0,648 |
| ConvIR-S | NH-Haze | NH-Haze | 20,65 | 0,806 |

Los datos de ConvIR-S provienen de la tabla de espejos del mismo autor y corresponden a tareas y conjuntos de prueba distintos; solo la fila de RESIDE-ITS / SOTS indoor es directamente comparable con SFNet.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB para una imagen de 620x460 en precision FP32; el modelo tiene 13,27 M de parametros (unos 53 MB en FP32).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100 o H100 sin problema, aunque no necesita ninguna de las grandes.
- Cabe en GPU de consumo: si, en cualquier GPU moderna (incluso integradas con suficiente memoria compartida) y en CPU.
- Opciones de despliegue: PyTorch con el codigo oficial de `c-yn/SFNet`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser una CNN de 13 M de parametros, la inferencia por imagen es del orden de decenas de milisegundos en GPU y de segundos en CPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | PSNR en SOTS indoor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SFNet (este repositorio) | 13,27 M | Imagen de cualquier tamano (multiplo de 8) | 41,24 dB | MIT | Hugging Face (espejo) y GitHub oficial |
| ConvIR-S (RESIDE-ITS) | 5,53 M | Imagen de cualquier tamano | 41,53 dB | no disponible en la informacion | Hugging Face (espejo del mismo autor) |
| MIMO-UNet | no disponible en la informacion | Imagen | no disponible en la informacion | no disponible en la informacion | GitHub oficial |
| Modelos de dehazing de RESIDE-ITS en general | variable | Imagen | variable | variable | Hugging Face |

La comparacion directa solo es posible con ConvIR-S entrenado en RESIDE-ITS, que obtiene 41,53 dB frente a los 41,24 dB de SFNet con menos de la mitad de parametros. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con datos sinteticos (RESIDE-ITS): los modelos entrenados con datos sinteticos pueden no transferir bien a fotografias reales con niebla, como advierte la propia model card.
- Especifico de interiores: el subconjunto ITS cubre escenas interiores; el rendimiento en exteriores o en niebla densa real no esta garantizado.
- Requiere que los lados de la imagen sean multiplos de 8; hay que aplicar padding reflectante y recortar la salida.
- La red de evaluacion (`build_net(['test', 'Indoor'])`) fija el tamano de kernel del pooling por ventanas a partir de la primera imagen que ve; para imagenes de tamanos distintos hay que construir una red nueva por tamano.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero la red puede inventar texturas o colores en zonas con niebla muy densa donde la informacion es ambigua.
- Sesgos conocidos: no documentados en la informacion proporcionada; al entrenarse con un dataset sintetico, puede heredar los sesgos de las escenas interiores de RESIDE.
- Licencia MIT: permite uso comercial, pero el espejo no es oficial y no hay garantia de soporte por parte del autor original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un espejo reciente sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/sfnet-reside-its
- Codigo oficial: https://github.com/c-yn/SFNet
- Paper (ICLR 2023): https://openreview.net/forum?id=tyZ1ChGZIKO
- Dataset RESIDE-ITS (espejo): https://huggingface.co/datasets/dronefreak/RESIDE-ITS
- Espejo ConvIR-S en RESIDE-ITS: https://huggingface.co/dronefreak/convir-s-reside-its
- Espejo ConvIR-S en CSD: https://huggingface.co/dronefreak/convir-s-csd
- Espejo ConvIR-S en Dense-Haze: https://huggingface.co/dronefreak/convir-s-dense-haze
- Espejo ConvIR-S en NH-Haze: https://huggingface.co/dronefreak/convir-s-nh-haze
- Espejo ConvIR-S en I-Haze: https://huggingface.co/dronefreak/convir-s-i-haze
- pytorch-msssim: https://github.com/VainF/pytorch-msssim
