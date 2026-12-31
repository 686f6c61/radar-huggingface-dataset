# heypatkay/solume-objectclear-coreml

## Resumen
Solume-objectclear-coreml es la conversion a Core ML de ObjectClear, un modelo de inpainting derivado de SDXL 1.0 Inpainting 0.1 cuyo UNet ha sido ajustado para eliminar un objeto junto con su sombra o reflejo. El modelo original fue desarrollado por investigadores del NTU S-Lab (Jixin Zhao, Shangchen Zhou, Zhouxia Wang, Peiqing Yang y Chen Change Loy) y publicado en 2025; esta version la convierte Solume, una aplicacion de fotografia para macOS.

El modelo resuelve el problema de la eliminacion completa de objetos: en lugar de borrar solo la mascara, atiende al "efecto" del objeto (sombras, reflejos, oclusion) para reconstruir coherentemente la escena. Se empaqueta como ML Programs con la UNet en fp16, el VAE en fp32 y el codificador de objeto en fp16, con los text encoders sustituidos por embeddings precalculados de un prompt fijo ("remove the instance of object"). El repositorio ocupa 6,1 GB y la licencia S-Lab 1.0 restringe el uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SDXL 1.0 Inpainting (UNet diffusion) fine-tuned; conversion a Core ML (ML Program) |
| Parametros totales | no disponible (peso del repo: 6,1 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (UNet y codificador de objeto), fp32 (VAE encoder/decoder); sin cuantizacion int8/int4 |
| Idiomas soportados | no disponible (prompt fijo en ingles: "remove the instance of object") |
| Licencia | S-Lab License 1.0 (no comercial) + CreativeML Open RAIL++-M (restricciones de uso de SDXL, Attachment A) |
| Formato de pesos | Core ML ML Program (`.mlpackage`); UNet con funciones `s512` y `s1024` compartiendo un unico fichero de pesos |

## Arquitectura y entrenamiento
El pipeline es de difusion tipo SDXL Inpainting: una UNet recibe el latente ruidoso, la mascara y el embedding precalculado del prompt, y produce el latente reconstruido mas un segundo output con el mapa de atencion de efecto de objeto (object-effect attention). El VAE de SDXL se usa como encoder (salida: media de la distribucion latente) y decoder, en fp32 porque el VAE de SDXL desborda en fp16. El codificador de objeto es el vision tower CLIP ViT-L/14 con la proyeccion y el MLP post-fuse de ObjectClear, en fp16.

No se han publicado en esta informacion detalles sobre el dataset y el volumen de entrenamiento de ObjectClear original. La conversion no ha reentrenado pesos: la model card indica explicitamente que los pesos no se han fine-tuned. La innovacion tecnica destacable es el mecanismo de object-effect attention, que guia la generacion para eliminar sombras y reflejos asociados al objeto, no solo el area enmascarada. La conversion usa Python 3.12, torch 2.15.0, coremltools 9.0, diffusers 0.42.1 y transformers 5.22.0 sobre macOS 27 (Apple silicon); el output es determinista para esa toolchain.

## Capacidades
- Eliminacion de objetos en imagen (inpainting) a partir de una mascara, con reconstruccion de sombras y reflejos mediante object-effect attention.
- Generacion de imagen condicionada por prompt fijo en ingles ("remove the instance of object"); no acepta prompts libres.
- Funciones `s512` y `s1024` para resoluciones de trabajo 512 y 1024 pixeles; la UNet `s512` se reconvirtio a batch 2 para ejecutar en una sola llamada las dos mitades del classifier-free guidance (negativo cero y prompt fusionado).
- Mapa auxiliar de atencion de efecto de objeto como segundo output de la UNet.
- Soporte de tool calling, agentes, razonamiento y capacidades multilingues: no disponibles (modelo de imagen).
- Modos de pensamiento o vision adicionales a la condicionada por mascara: no disponibles.

## Casos de uso
- Eliminacion de objetos en fotos desde una app de escritorio: el modelo encaja en un pipeline local de macOS que envia imagen + mascara a la ML Program y devuelve la imagen limpia, sin depender de servicios en la nube; Solume lo descarga e instala solo si los ficheros coinciden con el tamano y el SHA-256 fijados.
- Limpieza de fotografias de producto: al eliminar el objeto principal tambien se reconstruyen su sombra de contacto y su reflejo, que es precisamente el caso problematico que ObjectClear trata.
- Retoque de fotografia de interiores y arquitectura: borrar muebles o elementos temporales (cables, postes, senales) manteniendo la coherencia de suelos, paredes y sombras proyectadas.
- Investigacion sobre inpainting y atencion en difusion: el mapa de atencion de efecto de objeto como segundo output permite estudiar que regiones guian la reconstruccion de sombras y reflejos.
- Automatizacion de limpieza de datasets de vision: quitar marcas de agua, logos o elementos superpuestos de imagenes de entrenamiento en entornos no comerciales.
- Integracion en prototipos de edicion foto asistida on-device: el formato Core ML permite ejecucion nativa en Apple silicon sin Python en tiempo de inferencia, con embeddings de prompt precalculados que reducen la carga del pipeline.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/unified memory estimada: no disponible cifra exacta en la informacion; el repositorio pesa 6,1 GB y la UNet va en fp16 mientras que el VAE esta duplicado en fp32, por lo que la huella en memoria sera del orden de varios GB.
- Diseñado para ejecucion en macOS sobre Apple silicon (toolchain macOS 27, apple silicon); el modelo Core ML no esta pensado para GPUs NVIDIA.
- GPU recomendadas para el modelo original (SDXL Inpainting): no disponibles en la informacion; los modelos de la familia SDXL suelen requerir GPUs con al menos 8-12 GB de VRAM en fp16.
- Cabida en GPU de consumo: no disponible en la informacion para esta conversion Core ML.
- Opciones de despliegue: Core ML / ML Program en macOS; el modelo upstream `jixin0101/ObjectClear` (safetensors fp16) es desplegable con diffusers/PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de difusion).
- Latencia y throughput: no disponibles; solo se indica una mejora cualitativa de velocidad de carga en macOS 27.2 y posteriores, porque la UNet duplica la entrada de cada capa lineal que compartia entrada, sin cambiar pesos ni salida.
- Restriccion practica del despliegue: sin tokenizer ni text encoder; el prompt esta fijo, por lo que no se puede cambiar la instruccion en tiempo de ejecucion.

