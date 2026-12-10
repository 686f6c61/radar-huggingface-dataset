# fastforks/hed

## Resumen

HED soft edges (ControlNet 1.1) es un preprocesador de deteccion de bordes suaves que forma parte del conjunto de herramientas de ControlNet 1.1. Se trata de la reimplementacion Apache-2.0 de lllyasviel del detector de bordes HED (holistically-nested edge detection) de Xie y Tu, una red de estilo VGG cuyas cinco salidas laterales se promedian para producir un mapa de bordes suave. El modelo acepta una imagen RGB y devuelve un mapa de lineas/bordes en el rango [0, 1] a la resolucion de entrada, donde el valor 1 indica linea.

Este repositorio concreto, publicado por el usuario fastforks, no contiene pesos: es unicamente una model card que documenta como descargar los pesos originales desde el repositorio de lllyasviel (Annotators) y verificarlos mediante SHA-256. La libreria fastforks se encarga de la descarga, la comprobacion de integridad y la ejecucion del modelo con distintos backends (portable y kernels).

El modelo es relevante en el ecosistema de generacion de imagenes controlada, ya que actua como preprocesador de ControlNet para condicionar modelos de difusion a partir de los contornos de una imagen de referencia. Su tamano reducido, su licencia Apache-2.0 y su capacidad de ejecutarse en GPU de consumo lo hacen util para pipelines de image-to-image y para la generacion de line art.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de estilo VGG con cinco salidas laterales (HED, holistically-nested edge detection) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp32 y fp16 (segun la documentacion de fastforks); no se documentan cuantizaciones de 8 o 4 bits |
| Idiomas soportados | no disponible (no aplica, modelo de vision) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pth` (PyTorch); los pesos no se alojan en este repositorio |
| Tamano de entrada | cualquier H x W >= 32, con padding a multiplo de 32 |
| Salida | mapa de bordes `[H, W]` float32 en [0, 1] |
| Backends | portable, kernels |
| Pipeline | image-to-image |

## Arquitectura y entrenamiento

El modelo implementa HED (holistically-nested edge detection), una arquitectura de estilo VGG en la que una red troncal convolucional produce cinco mapas de bordes laterales a distintas escalas que posteriormente se fusionan (promediandose) para obtener un unico mapa de bordes suave. Esta variante de ControlNet 1.1 acepta entrada RGB y genera bordes mas suaves que el HED original, lo que la hace adecuada como preprocesador para ControlNet.

En cuanto a los datos de entrenamiento, la model card indica que no se especifican para estos checkpoints (lllyasviel/Annotators, ControlNet 1.1). El HED original de Xie y Tu se entrena sobre BSDS500, pero este modelo reentrenado no declara sus datos. No se documentan fases de RLHF, DPO ni tecnicas de alineacion, al tratarse de un modelo discriminativo de vision y no de un modelo generativo de lenguaje.

## Capacidades

- Deteccion de bordes y contornos suaves a partir de una imagen RGB de entrada.
- Generacion de mapas de lineas (line art) utilizables como condicionamiento en ControlNet.
- Salida a la misma resolucion que la entrada, con valores normalizados en [0, 1].
- Soporte de imagenes de cualquier tamano H x W >= 32 (con padding a multiplo de 32); probado hasta 1080x1920.
- Ejecucion en fp32 y fp16, con backends portable y kernels.
- Compatibilidad con torch.compile y TensorRT para aceleracion de inferencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo thinking, vision multimodal ni audio.

## Casos de uso

- Preprocesado para ControlNet en generacion de imagenes: el modelo produce el mapa de bordes suaves que se pasa como condicionamiento a un modelo de difusion para conservar la estructura de una imagen de referencia en tareas de image-to-image.
- Generacion de line art para ilustracion: a partir de una fotografia se obtiene un mapa de lineas que puede usarse como base para colorear o para estilizar ilustraciones.
- Integracion en ComfyUI: corresponde al nodo "HED Soft-Edge Lines", de modo que puede insertarse directamente en flujos de trabajo de generacion de imagenes en dicha interfaz.
- Extraccion de contornos en pipelines de vision por computador: el mapa de bordes puede alimentar etapas posteriores de segmentacion, deteccion de formas o registro de imagenes.
- Prototipado rapido en GPU de consumo: con un pico de memoria de 0,2 GiB a 1080x1920 en fp16, cabe en tarjetas como la RTX 5060 Ti de 16 GB y permite iterar sin infraestructura dedicada.
- Aceleracion en produccion con TensorRT: los benchmarks documentan 2,57 ms por imagen a 1024x1024 con TensorRT fp16, adecuado para procesar lotes de imagenes en servicios de generacion.
- Investigacion en deteccion de bordes: al ser una reimplementacion verificada contra el codigo original (max |diff| <= 0,002 en CPU fp32), sirve como referencia reproducible para experimentos academicos.

## Benchmarks y rendimiento

Precision en el conjunto de test de BSDS500 (200 imagenes), metrica de correspondencia oficial de fronteras con tolerancia de 0,0075 de la diagonal y 99 umbrales sobre predicciones de 8 bits sin adelgazamiento:

| Variante | Dataset | Original fp32 (ODS / OIS / AP %) | Portable fp32 | Kernels |
|---|---|---|---|---|
| hed | BSDS500 test (200 imagenes) | 61,96 / 63,49 / 61,47 | 61,95 / 63,51 / 61,47 | no disponible |
| hed | BSDS500 test (primeras 75 imagenes) | 61,63 / 62,62 / 61,38 | 61,63 / 62,64 / 61,38 | 61,64 / 62,61 / 61,38 |

Rendimiento y memoria (RTX 5060 Ti 16 GB, sm_120; entrada sintetica 1080x1920):

| Metrica | Original | Portable | Kernels |
|---|---|---|---|
| Tiempo (ms) | 38,5 | 11,3 | 8,25 |
| Aceleracion vs portable | no aplica | no aplica | 1,4x |
| Memoria pico asignada / reservada (MiB) | 300 / 324 | 187 / 224 | 193 / 264 |

Aceleracion adicional (1024x1024): portable 6,02 ms; torch.compile 4,81 ms; TensorRT fp16 2,57 ms; kernels 4,44 ms. A 1080x1920: portable 11,3 ms; compile 8,25 ms; TensorRT fp16 4,96 ms; kernels 8,25 ms. Tiempos de preparacion: compilacion en frio 9,37 s (1024x1024) y 11,7 s (1080x1920); construccion de ONNX + engine 11,6 s y 13,9 s respectivamente.

Paridad con el codigo original: en CPU float32 la diferencia maxima absoluta es <= 0,002; en GPU float16 la diferencia media es <= 0,02 y el p99 <= 0,25.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,2 GiB de pico a 1080x1920 en fp16 (187 MiB asignados, 224 MiB reservados en el backend portable); 117 MiB asignados a 1024x1024.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; los benchmarks se realizaron en una RTX 5060 Ti de 16 GB (sm_120).
- Cabe holgadamente en GPU de consumo: si, en tarjetas con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: libreria fastforks (backends portable y kernels), exportacion a ONNX y TensorRT, y torch.compile; tambien es accesible a traves de controlnet_aux y ComfyUI.
- Latencia: 11,3 ms a 1080x1920 en portable y 8,25 ms con kernels; 2,57 ms a 1024x1024 con TensorRT fp16.
- Arranque: carga del modelo en 0,18-0,31 s; primera llamada en 0,01-0,12 s segun backend.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada / salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| HED soft edges (este) | Deteccion de bordes suaves (HED) | RGB / mapa de bordes [0,1] | Apache-2.0 | Pesos en lllyasviel/Annotators |
| Line art (ControlNet 1.1) | Deteccion de line art | RGB / mapa de lineas | Apache-2.0 (pesos de lllyasviel) | Pesos en lllyasviel/Annotators |
| PiDiNet (ControlNet 1.1) | Deteccion de bordes | RGB / mapa de bordes | Apache-2.0 (pesos de lllyasviel) | Pesos en lllyasviel/Annotators |
| TEED / Anyline (ControlNet 1.1) | Deteccion de bordes | RGB / mapa de bordes | Apache-2.0 (pesos de lllyasviel) | Pesos en lllyasviel/Annotators |

No se dispone de datos comparativos de precision o latencia frente a estas alternativas en la informacion proporcionada; la model card unicamente menciona que forman parte del mismo conjunto de preprocesadores de ControlNet.

## Limitaciones y advertencias

- Este repositorio no contiene pesos: es solo una model card; la libreria fastforks descarga los pesos desde lllyasviel/Annotators y los verifica por SHA-256.
- Los datos de entrenamiento de estos checkpoints no estan declarados, lo que limita el analisis de sesgos y de cobertura del dominio.
- Riesgo de bordes incompletos o ruidosos en imagenes con bajo contraste, texturas complejas o iluminacion adversa, inherente a la deteccion de bordes.
- La salida es un mapa de bordes, no una imagen final: requiere un modelo de difusion u otra etapa posterior para generar imagenes.
- La licencia del codigo es Apache-2.0 y la de los pesos tambien se declara Apache-2.0 con uso comercial permitido, pero la model card advierte que se trata de un paquete de uso de investigacion y recomienda revisar las cadenas de licencia originales antes de cualquier otro uso.
- El modelo ha sido probado hasta 1080x1920; resoluciones muy superiores no estan validadas y pueden incrementar el uso de memoria.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingues.
- El estado de la variante se etiqueta como "experimental" en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/hed
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend kernels: https://huggingface.co/fastforks/kernels
- Codigo original (controlnet_aux): https://github.com/huggingface/controlnet_aux
- Repositorio de pesos del autor: https://huggingface.co/lllyasviel/Annotators
- Pesos ControlNetHED.pth: https://huggingface.co/lllyasviel/Annotators/resolve/982e7edaec38759d914a963c48c4726685de7d96/ControlNetHED.pth
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Evidencia de licencia (controlnet_aux): https://github.com/huggingface/controlnet_aux/blob/b1aac318b15c4e65a21bc516dc236ad4bf593d46/src/controlnet_aux/hed/__init__.py
- Fichero card.toml con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/edges/models/hed/card.toml
