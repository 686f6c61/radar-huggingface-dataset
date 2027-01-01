# neavo/LGTextMask-20270101-v2

## Resumen

LGTextMask-20270101-v2 es un modelo de segmentacion de texto a nivel de pixel desarrollado por neavo para el proyecto LinguaGacha. No es un modelo de lenguaje, sino una red convolucional ligera (7,7 millones de parametros) basada en un encoder MobileNetV4-Conv-Medium que, dada una recorte RGB y una mascara binaria de seleccion, produce en una sola pasada tres mapas de probabilidad independientes (erase, core y stroke) y la orientacion del bloque de texto.

Su relevancia practica reside en que resuelve un problema muy concreto del pipeline de traduccion automatica de manga, webtoon, comic occidental, ilustracion CG e interfaz de videojuegos: aislar de forma fiable el texto y su contorno para borrarlo y volver a renderizar la traduccion encima, extraer los colores de relleno y trazo, y estimar la inclinacion vertical u horizontal del rotulo.

El peso completo en FP32 ocupa 29,44 MB en ONNX dinamico (250 nodos, 17 operaciones), lo que permite inferencia en CPU sin GPU y despliegue multiplataforma con ONNX Runtime. El modelo se distribuye con licencia Apache 2.0 y cubre seis idiomas declarados (zh, ja, en, ko, fr, ru).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV4-Conv-Medium (encoder e250_r384_in12k_ft_in1k) + PromptPPM con conciencia de cavidad de prompt + decoder UpFuse8 k=3 (160→96→64→32) + DualHeadUp1 depthwise (48→16/24) + MultiScaleOrientHead x8/x32 |
| Parametros totales | 7.716M (7.785.879 elementos de tensor en model.safetensors) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada dinámica en alto y ancho, multiplos de 32) |
| Tipos de cuantizacion | FP32 en ONNX dinamico; cuantizaciones INT8/FP16 no documentadas |
| Idiomas soportados | zh, ja, en, ko, fr, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (636 tensores, FP32/INT64) y ONNX dinamico (opset 17) |

## Arquitectura y entrenamiento

La red es una CNN de segmentacion de una sola etapa. El encoder MobileNetV4-Conv-Medium extrae caracteristicas y las agrega mediante PromptPPM, un modulo de context pooling que tiene en cuenta la cavidad generada por la mascara de prompt. El decoder UpFuse8, alineado a 8 y con kernels de 3, reconstruye la resolucion junto con la rama dual DualHeadUp1, de convolucion depthwise, que produce las tres cabezas sigmoidales de segmentacion. La orientacion se calcula con una cabeza de self-attention sobre trazo a dos escalas (x8 y x32), que devuelve is_vertical, sin_theta y cos_theta (vector unitario, angulo positivo en sentido horario, entrenado en un rango de ±45°).

La entrada es input [1, 4, alto, ancho] float32: canales 0-2 RGB normalizados a [0, 1] y canal 3 como mascara binaria de prompt; el recorte se rellena por la derecha e inferior a multiplos de 32 (reflect-pad en RGB, zero-pad en el prompt). Las salidas son mask [1, 3, alto, ancho] con probabilidades sigmoidales independientes (0: erase, 1: core, 2: stroke) y orient [1, 3].

El entrenamiento combina supervisado de una etapa con destilacion pura en cinco dominios (manga/CG) sobre 22.400 paginas sin fugas, incluyendo zh_manga_translated. Se emplean negativos duros de cavidades blancas y JPEG degradado, negativos de iconos geometricos de UI, una funcion de perdida de exclusion mutua con ground truth direccional, una perdida de erase no sesgada y suavizado EMA de buffers de BatchNorm en BF16 y TF32 nativos, seguido de refinamiento con learning rate bajo. El grafico ONNX pliega las BatchNorm y mantiene concordancia con PyTorch dentro de 1,66e-5 en las formas dinamicas probadas.

## Capacidades

- Segmentacion de texto a nivel de pixel con tres mapas independientes: erase (texto completo, incluidas sombras, brillos y furigana), core (relleno de glifo puro) y stroke (contorno primario visible).
- Extraccion de estilo de doble color: a partir de core y stroke se obtienen los colores de relleno y de trazo, lo que permite re-renderizar la traduccion con el estilo original.
- Estimacion de orientacion de bloque: clasificacion vertical/horizontal y angulo mediante sin_theta y cos_theta, util para rotular texto en globos y cartelas inclinadas.
- Procesamiento de multiples dominios visuales: manga, webtoon, comic occidental, ilustracion CG e interfaz de videojuegos (iconos y elementos de UI).
- Uso con prompt de seleccion binara para limitar la region de interes y reducir falsos positivos.
- No soporta tool calling, agentes ni generacion de texto; es exclusivamente un modelo de vision.
- Idiomas declarados en metadatos: chino, japones, ingles, coreano, frances y ruso, en el sentido de lenguas cuyos glifos aparecen en las imagenes tratadas.

