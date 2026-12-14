# dgrauet/direct3d-v3-1.1-mlx

## Resumen

Direct3D-V3-1.1-mlx es la conversión al formato MLX del modelo Direct3D-V3-1.1, desarrollado originalmente por wushuang98 y adaptado por el usuario dgrauet para su ejecución en Apple Silicon. No se trata de un modelo de lenguaje generativo al uso, sino de un pipeline de generación de geometría 3D a partir de imágenes, basado en transformadores de formas (shape transformers) que operan a distintas resoluciones (512, 1024 y 1536). El repositorio empaqueta los pesos en bfloat16 y los adapta a la librería MLX de Apple.

La relevancia de esta ficha radica en que permite ejecutar un sistema de reconstrucción y generación 3D en hardware de Apple, algo poco habitual en un ecosistema dominado por CUDA. Sin embargo, la conversión es parcial: el pipeline MLX solo soporta el modo `--coarse-mesh`, y los pasos VecShape y Qwen-Image del pipeline original no han sido portados. Además, el codificador de imágenes DINOv3 que alimenta el sistema no está incluido en el repositorio y debe descargarse por separado.

El modelo se distribuye bajo licencia MIT, con un tamaño de repositorio de 9,1 GB repartido en tres ficheros safetensors de 2,83 GB cada uno (uno por resolución). No se dispone de información pública sobre parámetros totales, longitud de contexto ni idiomas soportados, ya que la model card no los detalla y el modelo no es de naturaleza textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformadores de formas (shape transformers) para generacion 3D; pipeline multimodal con codificador DINOv3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (unico dtype publicado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo se compone de tres transformadores de formas independientes, cada uno especializado en una resolución de salida distinta: 512, 1024 y 1536. Cada uno se almacena en su propio fichero safetensors de 2,83 GB, lo que sugiere arquitecturas de tamaño comparable entre resoluciones. El pipeline completo, según la model card, incluye etapas VecShape y Qwen-Image que no han sido portadas a MLX, por lo que la conversión actual solo cubre la generación de malla gruesa (`--coarse-mesh`).

La entrada visual la proporciona el codificador DINOv3 (`facebook/dinov3-vith16plus-pretrain-lvd1689m`), que es un modelo con acceso restringido (gated) y no se incluye en el repositorio; el usuario debe descargarlo aparte. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión fue realizada con la herramienta mlx-forge, del mismo autor.

## Capacidades

- Generación de geometría 3D a partir de imágenes, en tres resoluciones de malla (512, 1024 y 1536).
- Reconstrucción de formas 3D en modo malla gruesa (`--coarse-mesh`).
- Ejecución nativa en Apple Silicon mediante la librería MLX.
- Integración con el codificador de imágenes DINOv3 para la extracción de características visuales.
- No soporta generación de texto, código, matemáticas ni razonamiento lingüístico.
- No dispone de tool calling ni de capacidades de agente.
- No se documentan capacidades multilingües.

## Casos de uso

- Prototipado de assets 3D en estudios pequeños: el modelo permite generar mallas gruesas a partir de imágenes de referencia en un Mac con Apple Silicon, sin necesidad de GPU NVIDIA, lo que abarata la fase de exploración conceptual.
- Reconstrucción rápida de objetos para impresión 3D: a partir de una fotografía se obtiene una malla base que luego puede refinarse en software de modelado, usando la resolución 512 para iteraciones rápidas.
- Docencia e investigación en visión por computador: el pipeline MLX permite experimentar con generación 3D en entornos académicos con hardware Apple, sin depender de clústeres CUDA.
- Generación de variantes de malla para videojuegos indie: la resolución 1024 ofrece un equilibrio entre detalle y coste computacional para assets de fondo o props secundarios.
- Previsualización en flujos de diseño de producto: integrar el modelo en una herramienta interna que convierta bocetos o fotos en mallas preliminares para revisión rápida antes de modelado manual.
- Investigación en conversión de modelos: el repositorio sirve como caso de estudio de portabilidad de pipelines multimodales a MLX mediante mlx-forge, útil para quienes trabajan en interoperabilidad de ecosistemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repositorio ocupa 9,1 GB en disco y los pesos están en bfloat16, por lo que se requiere memoria unificada suficiente para cargar al menos uno de los tres transformadores (2,83 GB) más el codificador DINOv3.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra), ya que el formato es MLX. No es compatible con CUDA.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada de 16 GB o superior; se recomienda 32 GB para cargar el pipeline completo con margen.
- Opciones de despliegue: librería MLX y el repositorio Direct3D-V3-mlx del mismo autor. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resoluciones | Licencia | Plataforma | Disponibilidad |
|---|---|---|---|---|---|
| Direct3D-V3-1.1-mlx (este) | Generacion 3D | 512, 1024, 1536 | MIT | Apple Silicon (MLX) | Hugging Face |
| Direct3D-V3-1.1 (upstream) | Generacion 3D | 512, 1024, 1536 | MIT | CUDA (pipeline completo) | Hugging Face |
| Direct3D-V3-mlx (release 1.0) | Generacion 3D | no disponible | MIT | Apple Silicon (MLX) | Hugging Face |

La comparativa se limita al linaje directo del modelo, ya que no se dispone de datos verificables de alternativas de terceros en la información proporcionada.

## Limitaciones y advertencias

- La conversión MLX es parcial: solo funciona el modo `--coarse-mesh`; los pasos VecShape y Qwen-Image no están portados, por lo que la calidad y funcionalidad son inferiores al pipeline original.
- El codificador DINOv3 no está incluido y es un modelo con acceso restringido (gated), lo que añade un paso manual y posibles demoras en la puesta en marcha.
- No hay información sobre sesgos, datos de entrenamiento ni evaluación de calidad de las mallas generadas.
- Al ser un modelo 3D y no lingüístico, no aplican riesgos de alucinación textual, pero sí de geometrías incorrectas o incompletas no documentadas.
- La licencia MIT permite uso comercial, pero el modelo base y DINOv3 pueden tener condiciones adicionales que conviene revisar por separado.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación comunitaria; úsese con cautela en producción.
- No hay garantías de mantenimiento ni soporte por parte del autor de la conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dgrauet/direct3d-v3-1.1-mlx
- Modelo base: https://huggingface.co/wushuang98/Direct3D-V3-1.1
- Codigo upstream: https://github.com/DreamTechAI/Direct3D-V3
- Implementacion MLX: https://github.com/dgrauet/Direct3D-V3-mlx
- Herramienta de conversion: https://github.com/dgrauet/mlx-forge
- Release 1.0 en MLX: https://huggingface.co/dgrauet/direct3d-v3-mlx
- Codificador DINOv3: https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m
