# huawei-csl/Z-Image-MACaQ-Diff4Diff-W4A4

## Resumen

Z-Image-MACaQ-Diff4Diff-W4A4 es un checkpoint de generacion de imagenes texto-a-imagen desarrollado por Huawei CSL (Computing Systems Lab) que consiste en el transformer del modelo Z-Image (de Tongyi-MAI) cuantizado a W4A4 (pesos y activaciones de 4 bits) mediante los metodos MACaQ y Diff4Diff, con una correccion de bajo rango (SVD, rango 32) en BF16.

El modelo resuelve el problema del coste computacional de los transformers de difusion en produccion: al cuantizar a 4 bits tanto pesos como activaciones, reduce el peso del transformer a 3,64 GB (el repo completo ocupa 3,6 GB) y acelera la generacion completa de imagen en 1,61x frente a la version BF16, con una calidad medida de 18,01 dB de PSNR y 0,3832 de LPIPS frente al modelo original.

Es relevante ahora porque combina dos tecnicas recientes de cuantizacion (MACaQ, un esquema de calibracion agnóstico al modelo, y Diff4Diff, cuantizacion diferencial de activaciones especifica para diffusion transformers) con un runtime Triton fusionado, permitiendo inferencia de Z-Image en GPUs con menos VRAM y con menor latencia. El checkpoint solo incluye el transformer; el text encoder, tokenizer, VAE y scheduler se cargan automaticamente del modelo base Z-Image.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (base: Tongyi-MAI/Z-Image), cuantizado W4A4 |
| Parametros totales | 3.415.568.448 (3,42 mil millones, pesos del checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen; sin ventana de contexto de texto) |
| Tipos de cuantizacion | W4A4 (pesos y activaciones de 4 bits); correccion SVD de rango 32 en BF16; Diff4Diff para activaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers cuantizado; el resto de componentes se cargan del modelo base) |

Propiedades adicionales del checkpoint:

| Propiedad | Valor |
|---|---|
| Modelo base | Tongyi-MAI/Z-Image |
| Metodo de cuantizacion | MACaQ |
| Guiado (guidance) | Diff4Diff |
| Correccion SVD | Rango 32, BF16 |
| Peso de los transformers | 3,64 GB |
| Tamano del repositorio | 3,6 GB |
| Resolucion de generacion de ejemplo | 1024 x 1024, 28 pasos, guidance 4 |

## Arquitectura y entrenamiento

El modelo es el transformer de difusion de Z-Image cuantizado a W4A4. La cuantizacion se realiza con MACaQ (Fast, Model Agnostic Calibrated Quantization for Low-Precision Weights and Activations), un metodo de calibracion agnóstico al modelo, combinado con Diff4Diff (Differential Activation Quantization for Diffusion Transformers), una tecnica de cuantizacion diferencial de activaciones especifica para diffusion transformers que se activa por defecto en la inferencia. Ademas se aplica una correccion SVD de rango 32 en BF16 para compensar el error de cuantizacion de los pesos.

No se dispone de informacion sobre los datos de entrenamiento del modelo base Z-Image (numero de tokens, composicion del dataset, uso de RLHF/DPO), ya que la model card no los detalla y el checkpoint es una version cuantizada, no reentrenada. La innovacion tecnica destacable es el runtime fusionado en Triton de MACaQ, que ejecuta las operaciones cuantizadas de forma fusionada y habilita Diff4Diff, la correccion SVD y la inferencia fusionada de forma automatica.

## Capacidades

- Generacion de imagenes texto-a-imagen con prompts en lenguaje natural (ejemplo de la model card: generacion de una imagen 1024x1024 en 28 pasos con guidance 4).
- Prompt negativo opcional mediante `--negative-prompt` para describir contenido no deseado.
- Control de la generacion mediante altura, anchura, numero de pasos, escala de guidance y semilla.
- Inferencia de bajo coste: las activaciones y pesos cuantizados a 4 bits con runtime Triton fusionado reducen la VRAM y la latencia frente a BF16.
- Compatibilidad con el pipeline de diffusers del repositorio MACaQ (el checkpoint contiene solo el transformer; text encoder, tokenizer, VAE y scheduler se cargan del modelo Z-Image original).
- No se documentan capacidades de vision, audio, tool calling, agentes ni razonamiento en la model card.
- Idiomas soportados: no disponible.

## Casos de uso

