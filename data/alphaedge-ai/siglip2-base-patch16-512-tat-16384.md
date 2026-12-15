# alphaedge-ai/siglip2-base-patch16-512-tat-16384

## Resumen

`siglip2-base-patch16-512-tat-16384` es una version podada (trimmed) del codificador vision-lenguaje `google/siglip2-base-patch16-512`, publicada por el usuario `alphaedge-ai`. El modelo reduce el vocabulario original de 256.000 tokens a 16.384 (una reduccion del 93,60%) para optimizarlo en tatar, lo que rebaja el numero de parametros de 375.823.874 a 191.798.786 (un 48,97% menos) y el tamano del repositorio a unos 0,8 GB.

La poda se realizo con la tecnica de trimming descrita en el blog de Hugging Face, usando 27.911 textos del conjunto `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del idioma tatar. El resultado conserva la arquitectura SigLIP 2 (un codificador de imagenes y texto con perdida sigmoidea) y la tarea de clasificacion zero-shot de imagenes, pero con una huella de memoria mucho menor.

Es relevante porque demuestra una via practica para desplegar modelos vision-lenguaje multilingues en entornos con recursos limitados o para idiomas concretos, manteniendo la licencia Apache 2.0 del modelo base y la compatibilidad con `sentence-transformers` y `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador dual vision-lenguaje, transformer) |
| Parametros totales | 191.798.786 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings; no aplica ventana generativa) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posterior no documentada) |
| Idiomas soportados | tt (tatar) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Resolucion de parche | patch16, 512 (segun nombre del modelo) |
| Tamano del vocabulario | 16.384 tokens |
| Tamano del repositorio | 0,8 GB |
| Libreria | sentence-transformers |
| Tarea (pipeline) | zero-shot-image-classification |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base `google/siglip2-base-patch16-512`, un codificador dual que proyecta imagenes y textos a un espacio comun mediante una funcion de perdida sigmoidea, en lugar de la softmax clasica de CLIP. El nombre indica parches de 16x16 y una resolucion de entrada de 512 pixeles.

No se ha realizado un reentrenamiento completo: la adaptacion consiste en una reduccion del vocabulario (trimming) guiada por 27.911 textos en tatar extraidos de `lbourdois/fineweb-2-trimming`. Se eliminan los tokens poco frecuentes en ese idioma y se conservan 16.384, lo que reduce el tamano del modelo casi a la mitad. No se documentan detalles sobre datos de entrenamiento adicionales, RLHF/DPO ni innovaciones tecnicas propias mas alla de la poda del vocabulario.

## Capacidades

- Clasificacion zero-shot de imagenes mediante etiquetas candidatas en tatar.
- Generacion de embeddings de imagen y de texto para calcular similitud texto-imagen.
- Recuperacion y busqueda multimodal (image-text retrieval) usando los embeddings.
- Compatibilidad con `transformers` (pipeline `zero-shot-image-classification`) y con `sentence-transformers`.
- Soporte multilingue limitado: el vocabulario esta optimizado para tatar, por lo que el rendimiento en otros idiomas puede degradarse.
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni modo de pensamiento: es un modelo de representacion, no un modelo generativo.

## Casos de uso

- Clasificacion automatica de imagenes en tatar: etiquetar fotos de productos, documentos o escenas con etiquetas candidatas escritas en tatar, aprovechando el vocabulario podado para un rendimiento adecuado en ese idioma.
- Busqueda multimodal en tatar: indexar un catalogo de imagenes con embeddings y recuperar las mas relevantes a partir de consultas de texto en tatar.
- Moderacion de contenido visual con etiquetas en tatar: construir un clasificador zero-shot para detectar categorias concretas sin necesidad de entrenar un modelo supervisado.
- Sistemas de recomendacion visual: calcular similitud entre imagenes y descripciones textuales en tatar para sugerir productos o contenidos.
- Despliegue en entornos con recursos limitados: al ocupar unos 0,8 GB y tener la mitad de parametros que el modelo base, es viable en GPUs de gama media o incluso en CPU para inferencia por lotes.
- Investigacion sobre poda de vocabulario: sirve como referencia para estudiar el impacto del trimming en modelos vision-lenguaje para idiomas de bajos recursos.
- Accesibilidad y catalogacion: generar metadatos descriptivos en tatar a partir de imagenes en archivos o bibliotecas digitales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,8 GB de pesos mas overhead de activaciones; en fp16/bf16, en torno a 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; modelos como RTX 3060, RTX 4090, A100 o H100 son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo; tambien es viable en CPU para inferencia por lotes.
- Opciones de despliegue: `transformers` (pipeline), `sentence-transformers`, y potencialmente `vLLM`/`TGI` no estan documentados para este modelo; `llama.cpp` no aplica (no es un modelo GGUF generativo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Tarea |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-base-patch16-512-tat-16384 | 191.798.786 | 16.384 | tt | apache-2.0 | zero-shot image classification |
| google/siglip2-base-patch16-512 | 375.823.874 | 256.000 | multilingue | apache-2.0 | zero-shot image classification |
| google/siglip2-base-patch16-384 | no disponible | no disponible | multilingue | apache-2.0 | zero-shot image classification |

El modelo podado ofrece la mitad de parametros que el SigLIP 2 base de 512 pixeles, a costa de perder cobertura multilingue y centrarse en tatar. Frente a variantes de menor resolucion del modelo base, la comparacion directa no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El vocabulario reducido a 16.384 tokens esta optimizado para tatar; el rendimiento en otros idiomas puede degradarse notablemente.
- No se han publicado benchmarks que confirmen que el rendimiento en tatar iguale al del modelo original.
- Al ser un modelo de embeddings y clasificacion, no genera texto ni razona; no debe usarse para tareas generativas.
- Riesgo de sesgos heredados del modelo base y de los datos de mineria (`fineweb-2-trimming`), no evaluados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset de mineria.
- El modelo tiene muy pocas descargas (32) y ningun like, por lo que su validacion en produccion es limitada.
- No se documentan procesos de cuantizacion adicionales ni versiones GGUF/ONNX.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-tat-16384
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
