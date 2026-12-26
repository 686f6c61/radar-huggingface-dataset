# c2p-cmd/unigen

## Resumen

UniGen es un generador de imagenes incondicional de 25 millones de parametros desarrollado por el usuario c2p-cmd, publicado en Hugging Face y disenado para producir imagenes de 32x32 pixeles en cuatro estilos distintos: garabatos de QuickDraw, fotos de CIFAR-10, digitos de MNIST y prendas de Fashion-MNIST. El usuario elige el estilo y la clase, y puede mezclar dos clases (por ejemplo, gato y pajaro) para obtener mezclas.

Tecnicamente es un modelo de flow matching con 25 M de parametros que parte de ruido aleatorio y genera la imagen en 20 pasos. Su interes principal no es la calidad, sino la portabilidad: incluye pesos en fp32 y fp16 para MLX (Mac e iPhone), un checkpoint en safetensors para PyTorch y una version cuantizada a 8 bits compilada para el DPU del FPGA AMD KRIA KR260 con Vitis AI 2.5.

Es un modelo de investigacion y demostracion de flujo de trabajo completo (entrenamiento, despliegue en movil y en FPGA de bajo consumo), no un generador de proposito general. El repositorio ocupa 0,2 GB y se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching sobre red convolucional (detalle de bloques no disponible) |
| Parametros totales | 25 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (generacion de imagen condicionada por estilo y clase) |
| Tipos de cuantizacion | fp32, fp16 y 8 bits (este ultimo compilado para DPUCZDX8G_ISA1_B4096) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch), pesos MLX (fp32/fp16) y modelo compilado para Vitis AI 2.5 (kr260) |

## Arquitectura y entrenamiento

UniGen es un modelo de flow matching de 25 millones de parametros que opera sobre imagenes de 32x32. La generacion parte de ruido aleatorio y se resuelve en 20 pasos de integracion; la fuerza de guiado (guidance) es configurable por estilo (2,0 para CIFAR-10, 1,1 para QuickDraw y 1,0 para el resto). Los pesos fp32 y fp16 incluyen las capas BatchNorm fusionadas en las convoluciones, por lo que no cargan directamente en el codigo de PyTorch, que usa el checkpoint separado de `pytorch/`.

El entrenamiento se realizo en 8 horas sobre una unica RTX PRO 6000 con AdamW, dropout de 0,13 y media movil exponencial de los pesos. Los datos de entrenamiento son CIFAR-10, MNIST, Fashion-MNIST y 20 clases de Quick, Draw! (Google, CC BY 4.0). El autor verifico con 10.000 muestras de CIFAR-10 que las imagenes generadas estan aproximadamente tan cerca de fotos no vistas como de fotos de entrenamiento, lo que indica que el modelo no copia los datos en general.

Para el despliegue en FPGA existe una version cuantizada a 8 bits compilada para el DPU del KR260 (`DPUCZDX8G_ISA1_B4096`, Vitis AI 2.5), con un paquete de 26 MB que incluye los ficheros que necesita su demo.

## Capacidades

- Generacion de imagenes incondicionales de 32x32 pixeles en cuatro estilos: QuickDraw, CIFAR-10, MNIST y Fashion-MNIST.
- Seleccion de estilo y clase mediante condicionamiento; `config.json` lista las clases disponibles de cada estilo.
- Mezcla de dos clases (por ejemplo, gato y pajaro) para obtener combinaciones, aunque el resultado son mezclas difusas y no hibridos limpios.
- Ejecucion en Mac e iPhone mediante MLX, en Python con PyTorch y en la placa FPGA AMD KRIA KR260.
- Inferencia por lotes (hasta 16 imagenes simultaneas en M3 Pro).
- No soporta tool calling, agentes, razonamiento multimodal, vision, audio ni generacion de texto: es exclusivamente un generador de imagenes.

## Casos de uso

- Demostracion de flow matching en docencia: el modelo es lo bastante pequeno (25 M de parametros, 8 horas de entrenamiento en una GPU) como para reproducir el pipeline completo desde cero y explicar los 20 pasos de integracion y el guiado.
- Prueba de conceptos de despliegue en movil: los pesos fp16 de 46 MB y la app de iPhone/Mac del repositorio permiten prototipar generacion de imagenes local sin nube ni conexion.
- Validacion de aceleracion en FPGA edge: la version de 8 bits para KR260 dibuja una imagen CIFAR-10 en 0,30 s con 8,9 W de consumo total de la placa, util para experimentos de inferencia de bajo consumo en hardware reconfigurable.
- Generacion de datos sinteticos de apoyo para tareas de vision de baja resolucion: con las clases de CIFAR-10, MNIST y Fashion-MNIST se pueden ampliar conjuntos de entrenamiento de clasificadores pequenos, siempre que se acepte la calidad limitada.
- Experimentos de mezcla de clases: permite estudiar como un modelo condicional de bajo coste combina atributos de dos categorias (gato y pajaro) en una sola imagen.
- Integracion en el demo web del repositorio sobre KR260: el flujo con Streamlit y Vitis AI 2.5 sirve como plantilla para llevar otros modelos pequenos a un flujo MLX + Vitis AI.

