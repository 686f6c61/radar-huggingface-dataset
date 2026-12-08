# MarBad/metaclip-2-worldwide-b16-384-eng-16384-fineweb-2

## Resumen

MarBad/metaclip-2-worldwide-b16-384-eng-16384-fineweb-2 es un derivado del modelo multimodal MetaCLIP 2 Worldwide B/16 384 de Meta (facebook/metaclip-2-worldwide-b16-384), en el que se ha aplicado una poda de vocabulario sobre el tokenizador de texto. Concretamente, el vocabulario original se ha reducido a 16.384 tokens, seleccionados a partir de los tokens mas frecuentes en el corpus FineWeb-2, manteniendo intacto el resto de pesos del modelo base.

El modelo resultante conserva la arquitectura de MetaCLIP 2 (pares imagen-texto con encoder visual ViT-B/16 a resolucion 384 y encoder de texto tipo CLIP), pero con un tokenizador y una matriz de embeddings de texto recortadas. Segun la model card, los textos cuyos tokens estan completamente cubiertos por el vocabulario reducido producen exactamente los mismos vectores que el modelo original, lo que permite reducir el tamano del embedding de texto y acelerar ligeramente el preprocesado sin alterar las representaciones para ese subconjunto de entradas.

Se trata de un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta, publicado el 8 de diciembre de 2026, sin pipeline declarado ni licencia especificada en la ficha de Hugging Face. Su interes es acotado: sirve como experimento de compresion de vocabulario sobre un CLIP multilingue, no como sustituto general del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP bimodal (encoder visual ViT-B/16 a 384 px + encoder de texto transformer), base MetaCLIP 2 Worldwide |
| Parametros totales | 133.004.288 (segun safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF, ONNX ni cuantizaciones) |
| Idiomas soportados | no disponible (el modelo base es multilingue worldwide; el derivado no declara idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 0,5 GB |
| Vocabulario de texto | 16.384 tokens (podado desde el vocabulario original) |
| Modelo base | facebook/metaclip-2-worldwide-b16-384 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de MetaCLIP 2 Worldwide B/16 384: un encoder visual ViT-B/16 que procesa imagenes a 384x384 y un encoder de texto transformer que proyecta texto e imagen a un espacio latente comun para tareas de recuperacion y zero-shot. La innovacion de este derivado no esta en el entrenamiento, sino en la poda del vocabulario: se conservan 16.384 tokens seleccionados por frecuencia sobre FineWeb-2 y se recorta la matriz de embeddings de texto en consecuencia. El resto de pesos (encoder visual, capas del transformer de texto, proyecciones) permanece identico al modelo base.

No se documenta en la model card ningun reentrenamiento, ajuste fino adicional ni proceso de alineacion (RLHF/DPO). Tampoco se especifican el numero de tokens de entrenamiento del modelo base ni la composicion exacta del dataset, mas alla de la mencion a FineWeb-2 como fuente para el ranking de tokens. La afirmacion clave del autor es que, para textos cuyos tokens caen integramente dentro del vocabulario reducido, las representaciones coinciden exactamente con las del modelo original; para textos con tokens fuera del vocabulario, el comportamiento no esta descrito.

## Capacidades

- Recuperacion imagen-texto y texto-imagen en el espacio latente comun de CLIP.
- Clasificacion zero-shot de imagenes mediante prompts de texto.
- Generacion de embeddings multimodales para busqueda semantica y deduplicacion.
- Capacidades multilingues heredadas del modelo base worldwide (no verificadas en el derivado).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso (no es un modelo generativo de instrucciones).
- No se documenta vision de documentos, audio ni modo thinking.
- El vocabulario reducido limita la cobertura lexica: solo los tokens mas frecuentes de FineWeb-2 estan representados.

## Casos de uso

- Busqueda semantica de imagenes en catalogos: generar embeddings de imagen y texto con el encoder del modelo y usar similitud coseno para recuperar productos; el recorte de vocabulario reduce el coste del tokenizador en pipelines de alto volumen.
- Clasificacion zero-shot de imagenes en produccion: definir clases mediante prompts de texto y asignar etiquetas sin entrenamiento adicional, aprovechando que el encoder visual no se ha modificado.
- Deduplicacion de datasets multimodales: comparar embeddings de pares imagen-texto para detectar duplicados en corpus de entrenamiento.
- Filtrado de contenido en plataformas: puntuar la coherencia imagen-texto de publicaciones y descartar las que caigan por debajo de un umbral.
- Experimentos de compresion de vocabulario: servir como referencia para estudiar el impacto de la poda lexica en modelos CLIP, comparando sus embeddings con los del base.
- Prototipado de sistemas de recomendacion visual: indexar un catalogo de imagenes y consultar por texto en lenguaje natural, con un coste de almacenamiento de embeddings de texto reducido.
- Investigacion en sesgos de representacion: analizar como la eliminacion de tokens poco frecuentes afecta a la cobertura de conceptos en distintos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de recuperacion (Recall@K), zero-shot (ImageNet, etc.) ni comparaciones cuantitativas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos mas activaciones; en fp16/bf16, en torno a 0,3 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para lotes pequenos.
- GPU recomendadas para throughput alto: A100, H100 o L4 para procesar lotes grandes de imagenes a 384 px.
- Opciones de despliegue: al ser un CLIP estandar, puede servirse con PyTorch/Hugging Face Transformers, ONNX Runtime o TensorRT; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no es un modelo generativo de texto).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-b16-384-eng-16384-fineweb-2 | 133 M | no disponible | no disponible | Hugging Face (0 descargas) | Derivado con vocabulario podado a 16.384 tokens |
| facebook/metaclip-2-worldwide-b16-384 | no disponible en la informacion | no disponible | no disponible | Hugging Face (modelo base) | Modelo original de Meta, sin poda de vocabulario |
| CLIP ViT-B/16 de OpenAI | no disponible en la informacion | no disponible | no disponible | Hugging Face / repositorio OpenAI | Referencia clasica de CLIP bimodal, principalmente ingles |

La comparacion cuantitativa de rendimiento entre estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El vocabulario reducido a 16.384 tokens puede dejar fuera terminos poco frecuentes, nombres propios, dominios especializados y morfologia de idiomas distintos del ingles; el comportamiento en esos casos no esta documentado.
- La model card solo garantiza equivalencia exacta con el modelo base para textos integramente cubiertos por el vocabulario reducido.
- No se especifica licencia en la ficha de Hugging Face: verificar los terminos del modelo base antes de cualquier uso comercial.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de falsos positivos en recuperacion y clasificacion zero-shot cuando el texto de consulta usa tokens fuera del vocabulario.
- No hay benchmarks publicados que validen la degradacion (o ausencia de ella) respecto al modelo base.
- Modelo con 0 descargas y 0 likes: sin validacion comunitaria ni garantias de mantenimiento.
- El pipeline no esta declarado en Hugging Face, lo que puede complicar la carga automatica con `transformers`.
- El autor publica la documentacion en frances y con caracteres sin tildes; conviene revisar el tokenizador y el mapeo de ids antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-b16-384-eng-16384-fineweb-2
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-b16-384
- Corpus FineWeb-2 (referencia citada en la model card): no disponible en la informacion proporcionada
- Paper de MetaCLIP 2: no disponible en la informacion proporcionada
- Repositorio de codigo o demo: no disponible en la informacion proporcionada
