# Khalars/Qwen-Image-2.1-Uncensored-Quantized

## Resumen

Qwen-Image-2.1-Uncensored-Quantized es un paquete de cuantizaciones publicadas por el usuario Khalars (los enlaces de la model card apuntan al espacio `abenzerps`) a partir de los pesos del modelo base Qwen/Qwen-Image-2.1, un modelo de difusion texto-a-imagen de Qwen. El repositorio no introduce un modelo nuevo, sino versiones cuantizadas del transformer de difusion en formatos GGUF, safetensors (FP8, INT8 ConvRot, NVFP4) y MLX (4, 6 y 8 bits), ademas de los modelos auxiliares necesarios (text encoder Qwen3-VL 8B y VAE), pensados para ejecucion local en ComfyUI y Apple Silicon.

La relevancia practica reside en que reduce el peso del transformer de difusion de 14,23 GB en BF16 a 4,15-4,60 GB en Q4_0/Q4_K_M, lo que permite inferencia texto-a-imagen en GPUs de consumo y en Mac con memoria unificada. El repositorio completo ocupa 105,2 GB, pero el usuario descarga solo los ficheros necesarios (transformer cuantizado, text encoder y VAE). Los metadatos del Hub declaran 7.115.124.736 parametros para los pesos completos.

La ficha se elabora unicamente con los datos del Hub y de la model card, que no incluyen arquitectura, datos de entrenamiento, licencia completa ni resultados numericos de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen con text encoder Qwen3-VL 8B y VAE propio; detalles internos del transformer no disponibles |
| Parametros totales | 7.115.124.736 (pesos completos, metadatos del Hub); el paquete incluye ademas un text encoder de 8B no contabilizado en esa cifra |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0), safetensors (FP8, INT8 ConvRot, NVFP4, BF16), MLX (4, 6 y 8 bits); text encoder en BF16 e INT8 ConvRot |
| Idiomas soportados | no disponibles |
| Licencia | qwen-research (tag `license: other` en el Hub) |
| Formato de pesos | GGUF, safetensors y MLX safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del transformer de difusion: solo identifica el pipeline como `text-to-image`, el modelo base Qwen/Qwen-Image-2.1 y la relacion `quantized`, y enumera los ficheros derivados. El pipeline requiere tres componentes: el transformer de difusion (objeto de las cuantizaciones), un text encoder Qwen3-VL de 8B parametros (17,53 GB en BF16; 9,35 GB en INT8 ConvRot) y un VAE de 676 MB en BF16. El peso del transformer en BF16 es de 14,23 GB y en las variantes cuantizadas baja a 7,59 GB (Q8_0), 5,88 GB (Q6_K), 5,22 GB (Q5_K_M), 4,60 GB (Q4_K_M), 4,15 GB (Q4_0) y 4,20 GB (NVFP4).

No hay informacion disponible sobre volumen de datos de entrenamiento, composicion del dataset, uso de RLHF/DPO ni tecnicas de muestreo o decodificacion. La model card menciona un grafico de benchmark (`assets/Qwen-Image-2.1-Benchmark.png`) sin datos numericos legibles en el texto. El sufijo "Uncensored" sugiere la retirada o relajacion de filtros de contenido, pero la model card no documenta ningun procedimiento de reentrenamiento, fine-tuning ni comparacion entre las versiones GGUF "base" y "UC".

## Capacidades

- Generacion de imagenes a partir de prompts de texto (`pipeline_tag: text-to-image`).
- Ejecucion local mediante ComfyUI con el nodo ComfyUI-GGUF, con soporte nativo anunciado para Qwen-Image 2.1 en el fork `leejet/ComfyUI-GGUF`.
- Carga de pesos en formato GGUF y safetensors en ComfyUI, con ficheros auxiliares de text encoder y VAE en el mismo repositorio.
- Variantes optimizadas para Apple Silicon mediante MLX en 4, 6 y 8 bits.
- Variantes NVFP4 e INT8 ConvRot orientadas a GPUs con soporte de cuantizacion de baja precision.
- Text encoder basado en Qwen3-VL 8B, disponible en BF16 e INT8 ConvRot.
- No se documentan capacidades de edicion de imagen, inpainting, control de posicion, tool calling, agentes ni modo "thinking".

## Casos de uso

- Generacion de imagenes en local con GPU de consumo: usando Q4_K_M (4,60 GB) o Q4_0 (4,15 GB) mas el text encoder INT8 (9,35 GB) y el VAE (676 MB), el conjunto cabe en GPUs de 16-24 GB de VRAM dentro de ComfyUI.
- Estaciones de trabajo Apple Silicon: las variantes MLX de 4 bits (4,00 GB) y 6 bits (5,78 GB) permiten ejecutar el pipeline en Mac con memoria unificada, evitando GPU dedicada.
- Prototipado rapido de pipelines de generacion: Q4_K_M como opcion equilibrada en tamano y calidad dentro de ComfyUI para iterar prompt y sampler sin recompilar.
- Servidores con GPUs NVIDIA recientes: NVFP4 (4,20 GB) o INT8 ConvRot (6,76 GB) reducen el coste de memoria por instancia cuando se encolan varios jobs de generacion.
- Produccion con CDN/almacenamiento limitado: el repositorio 105,2 GB contiene todas las variantes; en despliegue solo se descarga el transformer, el text encoder y el VAE requeridos, reduciendo el traslado a entre 14 y 25 GB segun combinacion.
- Flujos de trabajo que requieren prompts sin restricciones editoriales: la variante etiquetada "Uncensored" apunta a usos artisticos o creativos donde los filtros previos son un estorbo, con las salvedades legales y de licencia indicadas mas abajo.
- Investigacion comparativa de cuantizacion: el repositorio proporciona el mismo transformer en BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0, FP8, INT8 ConvRot, NVFP4 y MLX 4/6/8 bits, lo que permite medir degradacion visual por nivel de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card enlaza un grafico (`assets/Qwen-Image-2.1-Benchmark.png`) sin valores transcribibles ni comparativas tabuladas.

