# alphaedge-ai/siglip2-large-patch16-512-vie-32768

## Resumen

`alphaedge-ai/siglip2-large-patch16-512-vie-32768` es una version podada (trimmed) del encoder vision-lenguaje `google/siglip2-large-patch16-512`, adaptada especificamente al vietnamita mediante reduccion del vocabulario del tokenizador de texto. El modelo conserva la arquitectura SigLIP 2 original (pares de encoders de vision y texto con atencion sigmoide) pero reduce el vocabulario de 256.000 a 32.768 tokens, lo que elimina el 87,20% de las entradas del tokenizador y reduce el numero total de parametros un 25,91%, pasando de 882.313.218 a 653.723.650.

El modelo esta pensado para tareas de clasificacion de imagenes zero-shot y calculo de similitud texto-imagen en vietnamita, y se distribuye integrado en la libreria `sentence-transformers` con pesos en formato safetensors. Su relevancia practica es la reduccion de huella de memoria (repo de 2,6 GB frente al original) manteniendo un comportamiento cercano al modelo base para el idioma objetivo, a costa de degradar el rendimiento en otros idiomas.

La poda se realizo con el metodo de trimming documentado por Hugging Face, minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del vietnamita. El modelo se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (encoder dual vision-lenguaje con atencion sigmoide), patch size 16, resolucion 512 |
| Parametros totales | 653.723.650 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (encoder de texto con limite de tokens no especificado en la informacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el modelo base figura como `quantized` respecto a google/siglip2-large-patch16-512 por reduccion de vocabulario) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 descrita en el paper arXiv:2502.14786: un par de encoders (vision y texto) entrenados con una funcion de perdida sigmoide en lugar de softmax, lo que permite escalar el entrenamiento con pares imagen-texto y obtener representaciones alineadas para tareas de recuperacion y clasificacion zero-shot. El checkpoint base es `google/siglip2-large-patch16-512`, con parches de 16x16 y entrada de imagen a 512 pixeles.

Sobre ese checkpoint se aplica una poda de vocabulario (trimming): se minan 200.000 textos en vietnamita del dataset `lbourdois/fineweb-2-trimming` para determinar que tokens del tokenizador original de 256.000 entradas son necesarios, y se recorta el vocabulario a 32.768 tokens. Esto elimina filas de la matriz de embeddings del encoder de texto y reduce el numero de parametros en 228.589.568 (25,91%). No se indica en la informacion disponible si hubo reentrenamiento adicional tras la poda, ni datos sobre el numero de tokens de entrenamiento original del modelo base, composicion del dataset o uso de RLHF/DPO.

## Capacidades

- Clasificacion de imagenes zero-shot con etiquetas candidatas en vietnamita.
- Calculo de similitud texto-imagen mediante embeddings (integracion con `sentence-transformers`).
- Recuperacion imagen-texto y texto-imagen en vietnamita.
- Generacion de embeddings de imagen y de texto alineados en un espacio comun.
- Soporte de pipeline `zero-shot-image-classification` de Transformers.
- Capacidades multilingues limitadas: el modelo esta optimizado para vietnamita y puede degradarse en otros idiomas.
- No dispone de generacion de texto, razonamiento, codigo ni tool calling: es un encoder, no un modelo generativo.
- No se documentan capacidades de vision densa, localizacion ni deteccion en la informacion proporcionada, aunque el modelo base SigLIP 2 las soporta.

## Casos de uso

- Moderacion de contenido visual en plataformas vietnamitas: clasificar imagenes subidas por usuarios contra un conjunto de etiquetas candidatas en vietnamita (por ejemplo, "contenido violento", "desnudos", "spam") usando el pipeline zero-shot, sin necesidad de entrenar un clasificador especifico.
- Busqueda visual en comercio electronico: indexar el catalogo de imagenes de producto con `sentence-transformers` y recuperar productos a partir de consultas textuales en vietnamita mediante similitud coseno entre embeddings.
- Organizacion automatica de bibliotecas de imagenes: etiquetar lotes de fotografias con categorias definidas por el usuario en vietnamita, aprovechando que el modelo no requiere fine-tuning para nuevas etiquetas.
- Filtrado de datasets para entrenamiento: puntuar pares imagen-texto en vietnamita por similitud para descartar ejemplos mal alineados antes de entrenar otros modelos.
- Accesibilidad y descripcion de imagenes: generar etiquetas y palabras clave en vietnamita para imagenes sin metadatos, utiles en sistemas de gestion documental.
- Clasificacion de imagenes medicas o agricolas de nicho: definir etiquetas especificas del dominio en vietnamita y clasificar imagenes sin datos etiquetados, gracias a la naturaleza zero-shot del modelo.
- Sistemas de recomendacion visual: combinar embeddings de imagen y de texto en vietnamita para sugerir contenido similar a partir de una consulta o de una imagen de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de reduccion de tamano (vocabulario de 256.000 a 32.768 tokens, 87,20% de reduccion; parametros de 882.313.218 a 653.723.650, 25,91% de reduccion) y afirma que el modelo podado "deberia comportarse de forma similar al original" en vietnamita, sin cifras concretas de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6 GB en fp32 para los pesos completos (653,7 M de parametros); en fp16/bf16 alrededor de 1,3 GB; en int8 alrededor de 0,7 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; tambien funciona en CPU para cargas por lotes pequenas.
- Cabe en GPU consumer: si, en tarjetas como RTX 3050, RTX 3060, RTX 4060, RTX 4090 o superiores.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`, y exportacion a ONNX u otros formatos compatibles con el ecosistema Transformers; no se documenta soporte nativo de llama.cpp, Ollama, vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto / entrada |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-large-patch16-512-vie-32768 | 653.723.650 | 32.768 | vietnamita | apache-2.0 | imagen 512 px, patch 16 |
| google/siglip2-large-patch16-512 | 882.313.218 | 256.000 | multilingue | apache-2.0 | imagen 512 px, patch 16 |
| google/siglip2-base-patch16-512 | no disponible en la informacion | no disponible | multilingue | apache-2.0 | imagen 512 px, patch 16 |

El modelo podado ofrece un 25,91% menos de parametros y un 87,20% menos de vocabulario que el SigLIP 2 Large original, a cambio de perder cobertura multilingue. Frente a variantes Base de SigLIP 2, el modelo podado conserva la capacidad del encoder Large pero restringida al vietnamita. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en vietnamita: los tokens de otros idiomas se eliminaron del vocabulario, por lo que el rendimiento fuera del vietnamita puede ser deficiente.
- Al ser un modelo de poda de vocabulario, puede degradarse en tareas que requieran tokenizacion fina de texto no vietnamita, como nombres propios, codigo o terminologia tecnica en otros idiomas.
- No hay benchmarks publicados que confirmen la afirmacion de la model card sobre el rendimiento similar al original; conviene validar en el dominio concreto antes de usarlo en produccion.
- Es un encoder de clasificacion y similitud: no genera texto ni responde preguntas, por lo que no debe emplearse como modelo conversacional.
- Riesgo de sesgo heredado del modelo base y del dataset de minado (`lbourdois/fineweb-2-trimming`), no evaluado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de minado pueden tener sus propias condiciones que conviene revisar.
- El numero de descargas (19) y likes (0) indica un modelo poco validado por la comunidad; no hay evidencia de uso en produccion.
- No se documenta la longitud maxima de texto soportada por el encoder de texto en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-large-patch16-512-vie-32768
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Imagen de estadisticas del trimming: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/siglip2-large-patch16-512-32768.png
