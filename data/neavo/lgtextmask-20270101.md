# neavo/LGTextMask-20270101

## Resumen

LGTextMask-20270101 es un modelo de segmentacion de texto a nivel de pixel desarrollado por neavo para el proyecto LinguaGacha. Con 7,744 millones de parametros (29,52 MB en ONNX FP32), recibe un recorte RGB junto con una mascara binaria de seleccion y devuelve, en una sola pasada, tres mapas de probabilidad independientes (erase, core y stroke) mas la orientacion del bloque de texto.

Su relevancia radica en que cubre un nicho muy concreto: la localizacion y limpieza de texto en manga, webtoons, comics occidentales, ilustraciones CG e interfaces de juegos. Se apoya en un encoder MobileNetV4-Conv-Medium con agregacion de contexto LightPPM y un decoder alineado a 8, lo que permite ejecutar inferencia en CPU sin PyTorch mediante ONNX Runtime.

No es un modelo de lenguaje, sino un modelo de vision multisalida (image-segmentation) entrenado para idiomas zh, ja, en, ko, fr y ru, lo que lo hace util en pipelines de traduccion automatica de contenido visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV4-Conv-Medium encoder + LightPPM + UpFuse8 decoder + DualHeadUp1 + rama de contexto de trazo 1/4 7x7 + cabeza de orientacion independiente |
| Parametros totales | 7.744M (7.813.790 elementos de tensor en model.safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada dinamica multiple de 32) |
| Tipos de cuantizacion | no disponible (artefactos publicados en FP32; ONNX FP32) |
| Idiomas soportados | zh, ja, en, ko, fr, ru |
| Licencia | no disponible |
| Formato de pesos | safetensors, config.json y ONNX dinamico FP32 (opset 17) |

## Arquitectura y entrenamiento

El modelo es una red convolucional de segmentacion con multi-cabeza. El encoder es MobileNetV4-Conv-Medium (variante in12k_ft_in1k) y se complementa con un modulo LightPPM para agregacion de contexto, un decoder UpFuse8 alineado a 8, un DualHeadUp1 con un unico upsample y una rama auxiliar de contexto de trazo a escala 1/4 con kernels 7x7. La cabeza de orientacion esta separada del flujo principal. La entrada es float32 [1, 4, altura, anchura] (RGB normalizado en [0, 1] mas prompt binario), con padding reflect-pad en RGB y zero-pad en el prompt hasta multiplos de 32. Las salidas son mask float32 [1, 3, H, W] (erase, core, stroke con Sigmoid independiente) y orient float32 [1, 3] (is_vertical, sin_theta, cos_theta).

El entrenamiento se realizo en dos fases: supervisado mas destilacion en dominio real, con EMA y SWA, seguido de un refinamiento contrastivo de contexto de trazo con backbone congelado (1.825 parametros entrenables sobre pares de mismo glifo limpio/texturizado/trazo visible y replay de interfaces claras). El grafo ONNX plegado con BatchNorm tiene 240 nodos, 0 operaciones BN y un tamano de 29,52 MB, y coincide con PyTorch dentro de 8,31e-6 en todas las formas dinamicas probadas.

## Capacidades

- Segmentacion de texto a nivel de pixel con tres mapas independientes: erase (texto completo con sombra, halo y ruby), core (relleno puro del glifo) y stroke (contorno primario visible).
- Extraccion de estilo de doble color, pensada para conservar el aspecto del texto original al traducirlo.
- Estimacion de orientacion de bloque via is_vertical, sin_theta y cos_theta (vector unitario con atan2 clockwise positivo, entrenado sobre +/-45 grados).
- Entrada dinamica con stride 32, apta para recortes de tamanos variables.
- Inferencia en CPU con ONNX Runtime sin dependencia de PyTorch.
- Cobertura multilingue declarada en zh, ja, en, ko, fr y ru.
- Casos especificos de dominio: manga, webtoon, comic occidental, ilustracion CG e interfaz de juego.
- No soporta tool calling, agentes, generacion de texto ni otras capacidades de LM (es un modelo de vision).

## Casos de uso

