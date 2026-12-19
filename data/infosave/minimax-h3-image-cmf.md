# infosave/MiniMax-H3-Image-cmf

## Resumen

MiniMax-H3-Image-cmf es una versión cuantizada del modelo de difusión MiniMax-H3-Image de MiniMaxAI, distribuida por el usuario infosave en formato CMF (un contenedor propio del motor de inferencia cortiq, escrito en Rust y sin dependencias de Python ni de frameworks de machine learning). El modelo original resuelve generación de imagen a partir de texto y edición de imagen, y esta variante lo empaqueta en un único fichero de 24,6 GB con el transformer de difusión y el codificador de prompt en 4 bits y el VAE en 8 bits.

La relevancia de esta ficha radica en que demuestra una vía de despliegue alternativa a los ecosistemas habituales (PyTorch, diffusers, ComfyUI): un binario nativo con backend CUDA, Vulkan y Metal que puede ejecutar el modelo en tarjetas de 16 GB e incluso con un límite de VRAM de 4 GB, y que además funciona en Apple silicon. El modelo trabaja en un rango de 4 a 16 megapíxeles en seis pasos de muestreo, con soporte declarado de inglés, chino y ruso.

La información disponible no detalla el número de parámetros del modelo base ni la arquitectura interna más allá de la mención de un diffusion transformer y un codificador de prompt, por lo que esos datos se marcan como no disponibles a lo largo de la ficha.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) con codificador de prompt y VAE; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4TP (transformer de difusion y codificador de prompt en 4 bits; VAE en 8 bits) |
| Idiomas soportados | en, zh, ru |
| Licencia | minimax-h3-image-community-license-agreement (campo license: other) |
| Formato de pesos | CMF (fichero unico minimax-h3-image-q4tp.cmf, 24,6 GB) |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3-Image emplea una arquitectura de diffusion transformer para la generación y edición de imágenes, acompañada de un codificador de prompt y un VAE. Esta variante CMF mantiene esa estructura pero la reempaqueta para el motor cortiq: el transformer de difusión y el codificador de prompt se almacenan en cuantización de 4 bits (etiqueta q4tp) y el VAE en 8 bits, todo dentro de un único fichero de 24,6 GB. El pipeline declarado es text-to-image, con capacidades adicionales de image-to-image y edición de imagen.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo original utilizó RLHF, DPO u otras técnicas de ajuste. Tampoco se documentan innovaciones de decodificación especulativa o mecanismos de atención lineal. La innovación destacable de esta distribución es de infraestructura más que de modelado: el motor cortiq permite ejecutar el modelo sin Python ni framework de ML, con backends nativos CUDA, Vulkan y Metal, y con control explícito del techo de memoria de la GPU mediante la variable `CMF_GPU_VRAM_MB`.

## Capacidades

- Generación de imagen a partir de texto (text-to-image) en resoluciones de 4 a 16 megapíxeles, con valores por defecto de 2048 x 2048 y dimensiones en múltiplos de 32.
- Edición de imagen guiada por prompt (image-to-image / image-editing): se pasa una imagen de referencia con `--image` y se referencia en el prompt mediante el marcador `<Picture 1>`.
- Muestreo en seis pasos, lo que reduce el coste computacional frente a pipelines de decenas de pasos.
- Soporte multilingüe de prompts en inglés, chino y ruso.
- Ejecución en CUDA (NVIDIA), Vulkan (NVIDIA RTX para los rendimientos publicados; otras tarjetas por una ruta más lenta) y Metal (Apple silicon).
- Control de memoria mediante `CMF_GPU_VRAM_MB`, que permite fijar un techo de VRAM (por ejemplo 4000 o 6000 MB) a costa de mayor tiempo de render.
- Ejecución en equipos con poca memoria unificada leyendo cada etapa desde disco (documentado para un MacBook Air M4 con 24 GB).

## Casos de uso

- Generación de ilustraciones y material gráfico a alta resolución: el modelo produce imágenes de 2048 x 2048 en seis pasos y llega a 4096 x 4096 (16 MP), lo que lo hace adecuado para fondos de pantalla, cartelería o assets de impresión sin reescalado posterior.
- Edición fotográfica por instrucciones en lenguaje natural: con el modo `--image`, se puede pedir la eliminación de objetos, el cambio de color de un elemento o la modificación de una escena manteniendo el resto del contenido, como muestra el ejemplo de la bicicleta repintada de azul pastel.
- Prototipado rápido de conceptos visuales en equipos sin GPU de gama alta: gracias al techo de VRAM configurable (4 GB en CUDA y Vulkan), el modelo puede ejecutarse en tarjetas modestas o compartidas con otros procesos, aceptando un mayor tiempo por imagen.
- Despliegue en estaciones de trabajo Apple silicon: el backend Metal permite renderizar en un MacBook Air M4 con 24 GB (1024 x 1024 en 138,8 s y 2048 x 2048 en 565,8 s), lo que abre el uso a flujos de trabajo de diseño en macOS sin GPU dedicada.
- Integración en pipelines nativos sin Python: al ser un binario Rust con CLI (`cortiq imagine`), puede invocarse desde scripts de shell, servicios CI o contenedores mínimos donde instalar PyTorch y diffusers no es viable.
- Generación de variaciones y ediciones encadenadas: una imagen generada por el propio modelo puede servir como referencia para una segunda edición, como en el ejemplo de la panadería cuya bicicleta se repinta, útil para iterar sobre un mismo concepto visual.
- Evaluación comparativa de cuantización: el fichero permite medir el impacto de Q4TP en calidad y velocidad frente al modelo original, útil para investigadores que estudian cuantización en modelos de difusión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (FID, CLIP score, etc.) en la información disponible. Los únicos datos de rendimiento son tiempos de inferencia medidos por el autor de la distribución:

