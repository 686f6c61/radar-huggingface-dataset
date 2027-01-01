# FrugalSDCPP/Image-2.1-Turbo-INT8-INT4

## Resumen

Image 2.1 Turbo INT8 / INT4 es una familia de cuantizaciones del modelo de difusión Qwen/Qwen-Image-2.1-Turbo, publicada por el usuario FrugalSDCPP en Hugging Face. Su objetivo es reducir el peso de los pesos originales en bf16 (14,23 GB) a formatos de 8 y 4 bits para que el modelo de generación de imágenes pueda ejecutarse en PC de gama baja, incluidos equipos con GPUs de 2 a 8 GB de VRAM o con poca RAM. La cuantización se hizo directamente desde los pesos bf16 completos, no desde copias ya comprimidas en fp8.

El modelo mantiene las capacidades del modelo base: generación de texto a imagen en 8 pasos, edición de imágenes por instrucciones en lenguaje natural, composición de dos imágenes en una y generación con fondo transparente. Los archivos se distribuyen en el formato `comfy_quant` (convrot) de ComfyUI y están pensados para el ejecutable FrugalSDCPP, aunque no se verificaron en otras herramientas. El repo ocupa 10,9 GB e incluye las variantes int8 (7,19 GB) e int4 (3,67 GB).

La relevancia actual es práctica: permite probar y evaluar uno de los modelos de imagen más recientes de Qwen en hardware doméstico sin necesidad de GPUs profesionales. Es importante señalar que se distribuye bajo licencia de investigación de Qwen, por lo que el uso comercial requiere una licencia aparte de los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (pipeline text-to-image) del tipo Qwen-Image; detalles internos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (7,19 GB) e INT4 (3,67 GB); pesos originales bf16 (14,23 GB) |
| Idiomas soportados | No disponibles (prompts de ejemplo en ingles) |
| Licencia | Qwen Research License (uso no comercial, investigación/evaluación) |
| Formato de pesos | safetensors con layout `comfy_quant` (convrot) de ComfyUI |

## Arquitectura y entrenamiento

El modelo es una cuantización del modelo de difusión Qwen/Qwen-Image-2.1-Turbo. No se han publicado en la información disponible detalles sobre la arquitectura interna (tipo de backbone, número de parámetros, parámetros de atención o número de pasos de entrenamiento del modelo original). Lo que sí consta es que los pesos int8 e int4 se obtuvieron directamente de los pesos bf16 completos mediante el proceso de cuantización de FrugalSDCPP, con las variantes int8 e int4 generadas por el mismo flujo y verificadas mediante sumas SHA-256.

El ajuste turbo del modelo base permite generar imágenes en 8 pasos con CFG 1 y sampler euler, lo que reduce el coste computacional frente a variantes de 40 pasos. El paquete requiere un codificador de texto Qwen3-VL de 8B (disponible en cuantizaciones int4 de 6,88 GB o int8 de 10,43 GB) y un VAE específico de Qwen-Image-2.1 (0,68 GB); el VAE de la versión anterior de Qwen-Image no es compatible.

## Capacidades

- Generación de texto a imagen en 8 pasos, con resolución de hasta 2048x2048 según la model card.
- Edición de imágenes mediante instrucciones en lenguaje natural.
- Combinación de dos imágenes en una sola composición.
- Generación de imágenes con fondo transparente.
- Ejecución en PC de gama baja mediante cuantización int4 o int8.
- Integración con el ejecutable FrugalSDCPP (Windows y Linux, versión 0.3.0 o superior).
- Compatibilidad declarada con el layout `comfy_quant` de ComfyUI (convrot), aunque el autor solo verificó los archivos en FrugalSDCPP.

## Casos de uso

- Generación de ilustraciones en equipos domésticos: la variante int4 (3,67 GB) permite obtener imágenes 1024x1024 en unos 11 segundos en una GPU RTX 5060 de 8 GB, y en unos 141 segundos en una GT 1030 de 2 GB, lo que abre la generación de imágenes a PCs sin GPUs de gama alta.
- Edición rápida de fotografías para prototipado: la edición por instrucciones en 16 segundos a 1024x1024 sirve para iterar borradores visuales en herramientas de diseño sin servidores dedicados.
- Composición de dos imágenes en una: la capacidad de unir dos imágenes en 23 segundos resulta útil para pruebas de concepto de diseño editorial, collage o generación de variantes de un producto con dos referencias visuales.
- Generación de assets con fondo transparente: los sprites, iconos y recursos de interfaz pueden generarse directamente con transparencia, simplificando el pipeline de integración en aplicaciones.
- Investigación y evaluación de modelos de difusión: al tratarse de una cuantización fiel al bf16 original, permite estudiar el impacto de int8 e int4 en la calidad de imagen sin acceder a hardware profesional.
- Pruebas de integración en pipelines de ComfyUI: el layout `comfy_quant` hace que los archivos sean candidatos a flujos de trabajo existentes en ComfyUI, siempre que se valide la compatibilidad, ya que el autor no la ha comprobado.
- Educación y prototipado de herramientas de IA generativa: el bajo requisito de VRAM (2-8 GB en int4) facilita demostraciones y talleres en equipos compartidos o antiguos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye mediciones de tiempo de inferencia:

