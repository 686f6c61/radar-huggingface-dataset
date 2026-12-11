# Nasochec/YOLO-1D_ECRv1

## Resumen

YOLO-1D_ECRv1 es un checkpoint preentrenado del detector unidimensional YOLO-1D, desarrollado por Nasochec para la deteccion de elementos constructivos de via ferroviaria en defectogramas multicanales de corrientes inducidas (eddy current testing). El modelo recibe una senal cruda de 15 canales en formato `int16`, con una muestra por milimetro de via (aproximadamente 50 000 muestras por registro), y devuelve los objetos detectados como intervalos `[begin, end]` con una clase y una puntuacion de confianza. Resuelve un problema de inspeccion no destructiva ferroviaria: localizar automaticamente soldaduras, juntas, contadores de ejes, travesias y otros elementos de via a partir de senales electromagneticas.

Tecnicamente es un detector tipo YOLO adaptado a senales 1-D, con backbone DarkNet 1-D compuesto por bloques CSP, SPP y atencion PSA, cuello FPN y cabeza anchor-free con Distribution Focal Loss de 16 bins. La variante publicada es la `large`, con 14,5 millones de parametros (111 MB), entrenada durante 50 epocas sobre el dataset publico ECRv1 (2953 fragmentos de 89 pasajes de inspeccion, 11 646 elementos anotados). El checkpoint seleccionado corresponde a la epoca 48 y usa los pesos EMA para inferencia.

Su relevancia actual radica en que aplica la filosofia de deteccion de objetos de una etapa a senales de inspeccion industrial, con un pipeline de preprocesado integrado (estandarizacion de referencia, sustitucion de canales muertos, supresion de interferencias mediante FastICA, alineamiento de baja frecuencia y normalizacion por umbral). La licencia Apache 2.0 y la publicacion del dataset y del codigo fuente facilitan su reproduccion y su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO-1D `large`: backbone DarkNet 1-D con bloques CSP, SPP y atencion PSA; cuello FPN; cabeza anchor-free con Distribution Focal Loss (16 bins) |
| Parametros totales | 14,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de inferencia de 49 152 muestras, equivalente a 49,152 m de via) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de senales, no linguistico; la model card declara `en` como idioma de documentacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`best.pt`, diccionario `torch.save` con claves `model`, `ema`, `epoch`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura YOLO adaptada al dominio 1-D. El backbone es de estilo DarkNet con bloques CSP, modulo SPP y atencion PSA, con strides de cabeza de 32, 128 y 256 sobre la senal de entrada. El cuello es una FPN y la cabeza es anchor-free con Distribution Focal Loss de 16 bins. La entrada tiene 30 canales y 49 152 muestras: los 15 canales crudos del sensor mas 15 canales "limpios" generados por la etapa de preprocesado, que incluye estandarizacion de referencia, deteccion y sustitucion de canales muertos, supresion de interferencias con FastICA, alineamiento de baja frecuencia por Fourier, normalizacion por umbral, padding a 50 000 muestras y redimensionado a 49 152.

El entrenamiento se realizo sobre el split fijo publicado con ECRv1 (56 pasajes y 8256 objetos en train, 25 pasajes y 2183 objetos en val, 16 pasajes y 1207 objetos en test), con optimizador SGD (momentum 0,937, weight decay 3,9e-4, learning rate de 0,01 a 1e-4, 3 epocas de warm-up), batch de 50, precision mixta, 50 epocas y semilla 0. Se aplicaron aumentaciones con probabilidad 0,5 por muestra: redimensionado y recorte aleatorios, ruido de espectro de fase, jitter, inversion de amplitud, escalado de canales, enmascarado de canales, enmascarado temporal, mosaic, mix-up, interferencia sinusoidal y interferencia de onda cuadrada. La seleccion del checkpoint se hizo por mejor mAP@0.5:0.95 en validacion, con EMA de decay 0,9999 y tau 2000. El post-procesado aplica NMS 1-D con IoU 0,65 y reescala las cajas a la rejilla original de muestras, con supresion opcional de detecciones de contador de ejes y travesia anidadas dentro de una travesia.

## Capacidades

- Deteccion de objetos en senales 1-D de corrientes inducidas, devolviendo intervalos `[begin, end]` con clase y confianza.
- Clasificacion en 6 clases de elementos constructivos de via: soldadura flash-butt, soldadura aluminotermica, junta atornillada (rail end), contador de ejes, travesia y soldadura de arco manual.
- Procesamiento de registros multicanales de 15 canales con una muestra por milimetro de via.
- Preprocesado integrado en la transformacion del modelo: estandarizacion de referencia, sustitucion de canales muertos, supresion de interferencias con FastICA y normalizacion.
- Robustez frente a interferencias: se ha evaluado con interferencia sintetica de onda cuadrada anadida al conjunto de test.
- Post-procesado configurable de objetos anidados para reducir falsos positivos entre clases relacionadas.
- Capacidades linguisticas, de codigo, matematicas, vision, audio, tool calling o agentes: no disponibles (no es un modelo de lenguaje).

## Casos de uso

