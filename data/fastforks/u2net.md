# fastforks/u2net

## Resumen

U²-Net es un modelo de segmentación de objetos salientes (salient object detection) y matting publicado originalmente por Qin et al. en Pattern Recognition (2020). Este repositorio, `fastforks/u2net`, no aloja pesos: es una model card que documenta la integración del modelo en la librería fastforks, que descarga los pesos originales de los autores y los verifica mediante SHA-256. El modelo produce una máscara alfa `[H, W]` en el rango [0, 1] que separa primer plano de fondo, lo que lo convierte en la base del removedor de fondos por defecto de rembg.

La arquitectura emplea una estructura U anidada de dos niveles: seis bloques residuales U (RSU) en el codificador y cinco en el decodificador, con un mapa sigmoide fusionado a 320 x 320. Existen tres variantes: `u2net` y `u2netp` (1,1 M de parámetros, entrenados sobre DUTS-TR con 10 553 imágenes) para segmentación de objetos salientes, y `u2net-human-seg`, especializado en segmentación de personas mediante el Supervisely Person Dataset.

Su relevancia actual reside en que fastforks ofrece backends optimizados (`portable` y `kernels`) que aceleran la inferencia hasta 3,1 veces respecto al código original y reducen el uso de memoria, con paridad de precisión verificada frente a la implementación de referencia. Está pensado para tareas de recorte y eliminación de fondo en producción con requisitos de latencia bajos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U²-Net: estructura U anidada de dos niveles con bloques residuales U (RSU), 6 en codificador y 5 en decodificador |
| Parametros totales | 1,1 M (variante `u2netp`); no disponible para `u2net` y `u2net-human-seg` |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp16 y fp32 (según backends); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pth` (PyTorch), descargados desde enlaces de los autores; no alojados en el repo |

## Arquitectura y entrenamiento

U²-Net es una red convolucional con una estructura en U anidada de dos niveles. El codificador contiene seis bloques RSU (residual U-blocks) y el decodificador cinco, con conexiones de salto y una fusión final que genera un mapa sigmoide a 320 x 320. La salida es una máscara alfa a la resolución de entrada, donde 1 indica primer plano. Admite entradas de cualquier tamaño H x W mayor o igual a 32, con padding a múltiplos de 32.

Las variantes `u2net` y `u2netp` se entrenaron sobre DUTS-TR (10 553 imágenes) para detección de objetos salientes; `u2net-human-seg` se entrenó sobre el Supervisely Person Dataset para segmentación de personas. La model card no detalla el número total de tokens ni si hubo etapas de refinamiento posteriores. La innovación destacable de esta integración es el backend `kernels`, que aplica optimizaciones específicas y logra aceleraciones de 3,1x (u2net) y 5,1x (u2netp) frente al código original, además de soporte para `torch.compile` y TensorRT.

## Capacidades

- Segmentación de objetos salientes y eliminación de fondo: genera una máscara alfa binaria o continua a partir de una imagen RGB.
- Matting con guía de trimap: los modelos guiados por trimap aceptan una entrada adicional con regiones de fondo, desconocido y primer plano.
- Segmentación de personas: la variante `u2net-human-seg` está especializada en figuras humanas.
- Procesamiento a resolución variable: acepta cualquier H x W mayor o igual a 32, con padding a múltiplos de 32.
- Inferencia en fp16 y fp32, con backend `portable` y backend `kernels` optimizado.
- Compatibilidad con `torch.compile` y TensorRT para despliegue de baja latencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- Eliminación de fondo en e-commerce: procesar catálogos de producto para generar imágenes con fondo transparente; el modelo produce máscaras alfa precisas a resolución completa y admite lotes de imágenes de tamaños variables.
- Recorte automático en herramientas de diseño: integrar el modelo en editores gráficos para separar sujetos del fondo en un solo paso, con latencia de 5,18 ms por imagen 1080x1920 en el backend `kernels`.
- Segmentación de personas en videoconferencia: usar `u2net-human-seg` para aislar al hablante y aplicar fondos virtuales en tiempo real, gracias a su bajo consumo de memoria (161 MiB en `kernels`).
- Preprocesado para pipelines de visión: generar máscaras de primer plano antes de tareas de detección, reconocimiento o reconstrucción 3D, reduciendo el ruido de fondo.
- Automatización de retoque fotográfico: producir máscaras alfa para composición de capas en flujos de postproducción, con paridad de precisión verificada frente al código original (MAE 0,1484 en DIS-VD).
- Procesamiento por lotes en servidores con GPU consumer: desplegar en una RTX 5060 Ti 16 GB procesando imágenes de hasta 3000x4000 con un pico de 0,8 GiB, lo que permite alta concurrencia.
- Generación de datasets de segmentación: usar las máscaras como etiquetas preliminares para entrenar otros modelos, con la ventaja de que los pesos son Apache-2.0 y permiten uso comercial.

## Benchmarks y rendimiento

Datos de precisión sobre DIS5K validation (DIS-VD, 235 imágenes), MAE / max F-beta con beta² = 0,3:

| Variante | Original fp32 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|
| `u2net` | 0,1484 / 0,5278 | 0,1485 / 0,5270 | 0,1484 / 0,5278 | 0,1485 / 0,5273 |
| `u2netp` | 0,1533 / 0,5374 | 0,1531 / 0,5391 | 0,1533 / 0,5374 | 0,1531 / 0,5405 |
| `u2net-human-seg` | 0,1717 / 0,3264 | 0,1717 / 0,3265 | 0,1717 / 0,3264 | 0,1717 / 0,3266 |

Rendimiento en matting sintético a 1080x1920 (RTX 5060 Ti 16 GB, sm_120):

| Modelo | Tiempo original | Portable | Kernels | Aceleración kernels vs original | Memoria pico (MiB, alloc/reserved) kernels |
|---|---|---|---|---|---|
| `u2net` | 15,9 ms | 9,77 ms | 5,18 ms | 3,1x | 161 / 236 |
| `u2net-human-seg` | 16,0 ms | 10,0 ms | 5,14 ms | 3,1x | 161 / 236 |
| `u2netp` | 14,8 ms | 15,1 ms | 2,92 ms | 5,1x | 72 / 124 |

Con TensorRT (fp16) a 1080x1920: `u2net` 3,07 ms, `u2net-human-seg` 3,08 ms, `u2netp` 1,87 ms. El tiempo de compilación de TensorRT es de 36,0 s, 34,7 s y 26,1 s respectivamente.

## Requisitos de hardware

- VRAM estimada: 161 MiB de memoria pico asignada con el backend `kernels` para `u2net` y `u2net-human-seg` a 1080x1920; 72 MiB para `u2netp`. Con el backend `portable`, 240 MiB y 139 MiB respectivamente.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; los benchmarks se realizaron en una RTX 5060 Ti 16 GB (sm_120).
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GiB de VRAM libre; incluso en GPUs de gama baja.
- Opciones de despliegue: librería fastforks con backends `portable` y `kernels`, `torch.compile` y TensorRT. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de visión).
- Latencia y throughput: 5,18 ms por imagen 1080x1920 con `kernels` en `u2net`; 3,07 ms con TensorRT. Carga del modelo: 1,37 s con `kernels`, 0,49 s con `portable`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Precisión (DIS-VD MAE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `u2net` (este repo) | 1,1 M (`u2netp`) | cualquier H x W mayor o igual a 32 | 0,1484 | Apache-2.0 | pesos vía enlaces de autores |
| `u2net-human-seg` | no disponible | cualquier H x W mayor o igual a 32 | 0,1717 | Apache-2.0 | pesos vía enlaces de autores |
| `u2netp` | 1,1 M | cualquier H x W mayor o igual a 32 | 0,1533 | Apache-2.0 | pesos vía enlaces de autores |

No se dispone en la información proporcionada de datos de otros modelos comparables (por ejemplo, BiRefNet o MODNet) más allá de la referencia al protocolo de evaluación de BiRefNet.

## Limitaciones y advertencias

- Este repositorio no contiene pesos: es solo una model card; la descarga y verificación de pesos depende de enlaces externos de los autores.
- La licencia del código original se registra tal cual (paquete de uso de investigación); conviene revisarla antes de cualquier uso distinto al comercial permitido por Apache-2.0 en los pesos.
- El modelo está entrenado para objetos salientes y personas; su rendimiento puede degradarse en escenarios con múltiples sujetos, objetos poco contrastados o fondos complejos.
- `u2net-human-seg` obtiene un MAE notablemente peor en DIS-VD (0,1717) que `u2net` (0,1484), lo que refleja su especialización y su menor generalidad.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling ni razonamiento; no debe evaluarse con métricas de NLP.
- Riesgo de alucinación no aplica en el sentido habitual, pero pueden aparecer máscaras incorrectas en imágenes ambiguas o con iluminación extrema.
- El backend `kernels` requiere compilación y tiene un tiempo de carga mayor (1,37 s frente a 0,49 s de `portable`); TensorRT añade hasta 36 s de compilación inicial.
- No se documentan sesgos demográficos ni de otro tipo en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/u2net
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels para backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original U²-Net: https://github.com/xuebinqin/U-2-Net (commit `ac7e1c817eca`)
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Pesos `u2net.pth`: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1ao1ovG1Qtx4b7EoskHXmi2E9rp5CHLcZ
- Pesos `u2net_human_seg.pth`: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1m_Kgs91b21gayc2XLW0ou8yugAIadWVP
- Pesos `u2netp.pth`: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1rbSTGKAE-MTxBYHd-51l2hMOQPT_7EPy