- Generacion de imagenes en produccion con restricciones de VRAM: el checkpoint cuantizado a W4A4 ocupa 3,64 GB de pesos del transformer, lo que permite servir Z-Image en GPUs con mucha menos memoria que la version BF16.
- Servicios de generacion de imagenes con requisitos de latencia: el runtime fusionado de MACaQ con Diff4Diff reporta una aceleracion de 1,61x frente a BF16 en la generacion completa de imagen, adecuado para entornos interactivos.
- Generacion de imagenes a 1024x1024 en un pipeline de diffusers con el CLI del repositorio MACaQ: el checkpoint se carga directamente y el resto de componentes se obtienen del modelo base, lo que simplifica el despliegue.
- Prototipado rapido de aplicaciones texto-a-imagen con prompt negativo: se pueden describir contenidos no deseados y ajustar pasos, guidance y semilla para iterar sobre la salida.
- Evaluacion comparativa de metodos de cuantizacion: el checkpoint sirve como referencia de un esquema W4A4 con correccion SVD, comparandolo con SVDQuant (1,21x y 17,91 dB de PSNR) para estudios de compression.
- Investigacion en cuantizacion de diffusion transformers: la combinacion MACaQ + Diff4Diff + SVD de rango 32 ofrece un caso de estudio reproducible sobre calidad (PSNR/LPIPS) y velocidad.
- Despliegue en entornos con presupuesto de memoria reducido para lotes moderados de generacion de imagenes (por ejemplo, generacion de miniaturas o assets) donde la cuantizacion a 4 bits de pesos y activaciones es aceptable.

## Benchmarks y rendimiento

La model card publica una comparativa de velocidad y calidad frente a SVDQuant, medidos en 200 imagenes emparejadas frente a BF16 (PSNR y LPIPS):

| Metodo | Velocidad (aceleracion) | PSNR (dB) | LPIPS |
|---|---:|---:|---:|
| SVDQuant | 1,21x | 17,91 | 0,3945 |
| MACaQ + SVD + Diff4Diff | 1,61x | 18,01 | 0,3832 |

Notas: la referencia SVDQuant usa kernels W4A4 nativos y proyecciones SVD en BF16 separadas; MACaQ usa el runtime Triton fusionado; ambos usan SVD de rango 32. No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, etc.) ni comparativas con el modelo base BF16 en otros contextos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion. El transformer cuantizado pesa 3,64 GB; a ello hay que sumar el text encoder, el VAE y el scheduler del modelo base Z-Image, ademas de las activaciones, que no se detallan.
- GPU recomendadas: no disponible. El runtime usa kernels Triton fusionados, por lo que se requiere soporte de Triton y de operaciones cuantizadas compatibles con la GPU.
- Cabe en GPU consumer: no disponible de forma explicita; el tamano del transformer cuantizado (3,64 GB) es compatible con GPUs consumer de VRAM media/alta, pero no se especifica el modelo concreto.
- Opciones de despliegue: el repositorio MACaQ (CLI `python diffusers/cli.py run` con el checkpoint descargado via `hf download`) y el pipeline de diffusers del propio repositorio. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de difusion de imagenes).
- Latencia y throughput estimados: la model card solo reporta la aceleracion relativa de 1,61x frente a BF16; no se publican valores absolutos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (PSNR / LPIPS) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Z-Image-MACaQ-Diff4Diff-W4A4 | 3,42 mil millones (checkpoint) | No aplica (imagen) | 18,01 dB / 0,3832 | Apache 2.0 | Hugging Face (huawei-csl) |
| Z-Image (base BF16) | no disponible | No aplica (imagen) | Referencia (1x velocidad) | Apache 2.0 | Hugging Face (Tongyi-MAI) |
| SVDQuant (referencia en la model card) | no disponible | No aplica (imagen) | 17,91 dB / 0,3945 | no disponible | no disponible |

La comparativa se limita a los datos de la model card; no se dispone de informacion sobre otros modelos de difusion cuantizados comparables ni de sus parametros.

## Limitaciones y advertencias

- Es un modelo de generacion de imagenes, no de texto: no soporta tool calling, agentes ni razonamiento multi-turno.
- La cuantizacion W4A4 introduce perdida de calidad frente a BF16: 18,01 dB de PSNR y 0,3832 de LPIPS medidos en 200 imagenes; en produccion esto puede ser apreciable en detalles finos.
- El checkpoint solo contiene el transformer cuantizado; es necesario cargar text encoder, tokenizer, VAE y scheduler del modelo base Tongyi-MAI/Z-Image, lo que anade dependencias y peso al despliegue.
- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar de Z-Image, los sesgos del modelo base no se documentan aqui.
- Riesgo de alucinacion: no disponible; en modelos de difusion se manifiesta como artefactos o contenido incorrecto generado a partir del prompt.
- Restricciones de licencia: Apache 2.0, uso comercial permitido; se recomienda conservar avisos de copyright y la atribucion a Tongyi-MAI/Z-Image.
- El CLI exige nombres de fichero de salida nuevos para cada imagen, y el prompt negativo se pasa como argumento opcional.
- Requiere el repositorio MACaQ y el runtime Triton fusionado; no funciona con un pipeline de diffusers generico sin dicho repositorio.
- Idiomas soportados: no disponible; la model card no detalla el soporte multilingue de los prompts.
- No se publican datos de sesgo, mitigaciones ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/huawei-csl/Z-Image-MACaQ-Diff4Diff-W4A4
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image
- Repositorio MACaQ: https://github.com/huawei-csl/MACaQ
- Guia Z-Image con Diff4Diff: https://github.com/huawei-csl/MACaQ/tree/main/diffusers#z-image-with-diff4diff
- Paper MACaQ: https://arxiv.org/abs/2611.10649
- Paper Diff4Diff: https://arxiv.org/abs/2611.36272
