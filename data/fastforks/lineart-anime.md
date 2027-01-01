# fastforks/lineart-anime

## Resumen

`lineart-anime` es un preprocesador de deteccion de bordes para ControlNet 1.1, empaquetado por el proyecto fastforks a partir de los pesos originales de lllyasviel/Annotators. Su funcion es convertir una ilustracion de estilo anime en un mapa de lineas limpio (line art) que despues se usa como condicionamiento en pipelines de generacion de imagen (ControlNet, ComfyUI). El modelo es un U-Net pix2pix con 8 niveles, normalizacion por instancias y 54 millones de parametros.

El repositorio en Hugging Face contiene unicamente la model card y los metadatos: no aloja pesos. fastforks descarga los pesos del autor original (netG.pth) y los verifica contra un SHA-256 documentado. Esta pensado para ejecutarse en GPU (CUDA, PyTorch) dentro del ecosistema de preprocesadores de ControlNet, con backend portable y backend de kernels optimizados.

Su relevancia practica es acotada pero clara: ofrece una implementacion reproducible, con benchmarks publicos y verificacion de paridad numerica frente al codigo original, de un preprocesador muy usado en flujos de trabajo de generacion de imagen. La licencia de los pesos no permite uso comercial, lo que restringe su aplicacion a investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net pix2pix, 8 niveles, instance norm |
| Parametros totales | 54 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen H x W >= 32, padding a multiplos de 32) |
| Tipos de cuantizacion | no disponible (ejecucion en fp16 y fp32) |
| Idiomas soportados | no disponible (no aplica, tarea de imagen a imagen) |
| Licencia | codigo MIT; pesos con LicenseRef-none, uso comercial no permitido |
| Formato de pesos | netG.pth (PyTorch checkpoint, no alojado en este repo) |

## Arquitectura y entrenamiento

El modelo es una red U-Net de tipo pix2pix con 8 niveles de resolucion y normalizacion por instancias, disenada originalmente como preprocesador de ControlNet 1.1 dentro de `controlnet_aux` (detector `LineartAnimeDetector`, equivalente a "Anime Lineart" en ComfyUI). Toma una imagen RGB y devuelve un mapa de lineas `[H, W]` en el rango [0, 1], donde 1 indica linea. La resolucion de entrada admite cualquier dimension mayor o igual a 32 px, redondeada a multiplos de 32; se ha probado hasta 1080x1920.

El entrenamiento se realizo sobre ilustraciones anime y sus correspondientes dibujos lineales segun la descripcion de ControlNet 1.1, aunque la tarjeta indica que la composicion exacta del dataset no esta detallada para estos checkpoints. No se menciona uso de RLHF, DPO ni tecnicas de refuerzo, al tratarse de una tarea supervisada de traduccion imagen a imagen. La innovacion del empaquetado fastforks esta en el rendimiento: ofrece implementacion portable, kernels optimizados, `torch.compile` y exportacion a ONNX/TensorRT, con paridad numerica verificada frente al codigo original (error absoluto medio <= 0.00016 y p99 <= 0.0013 en GPU fp16).

## Capacidades

- Deteccion de bordes y generacion de line art a partir de imagenes en estilo anime.
- Salida de mapa de lineas en [0, 1] a la misma resolucion de la entrada, apta como condicionamiento de ControlNet.
- Preprocesador para pipelines de imagen a imagen (ControlNet, ComfyUI).
- Ejecucion en GPU CUDA con PyTorch, con backends portable y kernels.
- Compatibilidad con `torch.compile`, ONNX y TensorRT para despliegue acelerado.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Generacion de ilustraciones anime controladas: el modelo extrae el line art de una imagen de referencia y se usa como condicionamiento en ControlNet para que el modelo generativo respete la composicion original.
- Limpieza de bocetos en produccion artistica: convertir fotogramas o dibujos escaneados en line art uniforme de un solo trazo para su posterior coloreado automatizado.
- Flujos de trabajo en ComfyUI: encadenar el nodo "Anime Lineart" como preprocesador antes de una etapa de img2img o inpainting.
- Prototipado rapido en investigacion de vision por computador: obtener una referencia de bordes reproducible y verificada numericamente frente al codigo original para comparar metodos.
- Extraccion de contornos en video anime: procesar fotogramas individuales de forma estadisticamente rapida (3,04 ms a 1080x1920 con backend kernels en RTX 5060 Ti) antes de tareas de rotoscopia o interpolacion.
- Despliegue en servidor de inferencia: exportar a ONNX o TensorRT para integrar la deteccion de bordes en un microservicio de preprocesamiento de imagenes con baja latencia (1,54 ms a 1024x1024 en TensorRT fp16).

## Benchmarks y rendimiento

Resultados en BSDS500 test (correspondencia de fronteras oficial, tolerancia 0,0075 de la diagonal, 99 umbrales sobre predicciones de 8 bits sin afinado):