## Comparativa con modelos similares

| Modelo | Base | Formato | Licencia | Contexto / resolucion | Disponibilidad |
|---|---|---|---|---|---|
| Solume-objectclear-coreml | SDXL 1.0 Inpainting + fine-tune ObjectClear | Core ML ML Program | S-Lab 1.0 (no comercial) + RAIL++-M | 512 y 1024 | Hugging Face (repo heypatkay) |
| jixin0101/ObjectClear (upstream) | SDXL 1.0 Inpainting + fine-tune ObjectClear | safetensors fp16 (PyTorch) | S-Lab 1.0 (no comercial) | no disponible en la informacion | Hugging Face |
| SDXL 1.0 Inpainting 0.1 | SDXL inpainting fine-tune de Hugging Face | safetensors (PyTorch) | CreativeML Open RAIL++-M | 1024 | Hugging Face |
| Modelos de object removal generalistas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Licencia restrictiva: S-Lab License 1.0 limita a uso no comercial; cualquier uso comercial o redistribucion requiere permiso de los autores (contactos al final de `LICENSE`).
- Se anaden las restricciones de uso de SDXL (CreativeML Open RAIL++-M, parrafo 5 y Attachment A) a todos los usos de estos ficheros y de cualquier derivado; si se distribuye, hay que acompanar ambas licencias.
- Prompt fijo: los text encoders no se incluyen; solo se pueden usar los embeddings precalculados de "remove the instance of object". No hay soporte para instrucciones personalizadas ni multilingues.
- Sin garantia de generalizacion fuera del caso de eliminacion de objetos: es un fine-tune especializado, no un modelo general de generacion.
- Riesgo de artefactos y alucinaciones visuales en regiones grandes o texturas complejas: no se documentan tasas de exito ni evaluaciones cuantitativas.
- La conversion es no oficial: no esta hecha, afiliada ni avalada por S-Lab, NTU, Stability AI ni Hugging Face.
- Actualizacion de 2026-11-08: se reconvirtio la funcion `s512` a batch 2; los ficheros del commit anterior siguen descargables, pero la integracion debe fijar el commit para evitar cambios de tamano o SHA-256.
- Solo macOS/Apple silicon: no es desplegable con runtimes CUDA o de servidor habituales sin reconvertir desde el modelo upstream.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/heypatkay/solume-objectclear-coreml
- Modelo base: https://huggingface.co/jixin0101/ObjectClear
- Repositorio de codigo de los autores: https://github.com/zjx0101/ObjectClear
- Paper de referencia (citado en la model card): "ObjectClear: Complete Object Removal via Object-Effect Attention", 2025, NTU S-Lab
- SDXL base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Licencia S-Lab 1.0 y licencia SDXL: ficheros `LICENSE` y `LICENSE-SDXL.md` en el repositorio
