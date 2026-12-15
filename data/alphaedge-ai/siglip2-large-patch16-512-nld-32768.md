# alphaedge-ai/siglip2-large-patch16-512-nld-32768

## Resumen

`siglip2-large-patch16-512-nld-32768` es una version recortada (trimmed) del modelo de vision-lenguaje `google/siglip2-large-patch16-512`, publicada por `alphaedge-ai`. El modelo original es un encoder SigLIP 2 de Google disenado para tareas de clasificacion zero-shot de imagenes y similitud texto-imagen; esta variante reduce el vocabulario de 256.000 a 32.768 tokens optimizando el modelo para el idioma neerlandes (nl).

La reduccion de vocabulario se realizo mediante la tecnica de trimming descrita en el blog de Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para decidir que tokens conservar. El resultado es un modelo un 25,91% mas pequeno en parametros (653.723.650 frente a 882.313.218) y con un vocabulario un 87,20% menor, lo que reduce la huella de memoria y el tamano del repositorio (5,2 GB) a costa de perder cobertura en otros idiomas.

Es relevante para desarrolladores que necesitan un encoder multimodal SigLIP 2 desplegado en produccion para casos de uso en neerlandes, donde el recorte de vocabulario permite ahorrar memoria y almacenamiento manteniendo un comportamiento cercano al modelo original en ese idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, transformer) |
| Parametros totales | 653.723.650 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (pesos en el repo); no se detallan cuantizaciones adicionales |
| Idiomas soportados | neerlandes (nl) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de `google/siglip2-large-patch16-512`, un encoder de vision-lenguaje con parches de 16x16 y resolucion de entrada de 512 pixeles, entrenado con el objetivo SigLIP (sigmoide en lugar de softmax para el contraste imagen-texto). SigLIP 2 introduce mejoras en comprension semantica, localizacion y caracteristicas densas respecto a la generacion anterior, segun el paper arXiv:2502.14786.

Esta variante concreta no se ha reentrenado desde cero: es un proceso de trimming sobre el modelo base en el que se eliminan los tokens del vocabulario poco frecuentes en neerlandes, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` como corpus de mineria. Se conservan 32.768 tokens frente a los 256.000 originales. No se dispone de informacion sobre el numero total de tokens de entrenamiento del modelo base ni sobre si hubo etapas de RLHF o DPO.

## Capacidades

- Clasificacion zero-shot de imagenes: el modelo asigna una imagen a etiquetas candidatas en neerlandes mediante similitud en el espacio de embeddings.
- Similitud texto-imagen: genera embeddings de imagenes y de textos que pueden compararse con similitud coseno (`sentence-transformers`).
- Recuperacion multimodal: busqueda de imagenes por descripcion textual (y viceversa) en neerlandes.
- Encoder de vision-lenguaje: representaciones densas de imagenes y textos para tareas downstream.
- Soporte de `pipeline` de Transformers para `zero-shot-image-classification`.
- Soporte de `SentenceTransformer` para codificacion y calculo de similitudes.
- Capacidades multilingues limitadas: el recorte de vocabulario esta optimizado para neerlandes; el rendimiento en otros idiomas puede degradarse.
- No es un modelo generativo: no produce texto, codigo ni razonamiento; es un encoder.

## Casos de uso

- Clasificacion automatica de imagenes en neerlandes: usar el pipeline `zero-shot-image-classification` para etiquetar imagenes con categorias definidas en neerlandes sin necesidad de entrenamiento adicional, aprovechando que el vocabulario recortado esta optimizado para ese idioma.
- Busqueda semantica de imagenes: indexar un catalogo de imagenes con embeddings y permitir consultas en neerlandes mediante similitud texto-imagen con `SentenceTransformer`.
- Moderacion de contenido visual: clasificar imagenes en categorias de riesgo definidas en neerlandes, con un modelo mas ligero que el original para reducir costes de memoria en produccion.
- Organizacion de bibliotecas multimedia: etiquetado automatico de fotos o videos con etiquetas en neerlandes para sistemas de gestion documental.
- Filtrado de productos en comercio electronico: asignar imagenes de producto a categorias del catalogo descritas en neerlandes, reduciendo el coste de inferencia respecto al modelo original.
- Sistemas de recomendacion visual: calcular similitud entre imagenes y descripciones textuales en neerlandes para sugerir contenido relacionado.
- Clasificacion en entornos con memoria limitada: al ser un 25,91% mas pequeno en parametros que el original, es adecuado para despliegues donde el ahorro de VRAM y almacenamiento es critico y el dominio es neerlandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 653.723.650 parametros en precision completa (fp32) serian aproximadamente 2,6 GB solo de pesos, y en fp16/bf16 aproximadamente 1,3 GB, mas el coste de activaciones y del encoder de vision a resolucion 512.
- GPU recomendadas: no disponible. Por tamano, el modelo cabe en GPUs consumer de gama media-alta (por ejemplo, RTX 3090, RTX 4090) en fp16, y potencialmente en GPUs con 8-12 GB de VRAM segun el lote y la resolucion.
- Cabe en consumer GPU: si, previsiblemente en GPUs con al menos 8 GB de VRAM en fp16; no se dispone de mediciones confirmadas.
- Opciones de despliegue: `transformers` (pipeline de `zero-shot-image-classification`), `sentence-transformers`, y en general el ecosistema Hugging Face; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-large-patch16-512-nld-32768` | 653.723.650 | 32.768 | neerlandes | apache-2.0 | Hugging Face |
| `google/siglip2-large-patch16-512` (base) | 882.313.218 | 256.000 | multilingue | no disponible en la informacion | Hugging Face |
| Otras variantes trimmed de SigLIP 2 | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo comparado directamente es el base `google/siglip2-large-patch16-512`: esta variante reduce parametros un 25,91% y vocabulario un 87,20%, a cambio de perder cobertura multilingue y centrarse en neerlandes. No se dispone de datos de benchmarks comparativos.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en neerlandes; el rendimiento en otros idiomas puede degradarse significativamente.
- No es un modelo generativo: no produce texto ni razonamiento; su uso se limita a embeddings y clasificacion.
- Riesgo de alucinacion: no aplica de forma directa al ser un encoder, pero la clasificacion zero-shot puede asignar etiquetas incorrectas con alta confianza si las etiquetas candidatas no son representativas.
- No se han publicado benchmarks que confirmen que el rendimiento en neerlandes se mantiene respecto al original; la model card indica que "deberia" comportarse de forma similar, sin garantia.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base `google/siglip2-large-patch16-512` y del dataset de mineria.
- El modelo tiene pocas descargas (22) y 0 likes en el momento de la consulta, lo que sugiere poca validacion comunitaria.
- No se dispone de informacion sobre longitud de contexto, cuantizaciones soportadas ni requisitos de hardware confirmados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-large-patch16-512-nld-32768
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-512
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
