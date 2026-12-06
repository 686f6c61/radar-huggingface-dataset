# heypatkay/solume-objectclear-coreml

## Resumen

ObjectClear Core ML for Solume es una conversión a Core ML del modelo ObjectClear, un fine-tune del UNet de SDXL 1.0 Inpainting 0.1 diseñado para eliminar un objeto de una imagen junto con su sombra o reflejo. El modelo original fue desarrollado por Jixin Zhao, Shangchen Zhou, Zhouxia Wang, Peiqing Yang y Chen Change Loy (NTU S-Lab) y publicado en 2025 con el artículo "ObjectClear: Complete Object Removal via Object-Effect Attention". Esta versión concreta ha sido convertida a Core ML por el equipo de Solume para su uso en la función Generative Remove de su aplicación de fotografía para macOS.

El repositorio contiene únicamente el modelo convertido, las licencias y la model card; no incluye fotografías ni datos de usuario. La conversión reimplementa la red a partir del artículo y el código de los autores, y sustituye los codificadores de texto por embeddings precalculados de un prompt fijo ("remove the instance of object"), de modo que no se distribuyen tokenizadores ni codificadores de texto.

Es relevante para desarrolladores que necesiten una pipeline de eliminación de objetos con gestión de sombras y reflejos ejecutable de forma local en Apple silicon mediante Core ML, con pesos en fp16 para el UNet y el codificador de objetos y fp32 para el VAE. La licencia es no comercial (S-Lab License 1.0) y hereda además las restricciones de uso de la CreativeML Open RAIL++-M de SDXL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SDXL 1.0 Inpainting 0.1 UNet fine-tuneado (ObjectClear), con object encoder (CLIP ViT-L/14 + proyección + post-fuse MLP), VAE y embeddings de texto precalculados |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; dos resoluciones de funciones UNet: s512 y s1024) |
| Tipos de cuantizacion | fp16 (UNet y object encoder), fp32 (VAE encoder y decoder); sin cuantizaciones adicionales publicadas |
| Idiomas soportados | no disponible (prompt fijo en inglés: "remove the instance of object") |
| Licencia | S-Lab License 1.0 (no comercial) + CreativeML Open RAIL++-M (restricciones de uso, párrafo 5 y Attachment A) |
| Formato de pesos | Core ML ML Program (.mlpackage); UNet fp16 con funciones s512 y s1024 compartiendo un único archivo de pesos; VAE fp32; object encoder fp16; prompts.bin con embeddings precalculados |

## Arquitectura y entrenamiento

El modelo se basa en el UNet de SDXL 1.0 Inpainting 0.1 (fine-tune de inpainting de Stable Diffusion XL 1.0 realizado por el equipo de diffusers de Hugging Face), ajustado por los autores de ObjectClear para eliminar un objeto junto con su sombra o reflejo. La innovación principal del trabajo original es la object-effect attention, que permite al modelo atender simultáneamente al objeto a eliminar y a sus efectos asociados (sombras, reflejos) durante el proceso de inpainting. El modelo incorpora además un codificador de objetos basado en la torre de visión de CLIP ViT-L/14, una proyección y un MLP post-fuse, que aportan información del objeto a eliminar.

La conversión a Core ML no ha reentrenado ni fine-tuneado los pesos: parte de los safetensors fp16 del repositorio upstream `jixin0101/ObjectClear` (revisión `c73af80888dbd519819d0a521b5c8d0f3cda6859`) y los transforma a ML Programs. El UNet se convierte como ML Program fp16 con dos funciones (`s512` y `s1024`) que comparten un único archivo de pesos y producen una segunda salida correspondiente al mapa de atención objeto-efecto. El VAE se convierte en fp32 (encoder y decoder) porque el VAE de SDXL desborda en fp16. Los dos codificadores de texto de SDXL se sustituyen por `prompts.bin`, los embeddings precalculados del prompt fijo "remove the instance of object". La conversión se realizó con Python 3.12, torch 2.15.0, coremltools 9.0, diffusers 0.42.1, transformers 5.22.0, safetensors 0.8.0 y numpy 2.5.4 sobre macOS 27 en Apple silicon. En la actualización de 2026-11-08 (Solume r136) la función `s512` del UNet se reconvirtió a batch 2 para ejecutar en una sola llamada las dos mitades del classifier-free guidance (la negativa cero y el prompt fusionado); `s1024` permanece en batch 1 y el archivo de pesos es idéntico byte a byte al del 2026-11-05.

## Capacidades

