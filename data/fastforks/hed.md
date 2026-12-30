# fastforks/hed

## Resumen

HED soft edges es un preprocesador de deteccion de bordes suaves para ControlNet 1.1, empaquetado por el proyecto fastforks bajo el identificador `fastforks/hed`. Se trata de la reimplementacion Apache-2.0 de lllyasviel de la red Holistically-Nested Edge Detection (HED) de Xie y Tu: una red de estilo VGG cuyas cinco salidas laterales se promedian para producir un mapa de bordes suave a partir de una imagen RGB, con transiciones mas limpias que el HED original. Es el mismo modelo que usa `controlnet_aux` bajo `HEDdetector` y ComfyUI como "HED Soft-Edge Lines".

El repositorio no aloja pesos: es una model card que describe como fastforks descarga los checkpoints del autor original (`ControlNetHED.pth`, alojado en `lllyasviel/Annotators`) y los verifica mediante SHA-256. La relevancia practica esta en el rendimiento medido: la implementacion portable con kernels reduce la inferencia de 1080x1920 a unos 4,87 ms frente a los 38,5 ms del codigo original, con un pico de memoria de 169-224 MiB en una RTX 5060 Ti de 16 GB. El modelo esta clasificado como tier experimental y sus salidas son mapas de lineas `[H, W]` en el rango [0, 1].

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional de estilo VGG con cinco salidas laterales promediadas (HED, reimplementacion de lllyasviel para ControlNet 1.1) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen); entrada de cualquier H x W >= 32, con relleno a multiplo de 32 |
| Tipos de cuantizacion | fp16 por defecto en GPU; fp32 en CPU y donde fp16 no es soportado; dispatch portable y kernels |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (codigo y pesos: `ControlNetHED.pth` con licencia Apache-2.0, uso comercial permitido) |
| Formato de pesos | `.pth` (PyTorch), descargado desde `lllyasviel/Annotators`; verificado por SHA-256 `5ca93762ffd6...` |

## Arquitectura y entrenamiento

La arquitectura corresponde a HED (Holistically-Nested Edge Detection), una red convolucional de estilo VGG que produce cinco salidas laterales a distintas profundidades; estas se agregan mediante promedio para generar un unico mapa de bordes suave. La variante empaquetada aqui es la reimplementacion Apache-2.0 de lllyasviel incluida en ControlNet 1.1 y `controlnet_aux` en el commit `b1aac318b15c`, orientada a un resultado mas suave que el HED original. La entrada es una imagen RGB y la salida es un mapa `[H, W]` en [0, 1] a la resolucion de entrada, donde 1 indica linea.

No se detalla el conjunto de entrenamiento de estos checkpoints concretos: la model card indica explicitamente que no se declara datos de entrenamiento para los pesos de `lllyasviel/Annotators`. Como referencia, el HED original de Xie y Tu se entrenó sobre BSDS500. No se reporta uso de RLHF ni DPO (no aplica en un modelo de vision). La innovacion tecnica en este paquete es la infraestructura: backends `portable` y `kernels`, compatibilidad con `torch.compile` y TensorRT, y paridad numerica verificada frente al codigo original (max |diff| <= 0,002 en CPU fp32; mean |diff| <= 0,0001 y p99 <= 0,001 en GPU fp16).

## Capacidades

- Deteccion de bordes suaves sobre imagenes RGB, devolviendo un mapa de lineas continuo en [0, 1].
- Generacion de mapas de line art y contornos aptos como preprocesador de ControlNet 1.1.
- Procesamiento a cualquier resolucion H x W >= 32 (con relleno a multiplo de 32); probado hasta 1080x1920.
- Ejecucion determinista con paridad numerica frente al codigo original en CPU y GPU.
- Backends seleccionables: `portable` (PyTorch), `kernels` (mayor velocidad) y `auto` (selecciona el mejor segun mediciones).
- Compatible con `torch.compile` y TensorRT (fp16) para reducir latencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de texto; no es un modelo de lenguaje.

## Casos de uso

- Preprocesado para ControlNet 1.1 en generacion condicionada por bordes: el modelo produce el mapa de lineas que alimenta al ControlNet, con la ventaja de bordes mas suaves que el HED original, adecuado para image-to-image en pipelines de difusion.
- Integracion en ComfyUI: corresponde exactamente al nodo "HED Soft-Edge Lines"; se usa como nodo de preprocesado previo a los modelos de difusion condicionados.
- Transcripcion de line art a imagen coloreada: partiendo de un dibujo o boceto, el mapa de bordes generado sirve para reconstruir la imagen final manteniendo la estructuras de trazos.
- Redimensionado de fotos reales con rellenos variables: los 4,87-11 ms por imagen a 1080x1920 permiten procesar lotes grandes en tiempo real o casi real.
- Extraccion de contornos para vision por computador: uso del mapa de bordes como etapa de preprocesado en deteccion de objetos, segmentacion o analisis de formas.
- Pipeline de control de calidad de diseno grafico: comparar el mapa de bordes extraido frente a referencias para detectar cambios de trazo en ilustraciones o maquetas.

## Benchmarks y rendimiento

Evaluacion en BSDS500 (correspondencia oficial de fronteras a 0,0075 de la diagonal, 99 umbrales, predicciones de 8 bits sin adelgazamiento):

| Variante | Dataset | Original fp32 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `hed@1` | BSDS500 test (200 imagenes), ODS / OIS / AP % | 61,96 / 63,49 / 61,47 | no disponible | 61,95 / 63,51 / 61,47 | no disponible |
| `hed@1` | BSDS500 test (75 primeras imagenes), ODS / OIS / AP % | 61,63 / 62,62 / 61,38 | 61,64 / 62,61 / 61,38 | 61,63 / 62,64 / 61,38 | 61,64 / 62,61 / 61,38 |

