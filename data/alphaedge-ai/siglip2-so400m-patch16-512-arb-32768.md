# alphaedge-ai/siglip2-so400m-patch16-512-arb-32768

## Resumen

siglip2-so400m-patch16-512-arb-32768 es una version recortada (trimmed) del modelo de vision-lenguaje google/siglip2-so400m-patch16-512, publicada por alphaedge-ai. El modelo original es un codificador SigLIP 2 de tipo So400M con parches de 16x16 y resolucion de 512 pixeles, disenado para tareas de clasificacion de imagenes zero-shot y similitud texto-imagen. La version recortada reduce el vocabulario de 256.000 a 32.768 tokens, lo que elimina los tokens poco frecuentes en arabe y disminuye el numero de parametros un 22,63% (de 1.136.555.698 a 879.392.434).

El objetivo es ofrecer una huella de memoria menor y un despliegue mas ligero para aplicaciones centradas en arabe (codigo de idioma `arb`), manteniendo un comportamiento cercano al modelo original en ese idioma. Es relevante porque permite ejecutar un codificador SigLIP 2 de 512 px en entornos con recursos limitados sin renunciar a la arquitectura base, a costa de perder cobertura en otros idiomas. El modelo se distribuye en formato safetensors con licencia Apache 2.0 y se integra en las librerias sentence-transformers y transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, transformer con parches de 16x16 y resolucion 512) |
| Parametros totales | 879.392.434 (original: 1.136.555.698) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings texto-imagen, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el recorte de vocabulario reduce el tamano, no es cuantizacion numerica) |
| Idiomas soportados | arabe (codigo `arb`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base google/siglip2-so400m-patch16-512: un codificador de vision y un codificador de texto entrenados de forma conjunta con la funcion de perdida sigmoidea de SigLIP, orientados a representaciones conjuntas imagen-texto. El modelo base fue desarrollado por Google y presentado en el articulo "SigLIP 2: Multilingual Vision-Language Encoders with Improved Semantic Understanding, Localization, and Dense Features" (arXiv:2502.14786).

La modificacion aplicada por alphaedge-ai es un recorte de vocabulario (trimming) segun el metodo descrito en el blog de Hugging Face "Introduction to Trimming". Para determinar que tokens conservar se utilizaron 200.000 textos del dataset lbourdois/fineweb-2-trimming, orientados al arabe. El vocabulario pasa de 256.000 a 32.768 tokens (reduccion del 87,20%), lo que reduce el numero de parametros un 22,63%. No se dispone de informacion sobre reentrenamiento adicional, ajuste fino ni datos de RLHF/DPO en la documentacion proporcionada.

## Capacidades

- Clasificacion de imagenes zero-shot: asigna una imagen a etiquetas candidatas en texto sin entrenamiento especifico para esas clases.
- Similitud texto-imagen: genera embeddings de imagen y de texto comparables mediante sentence-transformers.
- Recuperacion multimodal: busqueda de imagenes por descripcion textual o viceversa, dentro del dominio del arabe.
- Codificacion de vision: representaciones densas de imagenes a resolucion 512 con parches de 16x16.
- Soporte multilingue limitado: el recorte de vocabulario esta optimizado para arabe; el rendimiento en otros idiomas puede degradarse.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones; su salida son embeddings o puntuaciones de similitud.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento.

## Casos de uso

- Clasificacion automatica de imagenes en catalogo arabe: el modelo permite etiquetar productos, fotos o documentos con etiquetas candidatas en arabe sin reentrenar, usando el pipeline de zero-shot-image-classification.
- Moderacion de contenido visual en plataformas en arabe: comparar imagenes contra etiquetas textuales predefinidas para detectar categorias sensibles, con un coste de memoria inferior al del modelo original.
- Busqueda semantica de imagenes por texto en arabe: indexar embeddings de imagen y consultar con descripciones textuales mediante la similitud coseno de sentence-transformers.
- Organizacion de archivos fotograficos o documentales: agrupar imagenes por similitud con etiquetas en arabe en entornos con GPU de gama media.
- Sistemas de recomendacion visual: calcular similitud entre imagenes y descripciones de producto en arabe para sugerir articulos relacionados.
- Clasificacion de imagenes medicas o de campo con etiquetas en arabe: desplegar el codificador en dispositivos con VRAM limitada gracias a la reduccion del 22,63% de parametros.
- Extraccion de caracteristicas visuales para pipelines posteriores: usar los embeddings de imagen como entrada de clasificadores o sistemas de recuperacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo recortado "deberia comportarse de forma similar al original" en arabe, sin cifras concretas de MMLU, ImageNet u otras metricas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en precision completa (fp32) para los 879 millones de parametros; en fp16/bf16 alrededor de 1,8 GB; en int8 alrededor de 0,9 GB (estimacion a partir del tamano del repo de 3,5 GB y del numero de parametros, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100, H100 o RTX 4090 para lotes grandes y mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con al menos 4 GB de VRAM en fp16.
- Opciones de despliegue: transformers (pipeline zero-shot-image-classification), sentence-transformers, y servidores de inferencia compatibles con modelos de embeddings; no se documentan recetas especificas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-so400m-patch16-512-arb-32768 | 879.392.434 | 32.768 | arabe (arb) | apache-2.0 | Version recortada del SigLIP 2 So400M; 22,63% menos parametros |
| google/siglip2-so400m-patch16-512 | 1.136.555.698 | 256.000 | multilingue | apache-2.0 | Modelo base original, mayor cobertura idiomatica y mayor huella de memoria |
| SigLIP 2 (variantes mas pequenas, p. ej. B16) | no disponible en la informacion proporcionada | no disponible | multilingue | apache-2.0 | Alternativas de menor tamano de la misma familia, no evaluadas aqui |

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en arabe, por lo que el rendimiento en otros idiomas puede degradarse respecto al modelo original.
- No es un modelo generativo: no puede usarse para chat, generacion de texto ni razonamiento conversacional.
- Riesgo de alucinacion en clasificacion: las puntuaciones de similitud pueden asignar etiquetas incorrectas si las clases candidatas no se corresponden con el contenido de la imagen.
- Sesgos conocidos: no se documentan sesgos especificos, pero hereda los del modelo base SigLIP 2 y los del dataset de mineria lbourdois/fineweb-2-trimming.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset utilizado para el recorte.
- Caveat para produccion: la model card no incluye evaluaciones cuantitativas del modelo recortado frente al original; conviene validar en el dominio concreto antes de desplegar.
- El modelo tiene muy pocas descargas (6) y ningun like en el Hub, lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-arb-32768
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Articulo SigLIP 2: https://arxiv.org/abs/2502.14786
