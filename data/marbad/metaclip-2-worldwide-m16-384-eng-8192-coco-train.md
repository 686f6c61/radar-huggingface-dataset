# MarBad/metaclip-2-worldwide-m16-384-eng-8192-coco-train

## Resumen

`MarBad/metaclip-2-worldwide-m16-384-eng-8192-coco-train` es un derivado de `facebook/metaclip-2-worldwide-m16-384`, el modelo de vision-lenguaje de Meta que alinea imagenes y texto en un espacio comun. La unica modificacion respecto al modelo base es la reduccion (trimming) del vocabulario del tokenizador de texto a 8.192 tokens, seleccionados como los mas frecuentes en el split de entrenamiento de COCO. El resto de pesos y la arquitectura permanecen identicos al original.

La relevancia de esta variante es practica: un vocabulario mas pequeno reduce el tamano de la matriz de embeddings de texto y puede acelerar ligeramente la tokenizacion y el paso por la torre de texto, a costa de perder cobertura en palabras poco frecuentes. El autor indica que los textos cuyos tokens estan completamente cubiertos por el vocabulario reducido producen exactamente los mismos vectores que el modelo base.

Se trata de un artefacto de investigacion publicado por un tercero (MarBad), no por Meta. Tiene 81.107.456 parametros en safetensors y un repositorio de 0,3 GB, lo que sugiere que los pesos publicados corresponden a un subconjunto del modelo (probablemente la torre de texto o los embeddings), no al modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP multimodal (torre de texto + torre de vision), variante MetaCLIP 2 |
| Parametros totales | 81.107.456 (segun safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible en la model card; el sufijo "eng" y el vocabulario de 8.192 tokens sugieren orientacion a ingles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base `facebook/metaclip-2-worldwide-m16-384` pertenece a la familia MetaCLIP 2, una evolucion de CLIP entrenada con curacion de datos a escala mundial. La nomenclatura "m16-384" indica parches de 16x16 pixeles y resolucion de entrada de 384x384. La arquitectura es la clasica de dos torres (vision y texto) que se alinean mediante un objetivo contrastivo imagen-texto.

Esta variante concreta no reentrena el modelo: aplica un *vocabulary trimming* sobre el tokenizador. Se conservan 8.192 tokens seleccionados a partir de su frecuencia en el split de entrenamiento de COCO, y se reindexan los embeddings de texto en consecuencia. El autor afirma que para textos integramente cubiertos por el vocabulario reducido, los embeddings resultantes son identicos a los del modelo base. No se dispone de informacion sobre el numero de tokens de entrenamiento original ni sobre el proceso de curacion de datos de MetaCLIP 2 en esta ficha.

## Capacidades

- Generacion de embeddings multimodales: representaciones vectoriales conjuntas de imagenes y texto para tareas de recuperacion y clasificacion.
- Busqueda imagen-texto y texto-imagen (retrieval) mediante similitud coseno en el espacio compartido.
- Zero-shot image classification usando prompts textuales.
- Calculo de similitud imagen-texto para filtrado y deduplicacion de datasets.
- Tokenizacion de texto con vocabulario reducido de 8.192 tokens (orientado a ingles y al dominio COCO).
- No se documentan capacidades de generacion de texto libre, tool calling ni razonamiento multi-paso; no es un modelo de lenguaje generativo.

## Casos de uso

- Recuperacion multimodal en buscadores de imagenes: indexar un corpus de imagenes con la torre de vision y consultar con texto en ingles, aprovechando el vocabulario reducido para menor huella de memoria en la torre de texto.
- Zero-shot classification de imagenes en produccion: asignar etiquetas a imagenes sin entrenamiento especifico, usando prompts en ingles cubiertos por el vocabulario de COCO.
- Filtrado y curacion de datasets: calcular similitud imagen-texto para descartar pares mal alineados antes de entrenar otros modelos.
- Deduplicacion semantica de imagenes: comparar embeddings de vision para detectar duplicados o near-duplicates en grandes repositorios.
- Prototipado rapido en entornos con poca VRAM: al reducir el vocabulario, la matriz de embeddings de texto es menor, lo que facilita experimentos en GPUs de gama media.
- Evaluacion comparativa de tecnicas de compresion de vocabulario: sirve como referencia para medir la perdida de calidad al recortar el tokenizador frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repo pesa 0,3 GB, por lo que la inferencia de los pesos publicados cabe holgadamente en cualquier GPU consumer (8 GB o menos).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para los pesos publicados; para el modelo base completo se recomienda una GPU con 16 GB o mas.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: PyTorch/Hugging Face Transformers, ONNX Runtime, y frameworks de embeddings como sentence-transformers o open_clip si soportan la variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-m16-384-eng-8192-coco-train | 81.107.456 (repo) | no disponible | no disponible | Derivado con vocabulario recortado a 8.192 tokens |
| facebook/metaclip-2-worldwide-m16-384 | no disponible | no disponible | no disponible | Modelo base original de Meta |
| CLIP ViT-B/32 (OpenAI) | ~151 M | 77 tokens de texto | MIT | Referencia clasica de vision-lenguaje |

La comparacion cuantitativa de rendimiento no esta disponible porque no se han publicado benchmarks de esta variante.

## Limitaciones y advertencias

- El recorte de vocabulario a 8.192 tokens puede degradar el rendimiento en textos con palabras poco frecuentes o fuera del dominio COCO.
- El autor solo garantiza equivalencia exacta con el modelo base para textos integramente cubiertos por el vocabulario reducido; fuera de ese supuesto puede haber divergencias.
- La licencia no esta declarada en la informacion disponible; verificar los terminos del modelo base de Meta antes de cualquier uso comercial.
- Es un artefacto de terceros sin descargas ni likes, por lo que no ha sido validado por la comunidad.
- No es un modelo generativo: no produce texto ni responde a instrucciones; su uso se limita a embeddings y similitud.
- Riesgo de sesgos heredados del dataset de entrenamiento original (no documentados en esta ficha).
- Los 81 M de parametros del repo probablemente no corresponden al modelo completo; confirmar que componentes estan incluidos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-m16-384-eng-8192-coco-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-m16-384
