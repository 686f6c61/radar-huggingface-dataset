# fastforks/lineart-anime

## Resumen

Lineart anime es un preprocesador de deteccion de bordes especializado en ilustraciones de estilo anime, integrado en el ecosistema ControlNet 1.1. Se trata de una U-Net pix2pix de 8 niveles con normalizacion por instancias y 54 millones de parametros que transforma una imagen de estilo anime en un dibujo de lineas limpio, utilizable como mapa de control para modelos de difusion tipo ControlNet. El modelo original procede de lllyasviel (autor de ControlNet) y se distribuye a traves del paquete `controlnet_aux`; esta ficha corresponde al repositorio `fastforks/lineart-anime`, que no aloja pesos sino que actua como tarjeta de modelo y descriptor de variantes para el runtime fastforks.

El modelo resuelve un problema concreto dentro del pipeline de generacion de imagen controlada: extraer lineas de contorno estables y coherentes de una ilustracion anime para condicionar la generacion posterior. No es un modelo generativo ni un LLM, sino un extractor de caracteristicas de imagen (image-to-image) que produce un mapa de bordes `[H, W]` en el rango [0, 1]. Su relevancia actual radica en que permite reutilizar pesos ya establecidos (los de lllyasviel/Annotators) con implementaciones optimizadas (portable, kernels, torch.compile, TensorRT) y con verificacion de integridad mediante SHA-256.

La ficha describe un componente experimental de bajo coste computacional: 54 M de parametros, inferencia en milisegundos y un consumo de memoria que ronda los 200-400 MiB para resoluciones de hasta 1080x1920. No dispone de datos de idiomas ni de contexto textual, ya que opera exclusivamente sobre imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net pix2pix, 8 niveles, normalizacion por instancias |
| Parametros totales | 54 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, sin contexto textual) |
| Tipos de cuantizacion | fp32 y fp16 (precision de ejecucion); no se documentan cuantizaciones enteras |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | other / no-licence-stated; uso comercial: no |
| Formato de pesos | netG.pth (PyTorch); pesos no alojados en este repositorio |

## Arquitectura y entrenamiento

La arquitectura es una U-Net pix2pix con 8 niveles de profundidad y normalizacion por instancias, disenada para traduccion imagen-a-imagen. Recibe una imagen RGB y devuelve un mapa de lineas y bordes `[H, W]` en [0, 1], donde 1 indica presencia de linea. La entrada puede ser de cualquier tamano H x W mayor o igual a 32, con padding hasta un multiplo de 32; se ha probado hasta 1080x1920 en fp16 sobre una RTX 5060 Ti de 16 GB, con un pico de memoria asignada de 0,2 GiB (0,3 GiB reservada).

Los pesos son los originales de lllyasviel/Annotators (ControlNet 1.1), identificados por el SHA-256 `ccabdcc3f5cf...`. La model card indica que ControlNet 1.1 describe el modelo de line art anime como entrenado sobre ilustraciones anime y sus correspondientes dibujos de lineas, aunque no se detalla el numero de tokens ni la composicion exacta del dataset. No se documenta RLHF, DPO ni tecnicas de alineacion, al no tratarse de un modelo de lenguaje. La innovacion destacable no esta en la arquitectura sino en el runtime: fastforks ofrece backends `portable` y `kernels`, con paridad verificada frente al codigo original (diferencia maxima absoluta menor o igual a 0,002 en CPU fp32; error medio menor o igual a 0,02 y p99 menor o igual a 0,25 en GPU fp16).

## Capacidades

- Extraccion de line art a partir de imagenes de estilo anime, generando un mapa de bordes binario continuo en [0, 1].
- Deteccion de bordes y contornos con salida a la resolucion de entrada (padded a multiplo de 32).
- Integracion como preprocesador de ControlNet 1.1 (equivalente a `LineartAnimeDetector` de `controlnet_aux` y al nodo "Anime Lineart" de ComfyUI).
- Compatibilidad con los backends `portable` y `kernels` del runtime fastforks.
- Aceleracion mediante `torch.compile` y TensorRT (fp16), con reducciones de latencia documentadas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, por no ser un modelo de lenguaje.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla del procesamiento de imagen.

