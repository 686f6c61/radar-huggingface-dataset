# MarBad/metaclip-2-worldwide-m16-384-eng-8192-fineweb-2

## Resumen

metaclip-2-worldwide-m16-384-eng-8192-fineweb-2 es un ajuste fino (fine-tune) del modelo MetaCLIP 2 worldwide de Facebook, publicado por el usuario MarBad. No se trata de un modelo nuevo: es una variante del checkpoint base `facebook/metaclip-2-worldwide-m16-384` cuyo vocabulario de texto se ha recortado a 8.192 tokens seleccionados a partir del corpus fineweb-2, manteniendo intacto el resto de los pesos. El objetivo es reducir el tamano del vocabulario y, con ello, la matriz de embeddings de texto, sin alterar la representacion de los textos que quedan cubiertos por el vocabulario reducido.

MetaCLIP 2 es la familia de modelos de vision-lenguaje de Meta que aprende representaciones alineadas imagen-texto mediante aprendizaje contrastivo a gran escala, siguiendo la estela de CLIP. La variante "worldwide" esta pensada para datos multilingues y globales, con parche de 16 pixeles y resolucion de entrada de 384 pixeles. Este fine-tune concreto conserva la torre de vision y el resto de la arquitectura; solo cambia el tokenizador y la matriz de embeddings de texto asociada.

El modelo resulta relevante para quienes necesitan un CLIP con menor huella de parametros de texto y un vocabulario adaptado al ingles (etiqueta "eng") y a dominios representados en fineweb-2. Con 81.107.456 parametros totales y un repositorio de 0,3 GB en safetensors, es un checkpoint ligero orientado a tareas de recuperacion imagen-texto, clasificacion zero-shot y generacion de embeddings multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje contrastiva tipo CLIP (MetaCLIP 2), parche 16, resolucion 384 |
| Parametros totales | 81.107.456 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (segun etiqueta "eng" del nombre); cobertura multilingue del base no confirmada |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | facebook/metaclip-2-worldwide-m16-384 |
| Vocabulario de texto | 8.192 tokens (recortado desde el vocabulario original) |
| Corpus de seleccion de vocabulario | fineweb-2 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de MetaCLIP 2, un modelo de alineamiento imagen-texto de dos torres (una torre de vision y una torre de texto) entrenado con objetivo contrastivo. El checkpoint base usa parches de 16 pixeles y entradas de 384x384. Este fine-tune no reentrena las torres: parte del checkpoint `facebook/metaclip-2-worldwide-m16-384` y aplica un recorte de vocabulario ("vocabulary trimming"), conservando unicamente 8.192 tokens seleccionados como los mas frecuentes o relevantes en el corpus fineweb-2.

El autor indica que el resto del modelo es identico al base y que los textos integramente cubiertos por el vocabulario reducido producen exactamente los mismos vectores que el modelo original. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; al ser un modelo contrastivo, estas tecnicas no son de aplicacion habitual. La innovacion tecnica destacable es precisamente el recorte de vocabulario para reducir el coste de la matriz de embeddings de texto manteniendo la fidelidad de representacion.

## Capacidades

- Generacion de embeddings de imagen y de texto en un espacio compartido para busqueda y recuperacion.
- Clasificacion zero-shot de imagenes mediante prompts de texto.
- Recuperacion imagen-texto y texto-imagen (image retrieval, text retrieval).
- Similitud semantica entre pares imagen-texto.
- Deteccion de contenido y filtrado semantico por similitud.
- No es un modelo generativo: no produce texto ni imagenes.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingues: limitadas al ingles segun la etiqueta del nombre; cobertura real no confirmada.
- Capacidad especial: vocabulario de texto reducido a 8.192 tokens, con fidelidad de embeddings para textos cubiertos.

## Casos de uso

- Busqueda semantica de imagenes: indexar un catalogo de imagenes con los embeddings de la torre de vision y consultar en lenguaje natural usando la torre de texto; el vocabulario reducido acelera el calculo de embeddings de consulta.
- Clasificacion zero-shot de imagenes: definir categorias como prompts de texto y asignar la etiqueta de mayor similitud, util para etiquetado automatico de datasets sin entrenamiento adicional.
- Moderacion y filtrado de contenido: comparar imagenes con descripciones de politicas o categorias prohibidas mediante similitud coseno en el espacio compartido.
- Deduplicacion y curaduria de datasets multimodales: detectar pares imagen-texto redundantes o mal alineados calculando similitudes entre embeddings.
- Recuperacion aumentada para pipelines de vision: usar el modelo como extractor de features congelado en un sistema mayor de analisis de imagenes o recomendacion visual.
- Prototipado rapido en entornos con recursos limitados: al tener solo 81 millones de parametros y 0,3 GB de pesos, cabe en GPU de consumo y permite iterar sin infraestructura dedicada.
- Analisis de tendencias en redes sociales: agrupar publicaciones imagen-texto por tematica usando los embeddings y tecnicas de clustering.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa para los pesos (0,3 GB de repositorio); con overhead de activaciones, cabe holgadamente en cualquier GPU con 2-4 GB.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, A100, H100; cualquier GPU moderna sirve, incluso en entornos de consumo.
- Cabe en GPU de consumo: si, practicamente en todas las GPU dedicadas y en muchas integradas.
- Opciones de despliegue: PyTorch/Hugging Face Transformers (requiere el tokenizador recortado del repositorio), exportacion a ONNX, integracion en pipelines de OpenCLIP si se adapta el tokenizador.
- Latencia y throughput estimados: no disponibles; por el tamano reducido se espera baja latencia, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-m16-384-eng-8192-fineweb-2 | 81.107.456 | 384 px, parche 16, vocab 8.192 | no disponible | Hugging Face |
| facebook/metaclip-2-worldwide-m16-384 (base) | no disponible | 384 px, parche 16, vocab original | no disponible | Hugging Face |
| CLIP ViT-B/32 (OpenAI) | ~151 millones | 224 px, parche 32 | MIT (tipicamente) | Hugging Face / OpenAI |

El fine-tune de MarBad comparte arquitectura con el base de Meta y solo difiere en el vocabulario de texto; frente a CLIP ViT-B/32 tiene menos parametros y mayor resolucion de entrada, aunque la comparacion de rendimiento no puede establecerse sin benchmarks publicados.

## Limitaciones y advertencias

- Al ser un recorte de vocabulario, los textos que incluyan tokens fuera de los 8.192 conservados no se representaran igual que en el modelo base; la fidelidad solo esta garantizada para textos integramente cubiertos.
- El vocabulario se selecciono sobre fineweb-2 y orientado al ingles, por lo que el rendimiento en otros idiomas puede degradarse respecto al base worldwide.
- No es un modelo generativo: no debe usarse para generar texto, codigo ni imagenes.
- Riesgo de sesgos heredados del checkpoint base de Meta y de los datos de entrenamiento originales, no documentados en esta ficha.
- Riesgo de alucinacion en el sentido de asignaciones de similitud erroneas en dominios alejados de la distribucion de entrenamiento.
- Licencia no especificada en la informacion disponible; conviene verificar los terminos del modelo base de Facebook antes de un uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por la comunidad.
- No se documentan procesos de evaluacion ni metricas de calidad para este fine-tune concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-m16-384-eng-8192-fineweb-2
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-m16-384
- Corpus fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
