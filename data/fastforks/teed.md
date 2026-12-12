# fastforks/teed

## Resumen

TEED (Tiny and Efficient Edge Detector) es una red neuronal muy compacta disenada para extraer mapas de bordes suaves a partir de una imagen RGB. El modelo original procede de Soria et al. (ICCV 2023 workshops) y se ha popularizado como preprocesador de ControlNet (`TEEDdetector` en `controlnet_aux`) y como nodo "TEED Soft-Edge Lines" en ComfyUI. Esta ficha corresponde al repositorio `fastforks/teed`, que no aloja pesos: es una model card que documenta la integracion del detector en la libreria fastforks, con verificacion de los pesos de los autores mediante SHA-256.

La relevancia practica del modelo esta en su tamano: 58 000 parametros, lo que permite ejecutarlo a resolucion 1080x1920 en pocos milisegundos y con un consumo de memoria en torno a 122-146 MiB. Esto lo hace idoneo como paso de preprocesado en pipelines de generacion de imagen (ControlNet, line art, img2img) donde la latencia del detector de bordes no debe dominar el coste total.

La integracion de fastforks ofrece tres backends (`portable`, `kernels` y compilacion via `torch.compile` o TensorRT) y publica mediciones de velocidad, memoria y precision frente al codigo original. La licencia del codigo es MIT, pero los datos de entrenamiento (BIPED) son de uso no comercial, un matiz importante que se detalla en las advertencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional ligera para deteccion de bordes (TEED, Soria et al., ICCV 2023 workshops) |
| Parametros totales | 58 000 (58 k) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp16 (por defecto en GPU), fp32; backend `kernels`; exportacion ONNX/TensorRT |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT (codigo); pesos MIT; datos de entrenamiento BIPED de uso no comercial |
| Formato de pesos | `.pth` (checkpoint PyTorch de los autores, `teed_5_model.pth`); no se alojan en este repositorio |
| Entrada | imagen RGB unica, cualquier H x W >= 32 (padding a multiplo de 32) |
| Salida | mapa de bordes `[H, W]` float32 en [0, 1], 1 = linea, a la resolucion de entrada |
| Backends | `portable`, `kernels` |

## Arquitectura y entrenamiento

TEED es una red convolucional extremadamente compacta (58 k parametros) que produce cuatro salidas intermedias cuyo promedio se convierte en un mapa de bordes suave, cuantizado por defecto a unos pocos niveles. El modelo se entreno sobre el dataset BIPED (Barcelona Images for Perceptual Edge Detection), un conjunto orientado a deteccion perceptual de bordes. No se documentan en la informacion disponible detalles sobre el numero de imagenes, la composicion exacta del dataset ni el uso de tecnicas de refinamiento posteriores.

La integracion de fastforks no modifica la arquitectura: descarga los pesos originales del repositorio de los autores, los valida contra un SHA-256 registrado en `card.toml` y ofrece implementaciones `portable` (PyTorch) y `kernels` (kernels especificos). Ademas, documenta paridad numerica con el codigo original: en CPU float32 la diferencia maxima absoluta es <= 0.002, y en GPU float16 el error medio absoluto es <= 0.02 con p99 <= 0.25 sobre la salida `edges`.

## Capacidades

- Deteccion de bordes y generacion de mapas de lineas a partir de una imagen RGB.
- Salida de mapa suave (`soft edge`) util como preprocesador de ControlNet (line art, HED, PiDiNet, TEED/Anyline).
- Resolucion de entrada flexible: cualquier H x W >= 32, con padding automatico a multiplo de 32.
- Ejecucion en CPU (float32) y GPU (float16 por defecto).
- Backend `kernels` con aceleracion moderada (1,1x frente a `portable` en 1080x1920).
- Compatibilidad con `torch.compile` y exportacion a TensorRT/ONNX.
- No soporta texto, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision.

## Casos de uso