## Requisitos de hardware

- VRAM minima estimada solo para el transformer: 4,15 GB con Q4_0, 4,60 GB con Q4_K_M, 5,22 GB con Q5_K_M, 5,88 GB con Q6_K, 7,59 GB con Q8_0 o BF16 GGUF (14,23 GB), 4,20 GB con NVFP4, 6,63 GB con FP8 y 6,76 GB con INT8 ConvRot.
- Debe sumarse el text encoder: 17,53 GB en BF16 o 9,35 GB en INT8 ConvRot, mas 676 MB del VAE. Con Q4_K_M e INT8 ConvRot el total ronda los 15,5 GB, por lo que se recomienda GPU de 16-24 GB para margen de activaciones y latentes.
- GPU recomendadas: RTX 4080/4090 (16-24 GB) para Q4_0-Q6_K con text encoder INT8; A100/H100 para BF16 o Q8_0 con text encoder BF16; el soporte NVFP4 depende de GPU con esa capacidad (modelos recientes de NVIDIA) y no se detalla en la model card.
- Apple Silicon: MLX 4 bits (4,00 GB), 6 bits (5,78 GB) u 8 bits (7,56 GB) mas text encoder y VAE; funciona en Mac con memoria unificada de 16 GB o superior segun cuantizacion.
- Despliegue: ComfyUI con ComfyUI-GGUF (fork `leejet/ComfyUI-GGUF`); los ficheros safetensors se cargan en ComfyUI con el nodo de carga correspondiente. No se mencionan vLLM, llama.cpp, Ollama ni TGI porque el pipeline es de difusion, no autoregresivo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-Quantized | 7,12B (transformer) + 8B text encoder | no disponible | sin datos numericos | qwen-research | Hub HF, 0 descargas |
| Qwen/Qwen-Image-2.1 | no disponible | no disponible | no disponible | qwen-research | Hub HF (modelo base) |
| Otras cuantizaciones de Qwen-Image-2.1 | no disponible | no disponible | no disponible | dependiente del autor | no disponible en el material proporcionado |

No hay datos de modelos comparables proporcionados en la informacion; la unica referencia verificable es el modelo base Qwen/Qwen-Image-2.1.

## Limitaciones y advertencias

- Licencia `qwen-research`: es una licencia de investigacion, con restricciones para uso comercial; debe revisarse el texto completo antes de cualquier despliegue productivo.
- La model card enlaza al espacio `abenzerps` y no a `Khalars` para los ficheros, y las relaciones base "UC" y "base" aparecen con rutas distintas; conviene verificar que los ficheros descargados corresponden al commit deseado.
- No hay resultados de benchmarks publicados que permitan cuantificar la perdida de calidad por cuantizacion.
- El repositorio de 105,2 GB incluye todas las variantes; descargar el snapshot completo consume disco y ancho de banda innecesarios.
- La etiqueta "Uncensored" implica ausencia de filtros de contenido; el usuario asume la responsabilidad legal y de moderacion en cualquier servicio expuesto a terceros.
- Riesgo de sesgos y alucinaciones visuales inherente a modelos texto-a-imagen; no se han documentado evaluaciones de sesgo ni de fidelidad al prompt.
- Idiomas soportados no declarados: no se puede garantizar calidad en prompts en castellano.
- Requiere el fork `leejet/ComfyUI-GGUF`; con la version `city96/ComfyUI-GGUF` la model card advierte del error "Unknown model architecture!".
- La model card aparece truncada en la seccion de instalacion de ComfyUI; faltan los pasos finales de configuracion del nodo.
- Fecha de creacion 2026-12-30, 0 descargas y 0 likes: el repositorio no tiene validacion de la comunidad ni garantia de mantenimiento.

## Enlaces

- Repositorio en el Hub: https://huggingface.co/Khalars/Qwen-Image-2.1-Uncensored-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- ComfyUI-GGUF (fork recomendado): https://github.com/leejet/ComfyUI-GGUF
- Formulario de peticiones de modelos del autor: https://abenzerps.com/request-a-model/
- Grafico de benchmark enlazado en la model card: `assets/Qwen-Image-2.1-Benchmark.png` (ruta relativa dentro del repositorio)
- Ficheros citados en la model card (espacio `abenzerps`): qwen-image-2.1-UC-BF16.gguf, qwen-image-2.1-UC-fp8.safetensors, qwen-image-2.1-UC-int8_convrot.safetensors, qwen-image-2.1-UC-NVFP4.safetensors, qwen-image-2.1-UC-MLX-4bit.safetensors, qwen-image-2.1-UC-MLX-6bit.safetensors, qwen-image-2.1-UC-MLX-8bit.safetensors, qwen-image-2.1-UC-Q8_0.gguf, qwen-image-2.1-UC-Q6_K.gguf, qwen-image-2.1-UC-Q5_K_M.gguf, qwen-image-2.1-UC-Q4_K_M.gguf, qwen-image-2.1-UC-Q4_0.gguf, text_encoders/qwen3vl_8b_bf16.safetensors, text_encoders/qwen3vl_8b_int8_convrot.safetensors, vae/qwen_image_2.1_vae_bf16.safetensors
