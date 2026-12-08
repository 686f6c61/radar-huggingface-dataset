# MarBad/metaclip-2-worldwide-s16-384-eng-26588-coco-train

## Resumen

MarBad/metaclip-2-worldwide-s16-384-eng-26588-coco-train es un derivado de facebook/metaclip-2-worldwide-s16-384, el modelo de vision-lenguaje contrastivo (CLIP) de Meta. El autor ha aplicado una tecnica de poda de vocabulario (vocabulary trimming) sobre el tokenizador de texto, reduciendo el vocabulario a 26.588 tokens seleccionados a partir del conjunto de entrenamiento COCO-train. El resto de los pesos del modelo se mantiene identico al modelo base.

La relevancia de esta variante es practica: al reducir el vocabulario del codificador de texto, disminuye el tamano de la matriz de embeddings y, potencialmente, el coste computacional y de memoria en tareas de inferencia texto-imagen. Segun la model card, los textos cuyas palabras estan completamente cubiertas por el vocabulario recortado producen exactamente los mismos vectores que el modelo base, lo que preserva el comportamiento en esos casos.

El modelo tiene 53.640.576 parametros en formato safetensors y ocupa aproximadamente 0,2 GB. Es un modelo de investigacion con cero descargas y cero likes en el momento de la consulta, sin licencia ni idiomas declarados en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP contrastivo texto-imagen (base: MetaCLIP 2 worldwide s16 384) |
| Parametros totales | 53.640.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de facebook/metaclip-2-worldwide-s16-384: un codificador de imagen con patch size 16 y resolucion 384, y un codificador de texto, entrenados de forma contrastiva para alinear representaciones de imagen y texto en un espacio comun. La variante aqui descrita no reentrena los pesos; unicamente sustituye el vocabulario del tokenizador por uno reducido a 26.588 tokens, seleccionados a partir de las palabras presentes en el split de entrenamiento de COCO.

La innovacion concreta es la poda de vocabulario: se eliminan los tokens del vocabulario original que no aparecen en el corpus de referencia (COCO-train), manteniendo la correspondencia de los embeddings para los tokens conservados. Segun el autor, los textos enteramente cubiertos por el vocabulario recortado generan exactamente los mismos vectores que el modelo base. No se dispone de informacion sobre el numero de tokens de entrenamiento original, la composicion del dataset de MetaCLIP 2 ni si hubo fases de RLHF o DPO, ya que estos datos pertenecen al modelo base y no se detallan en la informacion proporcionada.

## Capacidades

- Representacion conjunta de imagen y texto (embedding contrastivo), heredada de MetaCLIP 2.
- Busqueda y recuperacion texto-imagen y imagen-texto.
- Clasificacion zero-shot de imagenes mediante prompts textuales.
- Generacion de embeddings para tareas de similitud semantica multimodal.
- Cobertura de vocabulario limitada a los tokens presentes en COCO-train; palabras fuera de ese vocabulario no estan representadas.
- No se documenta soporte de tool calling, agentes, vision generativa, audio ni modo de razonamiento extendido.

## Casos de uso

- Recuperacion de imagenes por descripcion textual: el modelo genera embeddings de imagen y texto comparables para construir indices vectoriales, aprovechando el vocabulario reducido para abaratar el codificador de texto.
- Clasificacion zero-shot de imagenes en dominios similares a COCO: se definen etiquetas en texto y se selecciona la de mayor similitud coseno con el embedding de imagen.
- Filtrado y deduplicacion de datasets multimodales: calculo de similitud imagen-texto para descartar pares mal alineados en pipelines de curacion de datos.
- Prototipado rapido en entornos con recursos limitados: el recorte de vocabulario reduce el tamano de la matriz de embeddings del codificador de texto, lo que puede facilitar el despliegue en memoria reducida.
- Investigacion sobre poda de vocabulario: sirve como referencia para estudiar el impacto del recorte de vocabulario en modelos contrastivos, comparando sus salidas con las del modelo base.
- Sistemas de moderacion o etiquetado de contenido visual: asignacion de categorias textuales a imagenes mediante similitud de embeddings en escenarios con vocabulario controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 53,6 millones de parametros en safetensors y un repo de 0,2 GB, el modelo es muy ligero y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) deberia poder ejecutar el modelo; no se dispone de mediciones oficiales.
- Cabe en GPU consumer: si, por el reducido numero de parametros.
- Opciones de despliegue: no se documentan opciones especificas (vLLM, llama.cpp, Ollama, TGI); al ser un modelo CLIP, el despliegue tipico seria mediante librerias de transformers o similares, aunque no se confirma en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-s16-384-eng-26588-coco-train | 53.640.576 | no disponible | no disponible | Hugging Face (0 descargas) |
| facebook/metaclip-2-worldwide-s16-384 | no disponible en la informacion | no disponible | no disponible | Hugging Face (modelo base) |
| CLIP original (OpenAI) | no disponible en la informacion | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La poda de vocabulario limita la cobertura lexica: textos con palabras fuera de los 26.588 tokens conservados no obtendran la misma representacion que en el modelo base.
- El autor solo garantiza vectores identicos para textos enteramente cubiertos por el vocabulario recortado; el resto de casos puede degradar la calidad del embedding.
- No se declara licencia en la ficha de Hugging Face, lo que impide confirmar si el uso comercial esta permitido; conviene consultar la licencia del modelo base facebook/metaclip-2-worldwide-s16-384.
- Riesgo de sesgo y alucinacion heredado del modelo base; no se documenta ninguna mitigacion especifica en esta variante.
- Modelo con cero descargas y sin validacion comunitaria: no hay evidencia publica de su comportamiento en produccion.
- No se especifican idiomas soportados; el recorte se ha hecho sobre COCO-train, predominantemente en ingles, lo que puede penalizar otros idiomas.
- No hay informacion sobre cuantizaciones disponibles ni sobre el pipeline de inferencia declarado.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-s16-384-eng-26588-coco-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-s16-384
