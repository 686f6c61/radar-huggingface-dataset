# keochansothea/fashn-vton-1.5

## Resumen

FASHN VTON v1.5 es un modelo de prueba virtual (virtual try-on) basado en difusión que genera imagenes fotorrealistas de una persona vistiendo una prenda a partir de dos imagenes RGB: una de la persona y otra de la prenda. Lo desarrolla FASHN AI (autores Dan Bochman y Aya Bochman) y se distribuye bajo licencia Apache-2.0 en Hugging Face a traves del repositorio `keochansothea/fashn-vton-1.5`.

El modelo emplea una arquitectura MMDiT (Multimodal Diffusion Transformer) de 972 millones de parametros que opera directamente en espacio de pixeles con un patch embedding de 12x12, evitando la perdida de informacion que introduce la codificacion VAE. Funciona en modo sin mascaras de segmentacion por defecto (maskless inference) y soporta tanto prendas fotografiadas sobre modelo como imagenes de producto planas (flat-lay).

Su relevancia actual reside en que elimina la dependencia de mascaras de segmentacion y parsers humanos complejos, preserva la identidad corporal (tatuajes, caracteristicas fisicas, prendas culturales como hiyabs) y reduce los requisitos de memoria a unos 8 GB de VRAM, lo que facilita su despliegue en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MMDiT (Multimodal Diffusion Transformer) |
| Parametros totales | 972M (971.814.240) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, precision bfloat16 en Ampere+) |
| Idiomas soportados | en (etiqueta de idioma del repositorio) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 1.9 GB) |

Especificaciones adicionales de arquitectura:

| Componente | Valor |
|---|---|
| Hidden size | 1280 |
| Cabezas de atencion | 10 |
| Bloques double-stream | 8 (atencion cross-modal) |
| Bloques single-stream | 16 (self-attention) |
| Bloques patch mixer | 4 (preprocesado) |
| Tamano de patch | 12x12 |
| Resolucion de salida | 576x864 |
| Precision | bfloat16 (GPUs Ampere+) |

## Arquitectura y entrenamiento

El modelo se basa en MMDiT, un transformer de difusion multimodal con 8 bloques double-stream que aplican atencion cruzada entre las representaciones de persona y prenda, seguidos de 16 bloques single-stream con self-attention y 4 bloques de patch mixer para el preprocesado. La innovacion principal es la generacion en espacio de pixeles: en lugar de codificar y decodificar mediante un VAE, el modelo trabaja directamente sobre pixeles RGB con patch embedding de 12x12, lo que conserva con mayor fidelidad texturas y patrones finos.

El entrenamiento se realizo desde cero en dos fases: la primera con 18 millones de pares de prueba virtual enmascarados; la segunda con una mezcla 50/50 de pares enmascarados y 4 millones de triples sinteticos generados a partir del checkpoint de la fase 1. Como optimizacion computacional se aplico token dropping de hasta el 75%. La inferencia es maskless por defecto, lo que permite que la prenda adopte su forma natural sin las restricciones de contorno impuestas por la ropa original.

## Capacidades

- Generacion de imagenes fotorrealistas de prueba virtual a partir de una imagen de persona y otra de prenda.
- Soporte de tres categorias de prenda: `tops` (camisetas, blusas, chaquetas, jerseys), `bottoms` (pantalones, faldas, pantalones cortos) y `one-pieces` (vestidos, monos, petos).
- Acepta tanto prendas fotografiadas sobre modelo (`model`) como imagenes de producto planas (`flat-lay`).
- Inferencia sin mascaras de segmentacion (maskless) por defecto, con preservacion de la identidad corporal (tatuajes, caracteristicas fisicas, prendas culturales como hiyabs).
- Extraccion automatica de keypoints de pose mediante DWPose (integrada en el pipeline).
- Generacion de 1 a 4 muestras por inferencia (`num_samples`), con control de pasos de muestreo (20/30/50) y escala de guidance (1.5 por defecto).
- No dispone de capacidades de texto, razonamiento, codigo, tool calling ni agentes: es un modelo puramente de imagen a imagen.

## Casos de uso

