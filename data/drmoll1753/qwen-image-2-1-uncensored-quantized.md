# Drmoll1753/Qwen-Image-2.1-Uncensored-Quantized

## Resumen

Qwen-Image-2.1-Uncensored-Quantized es un repositorio de cuantizaciones del modelo de generación de imágenes Qwen/Qwen-Image-2.1, publicado por el usuario Drmoll1753 (los enlaces internos de la model card apuntan al perfil abenzerps). El modelo base es un text-to-image de Qwen, y este repositorio ofrece versiones cuantizadas en GGUF, safetensors (FP8, INT8 ConvRot, NVFP4) y MLX para Apple Silicon, junto con los ficheros auxiliares necesarios (text encoder Qwen3-VL 8B y VAE) empaquetados para ComfyUI.

La variante "Uncensored" implica que los pesos han sido modificados respecto al modelo original para eliminar o reducir los filtros de contenido, algo relevante para quien necesite generación sin restricciones temáticas, pero con implicaciones legales y de seguridad importantes. El repositorio tiene 7.115.124.736 parámetros (unos 7,1 mil millones) en los metadatos del Hub y un tamaño total de 105,2 GB, con 0 descargas y 0 likes en el momento de la consulta.

La relevancia práctica reside en que permite ejecutar localmente un modelo de generación de imágenes en GPUs de consumo mediante cuantizaciones de 4 a 8 bits (4,15-7,59 GB los GGUF), y en hardware Apple mediante MLX (4-7,56 GB), integrándose en el ecosistema ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion text-to-image; detalles de backbone no publicados en la informacion disponible) |
| Parametros totales | 7.115.124.736 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, FP8, INT8 ConvRot, NVFP4, MLX 4-bit, MLX 6-bit, MLX 8-bit, GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | other (qwen-research) |
| Formato de pesos | GGUF, safetensors, MLX safetensors |

## Arquitectura y entrenamiento

No se han publicado detalles arquitectonicos en la informacion disponible. La model card identifica el modelo como text-to-image con pipeline `text-to-image` y libreria `gguf`, e indica que se trata de una cuantizacion de los pesos originales de Qwen/Qwen-Image-2.1. Por los ficheros auxiliares incluidos se deduce que el pipeline emplea un text encoder Qwen3-VL 8B (en BF16 o INT8 ConvRot) y un VAE propio (`qwen_image_2.1_vae_bf16.safetensors`, 676 MB), lo que es coherente con una arquitectura de difusion condicionada por texto con encoder multimodal.

No hay informacion sobre el numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas especificas del modelo base. La modificacion "Uncensored" aplicada por el autor del repositorio tampoco describe el procedimiento (fine-tuning, abliteration u otro) en la informacion disponible.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image).
- Ejecucion local en ComfyUI mediante el nodo ComfyUI-GGUF (fork de leejet con soporte nativo para Qwen-Image 2.1).
- Compatibilidad con cuantizaciones GGUF (Q4_0 a Q8_0) para GPUs de consumo y con formatos FP8, INT8 ConvRot y NVFP4 para GPUs con soporte de precision reducida.
- Compatibilidad con MLX en Apple Silicon (4, 6 y 8 bits).
- Variante "Uncensored" orientada a generar contenido sin los filtros de seguridad del modelo original.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues; al ser un modelo de imagen, no aplican en el sentido habitual.

## Casos de uso

- Generacion de ilustraciones y concept art en local: con la cuantizacion Q4_K_M (4,60 GB) o Q4_0 (4,15 GB) se puede ejecutar el modelo en una GPU de consumo de 8-12 GB dentro de ComfyUI, lo que permite iterar sobre prompts sin coste por API.
- Prototipado de pipelines de imagen en ComfyUI: el repositorio incluye text encoder y VAE ya empaquetados, de modo que un flujo estandar de ComfyUI puede montarse sin descargar dependencias adicionales.
- Despliegue en Mac con Apple Silicon: las variantes MLX 4-bit (4,00 GB) y 6-bit (5,78 GB) permiten inferencia local en equipos con memoria unificada, util para estudios y desarrolladores sin GPU dedicada.
- Servicios de generacion de imagenes con requisitos de contenido amplios: la variante Uncensored evita rechazos por filtros en casos creativos (horror, arte adulto, contenido sensible), aunque requiere revision legal y de politica de uso antes de exponerlo a usuarios finales.
- Investigacion sobre cuantizacion de modelos de difusion: el repositorio ofrece un conjunto amplio de formatos del mismo modelo (BF16, FP8, INT8 ConvRot, NVFP4, MLX 4/6/8-bit, GGUF Q4-Q8) que permite comparar calidad y rendimiento entre precisiones en un mismo pipeline.
- Integracion en entornos con GPU de datacenter: FP8 (6,63 GB), INT8 ConvRot (6,76 GB) y NVFP4 (4,20 GB) estan pensados para GPUs con soporte de esas precisiones, reduciendo huella de memoria frente a BF16 (14,23 GB).

