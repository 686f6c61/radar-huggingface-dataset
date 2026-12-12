# fastforks/mlsd

## Resumen

M-LSD (Mobile Line Segment Detector) es un detector de segmentos de linea recta disenado para ejecutarse en tiempo real sobre imagenes RGB. El modelo fue propuesto por Gu et al. en AAAI 2022 y este repositorio, `fastforks/mlsd`, es una ficha de integracion dentro del ecosistema fastforks que no aloja pesos propios: descarga los pesos originales del autor (checkpoint `mlsd_large_512_fp32.pth`) y los verifica mediante SHA-256.

El modelo resuelve la deteccion de bordes y line-art para su uso como preprocesador de ControlNet. Devuelve tanto los segmentos de linea recta como un mapa de lineas de 1 pixel de grosor, que es exactamente la entrada que espera el modelo MLSD de ControlNet. Es, por tanto, una pieza de infraestructura en pipelines de image-to-image y generacion condicionada por estructura.

La arquitectura es una MobileNetV2 que predice centros de segmento y desplazamientos de puntos finales. El checkpoint se ejecuta a 512 pixeles de lado corto en su configuracion de referencia. Su relevancia actual radica en que fastforks ofrece backends portables y optimizados con kernels, con paridad numerica verificada frente al codigo original y aceleraciones medibles en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (detector de segmentos de linea, Gu et al., AAAI 2022) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp32, fp16 (soportados en los backends portable y kernels); TensorRT fp16/fp32 |
| Idiomas soportados | no disponible (modelo de vision, independiente de idioma) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | `.pth` (PyTorch); exportacion a ONNX y TensorRT documentada |

## Arquitectura y entrenamiento

El modelo es una red convolucional basada en MobileNetV2 que predice, para cada punto de una rejilla, la probabilidad de ser centro de un segmento y los desplazamientos hacia sus dos puntos finales. A partir de esas predicciones se reconstruyen los segmentos rectos y se genera un mapa de lineas de 1 pixel. El checkpoint de referencia es `mlsd_large_512_fp32.pth`, entrenado segun el paper original sobre el dataset Wireframe (Huang et al. 2018, sin licencia declarada). La model card no detalla el numero de tokens ni la composicion exacta del dataset de entrenamiento.

La innovacion practica de este repositorio no esta en el modelo sino en la infraestructura de ejecucion: fastforks implementa backends `portable` y `kernels`, con paridad numerica verificada frente al codigo original (error maximo absoluto <= 0.002 en CPU fp32; error medio <= 0.02 y p99 <= 0.25 en GPU fp16). Ademas se documenta exportacion a ONNX y TensorRT, con tiempos de compilacion de 11,4-12,2 s y aceleraciones de hasta 1,8x sobre el backend portable con `torch.compile`.

## Capacidades

- Deteccion de segmentos de linea recta en imagenes RGB.
- Generacion de mapas de bordes y line-art de 1 pixel en rango [0, 1] al tamano de entrada.
- Salida compatible con el preprocesador MLSD de ControlNet y con el nodo "M-LSD Lines" de ComfyUI.
- Entrada de cualquier resolucion H x W >= 32, con padding a multiplo de 32.
- Ejecucion en backends `portable` (PyTorch) y `kernels` (optimizado), con seleccion automatica del backend preferido.
- Exportacion a ONNX y TensorRT para despliegue de baja latencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual.

## Casos de uso

- Preprocesado para ControlNet MLSD: se pasa una fotografia de arquitectura o interior y el modelo devuelve el mapa de lineas que condiciona la generacion de imagenes con estructura preservada.
- Generacion de line-art para ilustracion: a partir de una imagen de referencia se obtiene un mapa de bordes limpio que sirve como base para colorear o estilizar en pipelines de difusion.
- Extraccion de estructura en diseno de interiores: deteccion de lineas de paredes, marcos y mobiliario para tareas de remodelacion asistida por IA.
- Digitalizacion de bocetos y planos: conversion de fotografias de planos arquitectonicos en segmentos rectos vectorizables.
- Automatizacion en ComfyUI: uso del nodo "M-LSD Lines" dentro de grafos de generacion de imagen para condicionar por estructura sin intervencion manual.
- Procesado por lotes de baja latencia: con 7,7-9,3 ms por imagen a 1080x1920 en una RTX 5060 Ti, es viable procesar grandes volumenes de imagenes en pipelines de produccion.
- Investigacion en vision por computador: evaluacion de detectores de linea sobre YorkUrban con protocolo reproducible (sAP@5/@10/@15).

