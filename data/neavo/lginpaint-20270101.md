# neavo/LGInpaint-20270101

## Resumen

LGInpaint-20270101 es un modelo de eliminacion de texto e inpainting de pesos abiertos con 27,105 millones de parametros, desarrollado por neavo para el proyecto LinguaGacha. Su proposito es eliminar texto residual en manga, webtoons, comics occidentales, ilustraciones CG e interfaces de juego a partir de una imagen RGB sin enmascarar y una mascara binaria aproximada generada por un detector previo.

La aportacion principal es su tolerancia a mascaras imperfectas: corrige tanto el subenmascarado (trazos, sombras proyectadas, halos y texto desplazado fuera de la mascara) como el sobrenmascarado (line art, tramas, mechones de pelo y bordes de interfaz cubiertos accidentalmente), gracias a un envoltorio de seguridad cuadrado de 12 px en norma L-infinito. Se trata de un modelo especifico de imagen a imagen, no de un modelo generativo de proposito general.

Su relevancia tecnica radica en la eficiencia: el grafo ONNX dinamico FP32 ocupa 103,54 MB con 728 nodos y 25 operadores distintos, sin operadores DFT, BatchNormalization, Reshape, Mod ni Xor, lo que reduce la latencia en CPU entre 1,49 y 1,57 veces respecto a la generacion anterior de 18 bloques.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FFC ResNet de 9 bloques (TOP9: 0,1,2,3,7,13,14,15,17) con inyeccion dual-view vis_conv y cabezas desacopladas bg_head/alpha_head |
| Parametros totales | 27.105M (27.147.112 elementos en model.safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; entrada de altura y anchura multiples de 64) |
| Tipos de cuantizacion | no disponible (artefactos publicados en FP32; los tensores safetensors son FP32/INT64) |
| Idiomas soportados | zh, ja, en, ko, fr |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors, 548 tensores) y ONNX dinamico FP32 (onnx/model.onnx, opset 17) |

## Arquitectura y entrenamiento

El modelo emplea una columna vertebral FFC ResNet (Fast Fourier Convolution ResNet) de 9 bloques, obtenida mediante poda y fine-tuning a partir de la generacion anterior de 18 bloques (LGInpaint-20261229). Sobre esa columna se anaden una inyeccion dual-view con convolucion vis_conv inicializada a cero, un mecanismo de gating alfa desacoplado en las cabezas bg_head y alpha_head, y un envoltorio de seguridad cuadrado de 12 px en norma L-infinito implementado con tres MaxPool2d de kernel 9. La salida es un compuesto con gating que es matematicamente identico a la imagen de entrada fuera de ese envoltorio de 12 px.

El entrenamiento se realizo en una sola etapa en FP32 con TF32, durante 16.000 pasos con batch efectivo de 16, recortes multiescala con stride 64, perdida PatchGAN con regularizacion R1 a partir del paso 1.000 y EMA de 0,9985. El conjunto de datos consistio en 12.000 recortes limpios sin fuga de cinco dominios y 729 bases limpias compartidas. Posteriormente se aplico un refinamiento de 3.500 pasos con --freeze-bn y una guarda de croma pico topk(16). La entrada son dos tensores float32: image [batch, 3, alto, ancho] en [0, 1] sin enmascarar y mask [batch, 1, alto, ancho] binaria en {0, 1}; el relleno debe hacerse con reflect para la imagen y con 0 para la mascara hasta multiplos de 64.

## Capacidades

- Eliminacion de texto e inpainting con tolerancia a mascaras imprecisas (subenmascarado y sobrenmascarado).
- Limpieza de artefactos asociados al texto: sombras proyectadas, halos y texto desplazado fuera de la mascara.
- Preservacion de detalles finos: line art, tramas (screentones), mechones de pelo y bordes de interfaz nitidos.
- Procesamiento de cinco dominios visuales: manga, webtoon, comic occidental, ilustracion CG e interfaz de juego.
- Entrada y salida a resolucion dinamica, con altura y anchura multiplos de 64.
- Soporte multilingue de texto objetivo para las escrituras zh, ja, en, ko y fr.
- Inferencia en CPU, WebGPU y despliegue multiplataforma mediante ONNX Runtime, sin PyTorch.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de imagen a imagen.

## Casos de uso

