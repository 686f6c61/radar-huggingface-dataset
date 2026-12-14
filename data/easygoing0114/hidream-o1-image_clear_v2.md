# easygoing0114/HiDream-O1-Image_clear_v2

## Resumen

HiDream-O1-Image_clear_v2 es un modelo de difusion texto-a-imagen obtenido mediante el merge y ajuste fino de dos modelos de la familia HiDream-O1: HiDream-O1-Image y HiDream-O1-Image-Dev-2604. Lo publica el usuario easygoing0114, no el equipo original de HiDream-ai, y su objetivo declarado es reducir el ruido de bloque y la perdida de detalle respecto al modelo base, manteniendo la capacidad de edicion de imagen.

El modelo se distribuye como un checkpoint completo de 60,9 GB en el repositorio de Hugging Face, con licencia MIT y pipeline text-to-image. La model card lo presenta como una alternativa lista para usar en ComfyUI, con un flujo de trabajo especifico y un nodo personalizado recomendado (ComfyUI-uit-hidream-o1) para evitar nodos dummy no funcionales.

La relevancia de esta ficha es acotada: se trata de un fine-tune comunitario de un modelo subyacente, sin benchmarks publicados, sin descargas ni likes en el momento de la consulta y con documentacion tecnica limitada. Es util para quien ya trabaja con la familia HiDream-O1 y busca una variante con menos artefactos, pero no sustituye a la documentacion del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion texto-a-imagen de la familia HiDream-O1, arquitectura UiT segun la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a un modelo de difusion de imagen en el sentido de contexto de texto) |
| Tipos de cuantizacion | no disponible (la model card menciona FP/BF como formatos de precision, sin detallar cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de 60,9 GB; la model card no enumera safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card indica que el modelo es un merge de HiDream-O1-Image y HiDream-O1-Image-Dev-2604, seguido de un ajuste fino, con el objetivo de reducir ruido de bloque y perdida de detalle. La documentacion enlazada menciona la arquitectura UiT como base de la familia HiDream-O1, pero no se detallan en la informacion proporcionada el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens o imagenes vistas, ni si hubo etapas de RLHF o DPO.

Tampoco se especifican innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. La informacion disponible se limita a la relacion de merge entre los dos modelos base y a los ajustes recomendados de muestreo (sampler euler, scheduler normal, 8-14 pasos, noise scale 7,5-8), que sugieren un modelo de difusion con un numero de pasos bajo.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) en estilos fotorealista y anime, segun los ejemplos de la model card.
- Edicion de imagen, con un demo publicado en Hugging Face Spaces y un video de demostracion de edicion a 2K.
- Integracion con ComfyUI mediante nodos por defecto o el pack personalizado ComfyUI-uit-hidream-o1.
- Generacion con pocos pasos de muestreo (8-14), orientada a iteracion rapida.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingue explicito.
- No se documentan capacidades de vision, audio ni modo thinking.

## Casos de uso