## Benchmarks y rendimiento

Precision en YorkUrban test (102 imagenes), segmentos de linea, sAP@5 / @10 / @15 %:

| Variante | original fp32 | portable | portable fp32 | kernels | portable + torch.compile | TensorRT |
|---|---|---|---|---|---|---|
| `mlsd` | 6,69 / 13,44 / 17,01 | 6,65 / 13,37 / 16,92 | 6,69 / 13,44 / 17,02 | 6,66 / 13,35 / 16,96 | 6,66 / 13,35 / 16,94 | 6,69 / 13,44 / 17,02 |

Rendimiento a 1080x1920 (RTX 5060 Ti 16 GB, sm_120):

| Metrica | original | portable | kernels |
|---|---|---|---|
| Tiempo (ms) | 35,6 | 9,33 | 7,73 |
| Memoria pico asignada / reservada (MiB) | 185 / 212 | 127 / 170 | 127 / 148 |

Rendimiento a 1024x1024:

| Metrica | portable | torch.compile | TensorRT |
|---|---|---|---|
| Tiempo (ms) | 7,65 | 4,61 | 5,75 (fp32) |
| Memoria pico asignada / reservada (MiB) | 72 / 90 | 101 / 130 | 295 / 310 |

Tiempos de arranque: carga 0,17-0,57 s segun backend; primera llamada 0,01-0,49 s.

## Requisitos de hardware

- VRAM estimada: 0,1 GiB pico asignado a 1080x1920 en fp16 (0,2 GiB reservado); 72 MiB a 1024x1024.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1060, RTX 3060, RTX 4060 y RTX 5060 Ti.
- GPU recomendadas: RTX 5060 Ti 16 GB (referencia de las mediciones), cualquier GPU con soporte CUDA y sm_120 o superior para los kernels optimizados.
- Despliegue: fastforks (backend portable o kernels), PyTorch nativo, ONNX Runtime, TensorRT, integracion en ComfyUI y controlnet_aux.
- Latencia: 7,7-9,3 ms por imagen a 1080x1920; 4,6-7,6 ms a 1024x1024 segun backend.
- Throughput estimado: del orden de 100-130 imagenes por segundo a 1080x1920 en una RTX 5060 Ti con backend kernels (calculo derivado de la latencia medida).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M-LSD (este) | Detector de segmentos | no disponible (MobileNetV2) | no aplica | Apache-2.0 | Pesos via fastforks / lhwcv |
| HED | Detector de bordes | no disponible (VGG) | no aplica | no disponible | controlnet_aux |
| PiDiNet | Detector de bordes | no disponible | no aplica | no disponible | controlnet_aux |
| TEED / Anyline | Detector de bordes | no disponible | no aplica | no disponible | controlnet_aux |

M-LSD se distingue de HED, PiDiNet y TEED por devolver segmentos de linea recta ademas del mapa de bordes, lo que lo hace adecuado para estructuras arquitectonicas y geometrias rigidas. Los datos de parametros y precision de los competidores no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no aloja pesos: depende de enlaces externos al autor original, lo que introduce un riesgo de disponibilidad a largo plazo.
- El modelo esta marcado como "experimental" en la model card.
- Dataset de entrenamiento (Wireframe) sin licencia declarada, lo que puede afectar a la trazabilidad legal en produccion.
- La model card advierte que la licencia original es "research-use package" y recomienda verificar los terminos antes de cualquier otro uso, pese a que el codigo y los pesos figuran como Apache-2.0.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling ni razonamiento.
- La precision en YorkUrban es modesta (sAP@5 de 6,69 %), por lo que no es adecuado para tareas que requieran deteccion de lineas de alta exactitud.
- La ruta TensorRT medida usa preprocesado PyTorch y decodificacion de lineas, lo que anade dependencias fuera del motor.
- No hay informacion sobre sesgos, ya que es un modelo de vision de bajo nivel.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/mlsd
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels fastforks: https://huggingface.co/fastforks/kernels
- Codigo original controlnet_aux: https://github.com/huggingface/controlnet_aux
- Repositorio original de pesos: https://github.com/lhwcv/mlsd_pytorch
- Pesos: https://raw.githubusercontent.com/lhwcv/mlsd_pytorch/2312205254e66911703decf775f626995d260f17/models/mlsd_large_512_fp32.pth
- Licencia original: https://github.com/lhwcv/mlsd_pytorch/blob/2312205254e66911703decf775f626995d260f17/LICENSE
- Benchmarks fastforks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Paper M-LSD (Gu et al., AAAI 2022): no disponible en la informacion proporcionada