- Eliminación de objetos en imágenes (inpainting) con un prompt fijo: "remove the instance of object".
- Eliminación conjunta del objeto y de sus efectos asociados, como sombras y reflejos, gracias a la object-effect attention.
- Entrada image-to-image con máscara implícita derivada del objeto indicado mediante el codificador de objetos (CLIP ViT-L/14 + post-fuse MLP).
- Salida determinista para la cadena de herramientas fijada (identificadores de Manifest y fecha de conversión fijos).
- Dos resoluciones de inferencia: funciones `s512` (batch 2) y `s1024` (batch 1) del UNet.
- Segunda salida del UNet: mapa de atención objeto-efecto.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: el prompt es fijo y en inglés.
- No incluye capacidades de visión general, audio ni generación de texto.

## Casos de uso

- Eliminación de objetos en fotografías de producto: el modelo borra un objeto no deseado y su sombra proyectada sobre el fondo, lo que resulta útil para catálogos y fichas de e-commerce donde las sombras residuales son un defecto visible.
- Limpieza de fotografía de viajes o paisaje: retirar turistas, señales o elementos intrusos junto con sus reflejos en agua o cristales, aprovechando la atención objeto-efecto del modelo.
- Edición fotográfica de consumo en macOS: integrado en la función Generative Remove de Solume, permite al usuario eliminar un objeto de forma local sin subir la imagen a un servidor, ya que el modelo se ejecuta mediante Core ML en Apple silicon.
- Retoque de imágenes de inmobiliaria: eliminar objetos personales, muebles o reflejos en espejos de fotografías de viviendas para presentaciones comerciales, con inferencia local y determinista.
- Preparación de datasets de visión por computador: eliminar objetos y sus sombras de imágenes de entrenamiento para evitar sesgos o artefactos en los datos, usando la salida determinista del modelo para reproducibilidad.
- Flujos de edición por lotes en pipelines de fotografía: al ser un ML Program con funciones a 512 y 1024 píxeles, puede integrarse en scripts de procesamiento por lotes en macOS que apliquen la misma operación de eliminación a colecciones de imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 6,1 GB, con UNet fp16, VAE fp32 y object encoder fp16.
- GPU recomendadas: no disponible; el modelo está convertido a Core ML y está pensado para ejecutarse en Apple silicon (macOS 27 fue el sistema de conversión).
- Compatibilidad con GPU de consumo: no disponible; no se documenta soporte para GPU NVIDIA ni CUDA.
- Opciones de despliegue: Core ML (ML Program) en macOS; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resoluciones | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ObjectClear Core ML for Solume (este) | SDXL Inpainting UNet fine-tune, Core ML | 512 y 1024 | S-Lab License 1.0 (no comercial) + RAIL++-M | Hugging Face, Core ML | Prompt fijo en inglés, conversión para macOS |
| jixin0101/ObjectClear (upstream) | SDXL Inpainting UNet fine-tune, PyTorch | no disponible | S-Lab License 1.0 | Hugging Face | Pesos originales fp16 en safetensors; incluye codificadores de texto |
| SDXL 1.0 Inpainting 0.1 | SDXL Inpainting, PyTorch | 1024 | CreativeML Open RAIL++-M | Hugging Face (diffusers) | Base del fine-tune; no especializado en eliminación de sombras/reflejos |
| Otros modelos de eliminación de objetos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Licencia no comercial: la S-Lab License 1.0 restringe el uso a fines no comerciales; cualquier uso comercial o redistribución requiere permiso de los autores.
- Restricciones adicionales de la CreativeML Open RAIL++-M (párrafo 5 y Attachment A) aplican a todos los usos y derivados; al distribuir el modelo o un derivado deben transmitirse ambas licencias y restricciones.
- Prompt fijo: el modelo solo acepta el prompt "remove the instance of object"; no admite instrucciones en otros idiomas ni prompts personalizados, lo que limita su uso fuera de la eliminación de objetos.
- Dependencia de la cadena de herramientas: la salida es determinista solo para la cadena fijada (identificadores de Manifest y fecha de conversión); cambios en Core ML o en el hardware pueden alterar los resultados.
- Riesgo de alucinación visual: como modelo generativo de inpainting, puede inventar contenido plausible en la región eliminada que no coincida con el fondo real.
- Sesgos: no se documentan sesgos específicos, pero al derivar de SDXL puede heredar sesgos del dataset de entrenamiento original; no disponible información detallada.
- Limitaciones de resolución: solo se ofrecen funciones a 512 y 1024 píxeles; no se documenta soporte para otras resoluciones.
- No es un modelo de texto: no soporta tool calling, agentes, razonamiento ni capacidades multilingües.
- La conversión no está afiliada ni respaldada por S-Lab, NTU, Stability AI ni Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/heypatkay/solume-objectclear-coreml
- Modelo upstream: https://huggingface.co/jixin0101/ObjectClear
- Repositorio de código de los autores: https://github.com/zjx0101/ObjectClear
- SDXL 1.0 base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Licencia S-Lab: incluida en el repositorio como `LICENSE`
- Licencia SDXL (CreativeML Open RAIL++-M): incluida como `LICENSE-SDXL.md`
