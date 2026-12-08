# MarBad/metaclip-2-worldwide-m16-384-eng-26588-coco-train

## Resumen

MarBad/metaclip-2-worldwide-m16-384-eng-26588-coco-train es un derivado de facebook/metaclip-2-worldwide-m16-384, el modelo de vision-lenguaje contrastivo (CLIP) multilingue de Meta presentado en 2024. El autor, MarBad, ha aplicado una tecnica de "vocabulary trimming": se ha reducido el vocabulario del tokenizador de texto a los 26.588 tokens que aparecen en el split coco-train, manteniendo intactos el resto de pesos. El resultado es un modelo que produce exactamente los mismos embeddings de texto que la base siempre que la entrada este completamente cubierta por el vocabulario reducido, pero con una matriz de embeddings (y por tanto el checkpoint) mucho mas pequena.

La relevancia de esta ficha es acotada: no es un modelo nuevo ni un fine-tuning con capacidades adicionales, sino una optimizacion de tamano para despliegues donde el ingles y el dominio COCO son suficientes. El checkpoint original pesa varios GB y este derivado ocupa 0,4 GB en el repositorio, con 90.526.208 parametros declarados en los safetensors. Es util para quien quiera servir CLIP en entornos con restricciones de memoria o de ancho de banda, aceptando la perdida de cobertura de vocabulario fuera del corpus de entrenamiento de COCO.

Conviene subrayar que el modelo hereda la arquitectura y el comportamiento de MetaCLIP 2, un CLIP entrenado con pares imagen-texto a escala web y con un esquema de curacion de datos que amplia la cobertura linguistica respecto a CLIP original. La licencia del derivado no esta declarada en la model card, por lo que la reutilizacion comercial queda sujeta a la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP de dos torres (vision transformer + transformer de texto), variante MetaCLIP 2 |
| Parametros totales | 90.526.208 (segun safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base usa 77 tokens para texto, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni ONNX en el repo) |
| Idiomas soportados | ingles efectivo tras el recorte de vocabulario a coco-train; el modelo base es multilingue |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base facebook/metaclip-2-worldwide-m16-384 es un CLIP con torre de vision tipo ViT de patch 16 y resolucion 384, y torre de texto transformer. MetaCLIP 2 se entrena con pares imagen-texto recolectados de la web y un proceso de curacion de vocabulario y balanceo de conceptos que busca mejorar la cobertura multilingue frente a CLIP. El derivado de MarBad no reentrena ninguna torre: parte de los pesos publicados y sustituye la matriz de embeddings de texto por una version recortada a 26.588 tokens, seleccionados por su aparicion en el split coco-train.

El recorte se documenta como "vocabulary trimming": se eliminan las filas de la matriz de embeddings correspondientes a tokens que no aparecen en el corpus objetivo, y se reindexa el tokenizador. Segun la model card, los textos cuyos tokens estan todos cubiertos producen vectores identicos a los de la base. No se indica si se ha realizado calibracion, reentrenamiento de la capa de proyeccion ni ajuste de la temperatura del logit scale; la afirmacion de equivalencia exacta sugiere que no. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, porque el autor no los detalla y el modelo base no se reentrena aqui.

## Capacidades

- Generacion de embeddings de imagen y de texto en un espacio compartido, aptos para busqueda y recuperacion multimodal.
- Clasificacion zero-shot de imagenes mediante prompts de texto.
- Similitud imagen-texto para filtrado, deduplicacion y curacion de datasets.
- Recuperacion texto-a-imagen e imagen-a-texto en el dominio cubierto por el vocabulario reducido.
- Capacidades multilingues heredadas del modelo base, pero limitadas en la practica al vocabulario ingles de coco-train.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo contrastivo, no generativo.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Busqueda semantica de imagenes en catalogos en ingles: se indexan las imagenes con la torre de vision y se consultan con textos en ingles; el recorte de vocabulario no afecta si las consultas usan vocabulario comun.
- Clasificacion zero-shot de imagenes en pipelines de moderacion o etiquetado: se comparan embeddings de imagen con prompts de clase, con coste de memoria reducido gracias al checkpoint de 0,4 GB.
- Filtrado y deduplicacion de datasets de imagen-texto: se calculan similitudes coseno entre pares y se descartan los de baja puntuacion antes de entrenar otros modelos.
- Despliegue en dispositivos con memoria limitada: al ocupar 0,4 GB, cabe en GPUs de consumo y en entornos de borde donde el checkpoint original no entraria.
- Prototipado rapido de sistemas de recuperacion multimodal en ingles: permite montar un indice vectorial con la torre de vision congelada y consultas de texto sin infraestructura pesada.
- Evaluacion comparativa de tecnicas de compresion de vocabulario: sirve como referencia para medir la perdida de calidad al recortar el tokenizador de un CLIP multilingue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de retrieval, zero-shot ni comparaciones con el modelo base. La unica afirmacion cuantitativa es la equivalencia exacta de vectores para textos totalmente cubiertos por el vocabulario reducido.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,36 GB solo de pesos, mas activaciones; en la practica menos de 1 GB para lotes pequenos.
- VRAM estimada en fp16/bf16: alrededor de 0,18 GB de pesos, mas activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 y H100 son sobradas para inferencia.
- Cabe en GPU de consumo y en muchas GPU integradas o aceleradores de borde.
- Opciones de despliegue: transformers con PyTorch, ONNX Runtime si se exporta, o servidores de embeddings propios; no hay pesos GGUF publicados para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-m16-384-eng-26588-coco-train | 90.526.208 | no disponible | no disponible | no disponible | Hugging Face |
| facebook/metaclip-2-worldwide-m16-384 | no disponible en esta ficha | no disponible | no disponible | no disponible | Hugging Face |
| CLIP ViT-L/14 de OpenAI | no disponible en esta ficha | 77 tokens de texto | ampliamente reportado en literatura | licencia de OpenAI | Hugging Face y repositorios oficiales |
| SigLIP de Google | no disponible en esta ficha | no disponible | ampliamente reportado en literatura | licencia de Google | Hugging Face |

La comparacion cuantitativa con alternativas no esta disponible porque ni la model card ni la informacion proporcionada incluyen metricas. La diferencia principal frente al modelo base es el tamano del checkpoint y la cobertura de vocabulario, no la calidad del embedding en dominios cubiertos.

## Limitaciones y advertencias

- El vocabulario reducido a coco-train limita la cobertura a terminos frecuentes en ese corpus; textos con vocabulario fuera de esos 26.588 tokens no pueden tokenizarse correctamente y degradan la representacion.
- El modelo base es multilingue, pero este derivado pierde en la practica gran parte de esa cobertura; no debe usarse como CLIP multilingue.
- Riesgo de sesgos heredados del corpus web de MetaCLIP 2: sesgos de genero, raza, cultura y geografia en los pares imagen-texto.
- Riesgo de alucinacion en el sentido de asociaciones espurias entre imagen y texto; no es un modelo generativo, pero sus similitudes pueden ser erroneas en dominios fuera de distribucion.
- La licencia no esta declarada en la model card; antes de uso comercial hay que verificar la licencia de facebook/metaclip-2-worldwide-m16-384.
- No hay resultados de benchmarks que respalden la equivalencia funcional con la base mas alla de la afirmacion del autor sobre textos totalmente cubiertos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-m16-384-eng-26588-coco-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-m16-384
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la busqueda web proporcionada.
