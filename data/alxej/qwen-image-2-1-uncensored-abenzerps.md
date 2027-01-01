# Alxej/Qwen-Image-2.1-Uncensored-Abenzerps

## Resumen

Qwen-Image-2.1-Uncensored-Abenzerps es un paquete de cuantizaciones GGUF y safetensors del modelo de generacion de imagenes Qwen/Qwen-Image-2.1, publicado por el usuario Alxej (contenido vinculado a la cuenta abenzerps). Su proposito es permitir la ejecucion local del modelo de difusion text-to-image en ComfyUI mediante el nodo GGUF, ofreciendo variantes de 4 a 16 bits para adaptarse a distintos presupuestos de VRAM.

El paquete incluye no solo el transformador de difusion cuantizado, sino tambien los componentes auxiliares necesarios (text encoder Qwen3-VL de 8B y VAE), lo que simplifica el despliegue al concentrar todos los ficheros en un unico repositorio de 69,7 GB. El modelo base declara 7.115.124.736 parametros en sus metadatos.

La etiqueta "Uncensored" indica que el autor ha publicado variantes con las restricciones de contenido del modelo original relajadas. La relevancia actual es practica: permite generar imagenes con un modelo de ~7.000 millones de parametros en GPUs de consumo (la cuantizacion Q4_K_M ocupa 4,60 GB), aunque la licencia qwen-research limita severamente su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion text-to-image (arquitectura concreta no disponible) |
| Parametros totales | 7.115.124.736 (~7,1 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, FP8, INT8 ConvRot, NVFP4, MLX 4-bit, MLX 6-bit, MLX 8-bit, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0 |
| Idiomas soportados | No disponibles |
| Licencia | qwen-research (license: other) |
| Formato de pesos | GGUF y safetensors |

Kernel recomendado por el autor: Q4_K_M (4,60 GB) como mejor equilibrio tamano/calidad.

Componentes auxiliares incluidos:

| Componente | Fichero | Precision | Tamano |
|---|---|---|---|
| Text encoder | qwen3vl_8b_bf16.safetensors | BF16 | 17,53 GB |
| Text encoder | qwen3vl_8b_int8_convrot.safetensors | INT8 | 9,35 GB |
| VAE | qwen_image_2.1_vae_bf16.safetensors | BF16 | 676 MB |

## Arquitectura y entrenamiento

Se trata de un modelo de difusion para generacion de imagenes a partir de texto, derivado de Qwen/Qwen-Image-2.1. El pipeline emplea un transformador de difusion (cargado en ComfyUI con el nodo `Unet Loader (GGUF)`), un text encoder basado en Qwen3-VL de 8B (nodo `CLIPLoader` con `type: qwen_image`) y un VAE (nodo `VAELoader`). El autor no proporciona detalles en la model card sobre el tipo de difusion (por ejemplo, si es flow matching o DDPM), el numero de pasos de muestreo ni la resolucion nativa de generacion.

No hay informacion disponible sobre el dataset de entrenamiento, el numero de tokens o imagenes vistas, ni sobre si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documenta el metodo exacto con el que se ha aplicado la "descensura" (fine-tuning, merging o eliminacion de conceptos). La cuantizacion ha sido realizada por el publicador con herramientas GGUF, y la variante con soporte nativo para Qwen-Image 2.1 requiere la bifurcacion `leejet/ComfyUI-GGUF`.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) segun el pipeline declarado.
- Compatible con ComfyUI y ComfyUI-GGUF, incluyendo flujos de trabajo locales.
- Variantes "uncensored" que relajan las restricciones de contenido del modelo base.
- Cuantizaciones que permiten ejecucion en GPUs con 4-8 GB de VRAM (variantes Q4/MLX 4-bit).
- Conversiones para Apple Silicon (MLX 4-bit, 6-bit y 8-bit).
- Incluye text encoder Qwen3-VL de 8B, que aporta comprension de prompt textual (y potencialmente multimodal en el encoder).
- Soporte de tool calling, agentes, generacion de codigo y razonamiento: no disponibles en un modelos de difusion de imagen; no aplican.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Prototipado local de generacion de imagenes: cargar la variante Q4_K_M (4,60 GB) en ComfyUI permite iterar prompts sin depender de APIs en la nube, con un coste de VRAM compatible con GPUs de 8 GB.
- Ilustracion de contenido editorial sin restricciones de moderacion: la variante uncensored permite generar imagenes historicas, artisticas o de ficcion que el filtro del modelo base rechazaria, siempre que se cumpla la legislacion aplicable y la licencia.
- Flujos creativos en Apple Silicon: las variantes MLX 4-bit/6-bit/8-bit permiten ejecutar el modelo en Macs con memoria unificada, adecuadas para diseñadores e investigadores que trabajan en macOS.
- Investigacion sobre seguridad y moderacion: la disponibilidad de una variante uncensored y del base permite comparar comportamientos, estudiar sesgos filtrados y evaluar mecanismos de refusal en modelos de difusion.
- Despliegue en entornos aislados (air-gapped): al alojar todos los componentes en un repositorio unico, es posible montar una estacion de trabajo sin conexion para generar imagenes internas confidenciales.
- Generacion de recursos para videojuegos y prototipos indie: entail packaging de assets mediante prompts repetibles en ComfyUI, usando el VAE incluido para guardar los resultados en PNG directamente en la pipeline de assets.
- Integracion en pipelines de generacion por lotes: con el nodo GGUF y una GPU de gama media-alta (RTX 4090 o similar), se puede automatizar la produccion de variaciones de una imagen mediante scripting de la API de ComfyUI.