## Benchmarks y rendimiento

FID calculado sobre 10.000 imagenes por estilo con 20 pasos (menor es mejor):

| | CIFAR-10 | QuickDraw | MNIST | Fashion-MNIST |
|---|---|---|---|---|
| Imagenes reales reservadas | 3,2 | 0,9 | 1,2 | 1,5 |
| Precision completa | 12,3 | 1,7 | 1,4 | 4,4 |
| KR260, 8 bits | 16,0 | 16,9 | 32,1 | 8,0 |

Advertencias del autor sobre estos numeros: la fuerza de guiado se ajusto sobre las mismas imagenes de test, por lo que las puntuaciones son ligeramente optimistas; los valores de KR260 son mucho peores que los de precision completa, sobre todo en imagenes con fondo negro puro, aunque a la vista la diferencia media es de 2 a 5 niveles de 255 por pixel.

Velocidad:

| Dispositivo | Segundos por imagen CIFAR-10 |
|---|---|
| MacBook M3 Pro, media precision | 0,15 individual, 0,045 en lotes de 16 |
| KR260, 8 bits | 0,30, con 8,9 W de consumo total de placa |

En un iPhone se generaron 37 imagenes en unos 8 segundos (medicion manual).

## Requisitos de hardware

- VRAM: 25 M de parametros ocupan 88 MB en fp32 y 46 MB en fp16; la VRAM necesaria durante la inferencia es muy inferior a 1 GB en cualquier GPU convencional.
- GPU recomendadas: cualquier GPU moderna sirve; el checkpoint de PyTorch esta pensado para reentrenamiento, el modelo de referencia se entreno en una RTX PRO 6000.
- Consumer GPU: si, cualquiera; cabe holgadamente en iGPU, MacBook con chip M y iPhone.
- Despliegue: MLX (fp32 y fp16) en Mac e iPhone; Python con PyTorch y safetensors; Vitis AI 2.5 (VART y XIR) en la placa KR260 con DPUCZDX8G_ISA1_B4096, con una demo Streamlit.
- Latencia y throughput: 0,045 s por imagen en lotes de 16 en M3 Pro (fp16) y 0,30 s por imagen en KR260 a 8 bits.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Por categoria, los generadores incondicionales de 32x32 para CIFAR-10, MNIST o Fashion-MNIST (por ejemplo, basados en DDPM o en GAN) son los equivalentes directos, pero no hay datos de rendimiento comparativos en la informacion proporcionada.

| Modelo | Parametros | Tamano de imagen | Licencia | Despliegue | Datos de comparacion |
|---|---|---|---|---|---|
| UniGen | 25 M | 32x32 | MIT | MLX, PyTorch, KR260 | FID CIFAR-10 12,3 (fp32) |
| Alternativas de esta categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las imagenes son siempre de 32x32 pixeles; no hay generacion a mayor resolucion.
- En CIFAR-10, coches, barcos y caballos salen normalmente bien; gatos y perros son las clases mas debiles.
- Las combinaciones estilo-clase que no aparecieron juntas en entrenamiento (por ejemplo, una foto de una taza) normalmente no funcionan.
- La mezcla de dos clases produce mezclas difusas, no hibridos limpios.
- Los FID estan calculados con la fuerza de guiado ajustada sobre las mismas imagenes de test, por lo que son ligeramente optimistas.
- La version de 8 bits para KR260 degrada bastante el FID (hasta 32,1 en MNIST frente a 1,4 en precision completa), especialmente en fondos negros puros.
- No es un modelo de lenguaje: no genera texto ni responde a prompts en lenguaje natural.
- La licencia MIT cubre el codigo y los pesos, pero los datasets de entrenamiento (CIFAR-10, MNIST, Fashion-MNIST y Quick, Draw!) tienen sus propios terminos.
- Los pesos fp32 y fp16 llevan BatchNorm fusionada en las convoluciones, lo que impide cargarlos en el codigo de PyTorch.
- El uso en produccion queda limitado por la resolucion, la calidad y la ausencia de soporte multilingue o de prompts.

## Enlaces

- Hugging Face: https://huggingface.co/c2p-cmd/unigen
- Repositorio (codigo, apps de iPhone/Mac y demo de KR260): https://github.com/c2p-cmd/all_about_gans
- Demo KR260: https://github.com/c2p-cmd/all_about_gans/tree/master/unified/kr260/demo
- Dataset Quick, Draw!: https://github.com/googlecreativelab/quickdraw-dataset
- Datasets de entrenamiento: uoft-cs/cifar10, ylecun/mnist, zalando-datasets/fashion_mnist
- Paper: no disponible
- Blog del autor: no disponible
