# MarBad/metaclip-2-worldwide-l14-eng-4096-fineweb-2

## Resumen

`MarBad/metaclip-2-worldwide-l14-eng-4096-fineweb-2` es un ajuste fino derivado de `facebook/metaclip-2-worldwide-l14`, el modelo de vision-lenguaje contrastivo (CLIP) multilingue de Meta. La intervencion del autor, MarBad, es un *vocabulary trimming*: se reduce el vocabulario del codificador de texto a los 4.096 tokens mas frecuentes en el corpus FineWeb-2 para el subconjunto ingles, manteniendo intacto el resto de la red. El objetivo es comprimir el modelo para despliegues mas ligeros sin alterar el comportamiento sobre textos cubiertos por el vocabulario reducido.

El modelo conserva la arquitectura del base: un codificador de imagen ViT-L/14 y un codificador de texto transformer, entrenados con objetivos contrastivos. Con 392.816.896 parametros y un repositorio de 1,6 GB en safetensors, es un modelo de escala media pensado para tareas de recuperacion imagen-texto, clasificacion zero-shot y filtrado de datos multimodales.

La relevancia practica es acotada: el autor afirma que los textos totalmente cubiertos por el vocabulario reducido producen exactamente los mismos vectores que el modelo base, lo que permite sustituirlo en pipelines ya calibrados siempre que los textos de entrada no contengan tokens fuera del vocabulario. No obstante, la ficha de Hugging Face no declara licencia, idiomas ni pipeline, y el modelo no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP contrastivo imagen-texto (ViT-L/14 + codificador de texto transformer) |
| Parametros totales | 392.816.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el ajuste se orienta al subconjunto ingles de FineWeb-2) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | facebook/metaclip-2-worldwide-l14 |
| Tamano del repositorio | 1,6 GB |

## Arquitectura y entrenamiento

La arquitectura es la de MetaCLIP 2 Worldwide, un CLIP a escala con codificador visual ViT-L/14 y codificador de texto transformer. El entrenamiento contrastivo alinea pares imagen-texto en un espacio compartido, lo que habilita recuperacion, clasificacion zero-shot y similitud multimodal. El modelo base se entreno sobre una distribucion mundial de datos, de ahi el sufijo *worldwide*.

Sobre esa base, MarBad aplica una reduccion de vocabulario: se conservan los 4.096 tokens mas frecuentes en FineWeb-2 para el subconjunto ingles y se descartan el resto, reindexando las filas de la matriz de embeddings de texto. El resto de pesos (codificador visual, proyecciones y capas internas del codificador de texto) se mantiene identico al base. Segun la model card, los textos completamente cubiertos por el vocabulario reducido generan exactamente los mismos vectores que el modelo original. No se documenta un reentrenamiento posterior ni tecnicas como RLHF, DPO o decodificacion especulativa.

## Capacidades

- Recuperacion imagen-texto y texto-imagen mediante similitud en espacio latente compartido.
- Clasificacion zero-shot de imagenes usando prompts textuales.
- Filtrado y deduplicacion de datasets multimodales por similitud semantica.
- Generacion de embeddings de imagen para busqueda vectorial y sistemas de recomendacion visual.
- Generacion de embeddings de texto (con el vocabulario reducido) para indexacion y matching.
- Capacidades multilingues heredadas del base, aunque el recorte de vocabulario se calculo sobre el subconjunto ingles, lo que puede degradar la cobertura en otros idiomas.
- No se documenta soporte de tool calling, agentes, modo thinking, vision generativa ni audio.

## Casos de uso

- Busqueda visual en catalogos de producto: indexar embeddings de imagen con el codificador ViT-L/14 y consultar por texto en lenguaje natural, aprovechando la alineacion contrastiva del base.
- Moderacion y etiquetado automatico de imagenes: clasificacion zero-shot con prompts predefinidos para detectar categorias sin entrenamiento especifico.
- Curacion de datasets multimodales: calcular similitud imagen-texto para filtrar pares mal alineados o deduplicar antes del entrenamiento de otros modelos.
- Sistemas de recomendacion visual: generar embeddings de imagen para similitud entre items y alimentar un motor de ranking vectorial.
- Investigacion en eficiencia de modelos: el recorte de vocabulario sirve como caso de estudio para medir el impacto de la compresion del tokenizer en tareas contrastivas.
- Prototipado de recuperacion multimodal en entornos con presupuesto de memoria ajustado: los 1,6 GB en safetensors permiten cargar el modelo en GPUs de gama media para pruebas.
- Evaluacion comparativa de tokenizers: analizar la degradacion de rendimiento cuando los textos contienen tokens fuera del vocabulario reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB de pesos, mas overhead de activaciones y del codificador visual; en la practica conviene reservar 3-4 GB.
- VRAM estimada en fp16/bf16: alrededor de 0,8 GB de pesos, con margen de 2-3 GB para activaciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en precision reducida; A100 o H100 solo si se procesan lotes grandes.
- Cabe en GPUs de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o mas.
- Opciones de despliegue: transformers (carga directa desde safetensors), ONNX Runtime tras exportacion, y frameworks de embeddings como sentence-transformers si se adapta la interfaz. vLLM y llama.cpp no aplican de forma nativa a CLIP.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-l14-eng-4096-fineweb-2 | 392.816.896 | no disponible | no disponible | Hugging Face, 0 descargas |
| facebook/metaclip-2-worldwide-l14 | no disponible en la informacion | no disponible | no disponible | Hugging Face (modelo base) |
| Otros CLIP ViT-L/14 de la familia MetaCLIP | no disponible | no disponible | no disponible | Hugging Face |

La comparacion cuantitativa de rendimiento con alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario se calculo sobre el subconjunto ingles de FineWeb-2; textos con tokens fuera de ese vocabulario pueden producir embeddings distintos a los del modelo base.
- La model card solo garantiza equivalencia exacta para textos completamente cubiertos por el vocabulario reducido; no se documenta el comportamiento en el resto de casos.
- No se declara licencia en la ficha de Hugging Face, lo que impide confirmar si el uso comercial esta permitido. Conviene verificar la licencia del modelo base antes de desplegarlo en produccion.
- No se declaran idiomas soportados; el caracter multilingue del base puede verse afectado por el recorte.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; al ser un modelo contrastivo, el riesgo se manifiesta como falsos positivos en similitud mas que como texto generado.
- El modelo no registra descargas ni likes, por lo que no hay evidencia de uso en produccion ni validacion externa.
- No se documentan pipelines de evaluacion ni resultados de benchmarks que permitan estimar la degradacion frente al base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-l14-eng-4096-fineweb-2
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-l14
