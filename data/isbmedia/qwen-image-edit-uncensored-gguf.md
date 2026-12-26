# ISBMedia/qwen-image-edit-uncensored-GGUF

## Resumen

ISBMedia/qwen-image-edit-uncensored-GGUF es un empaquetado en GGUF de un modelo de difusion para edicion de imagenes (image-to-image) y generacion texto-a-imagen derivado de Qwen/Qwen-Image-Edit-2511. El autor lo presenta como un build con dos fine-tunes fusionados directamente en los pesos: un LoRA Turbo (Lightning, 4 pasos) y un LoRA NSFW, por lo que la model card lo etiqueta como `not-for-all-audiences`.

El repositorio ocupa 56,2 GB e incluye los componentes separados necesarios para inferencia (transformer cuantizado Q4_K_M de 11,7 GB, text encoder Qwen2.5-VL-7B-Instruct en q4_0, mmproj f16 y el VAE en safetensors). Los metadatos del Hub indican 20.430.401.088 parametros de pesos completos. La licencia figura como desconocida y no se declaran idiomas soportados.

Su relevancia es limitada pero concreta: ofrece una via de ejecucion local y acelerada (4 pasos, CFG 1.0) en ComfyUI mediante el cargador GGUF actualizado, sin proceso de destilacion ni merging adicional por parte del usuario. El propio autor advierte de que la edicion no es el punto fuerte del modelo y de que falta ajuste adicional para ediciones NSFW mas consistentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (transformer) para image-to-image y texto-a-imagen; empaquetado GGUF con text encoder Qwen2.5-VL-7B-Instruct y VAE separados |
| Parametros totales | 20.430.401.088 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (transformer), q4_0 (text encoder), f16 (mmproj); repo de 56,2 GB |
| Idiomas soportados | No disponible |
| Licencia | unknown (desconocida) |
| Formato de pesos | GGUF (transformer, text encoder y mmproj) y safetensors (VAE) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del transformer de difusion ni sobre el dataset de entrenamiento, el numero de tokens o las tecnicas de alineacion empleadas en el modelo base Qwen/Qwen-Image-Edit-2511. Lo que documenta el autor es que este build parte de Qwen-Image-Edit-2511 y de Phr00t/Qwen-Image-Edit-Rapid-AIO, y que sobre esos pesos se fusionan dos LoRA: un Turbo tipo Lightning de 4 pasos y un LoRA NSFW.

El resultado es un modelo pre-merged y cuantizado que no requiere cargar LoRA por separado en el grafo. Los ajustes recomendados por el autor son resolucion 1024x1024 (minimo 512x512), 4 pasos (rango de 4 a 16) y CFG 1.0, valor obligatorio para las variantes turbo. La inferencia en ComfyUI exige el nodo `comfyui-gguf-loader` desde el canal remoto del ComfyUI Manager.

## Capacidades

- Edicion de imagen a partir de imagen y prompt textual (image-to-image) a 1024x1024.
- Generacion texto-a-imagen, que el autor senala como el punto mas fuerte del build por velocidad y ausencia de filtros.
- Edicion rapida en 4 pasos con CFG 1.0, lo que reduce el coste computacional frente a un sampling clasico de 20-50 pasos.
- Composicion de elementos: en el ejemplo publicado se transfiere un logo de una imagen de entrada a la camiseta de un oso de peluche generado.
- Generacion sin censura de contenido para adultos (NSFW), con la advertencia del autor de que existen guardarrailes contra contenido ilegal.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, audio ni capacidades adicionales propias de modelos de lenguaje.

## Casos de uso

