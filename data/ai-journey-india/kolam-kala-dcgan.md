# ai-journey-india/kolam-kala-dcgan

## Resumen

Kolam Kala DCGAN es un modelo generativo de imagenes incondicional desarrollado por ai-journey-india (Raj Patil y Bhavesh Patil) que sintetiza kolams, patrones geometricos tradicionales de Tamil Nadu, a partir de vectores de ruido de 100 dimensiones. Se basa en la arquitectura del generador descrita en el paper original de DCGAN (Radford, Metz y Chintala, 2015), con cinco convoluciones transpuestas y normalizacion por lotes, y cuenta con 1.099.201 parametros (4,4 MB en `safetensors`).

El modelo se entrena exclusivamente con 18.000 kolams generados por programa (rejilla de 7 x 7 puntos, tres formas y simetria de cuarto de giro), no con dibujos reales, y su proposito es didactico: comprender el funcionamiento interno de una GAN y experimentar con arte generativo. Es relevante como ejemplo reproducible de un entrenamiento completo en una GPU de portatil (RTX 3050 Ti de 4 GB) en unos siete minutos, con un analisis critico de colapso de modo y memorizacion publicado junto al modelo.

Su rendimiento, no obstante, es limitado: solo el 14,0 % de las muestras siguen todas las reglas del generador, con una diversidad baja (25 kolams validos distintos de 1.000) y un KID x1000 de 188,1, muy por detras del modelo VAE hermano (4,6). La salida es una imagen en escala de grises de 64 x 64 pixeles con valores entre -1 y 1 (representando el suelo y la harina de arroz).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DCGAN (generador con cinco convoluciones transpuestas y batch norm) |
| Parametros totales | 1.099.201 (segun la model card; el Hub informa de 1.100.161) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de generacion de imagenes; entrada de 100 numeros aleatorios) |
| Tipos de cuantizacion | fp16 (pesos ONNX en 16 bits); fp32 en `safetensors` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (2,2 MB, salida 0-1 para navegador) |

## Arquitectura y entrenamiento

El generador sigue la arquitectura del paper de DCGAN: cinco capas de convolucion transpuesta con normalizacion por lotes que transforman un vector de ruido gaussiano estandar de 100 dimensiones en una imagen de 64 x 64 pixeles en escala de grises. El discriminador no se publica. El repositorio incluye una version ONNX con pesos en 16 bits y salida reescalada a 0-1, pensada para ejecucion en navegador.

El entrenamiento se realizo sobre 18.000 kolams sinteticos generados por un programa propio (MIT) con rejilla de 7 x 7 puntos, tres formas y simetria de cuarto de giro, sin duplicados incluso tras rotaciones o reflexiones. Se uso una RTX 3050 Ti de portatil (4 GB), precision fp16, tamano de lote 64, optimizador Adam (lr 2e-4, beta1 0,5), entropia cruzada binaria con suavizado de etiquetas (0,9 para reales) y 60 epocas (aproximadamente siete minutos). Los pesos publicados son la media lenta a lo largo del entrenamiento.

Con el discriminador del paper original el generador colapso y producia el mismo kolam para cualquier entrada. Los autores lo resolvieron con tres cambios: el discriminador observa la diversidad del lote, observa cada imagen junto con sus tres rotaciones de cuarto de giro (una pista explicita sobre la simetria de los datos) y aplica un gradiente de penalizacion R1 en lugar de normalizacion por lotes.

## Capacidades

- Generacion incondicional de imagenes a partir de vectores de ruido gaussiano de 100 dimensiones.
- Salida de imagenes de 64 x 64 pixeles en escala de grises con valores [-1, 1] (o [0, 1] en la version ONNX).
- Generacion de patrones kolam de tipo sikku (lineas en bucle) sobre rejilla de 7 x 7 puntos.
- Cierres de bucles y colocacion de puntos en rejilla: el 94,4 % y el 95,1 % de las muestras cumplen, respectivamente, estos requisitos.
- Ejecucion en navegador mediante el export ONNX de 2,2 MB.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- **Aprendizaje y docencia de GANs**: el modelo sirve como caso de estudio completo (codigo, datos sinteticos, entrenamiento y evaluacion) para explicar energimienton de un generador, el colapso de modo y el papel del discriminador, con una GPU de consumo y siete minutos de entrenamiento.
- **Demos interactivas en navegador**: gracias al export ONNX de 2,2 MB con pesos en 16 bits y salida 0-1, puede embeberse en una pagina web o en un Space de Hugging Face para generar patrones bajo demanda sin servidor GPU.
- **Arte generativo y experimentacion con patrones**: genera variaciones de kolams sikku sobre rejilla 7 x 7 que pueden usarse como bocetos, fondos o material de inspiracion, dado su caracter puramente ornamental.
- **Investigacion sobre sesgo inductivo en GANs**: el entrenamiento comparado con y sin la pista de simetria por rotacion (segundo ajuste del discriminador) permite estudiar como inyectar conocimiento estructural del dominio mejora el aprendizaje.
- **Estudio de memorizacion en modelos generativos**: con un 37,1 % de muestras validas presentes en el conjunto de entrenamiento frente al 8,1 % esperado por azar, el modelo es un ejemplo util para analizar memorizacion y sobreajuste en conjuntos de datos pequenos.
- **Pipeline de ampliacion del dataset**: las muestras podrian emplearse como datos sinteticos de arranque o para probar tecnicas de filtrado y postprocesado, aunque con las precauciones de calidad descritas en las limitaciones.