- Probador virtual en comercio electronico: el modelo recibe la foto del usuario y la imagen de producto del catalogo (flat-lay) y devuelve una imagen fotorrealista de la persona con la prenda puesta, reduciendo las devoluciones por talla o aspecto.
- Generacion de catalogos de moda a escala: con una sola imagen de prenda y varias imagenes de modelos se pueden producir variantes de producto en distintos cuerpos y poses, usando `num_samples` de 1 a 4 por inferencia y seed fija para reproducibilidad.
- Aplicaciones de estilismo y recomendacion: integrado en un asistente de moda que combina prendas de las tres categorias (tops, bottoms, one-pieces) sobre la foto del usuario para previsualizar conjuntos.
- Prototipado de diseno de prendas: los disenadores pueden validar como queda un patron o estampado sobre un cuerpo real antes de fabricar, gracias a la preservacion de texturas del espacio de pixeles.
- Investigacion en vision por computador: como referencia maskless para estudios de transferencia de prenda, preservacion de identidad y generacion en espacio de pixeles frente a enfoques basados en VAE.
- Creacion de contenido para redes sociales y moda digital: generacion de imagenes de outfit a partir de fotos de producto con ~5 segundos de inferencia en H100, adecuado para flujos de produccion por lotes.
- Demostraciones interactivas en Spaces: el repositorio incluye un Space oficial de Hugging Face para probar el modelo sin infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados en la model card son de inferencia: aproximadamente 5 segundos por imagen en una NVIDIA H100 y un requisito de unos 8 GB de VRAM.

## Requisitos de hardware

- VRAM estimada para inferencia: ~8 GB segun la model card.
- Precision: bfloat16 automatico en GPUs Ampere o superiores (RTX 30xx/40xx, A100, H100).
- GPU recomendadas: NVIDIA H100 para el mejor rendimiento (~5 s por inferencia); A100 y RTX 30xx/40xx son compatibles con bfloat16.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM (por ejemplo RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 y superiores).
- Opciones de despliegue: pipeline Python propio (`fashn_vton.TryOnPipeline`) y CLI (`examples/basic_inference.py`); el repositorio incluye scripts de descarga de pesos (`scripts/download_weights.py`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM).
- Dependencias adicionales: modelos ONNX de DWPose para deteccion de pose y pesos de parser humano (~244 MB) que se descargan automaticamente en el primer uso.
- Latencia y throughput: ~5 segundos por imagen en H100; no se proporcionan datos para otras GPUs.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. A continuacion se comparan unicamente los atributos conocidos de este modelo frente a alternativas del mismo ambito, marcando como "no disponible" los datos no confirmados:

| Modelo | Parametros | Resolucion de salida | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FASHN VTON v1.5 | 972M | 576x864 | MMDiT en espacio de pixeles, maskless | Apache-2.0 | Hugging Face, GitHub, Space |
| Alternativas VTON basadas en VAE (p. ej. IDM-VTON, OOTDiffusion) | no disponible | 1K+ segun la model card | Difusion con VAE y mascaras | no disponible | no disponible |
| Alternativas basadas en GAN (p. ej. HR-VITON, VITON-HD) | no disponible | no disponible | GAN con parser humano | no disponible | no disponible |

Nota: la model card menciona explicitamente que las arquitecturas basadas en VAE soportan resoluciones de 1K o superiores, frente a los 576x864 de FASHN VTON v1.5, pero no ofrece cifras concretas de los modelos comparados.

## Limitaciones y advertencias

- Resolucion limitada: la salida de 576x864 es inferior a la de arquitecturas basadas en VAE que soportan 1K o mas.
- Preservacion de la forma corporal imperfecta: puede haber desviaciones debido a la generacion de triples sinteticos durante el entrenamiento.
- Transiciones de prenda: pueden quedar trazas de la prenda original al cambiar de prendas largas a cortas o de voluminosas a ajustadas.
- Requisitos de hardware: se recomienda GPU dedicada para velocidades de inferencia razonables; sin GPU el rendimiento no es practico.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; al tratarse de un modelo entrenado con datos de moda, es previsible que refleje los sesgos de ese dominio (no confirmado en la model card).
- Riesgo de alucinacion visual: como modelo generativo de difusion, puede producir detalles de prenda o cuerpo no presentes en las imagenes de entrada; no se documenta una tasa concreta.
- Idioma: el modelo no procesa texto; la etiqueta de idioma `en` del repositorio no implica capacidades linguisticas.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantia; conviene revisar las obligaciones de distribucion de la licencia antes de integrarlo en produccion.
- Repositorio de terceros: el modelo aparece bajo el usuario `keochansothea` con 0 descargas y 0 likes; el codigo y los pesos oficiales se referencian en GitHub (`fashn-AI/fashn-vton-1.5`) y en el Space oficial, por lo que conviene verificar la procedencia de los pesos antes de usarlos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/keochansothea/fashn-vton-1.5
- Pagina del proyecto: https://fashn.ai/research/vton-1-5
- Repositorio GitHub: https://github.com/fashn-AI/fashn-vton-1.5
- Hugging Face Space: https://huggingface.co/spaces/fashn-ai/fashn-vton-1.5
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
