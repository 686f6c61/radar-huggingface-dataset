# fastforks/isnet

## Resumen

IS-Net es una red neuronal para segmentación dicotómica de imágenes (DIS, por sus siglas en inglés), publicada originalmente por Qin et al. en ECCV 2022. El repositorio `fastforks/isnet` no contiene pesos propios: actúa como model card de referencia que descarga los pesos de los autores y los valida mediante SHA-256. La arquitectura es un encoder-decoder tipo U²-Net, compuesto por bloques residuales U (RSU) apilados, que opera a resoluciones de hasta 1024 x 1024 mediante un stem con stride, y que se entrena con supervisión intermedia en múltiples etapas del decoder.

El modelo resuelve la tarea de matting y eliminación de fondo: dada una imagen RGB, produce un canal alfa `[H, W]` en el rango [0, 1] donde 1 indica primer plano. Se distribuyen dos variantes: `isnet`, el modelo académico entrenado sobre DIS5K V1.0 (DIS-TR), e `isnet-general-use`, la versión optimizada para uso general que emplea rembg. Ambas comparten red y configuración, y la documentación las reporta con idéntico rendimiento y consumo.

La relevancia actual del repositorio reside en su empaquetado para el ecosistema `fastforks`, con backends `portable` y `kernels` que aceleran la inferencia (hasta 3,2x frente al código original) y reducen el pico de memoria (512 MiB frente a 993 MiB en 1080x1920). La licencia Apache-2.0 permite uso comercial, y el modelo acepta entradas de cualquier resolución H x W mayor o igual a 32, con padding a múltiplo de 32.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U²-Net-style encoder-decoder de bloques residuales U (RSU) con supervisión intermedia |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | fp16 (por defecto en GPU), fp32; no se documentan cuantizaciones de enteros |
| Idiomas soportados | no aplica (procesa imágenes, sin capacidad lingüística) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | `.pth` (PyTorch); descarga desde enlaces de los autores, no alojados en el repo |
| Tarea | Matting / eliminación de fondo / segmentación dicotómica |
| Entrada | Una imagen RGB; resolución mínima 32x32, padding a múltiplo de 32 |
| Salida | Matriz alfa `[H, W]` float32 en [0, 1] a la resolución de entrada |
| Backends | `portable`, `kernels` |
| Variantes | `isnet@1`, `isnet-general-use@1` |
| Dataset de entrenamiento | DIS5K V1.0 (DIS-TR) para `isnet`; no especificado para `isnet-general-use` |
| Librería | `fastforks` |

## Arquitectura y entrenamiento

IS-Net sigue el diseño U²-Net: un encoder-decoder completamente convolucional formado por bloques residuales U (RSU) que combinan convoluciones dilatadas con conexiones residuales para capturar contexto multiescala sin perder resolución espacial. La red procesa la imagen a través de un stem con stride que reduce la resolución antes de los bloques principales, y aplica supervisión intermedia: cada etapa del decoder genera una predicción de máscara que contribuye a la función de pérdida, lo que estabiliza el entrenamiento y mejora la delimitación de bordes finos. El modelo opera a 1024 x 1024 en su configuración de referencia.

El entrenamiento de `isnet` se realizó sobre DIS5K V1.0 (partición DIS-TR), un conjunto diseñado específicamente para segmentación dicotómica con anotaciones de alta calidad en objetos salientes. La model card no detalla el número de tokens ni la composición exacta del dataset, ni confirma el uso de RLHF o DPO (técnicas no aplicables a un modelo de segmentación). La variante `isnet-general-use` se describe como "optimizada para uso general", sin que se nombre el conjunto de entrenamiento. El repositorio verifica la paridad numérica con el código original: en CPU y float32 la diferencia máxima absoluta es menor o igual a 0,002; en GPU y float16 la diferencia media es menor o igual a 0,02 y el p99 menor o igual a 0,25.

## Capacidades