| Escenario | Hardware | Resolucion | Tiempo |
|---|---|---|---|
| CUDA, sin techo de VRAM | RTX 2000 Ada 16 GB | 2048 x 2048 | 50,3 s |
| CUDA, techo de 4 GB | RTX 2000 Ada 16 GB | 2048 x 2048 | 60,2 s |
| CUDA, sin techo de VRAM | RTX 2000 Ada 16 GB | 4096 x 4096 | 283,7 s |
| CUDA, edicion de imagen | RTX 2000 Ada 16 GB | 2048 x 2048 | 95,2 s |
| CUDA, edicion de imagen | RTX 2000 Ada 16 GB | 1024 x 1024 | 42,8 s |
| Vulkan, sin techo de VRAM | RTX A5000 | 2048 x 2048 | 33,7 s |
| Vulkan, techo de 4 GB | RTX A5000 | 2048 x 2048 | 46,8 s |
| CUDA (referencia) | RTX A5000 | 2048 x 2048 | 24,8 s |
| Metal | MacBook Air M4 24 GB | 2048 x 2048 | 565,8 s |
| Metal | MacBook Air M4 24 GB | 1024 x 1024 | 138,8 s |

## Requisitos de hardware

- VRAM: 16 GB de tarjeta sin techo de memoria; desde 4 GB configurando `CMF_GPU_VRAM_MB` en CUDA y Vulkan.
- Memoria del sistema: aproximadamente 28 GB de RAM o caché de página para el fichero de 24,6 GB; un Mac con 24 GB puede ejecutarlo leyendo cada etapa desde disco.
- GPU recomendadas: NVIDIA RTX 2000 Ada (16 GB) para los tiempos CUDA publicados; NVIDIA RTX A5000 para los tiempos Vulkan publicados. En Vulkan, otras tarjetas distintas de las RTX funcionan por una ruta más lenta.
- Apple silicon: soportado vía Metal, con tiempos documentados en un MacBook Air M4 de 24 GB.
- Requisitos de software: `cortiq` 0.8.73 o superior (0.8.75 para los rendimientos Vulkan y Metal); para CUDA, compilación con la feature `cuda` (Rust estable, sin enlazado contra CUDA en tiempo de compilación; los binarios precompilados no incluyen ese backend) y las librerías `libnvrtc.so.12` y `libcublas.so.12` en la ruta del cargador.
- Opciones de despliegue: CLI `cortiq` instalada con `cargo install cortiq-cli --features cuda`; descarga del fichero con `hf download`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no son motores orientados a difusión.
- Latencia y throughput: ver la tabla de benchmarks; el rendimiento se expresa como tiempo por imagen, no como imágenes por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base MiniMax-H3-Image ni de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| MiniMax-H3-Image-cmf (esta ficha) | no disponible | no disponible | minimax-h3-image-community-license-agreement | CMF cuantizado Q4TP |
| MiniMax-H3-Image (base) | no disponible | no disponible | minimax-h3-image-community-license-agreement | no disponible |
| Alternativas de difusion de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; como todo modelo de difusión entrenado con datos web, es previsible que reproduzca sesgos de representación, pero no hay evidencia publicada en esta ficha.
- Riesgo de alucinación visual: no se aportan métricas de fidelidad al prompt ni de coherencia; los ejemplos mostrados son seleccionados por el autor.
- Idiomas: solo se declaran inglés, chino y ruso; el comportamiento con prompts en castellano no está documentado.
- Licencia: la licencia comunitaria de MiniMax-H3-Image (campo `license: other`) impone condiciones que deben revisarse antes de cualquier uso comercial; no se detallan en la información disponible.
- Dependencia de un motor propietario: el formato CMF solo es legible por cortiq, un proyecto de un único autor; no hay interoperabilidad documentada con diffusers, ComfyUI u otras herramientas habituales.
- Requisitos de memoria: el fichero de 24,6 GB exige unos 28 GB de RAM o caché de página, lo que puede ser un cuello de botella en máquinas con poca memoria aunque la GPU tenga VRAM suficiente.
- Rendimiento en Vulkan y Metal: los tiempos publicados son sensiblemente peores que en CUDA (33,7 s frente a 24,8 s en RTX A5000; 565,8 s en MacBook Air M4), y en Vulkan las tarjetas no RTX siguen una ruta más lenta no cuantificada.
- Madurez: el repositorio tiene 59 descargas y 1 like en el momento de la consulta, y la versión del motor requerida (0.8.73 o superior) indica un ecosistema joven con posible inestabilidad.
- Los binarios precompilados de cortiq no incluyen el backend CUDA, por lo que es necesario compilar desde fuente para aprovechar los tiempos CUDA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/MiniMax-H3-Image-cmf
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Repositorio del formato CMF: https://github.com/infosave2007/cmf
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
- Prompts de ejemplo: https://huggingface.co/infosave/MiniMax-H3-Image-cmf/tree/main/examples/prompts
- Licencia: https://huggingface.co/infosave/MiniMax-H3-Image-cmf/blob/main/LICENSE