- Prototipado artistico local en ComfyUI: el flujo de 4 pasos con CFG 1.0 permite iterar composiciones a 1024x1024 en pocos segundos por imagen en una GPU de consumo, lo que reduce el ciclo de prueba y error frente a un modelo de difusion no turbo.
- Generacion texto-a-imagen sin filtros de contenido: el autor lo presenta como el caso de uso principal, util para creadores que necesitan imagenes de caracter adulto sin bloqueos del modelo base.
- Edicion rapida de imagenes de producto o maquetas: sustituir elementos, anadir textos o logos y cambiar el fondo en una sola pasada de difusion, aprovechando que la edicion funciona aunque no sea el punto fuerte del build.
- Integracion dentro de pipelines automatizados de generacion de imagenes: al estar en GGUF y funcionar con el cargador de ComfyUI, puede encadenarse en grafos por lotes para procesar colecciones de imagenes de entrada.
- Investigacion sobre merges de LoRA y cuantizacion: el repositorio sirve como referencia de como se comporta un modelo de difusion Qwen con dos LoRA fusionados y cuantizado a Q4_K_M.
- Evaluacion del impacto de cuantizar el transformer de difusion a Q4_K_M (11,7 GB) frente a pesos f16, manteniendo el text encoder Qwen2.5-VL-7B en q4_0.
- Experimentos de generacion de contenido sensible en entornos controlados: util para estudios sobre censura y sesgos en modelos de difusion abiertos, con la advertencia de que la licencia del modelo es desconocida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el transformer Q4_K_M ocupa 11,7 GB, el text encoder 4,43 GB, el mmproj 1,35 GB y el VAE 254 MB, es decir, unos 18 GB de pesos en disco; en inferencia hay que sumar activaciones y latentes, por lo que un objetivo razonable es 24 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) o superior; tarjetas de 16 GB pueden quedarse justas y requerir descarga parcial de pesos a RAM del sistema. No se proporcionan datos para A100, H100 u otras GPU de datacenter.
- Despliegue: ComfyUI con el nodo `comfyui-gguf-loader` (canal remoto del ComfyUI Manager), que es el unico flujo documentado por el autor. No se mencionan vLLM ni TGI, que ademas no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El autor solo indica que el flujo de 4 pasos es rapido, sin tiempos medidos ni hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ISBMedia/qwen-image-edit-uncensored-GGUF | 20.430.401.088 (metadatos) | No disponible | unknown | Hugging Face, GGUF |
| Qwen/Qwen-Image-Edit-2511 | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| Phr00t/Qwen-Image-Edit-Rapid-AIO | No disponible | No disponible | No disponible | Hugging Face (modelo base) |

No se dispone de datos de rendimiento comparativo entre estas variantes, por lo que la comparativa se limita a procedencia, formato y licencia.

## Limitaciones y advertencias

- Contenido NSFW: el modelo esta etiquetado como `not-for-all-audiences` y genera contenido para adultos; el autor afirma que mantiene guardarrailes contra contenido ilegal, pero no se especifica como se implementan ni se garantiza su eficacia.
- Licencia desconocida: al figurar como `unknown`, no se puede asumir permiso para uso comercial ni redistribucion; conviene consultar la licencia de los modelos base antes de cualquier despliegue en produccion.
- Edicion debil: el autor reconoce explicitamente que la edicion de imagenes no es el punto fuerte del modelo y que necesita ajuste adicional para ediciones NSFW mas consistentes.
- Riesgo de alucinacion visual: al ser un modelo de difusion, puede inventar detalles no presentes en la imagen de entrada, especialmente al transferir texto o logos.
- Sin datos de evaluacion: no hay benchmarks, ni mediciones de latencia, ni informacion sobre el comportamiento multilingue.
- Idiomas no declarados: no hay informacion sobre que idiomas soportan los prompts, aunque el text encoder es Qwen2.5-VL-7B-Instruct.
- Dependencia de herramientas: requiere el canal remoto del ComfyUI Manager y el nodo `comfyui-gguf-loader`; con otros cargadores GGUF el modelo puede no cargar correctamente.
- Parametros de sampling restringidos: CFG obligatorio a 1.0 y 4 pasos minimos para las variantes turbo; salirse de ese rango degrada el resultado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ISBMedia/qwen-image-edit-uncensored-GGUF
- Modelo base Qwen/Qwen-Image-Edit-2511: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Modelo base Phr00t/Qwen-Image-Edit-Rapid-AIO: https://huggingface.co/Phr00t/Qwen-Image-Edit-Rapid-AIO
- Workflow de ejemplo (NSFW): https://huggingface.co/ChrisColeTech/qwen-image-edit-uncensored-GGUF/resolve/main/workflow_example/qwen_image_edit_nsfw.json
- Imagen del workflow de ejemplo: https://huggingface.co/ChrisColeTech/qwen-image-edit-uncensored-GGUF/resolve/main/workflow_example/workflow_example_qwen_nsfw.png
- Componentes referenciados en la model card (transformer Q4_K_M, text encoder, mmproj, VAE): https://huggingface.co/ChrisColeTech/qwen-image-edit-uncensored-GGUF/resolve/main/split/diffusion_models/qwen-image-edit-2511-uncensored-Q4_K_M.gguf
