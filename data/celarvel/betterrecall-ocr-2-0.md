# Celarvel/BetterRecall-OCR-2.0

## Resumen

BetterRecall-OCR-2.0 es un modelo de reconocimiento de texto de una sola linea (rec, no deteccion) afinado por Celarvel a partir de PaddlePaddle/PP-OCRv6_medium_rec (Apache 2.0). Recibe una linea de texto ya recortada en imagen y devuelve la cadena reconocida; la deteccion de texto es un modelo separado. Cubre 41 idiomas, ampliando los de la version 1.0 con tailandes, arabe, persa, urdu, hindi, marathi, nepali, telugu, tamil, griego, coreano, ruso, ucraniano y bulgaro, y ampliando el diccionario de 18.796 a 31.431 caracteres.

El caso de uso principal del autor es la lectura de texto de pantalla para permitir su busqueda posterior, por lo que el entrenamiento prioriza texto de pantalla sobre fotos. Se distribuye como modelo ONNX (opset 17) con variantes fp32, fp16 e int8 estatica, mas un diccionario de caracteres obligatorio y el modelo de inferencia de Paddle.

Su relevancia practica esta en el salto de precision frente al modelo base Paddle en texto de pantalla: por ejemplo, vietnamita pasa de 52,7% a 98,4% y el conjunto de 24 idiomas latinos de 90,2% a 96,8%, con todos los artefactos por debajo de 100 MB, lo que lo hace desplegable en entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de reconocimiento OCR de PaddleOCR (CNN + atencion) con cabeza CTC; head rec de PP-OCRv6_medium_rec |
| Parametros totales | No disponible (peso fp32 de 86,4 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de entrada de 48 px de alto y W variable, con padding a multiplos de 64 px en la evaluacion |
| Tipos de cuantizacion | fp32 (86,4 MB), fp16 (43,3 MB), int8 estatica QDQ per-channel (22,4 MB) |
| Idiomas soportados | 41: vi, en, zh, ja, ko, th, ar, fa, ur, hi, mr, ne, te, ta, el, ru, uk, bg, ca, cs, da, de, es, et, fi, fr, hr, hu, id, it, lt, lv, nl, no, pl, pt, ro, sk, sl, sv, tr |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17) y modelo de inferencia Paddle (`paddle/`), mas `dict.txt` y `config.json` |

## Arquitectura y entrenamiento

El modelo parte de PP-OCRv6_medium_rec, el head de reconocimiento de PaddleOCR (red convolucional con atencion y decodificacion CTC). La entrada `x` tiene forma [N, 3, 48, W] en formato BGR, normalizada como x / 127.5 - 1, y la salida es una softmax CTC sobre blank + diccionario + espacio. El diccionario, `dict.txt`, es obligatorio y contiene 31.431 entradas.

No se detalla en la informacion disponible el volumen de tokens, la composicion exacta del dataset ni si se aplico RLHF o DPO; al tratarse de un modelo de reconocimiento de texto, el ajuste se hace sobre pares imagen-linea/transcripcion. La model card indica que el entrenamiento prioriza texto de pantalla y que las fotos tienen un papel secundario, y que la version 2.0 conserva los idiomas de 1.0 y anade 14 scripts nuevos. La cuantizacion int8 utiliza ONNX Runtime QDQ con pesos per-channel, calibrada sobre 300 lineas de todos los scripts, manteniendo en float la capa de salida, las capas de atencion y las convoluciones mas sensibles (la receta estandar costaba 5 puntos en coreano).

## Capacidades

- Reconocimiento de texto linea a linea (image-to-text) en 41 idiomas y multiples scripts: latin, chino, japones, coreano, tailandes, arabe, persa, urdu, devanagari (hindi, marathi, nepali), telugu, tamil, griego, cirilico (ruso, ucraniano, bulgaro).
- Operacion en CPU o GPU via ONNX Runtime (opset 17) y soporte de inferencia Paddle.
- Tres precisiones intercambiables segun presupuesto de memoria: fp32, fp16 (misma precision que fp32 en la muestra comprobada) e int8 (perdidas de 0,1 a 1,1 puntos segun script).
- Orientada a texto de pantalla en tamano limpio (12-20 px) con tolerancias razonables en texto pequeno (9-12 px con JPEG).
- No realiza deteccion de texto: requiere un modelo de deteccion separado que recorte las lineas.
- No soporta tool calling, agentes, multimodalidad general ni audio; es estrictamente un modelo OCR de lineas.

## Casos de uso