- Preprocesado para ControlNet: el modelo genera el mapa de bordes que alimenta a un ControlNet de line art o soft edge en flujos de img2img, con latencia de 2-4 ms a 1024x1024 o 1080x1920, por lo que no penaliza el pipeline de difusion.
- Nodos en ComfyUI: se integra como "TEED Soft-Edge Lines" para condicionar la generacion de imagenes a partir de bocetos o fotografias, manteniendo la estructura de la escena original.
- Extraccion de line art para ilustracion: convierte fotografias en mapas de lineas utilizables como base para coloreado o entintado en flujos de produccion artistica.
- Segmentacion y vision por computador clasica: el mapa de bordes sirve como entrada para deteccion de contornos, segmentacion basada en bordes o generacion de mascaras en pipelines de postproduccion.
- Procesado por lotes en servidores modestos: con 122-146 MiB de pico y 58 k parametros, se puede ejecutar en GPUs de consumo (por ejemplo, RTX 5060 Ti 16 GB) procesando muchas imagenes por segundo.
- Despliegue en el borde (edge computing): el reducido tamano y la exportacion a ONNX/TensorRT permiten ejecutarlo en dispositivos con recursos limitados para preprocesado en tiempo real.
- Comparacion y validacion de preprocesadores: sirve como referencia ligera frente a HED o PiDiNet en la seleccion de preprocesadores para un pipeline de ControlNet.

## Benchmarks y rendimiento

Precision en BSDS500 (protocolo oficial, tolerancia 0,0075 de la diagonal, 99 umbrales, predicciones de 8 bits sin adelgazamiento):

| Variante | Dataset | Original fp32 (ODS / OIS / AP %) | Portable fp32 | Kernels |
|---|---|---|---|---|
| `teed` | BSDS500 test (200 imagenes) | 53,18 / 56,46 / 48,54 | 53,18 / 56,47 / 48,54 | no disponible |
| `teed` | BSDS500 test (primeras 75 imagenes) | 51,58 / 54,40 / 47,90 | 51,58 / 54,41 / 47,90 | 51,58 / 54,34 / 47,89 |

Velocidad y memoria (RTX 5060 Ti 16 GB, sm_120; imagen sintetica 1080x1920):

| Modelo | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Aceleracion kernels vs portable | Memoria pico original (MiB, alloc/reserved) | Portable | Kernels |
|---|---|---|---|---|---|---|---|
| `teed` | 29,6 | 4,09 | 3,83 | 1,1x | 149 / 184 | 122 / 146 | 122 / 146 |

Rendimiento con compilacion (1024x1024 y 1080x1920):

| Entrada | Portable | torch.compile | TensorRT (fp16) | Kernels | Preparacion compile | ONNX + engine |
|---|---|---|---|---|---|---|
| 1024x1024 | 2,54 ms | 1,10 ms | 0,799 ms | 2,43 ms | 9,06 s | 12,5 s |
| 1080x1920 | 4,09 ms | 1,58 ms | 1,95 ms | 3,83 ms | 13,7 s | 13,7 s |

Arranque y primera llamada:

| Modelo | Carga original (s) | Portable (s) | Kernels (s) | Primera llamada original (s) | Portable (s) | Kernels (s) |
|---|---|---|---|---|---|---|
| `teed` | 0,13 | 0,16 | 0,16 | 0,08 | 0,01 | 0,44 |

## Requisitos de hardware

