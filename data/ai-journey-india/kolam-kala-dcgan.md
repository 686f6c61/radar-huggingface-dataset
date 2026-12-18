# ai-journey-india/kolam-kala-dcgan

## Resumen

Kolam Kala DCGAN es un generador de imagenes incondicional basado en la arquitectura DCGAN (Radford, Metz y Chintala, 2015) desarrollado por Raj y Bhavesh Patil dentro del proyecto ai-journey-india. El modelo genera imagenes en escala de grises de 64 x 64 pixeles que representan kolams, un arte tradicional de Tamil Nadu dibujado con harina de arroz sobre una cuadricula de puntos, a partir de un vector latente de 100 numeros aleatorios con distribucion normal estandar.

El modelo tiene 1.099.201 parametros (4,4 MB en safetensors) y se publica bajo licencia MIT. Su relevancia es principalmente educativa: sirve para comprender el funcionamiento interno de una GAN y experimentar con generacion de arte procedural. No esta pensado para sustituir a artistas ni para presentar las imagenes como kolams hechos a mano.

La ficha se basa exclusivamente en la informacion disponible en la model card y el repositorio del autor. No se dispone de datos adicionales sobre el modelo fuera de esa fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DCGAN: generador con cinco convoluciones transpuestas y batch norm |
| Parametros totales | 1.099.201 (4,4 MB en safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo generativo de imagenes, entrada de 100 numeros aleatorios) |
| Tipos de cuantizacion | no disponible; se ofrece una version ONNX con pesos en 16 bits |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (generador) y ONNX (2,2 MB, pesos en 16 bits, salida de 0 a 1) |

## Arquitectura y entrenamiento

El generador sigue la arquitectura propuesta en el paper de DCGAN: cinco capas de convolucion transpuesta con normalizacion por lotes, que transforman un vector latente de 100 dimensiones en una imagen de 64 x 64 pixeles en un solo canal, con valores entre -1 y 1 (donde -1 representa el suelo y 1 la harina de arroz). El discriminador no se publica. La version ONNX replica el generador para su uso en navegador, con pesos almacenados en 16 bits y salida reescalada al rango 0-1.

El entrenamiento se realizo sobre 18.000 kolams generados por un programa propio del autor (licencia MIT), con cuadriculas de 7 x 7 puntos en tres formas y simetria de cuarto de giro. Se entreno en una unica GPU de portatil RTX 3050 Ti (4 GB) en fp16, con batch de 64, optimizador Adam (tasa 2e-4, beta1 = 0,5), 60 epocas y unos siete minutos de duracion. La funcion de perdida fue entropia cruzada binaria con suavizado de etiquetas (0,9 para imagenes reales) y los pesos publicados son un promedio lento durante el entrenamiento. El discriminador original del paper provocaba colapso del generador; el autor lo corrigio con tres cambios: observar la variabilidad dentro del batch, ver cada imagen junto a sus tres rotaciones de cuarto de giro (una pista explicita sobre la simetria de los datos) y aplicar una penalizacion de gradiente R1 en lugar de batch norm.

## Capacidades

- Generacion incondicional de imagenes de 64 x 64 pixeles en un canal, a partir de ruido gaussiano de 100 dimensiones.
- Produccion de patrones de kolam con lineas en bucle sobre cuadricula de 7 x 7 puntos.
- Simetria de cuarto de giro en parte de las muestras generadas (15,2% de las muestras cumplen esa regla segun la evaluacion del autor).
- Lineas cerradas sin extremos sueltos en el 94,4% de las muestras y puntos alineados con la cuadricula en el 95,1%.
- Inferencia en navegador mediante el modelo ONNX.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni modos de pensamiento.

## Casos de uso

- Aprendizaje de GANs: el modelo sirve como ejemplo didactico completo, con codigo de entrenamiento, evaluacion y generacion, para entender como funciona un generador DCGAN y por que el colapso de modo es un problema real.
- Generacion de arte procedural para demostraciones: integrado en una demo web (Hugging Face Spaces) que produce kolams sinteticos a partir de ruido, util para mostrar generacion de imagenes en el navegador con el modelo ONNX.
- Estudio de simetria en datos: la evaluacion del autor compara reglas de simetria entre muestras reales, VAE y DCGAN, lo que permite usar el modelo como caso de estudio sobre como una GAN aprende (o no) invariancias.
- Prototipado de pipelines de generacion de imagenes: por su tamano reducido (4,4 MB) y su formato ONNX, puede servir como banco de pruebas para integrar modelos generativos en aplicaciones ligeras sin GPU.
- Comparacion de arquitecturas generativas: el autor publica tambien un VAE del mismo dominio, lo que permite contrastar cualitativamente y cuantitativamente (KID, validez, diversidad, memorizacion) dos enfoques sobre los mismos datos.
- Docencia e investigacion sobre memorizacion: el modelo muestra un 37,1% de muestras validas presentes en el conjunto de entrenamiento (frente al 8,1% esperado por azar), lo que lo convierte en un ejemplo practico para discutir memorizacion en modelos generativos.

