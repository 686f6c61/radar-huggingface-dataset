# CompVis/StaDy

## Resumen

StaDy (Static-Dynamic) es un modelo de transferencia de movimiento desarrollado por CompVis en la Universidad Ludwig Maximilian de Múnich (LMU) y el Munich Center for Machine Learning (MCML), presentado en NeurIPS 2026. El modelo factoriza una escena en dos componentes independientes: una representación estática (la apariencia de la imagen fuente) y una representación dinámica (el movimiento extraído de un par de fotogramas de referencia), mediante un esquema de coincidencia de verosimilitudes (likelihood matching).

El sistema se compone de un codificador de movimiento basado en DINOv2 ViT-L/14 con registros, un decodificador de flow matching que combina la representación de movimiento con la imagen fuente para generar el siguiente fotograma, y un juego de regularización que evita que el embedding de movimiento capture la apariencia del objetivo. El repositorio pesa 4,0 GB e incluye dos checkpoints preentrenados: `openworld` (3,37 GB) para movimiento en escenas abiertas y `celebv` (637 MB) para rostros, además de un conjunto de datos procedural de formas en movimiento para entrenamiento.

La relevancia de StaDy radica en que permite transferir movimiento entre escenas sin necesidad de que el sujeto o el fondo coincidan, lo que lo hace útil para animación, edición de vídeo y generación de contenido controlado. El modelo se distribuye bajo licencia no especificada en la información disponible y requiere Python 3.11 o superior con PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de movimiento DINOv2 ViT-L/14 con registros + decodificador de flow matching + autoencoder TAESD |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen/vídeo, no de texto) |
| Tipos de cuantizacion | No disponible (se menciona bfloat16 autocast opcional para entrenamiento) |
| Idiomas soportados | No aplica (modelo de imagen) |
| Licencia | No disponible (se remite a LICENSE en el repositorio) |
| Formato de pesos | Checkpoints PyTorch (.pt) |
| Resolucion de entrada | 256 × 256 (dimensiones espaciales divisibles por 16) |
| Dimension del embedding de movimiento | 96 (por defecto en entrenamiento); CelebV: [B, 1, 64, 8]; openworld: [B, 1, 2, 768] |
| Tamano del repositorio | 4,0 GB |

## Arquitectura y entrenamiento

StaDy se basa en una arquitectura de factorización estático-dinámica. Un codificador de movimiento, construido sobre DINOv2 ViT-L/14 con registros, observa un par de fotogramas y produce una representación de movimiento. Un decodificador de flow matching combina esa representación con la imagen fuente para generar el siguiente fotograma. El componente clave es un juego de regularización (likelihood matching) que penaliza que el embedding de movimiento transporte información de apariencia del objetivo de forma independiente a la fuente, lo que permite transferir movimiento entre escenas con apariencias distintas.

El entrenamiento se puede realizar sobre el conjunto de datos procedural de formas en movimiento incluido en el repositorio (pares de fotogramas RGB de 256 × 256 con círculos, cuadrados, triángulos y elipses que rebotan y rotan sobre fondos muestreados independientemente). El entrenamiento usa el modelo completo con un embedding de movimiento de 96 dimensiones y batch size de uno por GPU por defecto, con soporte para `torchrun` multi-GPU y autocast en bfloat16. El repositorio incluye dos checkpoints preentrenados: `openworld` (3,37 GB) y `celebv` (637 MB), descargables automáticamente vía Torch Hub sin necesidad de token de Hugging Face.

## Capacidades

