# MarBad/metaclip-2-worldwide-m16-384-eng-8192-flickr30k-train

## Resumen

MarBad/metaclip-2-worldwide-m16-384-eng-8192-flickr30k-train es un derivado de facebook/metaclip-2-worldwide-m16-384, el modelo de vision-lenguaje contrastivo de Meta. Se trata de una variante con poda de vocabulario (vocabulary trimming): el autor ha reducido el vocabulario del codificador de texto a los 8.192 tokens mas frecuentes extraidos del split de entrenamiento de Flickr30k, manteniendo intacto el resto de pesos. El resultado es un modelo con 81.107.456 parametros y un repositorio de 0,3 GB.

La motivacion de esta variante es reducir el coste computacional y de memoria del codificador de texto, manteniendo la fidelidad de los embeddings para los textos que quedan enteramente cubiertos por el vocabulario podado. Segun la model card, en esos casos los vectores generados son identicos a los del modelo base. Es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado ni licencia explicita.

Por su naturaleza (CLIP de doble torre para alineamiento imagen-texto), no es un modelo generativo de texto: su funcion es producir embeddings multimodales comparables mediante similitud coseno. La ficha se centra en ese uso y advierte de que muchos datos (licencia, idiomas, benchmarks) no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de doble torre (vision + texto) tipo CLIP, familia MetaCLIP 2 |
| Parametros totales | 81.107.456 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (resolucion de imagen 384 px segun el identificador del modelo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible a fp16/int8 a nivel de usuario) |
| Idiomas soportados | no disponible (el sufijo "eng" sugiere foco en ingles; el vocabulario podado se deriva de Flickr30k) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de MetaCLIP 2: dos codificadores independientes (uno visual, uno textual) que proyectan imagenes y textos a un espacio latente comun donde se compara la similitud coseno. El identificador indica resolucion de imagen de 384 px y patch de 16 px (m16). Los pesos del modelo base fueron entrenados por Meta con su pipeline de curacion de datos a escala web; esta variante no reentrena el modelo, sino que poda el vocabulario del tokenizador de texto a 8.192 entradas seleccionadas sobre el split de entrenamiento de Flickr30k.

La innovacion tecnica es exclusivamente la poda de vocabulario: los tokens no retenidos se eliminan del embedding de texto y de la matriz de salida asociada, lo que reduce el tamano del repositorio y el coste del codificador de texto. La model card afirma que los textos completamente cubiertos por el vocabulario podado producen exactamente los mismos vectores que el modelo base. No se documentan datos sobre volumen de entrenamiento, composicion del dataset ni uso de RLHF/DPO, ya que no hay reentrenamiento.

## Capacidades

- Generacion de embeddings de imagen (codificador visual) y de texto (codificador textual) en un espacio comun.
- Calculo de similitud imagen-texto para recuperacion y clasificacion zero-shot.
- Busqueda texto-a-imagen y imagen-a-texto mediante vecinos mas cercanos en el espacio de embeddings.
- Filtrado y curacion de datasets multimodales por alineamiento semantico.
- Clasificacion zero-shot de imagenes usando prompts textuales como prototipos.
- No soporta tool calling ni function calling (no es un modelo de instrucciones).
- No soporta agentes ni razonamiento multi-paso (no genera texto).
- Capacidades multilingues: no disponibles; el vocabulario podado esta orientado a ingles.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Recuperacion imagen-texto en buscadores internos: indexar un corpus de imagenes con el codificador visual y consultar con texto mediante similitud coseno; el vocabulario reducido abarata el codificador de texto en cada consulta.
- Deduplicacion y curacion de datasets: calcular embeddings de pares imagen-caption y descartar los que caigan por debajo de un umbral de similitud, usando el modelo como filtro de calidad.
- Clasificacion zero-shot de imagenes: definir clases con prompts textuales y asignar la etiqueta de mayor similitud, sin entrenamiento adicional.
- Moderacion de contenido visual: comparar embeddings de imagenes contra un conjunto de prompts de referencia para detectar categorias no deseadas.
- Etiquetado automatico de imagenes en pipelines de datos: generar candidatos de caption por recuperacion sobre un banco de textos previamente embebido.
- Prototipado de busqueda multimodal en entornos con poca VRAM: al reducir el vocabulario del codificador de texto, el modelo ocupa menos memoria que el base y cabe en GPUs de gama media para pruebas.
- Evaluacion de alineamiento en investigacion: usar la version podada como referencia para medir cuanto se degrada la similitud al recortar el vocabulario frente al modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo afirma equivalencia exacta de vectores para textos cubiertos por el vocabulario podado, sin cifras de recuperacion ni clasificacion.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,3-0,4 GB solo para pesos; en fp16 aproximadamente 0,16 GB. El consumo real depende del tamano del lote y de la resolucion de imagen (384 px).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para lotes pequenos; RTX 3060, RTX 4090, A100 o H100 para throughput alto.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: PyTorch/Hugging Face Transformers, ONNX Runtime, o exportacion a TensorRT; no se documenta soporte especifico de vLLM, llama.cpp u Ollama (no aplican a un modelo de embeddings CLIP).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-m16-384-eng-8192-flickr30k-train | 81.107.456 | imagen 384 px; contexto de texto no disponible | no disponible | Hugging Face (0 descargas) |
| facebook/metaclip-2-worldwide-m16-384 (base) | no disponible | imagen 384 px | no disponible en la informacion | Hugging Face |
| CLIP ViT-B/32 (OpenAI) | ~151 M | imagen 224 px | licencia MIT (segun publicacion original) | Hugging Face |
| SigLIP base | ~203 M | imagen 224-384 px | licencia Apache 2.0 (segun publicacion original) | Hugging Face |

La comparativa con modelos de la misma categoria (CLIP, SigLIP) es orientativa: los datos de parametros y licencia de las alternativas provienen de sus publicaciones originales y no se han verificado en esta consulta.

## Limitaciones y advertencias

- La poda de vocabulario implica que los textos con tokens fuera de los 8.192 retenidos no se codifican igual que en el modelo base; la equivalencia solo esta garantizada para textos completamente cubiertos.
- El vocabulario se selecciono sobre Flickr30k-train, por lo que el sesgo de dominio es fuerte: vocabulario y rendimiento pueden degradarse en otros corpus (medico, tecnico, otros idiomas).
- Al ser un modelo contrastivo, no genera texto ni respuestas; no debe usarse como sustituto de un LLM.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si hay riesgo de falsos positivos en recuperacion por similitud coseno en dominios alejados del entrenamiento.
- Licencia no declarada: no se puede asumir uso comercial sin verificar los terminos del modelo base de Meta.
- Sin descargas ni validacion de la comunidad: no hay evidencia externa de su calidad.
- Idiomas: el foco en ingles limita su uso en castellano u otras lenguas.
- No hay pipeline declarado en Hugging Face, por lo que la integracion requiere cargar manualmente los codificadores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-m16-384-eng-8192-flickr30k-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-m16-384
- Repositorio MetaCLIP 2: https://github.com/facebookresearch/MetaCLIP
- Paper MetaCLIP 2: no disponible en la informacion proporcionada
- Demo: no disponible