| Variante | Dataset | Original fp32 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| lineart-anime | BSDS500 test (200 imagenes), ODS / OIS / AP % | 38,40 / 41,95 / 23,84 | no disponible | 38,40 / 41,94 / 23,84 | no disponible |
| lineart-anime | BSDS500 test (primeras 75 imagenes), ODS / OIS / AP % | 38,23 / 41,73 / 23,76 | 38,24 / 41,69 / 23,76 | 38,23 / 41,71 / 23,76 | 38,24 / 41,69 / 23,76 |

Rendimiento en GPU RTX 5060 Ti 16 GB (sm_120), entrada sintetica 1080x1920:

| Modelo | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Aceleracion kernels vs portable | Memoria pico (MiB, alloc/reserved) original | Portable | Kernels |
|---|---|---|---|---|---|---|---|
| lineart-anime | 25,2 | 7,16 | 3,04 | 2,4x | 407 / 448 | 217 / 244 | 223 / 310 |

Otros datos de rendimiento:

| Entrada | Portable | torch.compile | TensorRT fp16 | Kernels | Preparacion compile | Preparacion ONNX + engine |
|---|---|---|---|---|---|---|
| 1024x1024 | 3,84 ms | 2,80 ms | 1,54 ms | 1,76 ms | 10,3 s | 13,4 s |
| 1080x1920 | 7,16 ms | 4,92 ms | 3,74 ms | 3,04 ms | 22,1 s | 16,6 s |

## Requisitos de hardware

- VRAM: aproximadamente 0,2 GiB de memoria pico asignada en fp16 para 1080x1920 (0,3 GiB reservada); entre 161 y 379 MiB segun backend y optimizacion.
- GPU recomendadas: cualquier GPU CUDA; los datos publicados se midieron en RTX 5060 Ti 16 GB. Con memoria tan reducida cabe en practicamente cualquier GPU consumer (GTX 1060 en adelante, RTX 3060, RTX 4090, etc.).
- Cabe sobradamente en GPU consumer: si, con menos de 0,5 GiB de VRAM.
- Opciones de despliegue: fastforks (backend portable y kernels), PyTorch con `torch.compile`, ONNX Runtime y TensorRT.
- Latencia: 7,16 ms por imagen a 1080x1920 con backend portable; 3,04 ms con kernels; 1,54 ms a 1024x1024 con TensorRT fp16. Arranque: 0,34-0,35 s de carga y 0,06-0,14 s para la primera llamada a 1024x1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lineart-anime (este) | 54 M | imagen >= 32 px, multiplos de 32 | ODS 38,40 % en BSDS500 | pesos LicenseRef-none, uso comercial no permitido | pesos en lllyasviel/Annotators |
| Otros preprocesadores de ControlNet (line art, HED, PiDiNet, TEED / Anyline) | no disponible | mapa de bordes `[H, W]` | no disponible en la informacion | varian; no disponible | incluidos en controlnet_aux y lllyasviel/Annotators |
| M-LSD | no disponible | devuelve segmentos de linea recta | no disponible | no disponible | incluido en controlnet_aux |

La informacion disponible menciona los preprocesadores de ControlNet (line art, HED, PiDiNet, TEED / Anyline, M-LSD) como alternativas del mismo paquete, pero no se publican sus numeros comparativos.

## Limitaciones y advertencias

- Licencia de pesos: LicenseRef-none, con uso comercial explicitamente indicado como no permitido. Para produccion comercial es necesario revisar la licencia original de lllyasviel/Annotators y de controlnet_aux.
- El modelo esta entrenado para ilustraciones de estilo anime: el rendimiento en imagenes fotorrealistas puede degradarse; los unicos datos de evaluacion son sobre BSDS500, que no es un dataset especifico de anime.
- La composicion exacta del dataset de entrenamiento no esta documentada en la tarjeta.
- El repo de Hugging Face no contiene pesos: la descarga depende de un enlace externo y de la verificacion SHA-256.
- Posibles sesgos derivados del dataset de ilustraciones anime (estilo, paleta, tipos de personaje); no se han cuantificado.
- Riesgo de alucinacion no aplica (no es un modelo generativo de texto), pero la deteccion de lineas puede omitir trazos debiles o generar ruido en zonas de textura.
- Es un componente auxiliar: no produce imagenes finales por si solo, requiere integrarse en un pipeline de ControlNet.
- Tier declarado como experimental en fastforks.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/lineart-anime
- Pesos originales (lllyasviel/Annotators): https://huggingface.co/lllyasviel/Annotators
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend: https://huggingface.co/fastforks/kernel-libs
- Codigo original (controlnet_aux): https://github.com/huggingface/controlnet_aux
- Licencia original (controlnet_aux, lineart_anime): https://github.com/huggingface/controlnet_aux/blob/b1aac318b15c4e65a21bc516dc236ad4bf593d46/src/controlnet_aux/lineart_anime/LICENSE
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Tarjeta de modelo (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/edges/models/lineart_anime/card.toml