- Traduccion automatica de manga con LinguaGacha: el modelo borra los globos de texto originales a partir de la mascara del detector OCR y permite superponer el texto traducido encima; el envoltorio de 12 px evita danar el line art del globo.
- Localizacion de webtoons a gran escala: el procesado por lotes con ONNX Runtime sobre CPU reduce el coste por pagina y la tolerancia a mascaras aproximadas elimina la necesidad de un paso de refinado manual de la mascara.
- Limpieza de comics occidentales escaneados: las sombras y halos tipicos del escaneo quedan cubiertos por el margen de 12 px, mientras las tramas y los contornos se preservan.
- Eliminacion de texto en ilustraciones CG: textos superpuestos con brillo o degradado se eliminan aunque la mascara del detector solo cubra los glifos, porque el modelo reconstruye el fondo subyacente.
- Limpieza de interfaces de juego: se eliminan etiquetas y rotulos sobre bordes de UI nitidos sin desenfocar los bordes de botones o paneles, gracias a la reconstruccion controlada por el gating alfa.
- Preparacion de conjuntos de datos de entrenamiento: generacion de versiones sin texto de imagenes con derechos para tareas de OCR, deteccion de texto o traduccion, con la ventaja de que fuera del envoltorio los pixeles son identicos al original.
- Integracion en pipelines de CI/CD de contenido editorial: al ser un grafo ONNX sin operadores problematicos (DFT, BatchNormalization, Reshape, Mod, Xor), puede ejecutarse en entornos restringidos y sin GPU.

## Benchmarks y rendimiento

Evaluacion sobre el banco congelado de 160 muestras con verdad de referencia en cuatro dominios:

| Metrica | LGInpaint-20270101 | LGInpaint-20261229 (18 bloques) | lama-manga |
|---|---|---|---|
| PSNR | 30,64 dB | 28,69 dB (+1,95 dB) | 22,02 dB (+8,62 dB) |
| LPIPS | 0,0339 | no disponible | no disponible |
| Croma gris maxima (920 paginas) | <= 18,0 | no disponible | no disponible |
| Latencia CPU | 1,49x-1,57x menor | referencia | no disponible |
| Parametros | 27.105M | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es de texto ni de codigo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 27,1 M de parametros en FP32, el peso del modelo ocupa unos 103,5 MB y las activaciones dependen de la resolucion del recorte.
- GPU recomendadas: no disponible. El modelo esta disenado para ejecutarse en CPU con ONNX Runtime; cualquier GPU NVIDIA, AMD o Apple con soporte ONNX Runtime es suficiente.
- Cabe en cualquier GPU de consumo, incluso integradas: al ocupar 103,5 MB de pesos, no hay restriccion practica de VRAM.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider, ejemplos de configuracion con 4 hilos intra-op y 1 inter-op), WebGPU mediante ONNX Runtime Web, y carga de pesos con PyTorch o safetensors.
- Latencia y throughput: no se publican valores absolutos; se reporta una reduccion de 1,49x-1,57x en CPU frente a la generacion de 18 bloques.
- El grafo ONNX es dinamico con stride 64; la imagen debe rellenarse con reflect y la mascara con 0 hasta multiplos de 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | PSNR (banco 160 muestras) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LGInpaint-20270101 | 27.105M | imagen de alto y ancho libres, multiplos de 64 | 30,64 dB | no disponible | Hugging Face, safetensors + ONNX |
| LGInpaint-20261229 | no disponible (18 bloques) | misma interfaz | 28,69 dB | no disponible | generacion anterior de neavo |
| lama-manga | no disponible | no disponible | 22,02 dB | no disponible | no disponible |
| LaMa (baseline generalista) | no disponible | no disponible | no disponible | no disponible | ampliamente disponible |

## Limitaciones y advertencias

- La licencia no esta declarada en la model card, por lo que el uso comercial requiere consulta previa al autor; no debe asumirse permisividad.
- No hay informacion publicada sobre sesgos por dominio visual, tipo de trazo o idioma del texto original.
- Riesgo de alucinacion de textura en zonas de fondo densamente detalladas (tramas y gradientes) cuando la mascara cubre areas grandes.
- La correccion solo garantizada es dentro del envoltorio de seguridad de 12 px; si se usa riteo de copia con mask > 0, las sombras y halos fuera de la mascara no se limpian, por lo que el autor recomienda pegar dentro de rect-dilate(mask, 12 px) o usar directamente el tensor de salida.
- La imagen de entrada no debe enmascararse con ceros externamente; el modelo espera la imagen RGB completa.
- La resolucion debe ser multiplo de 64 tras el relleno; el relleno incorrecto degrada el resultado en los bordes.
- Existe una guarda de croma con maximo de 18,0 en 920 paginas evaluadas, pero no se documenta comportamiento en imagenes fuera de los cinco dominios entrenados.
- No dispone de cuantizacion documentada ni de soporte para texto, audio o tareas generativas generales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neavo/LGInpaint-20270101
- Proyecto LinguaGacha: https://github.com/neavo/LinguaGacha
- Perfil del autor: https://huggingface.co/neavo
- Artefacto ONNX: https://huggingface.co/neavo/LGInpaint-20270101/blob/main/onnx/model.onnx
- Pesos safetensors: https://huggingface.co/neavo/LGInpaint-20270101/blob/main/model.safetensors