- Limpieza de texto en paginas de manga traducidas: el mapa erase permite reconstruir el fondo eliminando glifos con sombra y ruby, manteniendo intactas las lineas de trama.
- Preservacion de estilo tipografico: los mapas core y stroke permiten muestrear los colores originales y reaplicarlos al texto traducido, util en localizacion de comics.
- Deteccion de texto en webtoons: la entrada dinamica con stride 32 se adapta a tiras verticales largas sin redimensionar, evitando perdida de legibilidad en glifos pequenos.
- Procesado de interfaces de juego: el modelo esta entrenado sobre game UI y reporta un p90 de Delta E de 10,96 en FX UI, lo que permite sustituir cadenas de texto sin alterar paneles ni iconos.
- Pipeline de traduccion automatica visual: la orientacion detectada (is_vertical, angulo) envasa el OCR con direccion de lectura correcta en japones y chino, reduciendo errores de orden de lectura.
- Limpieza previa a OCR: el mapa erase puede servir como mascara de exclusión para evitar que lectores OCR capturen sombras y halos como caracteres falsos.
- Analisis de densidad textual: el mapa core permite estimar area ocupada por texto por region para priorizar paginas o secciones en un flujo de localizacion.

## Benchmarks y rendimiento

Datos publicados en la model card sobre el benchmark congelado de 180 muestras con verdad de referencia exacta:

| Metrica | Valor |
|---|---|
| IoU erase | 0,7768 |
| IoU core | 0,8389 |
| IoU stroke | 0,7489 |
| Delta E CIELAB global | 1,01 |
| Delta E CIELAB p90 en FX UI | 10,96 |
| Recall de trazo visible | 95,65% (154/161) |
| Tasa de falsos positivos | 1,74% (3/172) |
| Precision de orientacion | 100% |
| MAE de angulo | 0,72 grados |
| Diferencia ONNX vs PyTorch | 8,31e-6 |

No se han publicado comparaciones con modelos alternativos en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica estrictamente; el modelo pesa 29,52 MB en ONNX FP32 y 29,87 MB en safetensors, por lo que cabe en memoria de CPU sin GPU dedicada.
- GPU recomendadas: cualquier GPU moderna es sobrada; para cargas en lote organizadas se puede usar ONNX Runtime con CUDAExecutionProvider o TensorRT, aunque no hay datos publicados de latencia.
- Compatibilidad con GPU consumer: cabe en cualquier GPU consumer y en CPU. Incluso en CPU de un solo hilo el coste de 240 nodos convulcionales es bajo.
- Opciones de despliegue: ONNX Runtime (recomendado, incluye sesion optimizada con 4 hilos intra-op), PyTorch/timm para reentrenamiento o fine-tuning, conversiones a otros runtimes (TensorRT, OpenVINO) no documentadas.
- Latencia y throughput: no disponibles; la model card no proporciona tiempos de inferencia por tamano de imagen.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. La model card no cita modelos alternativos ni benchmarks cruzados con otros segmentadores de texto (por ejemplo, familias tipo TextBPN o Kraken) que permitan una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LGTextMask-20270101 | 7,744M | imagen dinamica, stride 32 | IoU erase 0,7768 / core 0,8389 / stroke 0,7489 | no disponible | Hugging Face (neavo/LGTextMask-20270101) |
| Alternativa comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; entrenada sobre manga, webtoon, comic occidental, ilustracion CG e interfaz de juego, por lo que el dominio de aplicacion es especifico y puede degradarse fuera de esas categorias.
- Riesgo de alucinacion: en segmentacion se traduce en falsos positivos de trazo o de mascara en texturas complejas (la propia metrica reporta un 1,74% de FPR, no cero). En fondos con mucho detalle puede confundir trama con texto.
- Limitaciones de contexto: se procesa por recortes RGB con prompt; no es un modelo global y requiere alinear los bordes del texto entre recortes adyacentes para no perder continuidad.
- Orientacion restringida: el angulo se entrena sobre +/-45 grados, por lo que textos girados mas alla de ese rango pueden producir predicciones incorrectas.
- Idioma: cobertura declarada de zh, ja, en, ko, fr y ru; no hay garantia para otros alfabetos (arabe, devanagari, cirilico no ruso, etc.).
- Licencia no publicada: la model card no especifica licencia, de modo que el uso comercial debe confirmarse con el autor antes de integrar en produccion.
- Umbrales de postproceso: la model card recomienda umbrales concretos (erase 0,42; core high 0,72 / main 0,55 / low 0,35; stroke high 0,72 / main 0,55, area minima y Delta E >= 24,0). Omitirlos altera drasticamente el resultado.
- Preprocesado obligatorio: padding reflect en RGB hasta multiplos de 32 y zero-pad en el prompt; no cumplirlo produce errores de forma.

## Enlaces

- Hugging Face: https://huggingface.co/neavo/LGTextMask-20270101
- Repositorio LinguaGacha: https://github.com/neavo/LinguaGacha
- Perfil del autor: https://huggingface.co/neavo
- Artefacto ONNX: https://huggingface.co/neavo/LGTextMask-20270101/tree/main/onnx