## Benchmarks y rendimiento

La model card enlaza una imagen de benchmark (`assets/Qwen-Image-2.1-Benchmark.png`) del modelo base, pero no se han transcrito resultados numericos en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del modelo de difusion): aproximadamente 4,2 GB con Q4_0, 4,6 GB con Q4_K_M, 5,2 GB con Q5_K_M, 5,9 GB con Q6_K, 7,6 GB con Q8_0 y 14,2 GB con BF16. Hay que sumar el text encoder (17,53 GB en BF16 o 9,35 GB en INT8 ConvRot) y el VAE (676 MB), por lo que el total en memoria es sensiblemente mayor que el del transformer.
- GPU recomendadas: no hay recomendaciones explicitas en la informacion disponible. Por tamano, las cuantizaciones Q4-Q6 son aptas para GPUs de consumo (RTX 3060 12 GB, RTX 4070, RTX 4090), mientras que BF16 y el text encoder BF16 requieren GPUs de mayor memoria (A100, H100 o similares). NVFP4 e INT8 ConvRot estan orientados a GPUs con soporte de esas precisiones.
- Cabe en GPU de consumo: si, con cuantizaciones Q4_0 a Q8_0 y el text encoder en INT8 ConvRot (9,35 GB), aunque el total combinado puede superar los 12 GB en configuraciones de mayor calidad.
- Opciones de despliegue: ComfyUI con ComfyUI-GGUF (fork de leejet), y formatos MLX para Apple Silicon. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a caracteristicas objetivas del repositorio:

| Modelo | Parametros | Formatos | Licencia | Notas |
|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-Quantized | 7.115.124.736 | GGUF, safetensors, MLX | qwen-research | Cuantizacion no oficial, variante Uncensored |
| Qwen/Qwen-Image-2.1 (base) | no disponible | no disponible | qwen-research (segun el repo derivado) | Modelo original de Qwen, sin modificar |
| Alternativas de text-to-image | no disponible | no disponible | no disponible | No se han identificado modelos comparables en la informacion disponible |

## Limitaciones y advertencias

- La licencia es `qwen-research` (etiqueta `other`): es una licencia de investigacion, por lo que el uso comercial no esta permitido sin autorizacion expresa de Qwen; conviene revisar los terminos completos antes de cualquier despliegue productivo.
- La variante "Uncensored" elimina o reduce los filtros de seguridad del modelo original; esto puede facilitar la generacion de contenido ilegal o danino y traslada al operador la responsabilidad legal y de moderacion.
- No es un repositorio oficial de Qwen: el autor es un tercero (Drmoll1753) y los enlaces de la model card apuntan a otro perfil (abenzerps), lo que introduce riesgo de procedencia y de integridad de los pesos.
- Riesgo de alucinacion visual y artefactos propios de modelos de difusion cuantizados: las cuantizaciones agresivas (Q4_0, MLX 4-bit, NVFP4) pueden degradar la fidelidad respecto a BF16.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad del modelo.
- El repositorio tiene 0 descargas y 0 likes, sin historial de validacion por la comunidad.
- El tamano total del repo (105,2 GB) y la necesidad de descargar text encoder y VAE aparte complican el despliegue; el text encoder en BF16 (17,53 GB) es el mayor cuello de botella de memoria.
- Requiere el fork `leejet/ComfyUI-GGUF`; con la version antigua `city96/ComfyUI-GGUF` puede aparecer el error "Unknown model architecture!".

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Drmoll1753/Qwen-Image-2.1-Uncensored-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- ComfyUI-GGUF (fork de leejet): https://github.com/leejet/ComfyUI-GGUF
- Formulario de peticiones de modelos (enlace de la model card): https://abenzerps.com/request-a-model/
- Perfil referenciado en los enlaces de ficheros: https://huggingface.co/abenzerps/Qwen-Image-2.1-Uncensored-Quantized
