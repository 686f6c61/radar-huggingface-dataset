# alphaedge-ai/siglip2-large-patch16-512-ydd-16384

## Resumen

`siglip2-large-patch16-512-ydd-16384` es una versión recortada (trimmed) del codificador visión-lenguaje `google/siglip2-large-patch16-512`, publicada por `alphaedge-ai` y optimizada para yiddish (código ISO 639-3 `ydd`). El modelo reduce el vocabulario original de 256.000 tokens a 16.384 tokens, lo que elimina el 93,60 % de las entradas del vocabulario y reduce el número de parámetros de 882.313.218 a 636.946.434, es decir, un 27,81 % menos de tamaño.

La tarea principal es la clasificación de imágenes zero-shot y la similitud texto-imagen mediante embeddings, con soporte para `sentence-transformers` y el pipeline de `transformers` de `zero-shot-image-classification`. Es relevante porque permite desplegar un codificador SigLIP 2 de gama grande en entornos con restricciones de memoria centrados en yiddish, manteniendo el comportamiento del modelo original en ese idioma a costa de degradar el rendimiento en otros idiomas.

El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors, con un repositorio de 2,5 GB, y deriva del SigLIP 2 descrito en el paper arXiv:2502.14786.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador visión-lenguaje, transformer con atención sigmoidea) |
| Parametros totales | 636.946.434 (frente a 882.313.218 del original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings; el original usa parches de 16x16 a 512 px de resolución) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar; el autor indica que es una versión "quantized" en relación al modelo base por reducción de vocabulario) |
| Idiomas soportados | yiddish (`ydd`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 2,5 GB |
| Pipeline | zero-shot-image-classification |
| Libreria | sentence-transformers |
| Modelo base | google/siglip2-large-patch16-512 |
| Vocabulario | 16.384 tokens (reducción del 93,60 % sobre 256.000) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base `google/siglip2-large-patch16-512`: un codificador de visión y un codificador de texto entrenados conjuntamente con una función de pérdida sigmoidea para alinear representaciones imagen-texto. El modelo base emplea parches de 16x16 píxeles a una resolución de 512 píxeles, y el paper de SigLIP 2 (arXiv:2502.14786) describe mejoras en comprensión semántica, localización y características densas respecto a SigLIP original.

La innovación principal de esta variante es el proceso de trimming aplicado por el autor: se minaron 125.061 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en yiddish y recortar el vocabulario de 256.000 a 16.384 entradas. Según la model card, no se realizó un reentrenamiento completo del modelo, sino una reducción del vocabulario y de las filas correspondientes de la matriz de embeddings, por lo que el comportamiento debería ser similar al original en yiddish. No se proporcionan detalles sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Clasificación de imágenes zero-shot con etiquetas candidatas en yiddish.
- Generación de embeddings de imagen y de texto para búsqueda y similitud multimodal.
- Similitud texto-imagen mediante `SentenceTransformer.similarity`.
- Codificación de imágenes a 512 píxeles con parches de 16x16.
- Soporte multilingüe limitado al yiddish; el resto de idiomas del modelo base queda degradado por el recorte de vocabulario.
- Integración con `transformers` (pipeline `zero-shot-image-classification`) y con `sentence-transformers`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión generativa ni modo de pensamiento.

## Casos de uso

- Clasificación automática de imágenes en archivos y colecciones en yiddish: el modelo permite etiquetar imágenes con categorías candidatas expresadas en yiddish sin necesidad de entrenamiento adicional, usando el pipeline zero-shot.
- Búsqueda multimodal en yiddish: generando embeddings de imagen y texto con `sentence-transformers`, se puede construir un índice vectorial para recuperar imágenes a partir de consultas textuales en yiddish.
- Moderación de contenido visual en plataformas en yiddish: clasificación zero-shot de imágenes contra etiquetas de contenido sensible definidas por el operador.
- Organización de fondos documentales y fotográficos históricos en yiddish: agrupación y etiquetado de imágenes mediante similitud de embeddings, útil en archivos y bibliotecas.
- Sistemas de recomendación visual con consultas en yiddish: comparación de embeddings de imagen y texto para sugerir contenidos relacionados.
- Despliegue en entornos con memoria limitada: al ser un 27,81 % más pequeño que el SigLIP 2 large original, es adecuado para servicios de inferencia en GPU de gama media o en CPU con cuantización posterior.
- Evaluación comparativa de técnicas de trimming: sirve como referencia para investigar el impacto del recorte de vocabulario en modelos visión-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 2,5-3 GB para los 636.946.434 parámetros, más memoria para las activaciones de imagen a 512 píxeles.
- VRAM estimada en fp16/bf16: aproximadamente 1,3-1,5 GB de pesos, más activaciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes. El modelo cabe en GPU de consumo.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`, y exportación a ONNX o cuantización posterior con herramientas estándar. No se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI, que no están orientados a codificadores visión-lenguaje de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto / resolucion |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-large-patch16-512-ydd-16384 | 636.946.434 | 16.384 | yiddish | apache-2.0 | parches 16x16 a 512 px |
| google/siglip2-large-patch16-512 | 882.313.218 | 256.000 | multilingue | apache-2.0 | parches 16x16 a 512 px |
| google/siglip2-base-patch16-512 | no disponible en la informacion proporcionada | no disponible | multilingue | apache-2.0 | parches 16x16 a 512 px |

La comparativa se limita al modelo base y a la variante base de SigLIP 2, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no utilizados en yiddish, por lo que el rendimiento en otros idiomas puede degradarse notablemente respecto al modelo base.
- La model card advierte explícitamente de que el modelo puede no funcionar bien para otros idiomas.
- No se han publicado benchmarks que validen el rendimiento en yiddish ni la magnitud de la degradación multilingüe.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al derivar de SigLIP 2, hereda los sesgos del dataset de entrenamiento del modelo base, que no se detalla.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de minado (`lbourdois/fineweb-2-trimming`) deben verificarse por separado.
- El modelo está etiquetado como `base_model_relation: quantized` en los metadatos, aunque la reducción es por trimming de vocabulario y no por cuantización numérica de pesos.
- No dispone de soporte documentado para tareas generativas, tool calling ni agentes; su uso está restringido a clasificación zero-shot y embeddings.
- El número de descargas (7) y likes (0) indica un modelo con muy poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-large-patch16-512-ydd-16384
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-512
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
