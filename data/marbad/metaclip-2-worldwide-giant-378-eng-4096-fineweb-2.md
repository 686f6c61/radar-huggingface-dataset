# MarBad/metaclip-2-worldwide-giant-378-eng-4096-fineweb-2

## Resumen

MarBad/metaclip-2-worldwide-giant-378-eng-4096-fineweb-2 es una variante con vocabulario reducido del modelo multimodal facebook/metaclip-2-worldwide-giant-378, desarrollado por Meta y publicado en el ecosistema Hugging Face. El autor del ajuste, MarBad, ha recortado el vocabulario del tokenizador de texto a 4.096 tokens, seleccionando los que aparecen con mayor frecuencia en el corpus fineweb-2 para el idioma ingles. El resto de los pesos del modelo se mantiene identico al modelo base.

La relevancia de esta variante es practica: al reducir el vocabulario del codificador de texto se disminuye el tamano de la matriz de embeddings y se acelera el procesamiento de texto en tareas de recuperacion o clasificacion, manteniendo la alineacion vision-lenguaje del modelo original. Segun la model card, los textos cuyos tokens estan completamente cubiertos por el vocabulario recortado producen exactamente los mismos vectores que el modelo base.

El modelo cuenta con 2.482.354.816 parametros (aproximadamente 2,48 mil millones) y un repositorio de 9,9 GB en formato safetensors. Es una finetune del modelo base, orientada a escenarios donde el texto de entrada esta mayoritariamente en ingles y se prioriza la eficiencia del tokenizador. No se dispone de informacion sobre licencia, idiomas soportados ni pipeline declarado en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: MetaCLIP 2, vision-lenguaje) |
| Parametros totales | 2.482.354.816 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (vocabulario recortado sobre fineweb-2 en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | facebook/metaclip-2-worldwide-giant-378 |
| Tamano del repositorio | 9,9 GB |
| Vocabulario de texto | 4.096 tokens (recortado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base facebook/metaclip-2-worldwide-giant-378, un sistema vision-lenguaje de tipo CLIP (contrastivo imagen-texto) entrenado por Meta. La variante publicada por MarBad no reentrena los pesos: aplica una reduccion del vocabulario del tokenizador a 4.096 tokens, seleccionados a partir de las frecuencias de aparicion en el corpus fineweb-2 para el idioma ingles. El resto de la red, incluidos los codificadores de vision y de texto y las proyecciones de alineacion, permanece identico al modelo base.

La innovacion tecnica declarada es el recorte de vocabulario (vocabulary trimming). Segun la model card, los textos cuyos tokens quedan completamente cubiertos por el vocabulario reducido generan exactamente los mismos vectores que el modelo base, lo que permite sustituir el tokenizador sin reentrenar ni recalibrar el modelo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original de MetaCLIP 2, ni sobre el uso de RLHF o DPO, ya que la model card no los detalla.

## Capacidades

- Representacion conjunta de imagen y texto (embedding contrastivo), heredada del modelo base MetaCLIP 2.
- Busqueda y recuperacion multimodal imagen-texto mediante similitud de embeddings.
- Clasificacion zero-shot de imagenes usando prompts de texto.
- Tokenizacion de texto en ingles con un vocabulario reducido de 4.096 tokens.
- Compatibilidad con los textos cubiertos por el vocabulario recortado, que producen vectores identicos a los del modelo base.
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se ha documentado soporte multilingue mas alla del vocabulario en ingles recortado sobre fineweb-2.
- No se ha documentado modo thinking, vision generativa ni audio.

## Casos de uso

- Recuperacion de imagenes por texto en ingles: se generan embeddings de imagen y de consulta con el modelo y se ordenan por similitud coseno; el vocabulario reducido acelera la tokenizacion de las consultas.
- Clasificacion zero-shot de imagenes: se construyen prompts de texto para cada clase y se asigna la etiqueta con mayor similitud; util en catalogacion automatica de imagenes.
- Filtrado y deduplicacion de datasets multimodales: los embeddings permiten agrupar imagenes y textos similares en pipelines de curacion de datos.
- Moderacion de contenido visual: comparacion de embeddings de imagenes frente a descripciones de referencia para detectar contenido no deseado.
- Sistemas de recomendacion visual: indexacion de un catalogo de imagenes en una base vectorial y busqueda por texto del usuario en ingles.
- Investigacion en eficiencia de tokenizadores: el modelo sirve como referencia para estudiar el impacto del recorte de vocabulario en tareas contrastivas sin reentrenar.
- Prototipado de busqueda semantica en aplicaciones con GPU de gama media, dado el tamano de 2,48 mil millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 2,48 mil millones de parametros, en fp16 se requieren aproximadamente 5 GB solo para los pesos, mas el overhead de activaciones y del codificador de vision.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo es compatible con GPU de consumo de gama alta (por ejemplo, RTX 4090 con 24 GB) y con GPU de datacenter (A100, H100) para lotes grandes.
- Cabe en GPU de consumo: previsiblemente si, en funcion de la cuantizacion y del tamano de lote, aunque no hay datos oficiales.
- Opciones de despliegue: no disponibles en la informacion proporcionada; al ser un modelo de tipo CLIP, es habitual su uso con librerias de inferencia de transformers y con motores de embeddings vectoriales.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-giant-378-eng-4096-fineweb-2 | 2.482.354.816 | no disponible | no disponible | Hugging Face |
| facebook/metaclip-2-worldwide-giant-378 (modelo base) | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| CLIP ViT-L/14 (OpenAI) | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| SigLIP (Google) | no disponible en la informacion | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- El vocabulario recortado a 4.096 tokens esta optimizado para ingles (fineweb-2); los textos con tokens fuera del vocabulario pueden degradar la calidad de los embeddings.
- Solo los textos completamente cubiertos por el vocabulario producen vectores identicos al modelo base; el resto puede diferir.
- No se ha publicado informacion sobre sesgos del modelo base ni sobre el impacto del recorte en ellos.
- Riesgo de alucinacion no aplica de forma directa a un modelo contrastivo, pero los embeddings pueden producir similitudes espurias en dominios alejados del entrenamiento.
- Licencia no disponible: no se puede confirmar el uso comercial sin verificar la licencia del modelo base y del repositorio.
- No hay informacion sobre contexto maximo, idiomas soportados ni cuantizaciones probadas.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria del funcionamiento del recorte.
- La fecha de creacion indicada (2026-12-08) es futura respecto a la fecha actual, lo que conviene verificar antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-giant-378-eng-4096-fineweb-2
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-giant-378
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