- Busqueda de texto en pantalla: usar el modelo junto a un detector de lineas para capturar texto de la interfaz de usuario y hacerlo indexable, aprovechando los 98,4% de precision en texto de pantalla vietnamita y el 97,7% en ingles.
- Digitalizacion de subtitulos y overlays en video: extraer lineas de subtitulos en varios idiomas con un pipeline de deteccion + reconocimiento, usando la variante int8 para procesar fotogramas en tiempo real en CPU.
- Indexacion de capturas de pantalla en herramientas de productividad: procesar capturas en lote y alimentar un indice de busqueda; el modelo es especialmente adecuado por su dominio de fuentes no vistas en entrenamiento (94,1% en vietnamita).
- Captura de texto en entornos de bajo recurso: desplegar `rec-int8.onnx` (22,4 MB) en dispositivos embebidos o navegador via ONNX Runtime Web para leer lineas de interfaz en aplicaciones offline.
- Procesamiento de documentos escaneados y fotos de formularios: aunque es mas debil en escenas, alcanza 64,6% en TextOCR, 70,1% en JaWildText y 74,3% en VinText, util como bloque de un OCR mas completo con detector de alta calidad.
- Soporte multilingue en aplicaciones de accesibilidad: leer texto de pantalla en tailandes (87,5% en limpio), hindi (96,2%), tamil (98,9%) o griego (95,9%) para lectores de pantalla y transcripcion.
- Analisis de logs y texto tecnico en ingles: con 97,7% en pantalla en ingles, sirve para extraer automaticamente lineas de terminal o codigo en capturas, con la caveat de las lineas muy pequenas o borrosas.

## Benchmarks y rendimiento

Precision de linea en %, linea exacta (todos los caracteres coinciden). Conjunto de test de 91.607 lineas no usadas en entrenamiento. Stock es PP-OCRv6_medium.

| Conjunto | Que es | Stock | 1.0 | 2.0 |
|---|---|---|---|---|
| val | Vietnamita y mixto (pantalla) | 52,7 | 97,5 | 98,4 |
| eval-text | Vietnamita, texto no visto | 21,9 | 95,8 | 95,6 |
| eval-fonts | Vietnamita, fuentes no vistas | 20,8 | 94,3 | 94,1 |
| eval-wikt | Vietnamita, palabras | 26,6 | 95,0 | 94,8 |
| gate-en | Ingles | 91,2 | 98,2 | 97,7 |
| gate-zh | Chino | 86,4 | 99,2 | 99,0 |
| gate-ja | Japones | 54,9 | 93,6 | 95,8 |
| latin | 24 idiomas con alfabeto latino | 90,2 | 96,8 | 96,8 |
| vintext-dev | Fotos Vietnam | 42,3 | 55,9 | 74,3 |
| textocr-val | Fotos Ingles | 57,9 | 61,0 | 64,6 |
| jawild-dev | Fotos Japones | 59,6 | 52,5 | 70,1 |
| bctr-dev | Fotos Chino | 67,4 | 30,2 | 44,3 |

Idiomas nuevos (stock = modelo mobile PP-OCRv5 del script; celdas como stock -> 2.0):

| Script | Limpio | Pequeno | Fuentes | Tatoeba | Fotos |
|---|---|---|---|---|---|
| Tailandes | 69,3 -> 87,5 | 28,7 -> 53,3 | 79,5 -> 95,5 | 75,5 -> 78,0 | 71,9 -> 81,8 |
| Arabe, persa, urdu | 35,8 -> 74,0 | 18,6 -> 57,1 | 36,0 -> 89,8 | 16,8 -> 69,5 | 74,5 -> 75,4 |
| Hindi, marathi, nepali | 69,3 -> 96,2 | 48,9 -> 90,0 | 62,7 -> 92,4 | 66,2 -> 96,8 | 49,9 -> 77,3 |
| Telugu | 61,2 -> 87,3 | 44,2 -> 79,3 | 75,7 -> 93,6 | 48,4 -> 66,5 | 26,9 -> 60,6 |
| Tamil | 82,9 -> 98,9 | 62,7 -> 90,5 | 83,3 -> 99,3 | 87,5 -> 95,2 | 38,6 -> 72,2 |
| Griego | 79,5 -> 95,9 | 50,9 -> 92,9 | 83,9 -> 96,6 | 91,5 -> 98,2 | no probado |
| Coreano | 61,8 -> 93,4 | 41,4 -> 90,1 | 61,8 -> 92,9 | 90,8 -> 87,5 | 69,4 -> 79,0 |
| Ruso, ucraniano, bulgaro | 90,1 -> 96,9 | 77,0 -> 92,5 | 84,9 -> 97,3 | 99,8 -> 99,8 | no probado |

Impacto de int8 (fp32 vs int8, delta):

