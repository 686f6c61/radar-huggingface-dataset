# alphaedge-ai/siglip2-large-patch16-512-urd-16384

## Resumen

`siglip2-large-patch16-512-urd-16384` es una version recortada (trimmed) del codificador vision-lenguaje `google/siglip2-large-patch16-512`, publicada por `alphaedge-ai` y optimizada para el idioma urdu. El modelo aplica una reduccion del vocabulario de 256.000 a 16.384 tokens, lo que elimina el 93,60% de las entradas del vocabulario y reduce el numero de parametros un 27,81%, pasando de 882.313.218 a 636.946.434 parametros.

El modelo conserva la arquitectura SigLIP 2 original (codificador dual de imagen y texto con atencion por parches de 16x16 a resolucion 512) y esta pensado para tareas de clasificacion de imagenes zero-shot y similitud texto-imagen en urdu. Al eliminar los tokens poco frecuentes en urdu, el modelo reduce su huella de memoria y su tamano en disco (2,5 GB en el repositorio) manteniendo un comportamiento esperado similar al original para ese idioma.

Su relevancia actual radica en que ejemplifica la tecnica de trimming de vocabulario aplicada a modelos multimodales: permite desplegar codificadores SigLIP 2 en entornos con recursos limitados y en idiomas de bajos recursos como el urdu, a costa de perder cobertura multilingue. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador dual vision-lenguaje, ViT con patch 16 y resolucion 512) |
| Parametros totales | 636.946.434 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base tiene relacion `quantized` en metadatos) |
| Idiomas soportados | urdu (ur) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de `google/siglip2-large-patch16-512`, un codificador vision-lenguaje de tipo SigLIP 2 descrito en el paper arXiv:2502.14786. SigLIP 2 emplea una arquitectura de doble torre (un codificador de imagenes basado en Vision Transformer con parches de 16x16 a 512 px y un codificador de texto) entrenada con una funcion de perdida sigmoidea en lugar de softmax, lo que permite escalar el entrenamiento multimodal. El modelo base incorpora mejoras de comprension semantica, localizacion y caracteristicas densas respecto a SigLIP original.

Sobre ese modelo base se aplico un proceso de trimming de vocabulario: se minaron 119.354 textos en urdu del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens mas relevantes en ese idioma, y se recorto el vocabulario de 256.000 a 16.384 tokens. Esto reduce el tamano del modelo un 27,81% y la memoria necesaria para la matriz de embeddings de texto. No se dispone de informacion sobre reentrenamiento adicional, ajuste fino, RLHF ni datos de entrenamiento propios del modelo recortado.

## Capacidades

- Clasificacion de imagenes zero-shot con etiquetas candidatas en urdu.
- Calculo de similitud texto-imagen mediante embeddings (integracion con `sentence-transformers`).
- Generacion de embeddings de imagen y de texto para busqueda y recuperacion multimodal.
- Soporte de pipeline `zero-shot-image-classification` en `transformers`.
- Capacidad multilingue limitada al urdu: los tokens de otros idiomas fueron eliminados del vocabulario.
- No es un modelo generativo: no produce texto libre, codigo ni razonamiento conversacional.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Clasificacion automatica de imagenes en urdu: etiquetar fotos de producto o contenido editorial con categorias escritas en urdu usando el pipeline de zero-shot image classification, sin necesidad de entrenar un clasificador especifico.
- Busqueda multimodal en urdu: indexar un catalogo de imagenes con embeddings y recuperar imagenes a partir de consultas textuales en urdu mediante similitud coseno.
- Moderacion de contenido visual con etiquetas en urdu: filtrar imagenes por categorias definidas en urdu (por ejemplo, contenido sensible) en plataformas dirigidas a hablantes de urdu.
- Organizacion de archivos y bibliotecas de imagenes: agrupar y etiquetar automaticamente colecciones de imagenes con descripciones en urdu, aprovechando la reduccion de memoria para ejecutar en servidores modestos.
- Sistemas de recomendacion visual: calcular similitud entre imagenes y descripciones en urdu para sugerir productos o articulos relacionados.
- Accesibilidad y descripcion asistida: emparejar imagenes con textos candidatos en urdu para generar sugerencias de etiquetas o descripciones breves en aplicaciones de accesibilidad.
- Prototipado rapido en entornos con recursos limitados: el modelo recortado (2,5 GB, 636 M de parametros) cabe en GPUs de consumo y permite iterar en tareas de vision-lenguaje en urdu sin infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 636.946.434 parametros en fp32 se situaria en torno a 2,5 GB de pesos, y en fp16/bf16 alrededor de 1,3 GB, mas el coste de activaciones y del codificador de imagen a 512 px.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el modelo es compatible con GPUs de consumo y con aceleradores de datacenter (A100, H100) para cargas por lotes.
- Cabe en GPU de consumo: si, por el numero de parametros (636 M) y el tamano del repositorio (2,5 GB); no se especifican modelos concretos.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers`, segun la model card. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto / uso |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-large-patch16-512-urd-16384 | 636.946.434 | 16.384 | urdu | Apache 2.0 | Embeddings y clasificacion zero-shot |
| google/siglip2-large-patch16-512 | 882.313.218 | 256.000 | multilingue | Apache 2.0 (segun modelo base) | Embeddings y clasificacion zero-shot |
| SigLIP original (google/siglip-large-patch16-512) | no disponible | no disponible | multilingue | no disponible | Embeddings y clasificacion zero-shot |

El modelo recortado reduce parametros y vocabulario frente al SigLIP 2 large original, a cambio de perder cobertura multilingue. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de otros idiomas: el modelo puede degradarse gravemente fuera del urdu.
- No es un modelo generativo; no debe usarse para tareas de generacion de texto, codigo o razonamiento.
- Riesgo de alucinacion en clasificacion zero-shot: las etiquetas candidatas pueden recibir puntuaciones altas aunque no correspondan a la imagen.
- No se han publicado benchmarks que validen el rendimiento del modelo recortado frente al original.
- La reduccion de vocabulario puede afectar a la tokenizacion de textos en urdu con variantes ortograficas o prestamos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de minado.
- El modelo tiene 26 descargas y 0 likes en el Hub, y fue creado en marzo de 2026; no hay evidencia de uso en produccion.
- No se documentan requisitos de hardware, latencia ni opciones de cuantizacion especificas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-large-patch16-512-urd-16384
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