- Extracción de movimiento a partir de un par de fotogramas de vídeo (representación latente de movimiento).
- Transferencia de movimiento: aplicar el movimiento extraído de un vídeo de referencia a una imagen fuente distinta, preservando la apariencia del receptor.
- Generación del siguiente fotograma mediante decodificación por flow matching con número de pasos configurable (por defecto 50).
- Modelo especializado en rostros (`celebv`) y modelo de propósito general para escenas abiertas (`openworld`).
- Entrenamiento desde cero o reanudación sobre el conjunto procedural de formas en movimiento.
- Soporte de inferencia en GPU con PyTorch y carga vía Torch Hub.
- No es un modelo de texto: no soporta generación de lenguaje, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- **Animación de retratos**: usar el checkpoint `celebv` para transferir expresiones y movimientos faciales de un vídeo de referencia a una fotografía estática, generando un fotograma animado con la apariencia del sujeto receptor. Adecuado porque el modelo separa explícitamente el movimiento de la identidad.
- **Edición de vídeo con control de movimiento**: extraer el movimiento de una secuencia de referencia y aplicarlo a un plano distinto para reutilizar coreografías o trayectorias de cámara sin regrabar. La factorización estático-dinámica permite cambiar el fondo y el sujeto.
- **Generación de datos sintéticos para entrenamiento**: entrenar el modelo sobre el conjunto procedural de formas en movimiento para generar pares de fotogramas etiquetados que sirvan como datos de aumento para modelos de seguimiento o predicción de movimiento.
- **Prototipado de efectos visuales**: generar el siguiente fotograma de una escena a partir de una imagen fuente y un par de fotogramas de referencia, útil para previsualizar transiciones en pipelines de postproducción.
- **Investigación en representaciones de movimiento**: utilizar los embeddings de movimiento (96 dimensiones, o [B, 1, 64, 8] en CelebV) como características para tareas downstream como clasificación de acciones o recuperación de vídeo.
- **Transferencia de movimiento entre dominios**: aplicar el movimiento de un vídeo de escena abierta (`openworld`) a una imagen de un dominio distinto, aprovechando que el regularizador evita que el embedding dependa de la apariencia del objetivo.
- **Benchmarking de modelos de flow matching**: el repositorio incluye el objetivo de entrenamiento completo en `model.py`, lo que permite usarlo como base para experimentos comparativos con otros decodificadores generativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita. El checkpoint `openworld` pesa 3,37 GB y `celebv` 637 MB, por lo que la inferencia en precisión completa requiere al menos ~4 GB de VRAM para `openworld` y ~1 GB para `celebv`, más el overhead de DINOv2 ViT-L/14 y TAESD.
- **GPU recomendadas**: no se especifican modelos concretos. El código usa `device="cuda"` y soporta `torchrun` multi-GPU para entrenamiento.
- **Consumer GPU**: el checkpoint `celebv` (637 MB) es viable en GPUs de consumo con 4-8 GB de VRAM; `openworld` (3,37 GB) requiere al menos 8 GB. No se confirma compatibilidad con GPUs concretas.
- **Opciones de despliegue**: PyTorch nativo vía Torch Hub (`torch.hub.load("CompVis/StaDy", ...)`), API directa (`StaDy.from_pretrained`) y entrenamiento con `train.py` (soporte multi-GPU con `torchrun`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen).
- **Latencia y throughput**: no disponibles. La generación usa 50 pasos de flow matching por defecto, configurable mediante el parámetro `steps`.
- **Requisitos de software**: Python 3.11 o superior, PyTorch y torchvision para la versión de CUDA correspondiente, dependencias en `requirements.txt`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StaDy (CompVis) | Transferencia de movimiento imagen-a-imagen | No disponible | No aplica | No disponible | Pesos en Hugging Face (4,0 GB) |
| WhatMoves (CompVis) | Transferencia de movimiento | No disponible | No aplica | No disponible | Repositorio GitHub citado como inspiración del layout |
| Modelos de image-to-image genéricos | Edición de imagen | Variable | No aplica | Variable | No disponible |

No se dispone de datos comparativos de rendimiento entre StaDy y alternativas en la información proporcionada. El único modelo comparable mencionado explícitamente es WhatMoves, del mismo grupo CompVis, cuya estructura de release inspiró la de StaDy, pero no se ofrecen métricas conjuntas.

## Limitaciones y advertencias

- **Licencia no especificada**: la información disponible no indica la licencia; el repositorio remite a un archivo LICENSE. Antes de uso comercial es imprescindible revisar dicho archivo.
- **Resolución limitada**: las dimensiones espaciales deben ser divisibles por 16 y el ejemplo usa 256 × 256; no se documenta soporte para resoluciones mayores.
- **Dependencia de checkpoints externos**: requiere descargar DINOv2 ViT-L/14 con registros y el autoencoder TAESD en el primer uso, lo que añade dependencias de red y almacenamiento.
- **Riesgo de artefactos generativos**: al ser un modelo de flow matching, la generación puede producir artefactos o inconsistencias temporales; no se documentan métricas de fidelidad.
- **Sesgos**: no se documentan sesgos conocidos, pero el checkpoint `celebv` está entrenado en un dominio facial concreto y puede no generalizar a otras demografías o condiciones de iluminación.
- **Sin soporte de texto ni multilingüe**: no es aplicable a tareas de lenguaje; no debe evaluarse como modelo de lenguaje.
- **Documentación incompleta**: no hay arXiv publicado (marcado como "coming soon"), no hay resultados de benchmarks y no se especifican requisitos de VRAM ni latencias.
- **Madurez**: el modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica un release reciente sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/CompVis/StaDy
- Página del proyecto: https://compvis.github.io/StaDy/
- Paper (PDF): https://compvis.github.io/StaDy/assets/paper.pdf
- arXiv: no disponible (marcado como "coming soon")
- DINOv2: https://github.com/facebookresearch/dinov2
- minDinoV2: https://github.com/cloneofsimo/minDinoV2
- TAESD: https://github.com/madebyollin/taesd
- Hugging Face Diffusers: https://github.com/huggingface/diffusers
- WhatMoves: https://github.com/CompVis/WhatMoves
