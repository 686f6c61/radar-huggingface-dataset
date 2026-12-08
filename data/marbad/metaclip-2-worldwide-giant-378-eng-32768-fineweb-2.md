# MarBad/metaclip-2-worldwide-giant-378-eng-32768-fineweb-2

## Resumen

metaclip-2-worldwide-giant-378-eng-32768-fineweb-2 es una variante con vocabulario reducido del modelo multimodal facebook/metaclip-2-worldwide-giant-378, publicada por el usuario MarBad en Hugging Face. El modelo conserva intacta la arquitectura y los pesos del modelo base y solo modifica la capa de embedding del tokenizador de texto, recortando el vocabulario a 32.768 tokens seleccionados por frecuencia de aparicion en el corpus fineweb-2 en ingles. El resultado es un modelo de 2.519.054.976 parametros totales (unos 2,52 mil millones) con un repositorio de 10,1 GB en formato safetensors.

La relevancia de esta variante es practica: al reducir el vocabulario se disminuye el tamano de la matriz de embeddings y se acelera la tokenizacion en dominios donde el vocabulario completo del modelo base aporta poco. Segun la model card, los textos que quedan enteramente cubiertos por el vocabulario recortado producen exactamente los mismos vectores que el modelo base, lo que permite sustituirlo sin recalibrar en muchos casos.

No obstante, la informacion publicada es muy escasa: no hay pipeline declarado, no consta licencia, no se indican idiomas soportados ni se han publicado resultados de benchmarks. La ficha siguiente refleja unicamente lo que puede verificarse a partir de los metadatos y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de facebook/metaclip-2-worldwide-giant-378; el nombre sugiere backbone ViT con patch de 378 px y torre de texto, sin confirmar en la informacion) |
| Parametros totales | 2.519.054.976 (2,52 mil millones) |
| Parametros activos | no aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible; el recorte de vocabulario se hizo sobre fineweb-2 en ingles (eng) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune (en la practica, un recorte de vocabulario) sobre facebook/metaclip-2-worldwide-giant-378. No se ha reentrenado ninguna capa mas alla de la adaptacion del vocabulario: la model card indica explicitamente que "el resto del modelo es identico a la base". El proceso consiste en seleccionar los 32.768 tokens mas frecuentes en fineweb-2 (ingles) y conservar unicamente las filas correspondientes de la matriz de embeddings de texto, con el objetivo declarado de 32.768 tokens retenidos.

No se especifican en la informacion disponible ni el numero de tokens de entrenamiento, ni la composicion del dataset mas alla de la referencia a fineweb-2, ni si hubo RLHF, DPO o cualquier otra fase de alineamiento. Tampoco se detalla la innovacion tecnica mas alla del propio recorte de vocabulario, que segun el autor preserva exactamente los mismos vectores para textos completamente cubiertos por el nuevo vocabulario.

## Capacidades

- Generacion de texto y representaciones multimodales heredadas del modelo base metaclip-2 (no verificadas en la informacion disponible).
- Procesamiento de texto en ingles con un vocabulario de 32.768 tokens optimizado para fineweb-2.
- Coincidencia exacta de vectores con el modelo base para textos cubiertos por el vocabulario recortado, segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponibles; el recorte se hizo sobre corpus ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion.

## Casos de uso

- Sustitucion directa del modelo base en pipelines existentes: al conservar los mismos pesos y solo recortar el vocabulario, puede reemplazar a facebook/metaclip-2-worldwide-giant-378 en tareas donde los textos esten cubiertos por el vocabulario reducido, con menor huella de memoria en la matriz de embeddings.
- Procesamiento de corpus en ingles a gran escala: el vocabulario derivado de fineweb-2 esta alineado con texto web en ingles, lo que lo hace adecuado para indexacion y filtrado de grandes colecciones documentales.
- Busqueda semantica y recuperacion de informacion: las representaciones de texto del modelo pueden emplearse para generar embeddings de consultas y documentos, reduciendo el coste de tokenizacion frente al vocabulario completo.
- Clasificacion y etiquetado de texto: con un vocabulario mas compacto, la capa de embedding ocupa menos y el modelo puede desplegarse en entornos con memoria limitada para tareas de clasificacion.
- Experimentacion e investigacion sobre tokenizacion: sirve como caso de estudio controlado para medir el impacto del recorte de vocabulario en tareas downstream, ya que el resto de pesos es identico al modelo base.
- Despliegue en entornos con restricciones de memoria: al reducir el vocabulario se disminuye el tamano de la matriz de embeddings, lo que puede facilitar la inferencia en GPUs de gama media, aunque no se han publicado mediciones concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 2,52 mil millones de parametros en safetensors (10,1 GB en el repositorio), una estimacion orientativa en fp16 ronda los 5 GB de pesos mas overhead, y en cuantizaciones de 8 o 4 bits podria reducirse, pero no hay datos publicados que lo confirmen.
- GPU recomendadas: no disponible en la informacion.
- Cabe en GPU de consumo: no confirmado; por tamano de parametros es plausible en GPUs con 8-16 GB de VRAM, pero no hay validacion publicada.
- Opciones de despliegue: no disponible; al ser safetensors, requeriria un runtime compatible con la arquitectura del modelo base (no se especifica vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-giant-378-eng-32768-fineweb-2 | 2,52 mil millones | no disponible | no disponible | Hugging Face, 0 descargas |
| facebook/metaclip-2-worldwide-giant-378 (base) | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

No se dispone de informacion suficiente para comparar con otras alternativas de la misma categoria; los datos de rendimiento y licencia del modelo base no estan incluidos en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario puede degradar la tokenizacion de textos que contengan tokens eliminados; la equivalencia con el modelo base solo esta garantizada para textos completamente cubiertos por el nuevo vocabulario.
- No consta licencia, lo que impide determinar si el uso comercial esta permitido; debe consultarse la licencia del modelo base antes de cualquier despliegue en produccion.
- No se han publicado benchmarks ni evaluaciones, por lo que no puede confirmarse que el rendimiento se mantenga en tareas downstream.
- El vocabulario esta optimizado para ingles (fineweb-2); el comportamiento en otros idiomas no esta documentado y probablemente sea peor que el del modelo base.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso ni validacion por parte de la comunidad.
- La fecha de creacion indicada (2026-12-08) es posterior a la fecha actual, lo que sugiere un posible error en los metadatos; conviene verificarlo antes de confiar en ellos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-giant-378-eng-32768-fineweb-2
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-giant-378
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a esta variante.