## Benchmarks y rendimiento

Resultados declarados por el autor, evaluados sobre 1.000 muestras aleatorias contra las reglas del generador. Se comparan con el modelo hermano Kolam Kala VAE y con kolams de prueba reales generados por el programa:

| Metrica | Test real | VAE | DCGAN |
|---|---|---|---|
| Valido: cumple todas las reglas | 100 % | 60,7 % | 14,0 % |
| Simetria tras un cuarto de giro | 100 % | 79,3 % | 15,2 % |
| Bucles cerrados, sin extremos sueltos | 100 % | 76,3 % | 94,4 % |
| Puntos en la rejilla | 100 % | 79,5 % | 95,1 % |
| Diversidad: validos y diferentes (de 1.000) | 1.000 | 607 | 25 |
| Distancia media entre dos dibujos | 15,8 | 14,5 | 10,0 |
| Memorizacion: validos presentes en entrenamiento (azar: 8,1 %) | 0 % | 6,1 % | 37,1 % |
| Distancia al kolam de entrenamiento mas cercano (frescos: 4,7) | 4,7 | 5,4 | 4,9 |
| Validos, diferentes y nuevos (de 1.000) (frescos: 918) | 1.000 | 570 | 20 |
| KID x 1000 (menor es mejor) | 0,0 | 4,6 | 188,1 |

Segun el model-index del autor, la metrica "Drawings that follow every rule" es 0,14 (14 %), los validos y diferentes son 25 de 1.000, los validos, diferentes y nuevos son 20 de 1.000, y el KID x 1000 es 188,1. Ninguno de los resultados esta marcado como verificado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (1,1 M de parametros) y alrededor de 0,5 GB en fp16; el entrenamiento original completo cupo en una GPU de 4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB es suficiente; el entrenamiento se realizo en una RTX 3050 Ti de portatil.
- Cabe en GPU de consumo: si, practicamente en cualquier tarjeta actual y tambien en CPU.
- Opciones de despliegue: PyTorch directamente, ONNX Runtime (incluido el export de navegador) y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Cumplimiento de reglas | Diversidad (validos y diferentes de 1.000) | KID x 1000 | Licencia |
|---|---|---|---|---|---|---|
| Kolam Kala DCGAN | 1.099.201 | Ruido de 100 dim. | 14,0 % | 25 | 188,1 | MIT |
| Kolam Kala VAE | no disponible | no disponible | 60,7 % | 607 | 4,6 | no disponible |
| DCGAN original (Radford et al., 2015) | no disponible | Ruido | no aplica | no disponible | no disponible | no disponible |

El VAE del mismo proyecto supera al DCGAN en cumplimiento de reglas, diversidad y KID, aunque el DCGAN es mejor en cierre de bucles (94,4 % frente a 76,3 %) y posicion de puntos en la rejilla (95,1 % frente a 79,5 %).

## Limitaciones y advertencias

- **Baja tasa de validez**: 86 de cada 100 muestras incumplen alguna regla, casi siempre la simetria de cuarto de giro (solo el 15,2 % la respeta).
- **Colapso de modo y repeticion**: 1.000 muestras contenian solo 25 kolams validos diferentes; el modelo nunca dibuja el octagono, una de las tres formas del conjunto de entrenamiento, y prefiere patrones con muchos cruces.
- **Memorizacion**: el 37,1 % de las muestras validas existen en el conjunto de entrenamiento, frente al 8,1 % esperado por azar.
- **Sensibilidad a la semilla**: una ejecucion mas corta con otra semilla alcanzo un 34 % de dibujos validos con 151 diferentes; el resultado puede variar mucho entre entrenamientos.
- **Dominio muy restringido**: solo kolams sikku de 7 x 7 puntos con simetria de cuarto de giro; los kolams reales incluyen otras rejillas, formas libres, flores, aves y lamparas.
- **Validez programatica, no artistica**: "valido" significa que cumple las reglas del generador, no que sea bello ni que un artista lo considere un buen kolam; ningun artista ha evaluado las imagenes.
- **Datos totalmente sinteticos**: el modelo nunca ha visto kolams reales; no debe presentarse su salida como kolams hechos a mano ni como obra de un artista.
- **Resolucion baja**: 64 x 64 pixeles; la demo amplia la imagen con bordes suavizados.
- **Licencia MIT**: permisiva para uso comercial, sin restricciones mas alla de la atribucion habitual.
- **Sin evaluacion verificada**: los benchmarks estan declarados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ai-journey-india/kolam-kala-dcgan
- Modelo VAE hermano: https://huggingface.co/ai-journey-india/kolam-kala-vae
- Demo (Space): https://huggingface.co/spaces/ai-journey-india/kolam-kala
- Repositorio del proyecto: https://github.com/bhaveshvinodpatil20/ai-journey/tree/main/03-kolam-kala
- Generador de datos de entrenamiento: https://github.com/bhaveshvinodpatil20/ai-journey/blob/main/03-kolam-kala/src/kolam_gen.py
- Notebook de evaluacion: https://github.com/bhaveshvinodpatil20/ai-journey/blob/main/03-kolam-kala/notebooks/03_evaluation.ipynb
- Perfil de Raj Patil: https://github.com/rajpatil1390
- Perfil de Bhavesh Patil: https://github.com/bhaveshvinodpatil20
- Paper de DCGAN: https://arxiv.org/abs/1511.06434