- Segmentación dicotómica de imágenes: genera una máscara alfa binaria suave que separa primer plano de fondo.
- Matting de alta resolución: probado hasta 3000x4000 píxeles con 0,9 GiB de pico asignado en una RTX 5060 Ti de 16 GB.
- Eliminación de fondo: la salida alfa puede aplicarse directamente como canal de transparencia.
- Procesamiento de imágenes de cualquier resolución H x W mayor o igual a 32, con padding automático a múltiplo de 32.
- Ejecución en dos backends (`portable` y `kernels`) con paridad numérica verificada frente al código original.
- Compatibilidad con `torch.compile` (13,1 ms en 1080x1920) y TensorRT en fp16 (6,7 ms en la misma resolución).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Eliminación de fondo en producción fotográfica: el modelo genera un alfa a la resolución de entrada, lo que permite recortar sujetos en imágenes de hasta 3000x4000 píxeles con un pico de memoria inferior a 1 GiB, adecuado para pipelines por lotes en GPUs de consumo.
- Generación de máscaras para edición de vídeo: con 12,1 ms por fotograma a 1080x1920 en el backend `kernels`, el modelo puede procesar secuencias a más de 80 fps en una RTX 5060 Ti, suficiente para postproducción en tiempo real.
- Preprocesado para modelos generativos: la máscara alfa sirve como entrada para inpainting, sustitución de fondos o composición en herramientas de diseño gráfico automatizado.
- Segmentación de productos en catálogos de comercio electrónico: la salida alfa a resolución completa permite extraer productos sobre fondos neutros sin pérdida de detalle en bordes (pelo, transparencias, tejidos).
- Automatización de flujos de diseño gráfico: integración en scripts que recortan sujetos de imágenes de entrada y los recomponen sobre plantillas, aprovechando la licencia Apache-2.0 para uso comercial.
- Procesamiento en el borde con GPUs de consumo: el backend `portable` carga en 0,23 s y ejecuta la primera llamada en 0,34 s, lo que facilita su despliegue en estaciones de trabajo con RTX 4090 o RTX 5060 Ti sin infraestructura de servidor.
- Investigación en segmentación dicotómica: la variante `isnet` reproduce el modelo académico de DIS5K con paridad numérica verificada, útil como línea base en experimentos de matting.

## Benchmarks y rendimiento

Rendimiento en matting sintético a 1080x1920 (RTX 5060 Ti 16 GB, sm_120):