## Casos de uso

- Preprocesado para ControlNet en generacion de imagen: se extrae el line art de una ilustracion anime y se usa como mapa de control para condicionar un modelo de difusion, manteniendo la composicion y los contornos originales.
- Limpieza y vectorizacion de bocetos: a partir de un dibujo o ilustracion con ruido, el modelo produce un mapa de lineas limpio que puede servir de base para entintado digital o conversion a vectores.
- Pipelines de animacion 2D: extraccion automatizada de lineas por fotograma para tareas de reentintado, interpolacion o restauracion, gracias a su latencia de milisegundos por imagen.
- Herramientas de edicion grafica: integracion en plugins o nodos de ComfyUI para ofrecer al usuario una previsualizacion inmediata del line art antes de aplicar un ControlNet.
- Generacion de datasets de pares imagen-linea: produccion masiva de pares (ilustracion, dibujo de lineas) para entrenar o evaluar otros modelos de extraccion de bordes o de difusion controlada.
- Prototipado e investigacion en vision por computador: evaluacion de tecnicas de deteccion de bordes sobre BSDS500 con un modelo ligero de 54 M de parametros y bajo consumo de memoria.
- Despliegue en hardware de consumo: ejecucion en GPU consumer (por ejemplo, RTX 5060 Ti de 16 GB) con un pico de memoria inferior a 0,4 GiB, lo que permite coexistir con otros modelos en la misma GPU.

## Benchmarks y rendimiento

Resultados de precision sobre BSDS500 (correspondencia de fronteras oficial, tolerancia 0,0075 de la diagonal, 99 umbrales, predicciones de 8 bits sin adelgazamiento):

| Variante | Dataset | original fp32 (ODS / OIS / AP %) | portable fp32 | kernels |
|---|---|---|---|---|
| lineart-anime | BSDS500 test (200 imagenes) | 38,40 / 41,95 / 23,84 | 38,40 / 41,94 / 23,84 | no disponible |
| lineart-anime | BSDS500 test (primeras 75 imagenes) | 38,23 / 41,73 / 23,76 | 38,23 / 41,71 / 23,76 | 38,24 / 41,69 / 23,76 |

Rendimiento y memoria (RTX 5060 Ti 16 GB, sm_120; entrada sintetica 1080x1920):

| Modelo | Tiempo original (ms) | Tiempo portable (ms) | Tiempo kernels (ms) | Aceleracion kernels vs portable | Memoria pico original (MiB, alloc/reserved) | portable | kernels |
|---|---|---|---|---|---|---|---|
| lineart-anime | 25,2 | 8,36 | 6,50 | 1,3x | 407 / 448 | 241 / 284 | 217 / 244 |

Aceleracion adicional con compilacion (entrada 1024x1024 y 1080x1920):

| Entrada | portable (ms) | torch.compile (ms) | TensorRT fp16 (ms) | kernels (ms) |
|---|---|---|---|---|
| 1024x1024 | 3,86 | 2,80 | 1,54 | 3,62 |
| 1080x1920 | 8,36 | 4,92 | 3,74 | 6,50 |