## Benchmarks y rendimiento

Evaluacion publicada por el autor sobre 1.000 muestras aleatorias, comparando el DCGAN con un VAE del mismo dominio y con kolams reales de test:

| Metrica | Kolams reales de test | VAE | DCGAN |
|---|---|---|---|
| Validos (siguen todas las reglas) | 100% | 60,7% | 14,0% |
| Misma imagen tras cuarto de giro | 100% | 79,3% | 15,2% |
| Bucles cerrados, sin extremos sueltos | 100% | 76,3% | 94,4% |
| Puntos sobre la cuadricula | 100% | 79,5% | 95,1% |
| Diversidad: validos y distintos (de 1.000) | 1.000 | 607 | 25 |
| Distancia media entre dos dibujos | 15,8 | 14,5 | 10,0 |
| Memorizacion: validos presentes en entrenamiento (azar: 8,1%) | 0% | 6,1% | 37,1% |
| Distancia al kolam de entrenamiento mas cercano (nuevos: 4,7) | 4,7 | 5,4 | 4,9 |
| Validos, distintos y nuevos (de 1.000; nuevos: 918) | 1.000 | 570 | 20 |
| KID x 1000 (menor es mejor) | 0,0 | 4,6 | 188,1 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 100 MB para el generador en fp32 (4,4 MB de pesos) y aun menor en la version ONNX de 2,2 MB.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU sin problemas. El autor lo entreno en una RTX 3050 Ti de portatil con 4 GB.
- Cabe en cualquier GPU consumer, incluidas integradas, y en CPU.
- Opciones de despliegue: PyTorch (safetensors) mediante el codigo del repositorio del autor, y ONNX Runtime para navegador o entornos ligeros.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una inferencia muy rapida incluso en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (validez) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kolam Kala DCGAN | 1.099.201 | vector latente de 100 | 14,0% validos; KID 188,1 | MIT | Hugging Face (safetensors y ONNX) |
| Kolam Kala VAE | no disponible | no disponible | 60,7% validos; KID 4,6 | MIT | Hugging Face |
| DCGAN original (Radford et al., 2015) | no disponible | vector latente | no aplica a este dominio | no disponible | paper y multiples implementaciones |

## Limitaciones y advertencias

- El 86% de las muestras rompen alguna regla del generador de kolams, casi siempre la simetria de cuarto de giro: algunas intersecciones no coinciden con las demas.
- El modelo repite patrones: 1.000 muestras solo contienen 25 kolams validos distintos. Nunca dibuja el octogono, una de las tres formas del conjunto de entrenamiento, y prefiere patrones con muchas intersecciones.
- Memorizacion elevada: el 37,1% de las muestras validas estan en el conjunto de entrenamiento, frente al 8,1% esperado por azar.
- Alta varianza entre ejecuciones: el autor indica que otra semilla de entrenamiento alcanzo un 34% de dibujos validos con 151 distintos.
- Dominio muy restringido: solo genera kolams de 7 x 7 puntos, lineas en bucle y simetria de cuarto de giro. Los kolams reales incluyen otras cuadriculas, formas libres, flores, aves y lamparas.
- "Valido" significa que cumple las reglas del generador del autor, no que sea bello ni que un artista lo considere un buen kolam. Ningun artista de kolam ha evaluado las imagenes.
- Resolucion fija de 64 x 64 pixeles; la demo amplia la imagen con bordes suavizados.
- No debe usarse para presentar las imagenes como kolams hechos a mano ni como obra de un artista.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre la calidad ni la originalidad de las salidas.
- No es un modelo de lenguaje: no tiene capacidades de texto, codigo, razonamiento ni multilingues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-journey-india/kolam-kala-dcgan
- Modelo VAE relacionado: https://huggingface.co/ai-journey-india/kolam-kala-vae
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ai-journey-india/kolam-kala
- Repositorio del proyecto (carpeta 03-kolam-kala): https://github.com/bhaveshvinodpatil20/ai-journey/tree/main/03-kolam-kala
- Generador de datos de entrenamiento: https://github.com/bhaveshvinodpatil20/ai-journey/blob/main/03-kolam-kala/src/kolam_gen.py
- Notebook de evaluacion: https://github.com/bhaveshvinodpatil20/ai-journey/blob/main/03-kolam-kala/notebooks/03_evaluation.ipynb
- Paper DCGAN: https://arxiv.org/abs/1511.06434