## Casos de uso

- Pipeline de traduccion de manga y webtoon: el mapa erase se usa como mascara de inpainting para borrar el texto original; core y stroke aportan los colores de relleno y contorno para volver a renderizar la traduccion con el aspecto original. El tamano de 29,44 MB permite ejecutarlo en CPU dentro del flujo de LinguaGacha.
- Rotulacion automatica de globos y cartelas: orient [is_vertical, sin_theta, cos_theta] permite decidir si el texto traducido debe colocarse en vertical u horizontal y con que inclinacion (precision del 100% y MAE de 0,46° en la benchmark del autor).
- Limpieza de capturas de interfaz de videojuegos: las negativos de iconos geometricos de UI incorporados en el entrenamiento reducen el riesgo de borrar botones o iconos al eliminar cadenas de texto de HUD.
- Post-edicion de comic occidental y CG: extraccion de estilo a dos colores (relleno y contorno) para sustituir rotulos manteniendo coherencia cromatica, con un ΔE CIELAB p90 de 5,02 en UI FX.
- Preprocesado para OCR y traduccion automatica: la mascara core aislada alimenta a un OCR posterior y reduce errores en imagenes con tramas, degradacion JPEG o sombras.
- Automatizacion editorial a escala: el modelo es dinamico en altura y anchura (multiplos de 32) y puede procesar lotes de paginas o capturas en un servidor sin GPU usando ONNX Runtime con cuatro hilos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto congelado de 180 muestras con ground truth exacto:

| Metrica | Valor |
|---|---|
| IoU erase | 0,7789 |
| IoU core | 0,8432 |
| IoU stroke | 0,7586 |
| LPIPS | 0,0180 |
| Error CIELAB global (ΔE) | 0,61 |
| Error CIELAB p90 en UI FX (ΔE) | 5,02 |
| Recall de trazo visible | 95,65% (154/161) |
| Tasa de falsos positivos | 2,33% (4/172) |
| Precision de orientacion | 100% |
| MAE angular | 0,46° |
| MAE en inclinacion fuerte | 0,80° |
| Concordancia ONNX frente a PyTorch | 1,66e-5 |

No se han publicado resultados comparativos con modelos de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como dato del autor. El grafo ONNX FP32 ocupa 29,44 MB y la entrada es un recorte RGB con mascara; el pico de memoria depende de la resolucion (multiplos de 32).
- GPU recomendadas: no disponible. El modelo esta disenado para CPU y despliegue multiplataforma; una GPU consumer no es necesaria.
- Cabe en consumer GPU: si, en cualquier GPU con al menos unos pocos cientos de MB libres; tambien funciona en CPU exclusivamente.
- Opciones de despliegue: ONNX Runtime (recomendado por el autor, Python 3.10+, onnxruntime, numpy, pillow y huggingface_hub); PyTorch con timm como via alternativa para cargar model.safetensors.
- Latencia y throughput: no disponibles. El autor sugiere 4 hilos intra-op y 1 inter-op, con spinning desactivado y flush de denormales para CPU.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de segmentacion de texto en manga, comic o UI.

## Limitaciones y advertencias

- Modelo de vision, no de lenguaje: no debe evaluarse ni desplegarse como un LLM; la ficha de idiomas (zh, ja, en, ko, fr, ru) se refiere a las lenguas de los glifos tratados, no a capacidad de generacion.
- Riesgo de falsos positivos: la tasa publicada es del 2,33%, por lo que puede marcar como texto elementos graficos que no lo son; los propios datos del autor recomiendan posprocesado con umbrales (erase 0,42; muestreo de color de core high 0,72 / main 0,55 / low 0,35 con minimo de 6 pixeles; gate de stroke high 0,72 / main 0,55, no fallback low, area >=16 px, >=8% del area de core y ΔE CIELAB >=24,0).
- Recall imperfecto de trazo: 154 de 161 trazos visibles detectados; algunos contornos pueden perderse y afectar al re-renderizado.
- Rango de orientacion limitado a ±45° y empate entre vertical y horizontal en rotulos muy breves o muy inclinados.
- Entrada restringida a recortes con mascara de seleccion; no es un detector de texto de imagen completa sin prompt.
- Sesgos por dominio: el modelo se entreno con enumeros de manga, comic, CG y UI; en fotografias reales o documentos escaneados el comportamiento no esta documentado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del repo y citar el proyecto LinguaGacha.
- No hay evidencia publicada de throughput ni de cuantizacion INT8; validar el rendimiento en el dispositivo objetivo antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neavo/LGTextMask-20270101-v2
- Perfil del autor: https://huggingface.co/neavo
- Repositorio LinguaGacha: https://github.com/neavo/LinguaGacha
- ONNX Runtime: https://onnxruntime.ai/