Tiempos de carga y primera llamada: carga de 0,74 s (original), 0,82 s (portable) y 0,54 s (kernels, 1024x1024); primera llamada de 0,04 s (original), 0,01 s (portable) y 0,13 s (kernels, 1024x1024). La preparacion de `torch.compile` requiere 10,3 s (1024x1024) y 22,1 s (1080x1920); la construccion de ONNX + engine TensorRT requiere 13,4 s y 16,6 s respectivamente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2-0,4 GiB de memoria pico del asignador de PyTorch segun resolucion y backend (241 MiB asignados / 284 MiB reservados en 1080x1920 con portable; 379-402 MiB con TensorRT incluyendo engine y torch).
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; los benchmarks se realizaron sobre RTX 5060 Ti 16 GB (sm_120). Para produccion de alto throughput, A100 o H100 no son necesarias por el reducido tamano del modelo, pero permitirian mayor paralelismo.
- Cabe holgadamente en GPU consumer: el modelo ocupa menos de 0,5 GiB, por lo que puede convivir con otros modelos en GPUs de 8 GB o superiores.
- Opciones de despliegue: runtime fastforks con backends `portable` y `kernels`; exportacion a ONNX y TensorRT; `torch.compile`; el codigo original de `controlnet_aux` como referencia.
- Latencia y throughput estimados: 3,86-8,36 ms por imagen en 1024x1024-1080x1920 con portable; 1,54-3,74 ms con TensorRT fp16; 3,62-6,50 ms con kernels. El throughput depende del batching y de la resolucion, pero a 1024x1024 en TensorRT se superan las 600 imagenes por segundo en teoria (1,54 ms por imagen en una sola GPU).

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / resolucion | Licencia | Uso comercial | Disponibilidad |
|---|---|---|---|---|---|---|
| lineart-anime (este) | 54 M | U-Net pix2pix (line art anime) | hasta 1080x1920 probado | other / no-licence-stated | no | pesos en lllyasviel/Annotators; runtime fastforks |
| HED (ControlNet preprocessor) | no disponible | Detector de bordes holistico | resolucion de entrada | no disponible | no disponible | incluido en controlnet_aux |
| PiDiNet (ControlNet preprocessor) | no disponible | Detector de bordes eficiente | resolucion de entrada | no disponible | no disponible | incluido en controlnet_aux |
| TEED / Anyline (ControlNet preprocessor) | no disponible | Detector de bordes | resolucion de entrada | no disponible | no disponible | incluido en controlnet_aux |

Los datos de parametros y licencia de HED, PiDiNet y TEED no se detallan en la informacion proporcionada; se listan como alternativas de la misma categoria (preprocesadores de bordes para ControlNet) sin cifras verificadas.

## Limitaciones y advertencias

- Licencia restrictiva: la licencia es "other" con nombre "no-licence-stated" y uso comercial marcado como "no". Es un paquete de uso en investigacion; debe revisarse el archivo LICENSE antes de cualquier otro uso.
- Los pesos no se alojan en este repositorio: fastforks los descarga desde lllyasviel/Annotators y los verifica por SHA-256, por lo que la disponibilidad depende de ese repositorio externo.
- Especializacion de dominio: el modelo esta entrenado para ilustraciones anime y sus line drawings; su comportamiento sobre fotografias u otros estilos no esta documentado y puede degradarse.
- Riesgo de alucinacion: al ser un extractor de bordes, puede generar lineas espurias o perder contornos finos en imagenes con bajo contraste, ruido o texturas complejas.
- Sin soporte de texto ni multilingue: no procesa prompts, instrucciones ni lenguaje natural.
- Paridad aproximada: en GPU fp16 el error medio absoluto es menor o igual a 0,02 y el p99 menor o igual a 0,25, lo que puede introducir diferencias visibles frente al original en casos limite.
- Entrada limitada: requiere H x W mayor o igual a 32 y padding a multiplo de 32; resoluciones muy altas no se han probado mas alla de 1080x1920.
- Sin datos de sesgo: no se documentan sesgos conocidos, pero al estar entrenado sobre un corpus no especificado de ilustraciones anime, puede heredar sesgos estilisticos y de representacion de ese corpus.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/lineart-anime
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Codigo original de controlnet_aux (commit fijado): https://github.com/huggingface/controlnet_aux/tree/b1aac318b15c
- Pesos del autor (lllyasviel/Annotators): https://huggingface.co/lllyasviel/Annotators
- Archivo LICENSE del modelo original: https://github.com/huggingface/controlnet_aux/blob/b1aac318b15c4e65a21bc516dc236ad4bf593d46/src/controlnet_aux/lineart_anime/LICENSE
- Documentacion de benchmarks de fastforks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Descriptor de variantes (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/edges/models/lineart_anime/card.toml