| Modelo | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico original (MiB) | Memoria pico portable (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|---|---|
| `isnet` | 38,5 | 21,0 | 12,1 | 3,2x | 993 / 1042 | 512 / 562 | 487 / 522 |

Precisión en DIS5K validation (DIS-VD, 235 imágenes, MAE / max F-beta con beta² = 0,3):

| Variante | Original fp32 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|
| `isnet-general-use` | 0,0157 / 0,9624 | 0,0157 / 0,9624 | 0,0157 / 0,9624 | 0,0157 / 0,9624 |
| `isnet` | 0,0768 / 0,7820 | 0,0768 / 0,7821 | 0,0768 / 0,7820 | 0,0768 / 0,7821 |

Aceleración con compilación (1080x1920):

| Modelo | Portable (ms) | torch.compile (ms) | TensorRT fp16 (ms) | Kernels (ms) | Compilación en frío (s) | Construcción ONNX + engine (s) |
|---|---|---|---|---|---|---|
| `isnet` | 21,0 | 13,1 | 6,70 | 12,1 | 33,8 | 34,4 |
| `isnet-general-use` | 21,0 | 13,1 | 6,66 | 12,1 | 33,9 | 32,3 |

Tiempos de arranque y primera llamada:

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `isnet` | 1,58 | 0,23 | 1,54 | 0,41 | 0,34 | 0,12 |
| `isnet-general-use` | 1,58 | 0,24 | 1,32 | 0,41 | 0,29 | 0,09 |

## Requisitos de hardware

- VRAM estimada: 512 MiB asignados y 562 MiB reservados en 1080x1920 con el backend `portable`; 487 / 522 MiB con `kernels`. En 3000x4000 el pico asignado es de 0,9 GiB y 1,0 GiB reservado.
- GPU recomendadas: RTX 5060 Ti 16 GB (hardware de referencia de los benchmarks); cualquier GPU con al menos 2 GB de VRAM libre puede ejecutar el modelo en resoluciones habituales.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o RTX 5060 Ti, con margen amplio incluso en resoluciones 4K.
- Opciones de despliegue: librería `fastforks` con backends `portable` y `kernels`; exportación a ONNX y TensorRT documentada; `torch.compile` disponible.
- Latencia: 12,1 ms (kernels), 13,1 ms (torch.compile), 21,0 ms (portable) y 6,7 ms (TensorRT fp16) a 1080x1920. Throughput aproximado de 82 fps con `kernels` y 149 fps con TensorRT en esa resolución.
- Coste de preparación: la compilación en frío de `torch.compile` tarda 33,8 s y la construcción de ONNX + engine de TensorRT 34,4 s, por lo que conviene amortizarlas en cargas de trabajo por lotes.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución de entrada | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| `fastforks/isnet` | no disponible | H x W mayor o igual a 32, padding a múltiplo de 32 | no aplica | Apache-2.0 | Hugging Face (model card), pesos en enlaces de los autores | MAE 0,0157 / F-beta 0,9624 en DIS-VD (`isnet-general-use`) |
| `isnet-general-use` (rembg) | no disponible | misma red que `isnet` | no aplica | Apache-2.0 | rembg, enlaces de los autores | idéntico a `isnet-general-use` de este repo |
| BiRefNet | no disponible | no disponible | no aplica | no disponible | Hugging Face | protocolo de evaluación de referencia citado en la model card, sin cifras comparativas publicadas aquí |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada; la comparativa se limita a las variantes documentadas y a la referencia metodológica a BiRefNet.

## Limitaciones y advertencias

- El repositorio no aloja pesos: la descarga depende de enlaces de Google Drive de los autores, lo que puede afectar a la reproducibilidad y a la disponibilidad a largo plazo.
- La variante `isnet` (académica) obtiene un MAE de 0,0768 en DIS-VD, notablemente peor que `isnet-general-use` (0,0157); no debe usarse como modelo de producción para eliminación de fondo general.
- El modelo está entrenado para objetos salientes y segmentación dicotómica; puede fallar en escenas con múltiples sujetos, objetos poco contrastados o fondos complejos.
- No se documentan sesgos demográficos ni de otro tipo, pero al ser un modelo visual entrenado sobre DIS5K, su comportamiento en dominios alejados del dataset (imágenes médicas, satelitales, microscopía) no está validado.
- La licencia del dataset DIS5K tiene sus propios términos de uso (`DIS5K-Dataset-Terms-of-Use.pdf`), independientes de la licencia Apache-2.0 del código y los pesos; deben revisarse antes de reentrenar o distribuir derivados.
- La model card advierte de que el paquete original es de uso de investigación y que deben comprobarse las cadenas de licencia antes de cualquier otro uso.
- En GPU con float16, la paridad con el código original tolera un error medio absoluto de hasta 0,02 y un p99 de 0,25 en el alfa, lo que puede ser relevante en aplicaciones que requieran precisión subpíxel en los bordes.
- No dispone de capacidades de texto, razonamiento ni agentes; cualquier uso en pipelines multimodales requiere un modelo adicional para las partes lingüísticas.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/isnet
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de IS-Net (DIS): https://github.com/xuebinqin/DIS
- Commit fijado del código original: https://github.com/xuebinqin/DIS/tree/b6764e20381f
- Licencia del código original: https://github.com/xuebinqin/DIS/blob/b6764e20381f6f42a70f83fa3324181529ed1403/LICENSE.md
- README del código original: https://github.com/xuebinqin/DIS/blob/b6764e20381f6f42a70f83fa3324181529ed1403/README.md
- Documentación de benchmarks de fastforks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Pesos `isnet.pth`: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1klUkUnQFAxPdFu9XE3Vhnn-e72CVz6oM
- Pesos `isnet-general-use.pth`: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1XHIzgTzY5BQHw140EDIgwIb53K659ENH