| Texto | fp32 | int8 | Cambio |
|---|---|---|---|
| Pantalla vietnamita (4 sets) | 95,7 | 95,4 | -0,3 |
| Pantalla inglesa | 97,7 | 97,2 | -0,6 |
| Pantalla china | 99,0 | 98,9 | -0,2 |
| Pantalla japonesa | 95,8 | 95,5 | -0,4 |
| Idiomas latinos | 96,8 | 96,8 | -0,1 |
| Fotos vi/en/ja/zh | 63,3 | 62,8 | -0,6 |
| Tailandes pantalla | 78,5 | 77,6 | -0,9 |
| Arabe/persa/urdu pantalla | 72,6 | 71,5 | -1,1 |
| Hindi/marathi/nepali pantalla | 93,4 | 92,9 | -0,5 |
| Telugu pantalla | 85,6 | 85,5 | -0,1 |
| Tamil pantalla | 96,1 | no disponible (dato cortado) | no disponible |

La comprobacion de fp16 sobre 2.100 lineas de siete conjuntos de test dio la misma puntuacion que fp32 en cada uno.

## Requisitos de hardware

- VRAM en inferencia: insignificante; el mayor artefacto es `rec-fp32.onnx` (86,4 MB). En fp16 baja a 43,3 MB y en int8 a 22,4 MB, por lo que cabe con holgura en CPU y en GPU consumer de gama baja.
- GPU recomendadas: cualquier GPU con ORT (RTX 3060, RTX 4090, A100 o H100 son excesivos); tambien inference en CPU es viable para ser inferencia linea a linea.
- Compatibilidad con GPU consumer: si, en todas las tarjetas actuales e incluso en dispositivos embebidos con el artefacto int8.
- Opciones de despliegue: ONNX Runtime (C++, Python, Web), modelos Paddle (`paddle/`) via Paddle Inference, integracion en pipelines de PaddleOCR combinando el head rec con un detector separado.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser inferencia por linea y con modelo < 100 MB, se espera baja latencia por linea en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros/peso | Contexto/entrada | Precision en pantalla | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BetterRecall-OCR-2.0 | 86,4 MB fp32 / 22,4 MB int8 | linea 48 px alto, W variable | 41 idiomas; 98,4% vi, 97,7% en | Apache 2.0 | HF (ONNX + Paddle) |
| PaddlePaddle/PP-OCRv6_medium_rec (stock) | no disponible | linea 48 px alto | no disponible; 52,7% vi, 91,2% en | Apache 2.0 (base) | HF / PaddleOCR |
| PP-OCRv5 mobile por script (stock) | no disponible | linea | por script, p. ej. 35,8% arabe, 61,8% coreano | Apache 2.0 | PaddleOCR |
| BetterRecall-OCR-1.0 | no disponible | linea | 27 idiomas, 18.796 caracteres; 97,5% vi | Apache 2.0 | HF (Celarvel) |

## Limitaciones y advertencias

- El arabe devuelve el texto en orden visual (izquierda a derecha), igual que el modelo stock PP-OCRv5 arabe; hay que reordenar la cadena antes de almacenarla o mostrarla.
- Fotos en chino son peores que el modelo stock: PP-OCRv6_medium lee 67,4% de lineas y este modelo 44,3%. No habia un conjunto de fotos chinas con licencia que permitiese entrenar.
- El ingles en pantalla esta 0,5 puntos por debajo de 1.0 (97,7% frente a 98,2%); las lineas perdidas son sobre todo codigo y texto tecnico pequenos y borrosos.
- Fotos en arabe tienen resultados desiguales: mejora al stock en un conjunto (86,7 frente a 82,4) pero esta 1,4 puntos por debajo en ICDAR MLT 2019 (67,5 frente a 68,9).
- Texto pequeno en tailandes y arabe sigue siendo dificil: a 9-12 px se lee 53% en tailandes y 57% en arabe.
- El modelo solo reconoce lineas ya recortadas; sin un detector de calidad el rendimiento cae. No procesa parrafos, tablas, formularios ni layout.
- En coreano, las frases de Tatoeba bajan respecto a 1.0 (90,8 -> 87,5), aunque mejora en casi todo lo demas.
- No hay datos de latencia ni de throughput publicados; hay que medirlos en el entorno de destino antes de dimensionar en produccion.
- int8 pierde entre 0,1 y 1,1 puntos segun script; si se requiere precision maxima en pantalla de arabe o tailandes, usar fp16/fp32.
- Licencia Apache 2.0 permite uso comercial con atribucion; conservar el aviso de licencia y los avisos del modelo base PaddlePaddle.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Celarvel/BetterRecall-OCR-2.0
- BetterRecall-OCR-1.0: https://huggingface.co/Celarvel/BetterRecall-OCR-1.0
- Modelo base (PP-OCRv6_medium_rec): https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Paper y repositorios adicionales: no disponibles en la informacion proporcionada.
