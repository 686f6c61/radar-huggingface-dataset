# alphaedge-ai/siglip2-base-patch16-512-swe-32768

## Resumen

`siglip2-base-patch16-512-swe-32768` es una versión recortada (trimmed) del codificador visión-lenguaje `google/siglip2-base-patch16-512` de Google, publicada por `alphaedge-ai`. El modelo reduce el vocabulario original de 256.000 tokens a 32.768 tokens, lo que disminuye el número de parámetros un 45,62 % (de 375.823.874 a 204.381.698) y reduce el tamaño del repositorio a 0,8 GB. Es, por tanto, una variante de SigLIP 2 optimizada para sueco (`sv`), con la misma arquitectura base pero una huella de memoria mucho menor.

SigLIP 2 es una familia de codificadores visión-lenguaje multilingües presentada en el paper arXiv:2502.14786. Este recorte se ha realizado con el método de trimming descrito en el blog de Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar y eliminar los tokens menos relevantes para el sueco. El resultado es un modelo pensado para tareas de clasificación de imágenes zero-shot y similitud texto-imagen en sueco, con licencia Apache 2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador visión-lenguaje basado en transformer con parcheo de 16x16 y resolución 512) |
| Parametros totales | 204.381.698 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; el modelo base es cuantizado/recortado por trimming de vocabulario) |
| Idiomas soportados | sueco (`sv`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SigLIP 2, un codificador visión-lenguaje que combina un encoder de imágenes con patch size 16 y resolución 512 con un encoder de texto, entrenado con una función de pérdida sigmoidea en lugar de softmax (de ahí el nombre SigLIP). SigLIP 2 introduce mejoras en comprensión semántica, localización y características densas, y está diseñado para ser multilingüe.

Este checkpoint concreto no se ha reentrenado desde cero: es un recorte del vocabulario del modelo base `google/siglip2-base-patch16-512`. El proceso de trimming utiliza 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para determinar qué tokens del vocabulario son relevantes para el sueco y elimina el resto, reduciendo el vocabulario un 87,20 % (de 256.000 a 32.768 tokens) y los parámetros un 45,62 %. No se dispone de información sobre datos de entrenamiento adicionales, RLHF/DPO ni innovaciones técnicas específicas de este checkpoint más allá del propio recorte.

## Capacidades

- Clasificación de imágenes zero-shot: permite asignar etiquetas de texto en sueco a una imagen y obtener puntuaciones de probabilidad.
- Similitud texto-imagen: genera embeddings de imágenes y de textos en sueco para calcular similitudes coseno.
- Codificación de imágenes y textos: utilizable como backbone para tareas de recuperación y búsqueda multimodal.
- Soporte multilingüe limitado: solo sueco (`sv`); el propio autor advierte que puede no funcionar bien en otros idiomas.
- No se indica soporte de tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni modo de pensamiento (thinking).

## Casos de uso

- Clasificación automática de imágenes en sueco: usar el pipeline `zero-shot-image-classification` para etiquetar imágenes con categorías definidas en sueco, por ejemplo para moderación de contenido o catalogación de productos en un marketplace sueco.
- Búsqueda multimodal en sueco: generar embeddings de imágenes y de consultas textuales en sueco con `sentence-transformers` y calcular similitudes para construir un motor de búsqueda imagen-texto.
- Etiquetado de datasets visuales: clasificar grandes volúmenes de imágenes con etiquetas suecas para construir o depurar datasets de entrenamiento, aprovechando el menor tamaño del modelo (0,8 GB) para despliegues con recursos limitados.
- Recomendación visual: comparar embeddings de imágenes de productos con descripciones textuales en sueco para sugerir artículos similares en un catálogo.
- Moderación de contenido visual: clasificar imágenes en categorías predefinidas en sueco en un pipeline de revisión, con la ventaja de un modelo más ligero que el original.
- Filtrado y deduplicación de imágenes: usar los embeddings de imagen para agrupar o detectar imágenes duplicadas o similares en un repositorio, con un coste de memoria reducido respecto al modelo base.
- Prototipado en entornos con poca VRAM: al ser un 45,62 % más pequeño que el original, es adecuado para pruebas y demos en GPU de consumo o incluso en CPU, siempre que el caso de uso sea en sueco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 204.381.698 parámetros en safetensors (aproximadamente 0,8 GB en fp32), la inferencia en fp16/bf16 requiere del orden de 0,4-0,5 GB de pesos más las activaciones, por lo que cabe holgadamente en GPU de consumo.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM debería ser suficiente (por ejemplo, RTX 3060, RTX 4090, A100, H100), aunque no hay datos oficiales.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna con 4 GB o más de VRAM; no hay confirmación oficial.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-base-patch16-512-swe-32768` | 204.381.698 | no disponible | no disponible | apache-2.0 | Hugging Face |
| `google/siglip2-base-patch16-512` (base) | 375.823.874 | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Otros recortes de SigLIP 2 | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base `google/siglip2-base-patch16-512` es la referencia directa: este checkpoint reduce parámetros un 45,62 % y vocabulario un 87,20 %, a cambio de perder cobertura multilingüe fuera del sueco. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El modelo está optimizado únicamente para sueco; el autor advierte explícitamente que puede no funcionar bien en otros idiomas porque se eliminaron tokens poco usados en el idioma seleccionado.
- Al ser un recorte del vocabulario, puede degradar el rendimiento en tareas que requieran tokens fuera del sueco o vocabulario técnico poco frecuente.
- No se han publicado benchmarks que confirmen que el rendimiento sea equivalente al del modelo original; el autor indica que "debería" comportarse de forma similar, pero no lo garantiza.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; al ser un modelo de clasificación/similitud, el riesgo se manifiesta como etiquetas incorrectas o similitudes sesgadas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El número de descargas (18) y likes (0) es muy bajo, lo que sugiere poca validación comunitaria; conviene evaluar antes de usarlo en producción.
- No se dispone de información sobre el contexto máximo, la cuantización soportada ni el rendimiento en hardware específico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-swe-32768
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