| PC | Tarea | Tiempo |
|---|---|---|
| GeForce RTX 5060 8 GB, Core i3-12100F, 64 GB RAM | 512x512, con carga del modelo | 11 s |
| GeForce RTX 5060 8 GB, Core i3-12100F, 64 GB RAM | 1024x1024, modelo ya cargado | 11 s |
| GeForce RTX 5060 8 GB, Core i3-12100F, 64 GB RAM | Edición, 1024x1024 | 16 s |
| GeForce RTX 5060 8 GB, Core i3-12100F, 64 GB RAM | Dos imágenes en una, 1024x1024 | 23 s |
| GeForce GT 1030 2 GB, Core i3-12100F, 64 GB RAM | 512x512, con carga del modelo | 141 s |

Estos tiempos corresponden a la variante int4.

## Requisitos de hardware

- VRAM estimada: int8 orientado a GPUs de 12 GB o más; int4 orientado a GPUs de 2 a 8 GB de VRAM o equipos con poca RAM.
- Además del modelo de difusión, hay que sumar el codificador de texto Qwen3-VL 8B (6,88 GB en int4 o 10,43 GB en int8) y el VAE (0,68 GB), por lo que el consumo real de memoria es mayor que el tamaño del archivo de difusión.
- GPU recomendadas según la propia model card: RTX 5060 de 8 GB funciona con int4 (11 s por imagen 1024x1024); GT 1030 de 2 GB también funciona, aunque a 141 s por imagen 512x512 con carga del modelo.
- Cualquier GPU con 12 GB o más puede usar int8 para mayor fidelidad respecto al bf16.
- Opciones de despliegue: principalmente FrugalSDCPP 0.3.0 o superior (Windows y Linux). ComfyUI es el formato de pesos de referencia (`comfy_quant`), pero no se ha verificado su funcionamiento en esta herramienta. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a modelos de difusión de este tipo.
- Latencia y throughput: ver la tabla de la sección de benchmarks. Fuera de esos datos no se dispone de más métricas.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Image 2.1 Turbo INT8 (este repo) | No disponible | safetensors, 7,19 GB | No disponible | Qwen Research (no comercial) | Hugging Face (FrugalSDCPP) |
| Image 2.1 Turbo INT4 (este repo) | No disponible | safetensors, 3,67 GB | No disponible | Qwen Research (no comercial) | Hugging Face (FrugalSDCPP) |
| Qwen/Qwen-Image-2.1-Turbo (original) | No disponible | bf16, 14,23 GB | No disponible | Qwen Research (no comercial) | Hugging Face (Qwen) |
| Qwen-Image (version anterior) | No disponible | No detallado | No disponible | No disponible | Hugging Face (Qwen) |

La model card advierte de que el VAE de la versión anterior de Qwen-Image no es compatible con esta versión. No se han publicado más datos comparativos con otros modelos de difusión en la información disponible.

## Limitaciones y advertencias

- Licencia restrictiva: Qwen Research License, solo para investigación o evaluación, sin uso comercial. Para uso comercial es necesario solicitar una licencia aparte a los autores originales. Si se redistribuye el archivo, hay que incluir `LICENSE` y `NOTICE`.
- Defecto conocido: tanto en int8 como en int4, al observar de cerca el musgo y el pelaje aparece un patrón de rejilla fino, que no es visible a tamaño normal.
- La cuantización int4 puede alterar pequeños detalles respecto al original bf16, aunque mantiene la composición de la escena.
- El autor no ha verificado los archivos en ComfyUI ni en otras herramientas: solo se han probado en FrugalSDCPP.
- El nombre del archivo debe contener la palabra `turbo` para que FrugalSDCPP distinga este modelo del de 40 pasos.
- No es una publicación oficial de Qwen y no cuenta con su respaldo.
- No se proporciona ningún tipo de garantía: se suministra "tal cual", con las limitaciones de responsabilidad de la licencia aplicables también a los autores originales.
- No hay datos sobre sesgos, idiomas soportados ni riesgo de alucinación en la información disponible.
- El repo tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validación por la comunidad es mínima.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FrugalSDCPP/Image-2.1-Turbo-INT8-INT4
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Licencia (copia en el repo): https://huggingface.co/FrugalSDCPP/Image-2.1-Turbo-INT8-INT4/blob/main/LICENSE
- Codificadores de texto: https://huggingface.co/FrugalSDCPP/Text-Encoders-INT8-INT4
- Peso original bf16 (Comfy-Org): https://huggingface.co/Comfy-Org/Qwen-Image-2.1/tree/main/diffusion_models
- VAE (Comfy-Org): https://huggingface.co/Comfy-Org/Qwen-Image-2.1/tree/main/vae
- Ejecutable FrugalSDCPP: https://github.com/Rogala/FrugalSDCPP
