# MarBad/metaclip-2-worldwide-s16-384-eng-8192-fineweb-2

## Resumen

MarBad/metaclip-2-worldwide-s16-384-eng-8192-fineweb-2 es un ajuste fino del modelo base facebook/metaclip-2-worldwide-s16-384, un modelo de vision-lenguaje de tipo CLIP desarrollado originalmente por Meta. La intervencion realizada por el autor consiste en un recorte de vocabulario (vocabulary trimming): se reduce el vocabulario del tokenizador de texto a 8.192 tokens, seleccionados por su frecuencia en el corpus fineweb-2 para el idioma ingles. El resto de los pesos del modelo se mantiene identico al modelo base.

Se trata, por tanto, de una variante optimizada para eficiencia en el tokenizador mas que de un modelo nuevo entrenado desde cero. La relevancia practica esta en que reduce el tamano de la capa de embedding de texto y el coste de la tokenizacion, lo que puede interesar en despliegues donde el vocabulario completo del modelo base resulta innecesario para el dominio de uso.

El modelo tiene 46.576.512 parametros totales segun los pesos en safetensors, un tamano de repositorio de 0,2 GB y una ventana de imagen de 384 pixeles (indicada por el sufijo s16-384). No dispone de descargas ni likes en el momento de la consulta, y la model card esta redactada en frances.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP multimodal (vision-lenguaje), variante MetaCLIP 2; tamano de parche 16, resolucion 384 |
| Parametros totales | 46.576.512 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el recorte de vocabulario se hizo sobre fineweb-2 en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | facebook/metaclip-2-worldwide-s16-384 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base facebook/metaclip-2-worldwide-s16-384: un codificador de imagen tipo ViT con parches de 16x16 y resolucion de entrada de 384x384, emparejado con un codificador de texto, entrenado con objetivos contrastivos para alinear representaciones imagen-texto. La unica modificacion respecto al base es el recorte del vocabulario del tokenizador de texto a 8.192 tokens, seleccionados por su frecuencia en fineweb-2 para ingles.

Segun la model card, los textos que quedan completamente cubiertos por el vocabulario reducido producen exactamente los mismos vectores que el modelo base. Esto implica que el ajuste no reentrena el modelo, sino que recorta la matriz de embeddings de texto y el vocabulario asociado, preservando el comportamiento en el subconjunto de tokens conservados. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Representaciones conjuntas de imagen y texto (embeddings multimodales) para tareas de recuperacion y clasificacion.
- Busqueda y recuperacion imagen-texto mediante similitud en el espacio de embeddings.
- Clasificacion zero-shot de imagenes usando prompts textuales.
- Generacion de embeddings de texto para el vocabulario reducido de 8.192 tokens.
- Capacidad multilingue: no disponible en la informacion proporcionada; el recorte se realizo sobre el subconjunto ingles de fineweb-2.
- Soporte de tool calling, agentes o razonamiento multi-paso: no aplica a un modelo CLIP.
- Modo thinking, vision o audio adicional: no disponible.

## Casos de uso

- Recuperacion multimodal en produccion: indexar un catalogo de imagenes y consultar por texto en lenguaje natural usando los embeddings alineados del modelo, con un tokenizador mas ligero que el del base.
- Clasificacion zero-shot de imagenes: etiquetar imagenes sin entrenamiento especifico comparando sus embeddings con los de descripciones textuales del dominio.
- Filtrado y moderacion de contenido visual: calcular similitud entre imagenes y descripciones textuales de politicas para priorizar revision manual.
- Busqueda semantica en bases de datos de productos: generar embeddings de imagenes de producto y de fichas textuales para busqueda cruzada.
- Deduplicacion y agrupacion de imagenes: usar los embeddings de vision para agrupar imagenes visualmente similares en pipelines de datos.
- Evaluacion de eficiencia de tokenizadores: servir como referencia para medir el impacto del recorte de vocabulario en coste de tokenizacion y tamano de la capa de embeddings frente al modelo base.
- Prototipado de sistemas de captioning asistido: usar los embeddings como entrada a un decodificador externo en lugar de generar texto directamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo es pequeno (46,6 M de parametros, 0,2 GB en safetensors); cabe holgadamente en cualquier GPU consumer con 4 GB o mas, e incluso en CPU para lotes pequenos.
- GPU recomendadas: RTX 3060, RTX 4090, A100 o H100 para procesamiento por lotes a gran escala; no requiere GPU de datacenter para uso individual.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: PyTorch nativo, Hugging Face Transformers (carga de safetensors), ONNX Runtime para exportacion; no se confirma soporte de vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles; dependen del hardware y del tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-s16-384-eng-8192-fineweb-2 | 46.576.512 | no disponible | no disponible | Vocabulario recortado a 8.192 tokens (ingles, fineweb-2) |
| facebook/metaclip-2-worldwide-s16-384 | no disponible | no disponible | no disponible | Modelo base sin recorte de vocabulario |
| CLIP ViT-B/16 (OpenAI) | ~150 M | 77 tokens de texto | MIT (segun publicacion original) | Referencia clasica de vision-lenguaje |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario a 8.192 tokens puede degradar el rendimiento en textos que contengan tokens fuera del vocabulario conservado; la model card solo garantiza equivalencia exacta para textos completamente cubiertos.
- El recorte se realizo sobre el subconjunto ingles de fineweb-2, por lo que el comportamiento en otros idiomas puede diferir del modelo base.
- No se especifica licencia, lo que impide confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base antes de usarlo en produccion.
- No hay informacion sobre sesgos del modelo base ni sobre como el recorte de vocabulario puede amplificarlos.
- Riesgo de alucinacion: no aplica directamente a un modelo CLIP, que produce embeddings y no texto generado.
- El modelo tiene 0 descargas y 0 likes, y la model card esta en frances sin documentacion adicional; la validacion por parte de la comunidad es nula.
- No se detallan los criterios exactos de seleccion de los 8.192 tokens ni el procedimiento de recorte de la matriz de embeddings.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-s16-384-eng-8192-fineweb-2
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-s16-384