## Benchmarks y rendimiento

La model card incluye una imagen de benchmark (`assets/Qwen-Image-2.1-Benchmark.png`) del modelo base, pero no se transcriben valores numericos en el texto proporcionado.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no hay cifras oficiales del autor. Como referencia, el transformador en Q4_K_M ocupa 4,60 GB y en BF16 14,23 GB; el text encoder Qwen3-VL 8B suma 17,53 GB en BF16 o 9,35 GB en INT8, y el VAE 676 MB. El total puede gestionarse con offloading en ComfyUI.
- Configuracion minima recomendada: GPU con 8-12 GB de VRAM usando Q4_K_M + text encoder INT8.
- GPU de gama alta: 24 GB (RTX 4090, A5000) o superior (A100/H100) para combinar multiplicidad de variantes y resoluciones altas sin offloading.
- Apple Silicon: las variantes MLX 4-bit (4,00 GB) y 6-bit (5,78 GB) permiten ejecucion en Macs con 16-32 GB de memoria unificada.
- Opciones de despliegue: ComfyUI + ComfyUI-GGUF (bifurcacion `leejet/ComfyUI-GGUF`, la unica confirmada con soporte nativo para Qwen-Image 2.1). No se mencionan vLLM, llama.cpp standalone, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen-Image-2.1 (base) | ~7,1 B | No disponible | qwen-research | Hugging Face (Qwen/Qwen-Image-2.1) |
| Qwen-Image-2.1-Uncensored-Abenzerps | ~7,1 B | No disponible | qwen-research | Hugging Face (este repo) |
| Modelos de difusion comparables de ~7 B | No disponibles | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de comparativas numericas con otros modelos de difusion de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso comercial y esta orientada a investigacion; cualquier despliegue en produccion debe revisarse legalmente antes de usarse.
- Variante "uncensored": el autor no documenta el metodo de modificacion, por lo que no se puede garantizar la fidelidad al modelo base ni la calidad tras el afinado, y puede producir contenido sensible o inapropiado; requiere politicas de moderacion en producto.
- Riesgo de alucinacion visual: como todo modelo de difusion, genera imagenes que pueden contener artefactos anatomicos, texto ilegible o contenido factualmente incorrecto.
- Sesgos: no se documentan evaluaciones de sesgo ni de representacion.
- Idiomas del text encoder: no se especifican los idiomas soportados por los prompts.
- Dependencia de un fork concreto de ComfyUI-GGUF: sin la version `leejet` puede aparecer el error `Unknown model architecture!` al cargar el GGUF.
- Repositorio con muy poca traccion (6 descargas, 0 likes): no hay evidencia de comunidad ni de pruebas extendidas; conviene validar las variantes antes de usarlas en produccion.
- Impacto de la cuantizacion: las variantes Q4_0 y Q4_K_M pueden degradar el detalle fino respecto a BF16; el autor recomienda Q4_K_M como compromiso.
- No se detallan resoluciones nativas, pasos de muestreo ni guias de prompt recomendadas.

## Enlaces

- Modelo en Hugging Face (este repo): https://huggingface.co/Alxej/Qwen-Image-2.1-Uncensored-Abenzerps
- Modelo base Qwen/Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- Repositorio original de cuantizaciones del autor: https://huggingface.co/abenzerps/Qwen-Image-2.1-Uncensored-GGUF
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- ComfyUI-GGUF (fork de leejet): https://github.com/leejet/ComfyUI-GGUF
- ComfyUI-GGUF (fork antiguo de city96): https://github.com/city96/ComfyUI-GGUF
- Imagen de benchmark referenciada en la model card: assets/Qwen-Image-2.1-Benchmark.png (dentro del repositorio de Hugging Face)