- Inspeccion automatica de via ferroviaria: el modelo recorre los defectogramas de corrientes inducidas de un pasaje de inspeccion y localiza soldaduras, juntas y travesias, sustituyendo la revision manual de senales de decenas de kilometros por un listado de intervalos con confianza.
- Mantenimiento predictivo de infraestructura: integrar las detecciones en un sistema de gestion de activos para correlacionar la posicion de soldaduras y juntas con incidencias registradas y priorizar inspecciones.
- Control de calidad de soldaduras: la clase `flashbutt` alcanza AP@50 de 0,985 y la clase `aluminothermic` 0,994, lo que permite usar el modelo como primer filtro para verificar la presencia y posicion de soldaduras en tramos recien instalados.
- Deteccion de contadores de ejes y travesias para senalizacion: util para inventariar equipos de via y cruces a partir de los registros de inspeccion, con la opcion de post-procesado de objetos anidados para evitar duplicados.
- Procesamiento por lotes de archivos historicos: con 14,5 M de parametros y 111 MB de pesos, el modelo puede ejecutarse sobre grandes volumenes de defectogramas archivados en una GPU de gama media para construir inventarios historicos.
- Investigacion en deteccion de objetos 1-D: el checkpoint y el codigo fuente permiten reproducir la ablacion de aumentaciones (configuracion A8) y servir de base para experimentos con otras senales industriales.
- Evaluacion de robustez frente a ruido electromagnetico: el archivo `noisy_test.json` y las aumentaciones de interferencia permiten estudiar el comportamiento del detector en condiciones de senal degradada.

## Benchmarks y rendimiento

Resultados en el split de test de ECRv1 (294 senales, 1206 objetos), con NMS plano, AP estilo COCO con umbrales de IoU 0,50:0,05:0,95 e interpolacion PR de 101 puntos:

| Clase | Objetos | AP@0.5:0.95 | AP@50 | Precision | Recall |
|---|---:|---:|---:|---:|---:|
| flashbutt | 481 | 0,858 | 0,985 | 0,947 | 0,958 |
| aluminothermic | 543 | 0,911 | 0,994 | 0,969 | 0,987 |
| rail end (junta atornillada) | 43 | 0,906 | 0,973 | 0,915 | 1,000 |
| axle counter | 58 | 0,603 | 0,977 | 0,964 | 0,931 |
| crossing | 39 | 0,852 | 0,924 | 0,655 | 0,923 |
| manual arc | 42 | 0,815 | 0,917 | 0,921 | 0,833 |
| **media macro** | 1206 | **0,824** | **0,962** | 0,895 | 0,939 |

La model card menciona tambien una evaluacion con post-procesado de objetos anidados (`metrics_pp.json`) y una prueba de robustez con interferencia sintetica de onda cuadrada (`noisy_test.json`), pero los valores numericos de esas evaluaciones no se incluyen en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 14,5 M de parametros y entrada de 30 canales x 49 152 muestras, el coste dominante es la activacion de la senal; una GPU con 4-8 GB de VRAM deberia ser suficiente para inferencia en precision completa, aunque este dato no esta confirmado en la model card.
- GPU recomendadas: no disponibles. Por tamano, el modelo es compatible con GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, y con GPUs de datacenter como A100 o H100 para procesamiento por lotes.
- Cabe en GPU de consumo: si, por el reducido numero de parametros (111 MB de pesos), aunque el requisito real depende de la longitud de la senal de entrada.
- Opciones de despliegue: PyTorch nativo (carga de `best.pt` con `args.yaml` para reconstruir la arquitectura). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de deteccion de objetos 1-D en defectogramas de corrientes inducidas en la documentacion proporcionada. La model card no incluye comparaciones con alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO-1D_ECRv1 | 14,5 M | ventana de 49 152 muestras | mAP@0.5:0.95 = 0,824 en test ECRv1 | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en defectogramas de corrientes inducidas de via ferroviaria con 15 canales y una muestra por milimetro; no es transferible directamente a otras senales o resoluciones sin reentrenamiento.
- La clase `axle counter` presenta un AP@0.5:0.95 de 0,603, notablemente inferior al resto, lo que indica dificultad para localizar con precision estos objetos aunque se detecten con recall alto.
- La clase `crossing` tiene una precision de 0,655, la mas baja del conjunto, con riesgo de falsos positivos que el post-procesado de objetos anidados trata de mitigar.
- El modelo se entreno con una unica semilla (seed 0) y una unica configuracion de aumentaciones (A8); no se documenta variabilidad entre semillas.
- El dataset declara pasajes anonimizados de 89 inspecciones; el rendimiento en vias con caracteristicas distintas a las del dataset (otro tipo de balasto, otra geometria o sensores diferentes) no esta caracterizado.
- La model card esta redactada en ingles y declara `en` como idioma; no hay soporte linguistico ni de otro tipo.
- Aunque la licencia es Apache 2.0, se debe conservar el archivo `NOTICE.txt` y la atribucion correspondiente en usos derivados.
- No se documentan sesgos especificos del dominio mas alla de la distribucion del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nasochec/YOLO-1D_ECRv1
- Dataset ECRv1: https://huggingface.co/datasets/Nasochec/ECRv1
- Codigo fuente: https://github.com/BystrovGladkov/YOLO1D