- Generacion de ilustracion anime: el modelo esta ajustado para reducir ruido de bloque en lineas y sombreados, lo que lo hace adecuado para producir ilustraciones con contornos limpios en pipelines de contenido editorial o videojuegos.
- Generacion fotorrealista de producto: con el sampler euler y 8-14 pasos, permite iterar rapidamente variaciones de una imagen de catalogo sin perder detalle en texturas.
- Edicion de imagen en flujo ComfyUI: el demo de edicion y el workflow incluido permiten modificar imagenes existentes dentro de un grafo de nodos, util para retoque asistido en estudios pequenos.
- Prototipado de concept art: la generacion en pocos pasos facilita explorar decenas de variantes por prompt antes de elegir una direccion visual.
- Automatizacion de assets para blogs o redes: al ser un checkpoint MIT, se puede integrar en scripts de generacion por lotes sin restricciones de licencia comercial.
- Experimentacion academica sobre merges de difusion: sirve como caso de estudio de como un merge y fine-tune comunitario altera la calidad percibida frente al modelo base.
- Pruebas de integracion en ComfyUI: util para validar el nodo ComfyUI-uit-hidream-o1 y flujos de edicion antes de adoptar la familia HiDream-O1 en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye comparaciones visuales cualitativas frente a HiDream-O1-Image-Dev-2604, sin metricas numericas como FID, CLIP score o similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 60,9 GB, lo que sugiere que el checkpoint completo no cabe en GPU de consumo sin cuantizacion o descarga por capas.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del repo, un despliegue comodo requeriria GPUs de datacenter (A100/H100) o varias GPUs de consumo, pero no hay dato confirmado.
- Compatibilidad con GPU de consumo: no confirmada. La model card no indica si cabe en RTX 4090 u otras.
- Opciones de despliegue: ComfyUI (nodos por defecto o pack ComfyUI-uit-hidream-o1). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de difusion de imagen.
- Latencia y throughput: no disponibles. Solo se indica el rango de 8-14 pasos de muestreo, sin tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| HiDream-O1-Image_clear_v2 | no disponible | no aplica | MIT | Hugging Face, 0 descargas | Merge y fine-tune comunitario |
| HiDream-O1-Image (base) | no disponible | no aplica | no disponible en la informacion | Hugging Face | Modelo original de HiDream-ai |
| HiDream-O1-Image-Dev-2604 (base) | no disponible | no aplica | no disponible en la informacion | Hugging Face | Version de desarrollo usada como base del merge |
| HiDream-O1-Image_clear_v1 | no disponible | no aplica | no disponible en la informacion | Hugging Face | Version previa del mismo autor, sustituida por v2 |

No se dispone de datos de rendimiento cuantitativos para establecer una comparativa numerica con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo comunitario: no lo publica HiDream-ai, sino un usuario independiente, por lo que no cuenta con el respaldo ni la validacion del equipo original.
- Sin benchmarks: no hay metricas objetivas que respalden las mejoras declaradas; la comparacion es puramente visual.
- Sin datos de entrenamiento: se desconoce el dataset, el numero de pasos de fine-tune y los posibles sesgos introducidos.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar detalles incoherentes, especialmente en manos, texto y estructuras finas.
- Idiomas no documentados: no se especifica que lenguas entiende en los prompts, lo que limita su uso en produccion multilingue.
- Tamano elevado: 60,9 GB de repositorio complican el despliegue en entornos con VRAM o almacenamiento limitados.
- Licencia MIT: permite uso comercial, pero el usuario debe verificar que los modelos base y los datos de entrenamiento no impongan restricciones adicionales.
- Dependencia de ComfyUI: el flujo recomendado requiere un nodo personalizado de terceros, lo que anade una dependencia de mantenimiento externo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/easygoing0114/HiDream-O1-Image_clear_v2
- Modelo base HiDream-O1-Image: https://huggingface.co/HiDream-ai/HiDream-O1-Image
- Modelo base HiDream-O1-Image-Dev-2604: https://huggingface.co/HiDream-ai/HiDream-O1-Image-Dev-2604
- Version previa v1: https://huggingface.co/easygoing0114/HiDream-O1-Image_clear_v1
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/easygoing0114/HiDream-O1-Image_clear_v1-Image-Edit
- Nodo personalizado para ComfyUI: https://github.com/easygoing0114/ComfyUI-uit-hidream-o1
- Guia en ingles: https://www.ai-image-journey.com/2026/11/hidream-o1-image-clear-v2.html
- Guia en japones: https://note.com/ai_image_journey/n/n3e6ab059bd70
- Guia sobre HiDream-O1-Image y arquitectura UiT (ingles): https://www.ai-image-journey.com/2026/05/hidream-o1-image.html
- Guia sobre HiDream-O1-Image y arquitectura UiT (japones): https://note.com/ai_image_journey/n/nc088edc43d6d
- Articulo sobre precision FP/BF y tiempo de generacion (ingles): https://www.ai-image-journey.com/2026/06/floating-point-precision-speed.html
- Articulo sobre precision FP/BF y tiempo de generacion (japones): https://note.com/ai_image_journey/n/n99d0ed2f1c1d
- Civitai: https://civitai.com/models/3059956/hidream-o1-imageclearv2
- Licencia MIT: https://huggingface.co/easygoing0114/HiDream-O1-Image_clear_v2/blob/main/LICENSE