- VRAM estimada: en torno a 122-146 MiB de memoria pico en GPU a 1080x1920 (fp16); 68-88 MiB a 1024x1024.
- GPU recomendadas: cualquier GPU con soporte CUDA; las mediciones publicadas usan una RTX 5060 Ti 16 GB (sm_120). Para TensorRT se recomienda una GPU con soporte de TensorRT.
- Cabe holgadamente en GPU de consumo: el modelo ocupa menos de 200 MiB, por lo que cualquier GPU moderna (RTX 3060 en adelante, o incluso integradas con CUDA) es suficiente.
- Opciones de despliegue: libreria `fastforks` (`pip install fastforks`), backend `portable` (PyTorch), backend `kernels`, `torch.compile`, exportacion ONNX + TensorRT. Tambien es accesible a traves de `controlnet_aux` (commit `b1aac318b15c`) y ComfyUI.
- Latencia y throughput: 2,54 ms a 1024x1024 y 4,09 ms a 1080x1920 en `portable`; 0,799 ms y 1,95 ms con TensorRT fp16; 1,10 ms y 1,58 ms con `torch.compile`. La primera llamada tarda 0,01 s en `portable` y 0,44 s en `kernels` (a 1024x1024).

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Contexto / entrada | Notas |
|---|---|---|---|---|---|
| TEED (`fastforks/teed`) | 58 k | CNN de bordes | MIT (codigo y pesos); datos BIPED no comerciales | Imagen RGB, H x W >= 32 | Muy ligero; 2-4 ms a 1080x1920; integrado en controlnet_aux y ComfyUI |
| HED | no disponible en la informacion | CNN de bordes | no disponible | Imagen RGB | Preprocesador de ControlNet mas pesado; no se dispone de datos comparativos en esta ficha |
| PiDiNet | no disponible en la informacion | CNN de bordes | no disponible | Imagen RGB | Preprocesador de ControlNet; no se dispone de datos comparativos en esta ficha |
| M-LSD | no disponible en la informacion | Detector de lineas rectas | no disponible | Imagen RGB | Devuelve segmentos de linea recta ademas del mapa de bordes; no se dispone de datos comparativos en esta ficha |

## Limitaciones y advertencias

- El repositorio no contiene pesos: es solo una model card. La libreria fastforks descarga los pesos de los autores y los valida por SHA-256, por lo que la disponibilidad depende de los enlaces originales.
- Los datos de entrenamiento (BIPED) son de uso no comercial. Aunque el codigo y los pesos se declaran MIT, conviene revisar las condiciones antes de un uso comercial en produccion.
- El modelo es un detector de bordes: no genera texto, no razona y no soporta tool calling ni agentes. Cualquier expectativa en ese sentido es erronea.
- La salida es un mapa de bordes cuantizado por defecto a pocos niveles; para aplicaciones que requieran bordes finos puede ser necesario ajustar el posprocesado.
- La precision en GPU float16 presenta un error medio absoluto de hasta 0,02 y p99 de hasta 0,25 respecto al codigo original; para maxima fidelidad numerica conviene usar CPU float32 (diferencia maxima <= 0,002).
- El backend `kernels` solo acelera ligeramente (1,1x) frente a `portable`; `torch.compile` y TensorRT ofrecen mayores ganancias a costa de tiempo de preparacion (9-13 s).
- No se documentan sesgos especificos ni tasas de alucinacion (no aplica a un detector de bordes), pero la calidad del mapa depende del dominio de la imagen de entrada.
- La informacion disponible no incluye datos sobre el numero de imagenes de entrenamiento ni sobre posibles sesgos del dataset BIPED.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/teed
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Codigo original de controlnet_aux (commit `b1aac318b15c`): https://github.com/huggingface/controlnet_aux
- Repositorio original de TEED: https://github.com/xavysp/TEED
- Pesos originales (`teed_5_model.pth`): https://raw.githubusercontent.com/xavysp/TEED/40fa4b1391dc6424f88989d0ca75d5b592c8681d/checkpoints/BIPED/5/5_model.pth
- Licencia original de TEED: https://github.com/xavysp/TEED/blob/40fa4b1391dc6424f88989d0ca75d5b592c8681d/LICENSE
- Checkpoints BIPED: https://github.com/xavysp/TEED/tree/40fa4b1391dc6424f88989d0ca75d5b592c8681d/checkpoints/BIPED/5
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- `card.toml` con hashes SHA-256: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/edges/models/teed/card.toml