Rendimiento y memoria (RTX 5060 Ti 16 GB, fp16):

| Modelo | Resolucion | Original | Portable | Kernels | Compile | TensorRT |
|---|---|---|---|---|---|---|
| `hed` | 1080x1920 | 38,5 ms | 11,0 ms | 4,87 ms (2,2x vs portable) | 8,25 ms | 4,96 ms |
| `hed` | 1024x1024 | no disponible | 5,98 ms | 2,96 ms | 4,81 ms | 2,57 ms |

| Metricas de memoria (allocated / reserved, MiB) | Portable | Compile | Kernels | TensorRT |
|---|---|---|---|---|
| 1080x1920 | 192 / 224 | 197 / 224 | 169 / 224 | 259 / 280 |
| 1024x1024 | 120 / 146 | 137 / 166 | 107 / 126 | 170 / 178 |

Arranque: carga 0,16 s (portable y kernels); primera llamada 0,26 s (portable) / 0,20 s (kernels) a 1024x1024. Preparacion: `torch.compile` 9,37-11,7 s; ONNX + engine de TensorRT 11,6-13,9 s.

## Requisitos de hardware

- VRAM estimada: pico de 169-224 MiB a 1080x1920 en fp16 con el backend `kernels`; 107-126 MiB a 1024x1024. Con TensorRT, 259-280 MiB (incluye engine y torch).
- GPU recomendadas: cualquier GPU CUDA con fp16; las mediciones se realizaron en una NVIDIA GeForce RTX 5060 Ti 16 GB (sm_120).
- Cabe en GPUs de consumo: si, con menos de 1 GiB de VRAM efectivo se ejecuta sin problemas; es adecuado para GPUs de gama media y baja con 4 GB o mas.
- Opciones de despliegue: libreria `fastforks` (`edges.load("hed")`), backend `portable` o `kernels`, optimizacion con `torch.compile` y exportacion a ONNX + TensorRT.
- Latencia y throughput estimados: 4,87 ms por imagen a 1080x1920 con `kernels` (equivalente a mas de 200 imagenes por segundo en teoria, sin contar transferencias); 5,98 ms a 1024x1024 en portable.
- CPU: soportado en float32 con paridad frente al original (max |diff| <= 0,002), aunque el rendimiento en CPU no esta cuantificado.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion de salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| HED soft edges (este, `fastforks/hed`) | HED reimplementado, bordes suaves | [H, W] en [0, 1] a resolucion de entrada | Apache-2.0 | Descarga de pesos desde `lllyasviel/Annotators`; integrado en `controlnet_aux` |
| HED original (`controlnet_aux` HEDdetector) | HED de lllyasviel | Mapa de bordes | Apache-2.0 | Disponible en `controlnet_aux` |
| Line art / PiDiNet / TEED (mencionados en la model card) | Preprocesadores de ControlNet | Mapas de lineas | no disponible en esta informacion | en `controlnet_aux` |
| M-LSD (mencionado) | Deteccion de segmentos rectos | Lineas y segmentos | no disponible en esta informacion | en `controlnet_aux` |

El modelo comparado directamente es el HED original de `controlnet_aux`: la model card reporta paridad numerica (ODS/OIS/AP practicamente identicos en BSDS500) con una mejora de 2,2x en velocidad a 1080x1920 y menor memoria en los backends `portable` y `kernels`. No hay datos comparativos de calidad frente a PiDiNet, TEED o M-LSD en la informacion disponible.

## Limitaciones y advertencias

- Tier experimental segun la propia model card; conviene validar en produccion antes de adoptarlo.
- No es un modelo de lenguaje: no genera texto ni soporta idiomas; no tiene ventana de contexto como tal.
- La model card no declara datos de entrenamiento para estos checkpoints, por lo que no se pueden evaluar sesgos de datos con precision.
- El repositorio `fastforks/hed` no contiene pesos: requiere descargar `ControlNetHED.pth` desde `lllyasviel/Annotators` y verificar el SHA-256 para evitar checkpoints manipulados.
- Riesgo de alucinacion: no aplica a generacion de texto, pero el mapa de bordes puede producir falsas lineas en zonas de textura o ruido.
- La resolucion de entrada debe ser multiplo de 32 tras el relleno; resoluciones extremas o inferiores a 32 no estan soportadas.
- La cuantizacion a lower precision que fp16 no esta reportada; la paridad numerica solo esta verificada en fp16 y fp32.
- Licencia Apache-2.0 permite uso comercial, pero la model card recomienda revisar las cadenas originales que se conservan tal cual y comprobar la licencia de los pesos antes de cualquier otro uso.
- Las metricas de memoria se midieron con el asignador de PyTorch y solo en una GPU concreta (RTX 5060 Ti, sm_120); otros entornos pueden variar.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/hed
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Pesos originales (lllyasviel/Annotators): https://huggingface.co/lllyasviel/Annotators
- Checkpoint directo: https://huggingface.co/lllyasviel/Annotators/resolve/982e7edaec38759d914a963c48c4726685de7d96/ControlNetHED.pth
- `card.toml` con hashes SHA-256: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/edges/models/hed/card.toml
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Codigo original de controlnet_aux (commit fijado): https://github.com/huggingface/controlnet_aux/blob/b1aac318b15c4e65a21bc516dc236ad4bf593d46/src/controlnet_aux/hed/__init__.py
