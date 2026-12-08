# MarBad/metaclip-2-worldwide-huge-378-eng-32768-fineweb-2

## Resumen

El modelo `MarBad/metaclip-2-worldwide-huge-378-eng-32768-fineweb-2` es una variante del codificador de texto de MetaCLIP 2 worldwide huge 378, publicado por el usuario MarBad en Hugging Face. Se trata de un ajuste fino del modelo base `facebook/metaclip-2-worldwide-huge-378` en el que se ha reducido el vocabulario del tokenizador de texto a 32.768 tokens, seleccionados por su frecuencia en el corpus fineweb-2 en ingles. El resto de pesos permanece identico al modelo original, de modo que las secuencias de texto cuyos tokens estan cubiertos por el nuevo vocabulario producen exactamente los mismos vectores que en la base.

La relevancia de esta variante es practica: al recortar el vocabulario se reduce el tamano de la matriz de embeddings del codificador de texto, lo que disminuye el uso de memoria y puede acelerar ligeramente la inferencia en tareas de recuperacion o clasificacion zero-shot, a costa de perder cobertura sobre tokens poco frecuentes. El modelo conserva la arquitectura CLIP de MetaCLIP 2, con un encoder de texto y un encoder de vision de tipo ViT, y esta pensado para tareas de alineacion imagen-texto.

El repositorio tiene 969.675.520 parametros en formato safetensors y ocupa 3,9 GB. No se han publicado resultados de benchmarks, ni datos de licencia, ni informacion sobre idiomas soportados mas alla del enfoque en ingles del corpus fineweb-2 empleado para el recorte de vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP (MetaCLIP 2): encoder de texto transformer y encoder de vision ViT, alineacion imagen-texto |
| Parametros totales | 969.675.520 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base usa 77 tokens de texto en CLIP estandar; no confirmado en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible; el recorte de vocabulario se basa en fineweb-2 en ingles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del MetaCLIP 2 worldwide huge 378 de Meta. MetaCLIP 2 es una familia de modelos CLIP entrenados con un pipeline de curacion de datos a escala web y con soporte para multiples idiomas y regiones; la variante "huge" emplea un encoder de vision de gran tamano con resolucion de entrada de 378 pixeles. El encoder de texto es un transformer que proyecta secuencias de tokens a un espacio compartido con las representaciones visuales mediante un objetivo contrastivo.

La unica modificacion respecto al modelo base es el recorte del vocabulario del tokenizador de texto a 32.768 tokens, elegidos por su frecuencia en fineweb-2 en ingles. No se indica en la model card que se haya realizado un reentrenamiento adicional de los pesos mas alla del ajuste de la matriz de embeddings al nuevo vocabulario; el autor afirma que las secuencias completamente cubiertas por el vocabulario recortado producen exactamente los mismos vectores que la base. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Alineacion imagen-texto: genera embeddings conjuntos para imagenes y texto, aptos para busqueda y recuperacion multimodal.
- Clasificacion zero-shot de imagenes mediante prompts de texto.
- Recuperacion imagen-texto y texto-imagen en indices vectoriales.
- Generacion de embeddings de texto con vocabulario reducido en ingles.
- No se documentan capacidades de generacion de texto libre, razonamiento, codigo, matematicas, tool calling ni agentes; el modelo es un encoder contrastivo, no un modelo generativo.
- Capacidades multilingues: no confirmadas; el recorte de vocabulario se ha optimizado para ingles.
- No se documentan modos especiales como thinking, vision generativa o audio.

## Casos de uso

- Busqueda multimodal en produccion: indexar un catalogo de imagenes con el encoder visual y consultar con texto en ingles; el vocabulario recortado reduce el coste de memoria del encoder de texto en el servicio de consulta.
- Clasificacion zero-shot de imagenes: definir clases mediante prompts de texto y asignar etiquetas a imagenes sin entrenamiento supervisado, util en moderacion de contenido o etiquetado automatico.
- Filtrado y deduplicacion de datasets multimodales: calcular similitud entre pares imagen-texto para descartar pares mal alineados antes del entrenamiento de otros modelos.
- Sistemas de recomendacion visual: generar embeddings de productos e imagenes de usuario para recuperacion por similitud en ingles.
- Deteccion de contenido no deseado: comparar imagenes entrantes con descripciones textuales de politicas para priorizar revision humana.
- Prototipado rapido en entornos con GPU de gama media: al reducir el vocabulario, el modelo puede desplegarse con menor huella de memoria que la base en tareas donde el texto esta en ingles y el vocabulario comun es suficiente.
- Investigacion en eficiencia de tokenizadores: servir como punto de comparacion controlado frente al modelo base para medir el impacto del recorte de vocabulario en tareas downstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 3,9 GB en safetensors; en precision fp16 se estima en torno a 2 GB de pesos, aunque no se proporcionan medidas oficiales.
- GPU recomendadas: no disponibles de forma especifica; por tamano, cabe en GPUs consumer con al menos 4-6 GB de VRAM en fp16.
- Cabe en GPU consumer: previsiblemente si, en tarjetas como RTX 3060, RTX 4060 o superiores, aunque no se confirma en la informacion proporcionada.
- Opciones de despliegue: no documentadas; al ser un modelo CLIP en safetensors, es compatible con librerias habituales de transformers, pero no se confirma en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-huge-378-eng-32768-fineweb-2 | 969.675.520 | no disponible | no disponible | Hugging Face |
| facebook/metaclip-2-worldwide-huge-378 (base) | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| Otros CLIP de tamano comparable | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado ni de especificaciones detalladas de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario puede degradar el rendimiento en textos con tokens poco frecuentes o fuera del dominio de fineweb-2 en ingles.
- El modelo esta orientado al ingles; el comportamiento en otros idiomas no esta documentado y previsiblemente empeora respecto a la base.
- Es un encoder contrastivo, no un modelo generativo: no debe usarse para generacion de texto, razonamiento ni agentes.
- Riesgo de sesgos heredados del corpus de entrenamiento de MetaCLIP 2, no evaluado en esta variante.
- No se especifica la licencia, por lo que el uso comercial no esta garantizado y requiere verificacion con el autor o con la licencia del modelo base.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, sin validacion externa conocida.
- No se han publicado evaluaciones que confirmen que las representaciones coinciden con la base mas alla de la afirmacion del autor.
- Para produccion, conviene validar el tokenizador recortado contra el corpus real de la aplicacion antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-huge-378-eng-32768-fineweb-2
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-huge-378
