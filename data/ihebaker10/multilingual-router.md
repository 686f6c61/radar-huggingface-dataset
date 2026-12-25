# ihebaker10/multilingual-router

## Resumen

`ihebaker10/multilingual-router` es un adaptador LoRA sobre el modelo base `intfloat/multilingual-e5-small` orientado a clasificacion de texto y enrutado multilingue (etiquetado como "routing"), distribuido en formato ONNX para ejecucion con `onnxruntime`. Lo publica el usuario `ihebaker10` en Hugging Face el 23 de diciembre de 2026 y su acceso esta restringido: requiere aceptar condiciones en la plataforma antes de la descarga.

El modelo hereda la arquitectura y las capacidades linguisticas de `multilingual-e5-small`, un encoder basado en transformer de tipo BERT small orientado a embeddings multilingues, al que se anade un adaptador LoRA para la tarea de clasificacion. Esta pensado para decidir a que rama, modelo o tratamiento debe dirigirse una consulta de texto en entornos multilingues, con soporte declarado de ingles y frances.

Su relevancia radica en el despliegue ligero: al combinar un encoder pequeno, un adaptador LoRA y exportacion a ONNX, puede ejecutarse en CPU con latencia baja y sin GPU dedicada, lo que encaja en pipelines de enrutado de peticiones o clasificacion previa en sistemas de atencion al cliente y agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base: `intfloat/multilingual-e5-small`) con adaptador LoRA |
| Parametros totales | No disponible con precision; el base `multilingual-e5-small` ronda los 118 millones de parametros, mas el adaptador LoRA (tamano del repo: 1.0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible formalmente; el repo distribuye pesos en ONNX, lo que permite cuantizacion posterior (int8, fp16) |
| Idiomas soportados | Ingles (en) y frances (fr) declarados |
| Licencia | No disponible |
| Formato de pesos | ONNX (libreria `onnxruntime`) |

## Arquitectura y entrenamiento

El modelo parte de `intfloat/multilingual-e5-small`, un encoder transformer de tipo BERT small entrenado por intfloat para generar embeddings de frases multilingues. Sobre ese backbone se aplica un adaptador LoRA (Low-Rank Adaptation) que ajusta la representacion para la tarea de clasificacion de texto/enrutado, sin reentrenar el modelo completo. El adaptador se distribuye fusionado o exportado en formato ONNX para inferencia con `onnxruntime`, lo que permite ejecutar el modelo en CPU y simplifica el despliegue en produccion.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, si se emplearon tecnicas de alineacion como RLHF o DPO (poco habituales en un encoder de clasificacion), ni los hiperparametros del adaptador LoRA (rango, alpha, capas objetivo). La etiqueta `routing` sugiere que la tarea de clasificacion se orienta a decidir rutas o categorias para cada entrada.

## Capacidades

- Clasificacion de texto: tarea principal declarada (`text-classification`), apta para asignar categorias o rutas a cada entrada.
- Enrutado multilingue: la combinacion de etiquetas `multilingual` y `routing` apunta a decidir a que rama o modelo debe dirigirse una consulta.
- Soporte bilingue de ingles y frances.
- Inferencia con `onnxruntime`, apta para CPU y entornos sin GPU.
- Adaptacion ligera via LoRA sobre un encoder ya preentrenado, con bajo coste de almacenamiento adicional.
- No se declaran capacidades de generacion de texto, tool calling, agentes, vision ni audio; se trata de un modelo encoder de clasificacion, no de un modelo generativo.

## Casos de uso

- Enrutado de consultas en un sistema multi-modelo: el clasificador asigna cada peticion a la rama o modelo especializado correspondiente (por ejemplo, factual frente a creativo) en funcion de la etiqueta predicha.
- Deteccion de idioma y clasificacion conjunta: en un servicio de atencion al cliente en ingles y frances, el modelo distingue el idioma y la intencion en una sola pasada para dirigir la peticion al equipo o flujo adecuado.
- Triaje de tickets de soporte: clasificar tickets entrantes por categoria y prioridad antes de encolarlos, con inferencia en CPU que permite escalar horizontalmente sin GPUs.
- Filtrado previo en pipelines de RAG: decidir si una consulta debe responderse con recuperacion documental, con un modelo generativo o con una respuesta fija, reduciendo el coste de invocar el modelo grande en consultas triviales.
- Moderacion preliminar de contenido: preclasificar comentarios o mensajes en categorias (spam, ofensivo, valido) en un servidor de bajo coste con ONNX.
- Clasificacion en el borde (edge): al distribuirse en ONNX y estar basado en un encoder pequeno, es adecuado para entornos con recursos limitados, como funciones serverless o dispositivos sin GPU.
- Segmentacion de datasets multilingues: etiquetar automaticamente corpus en ingles y frances por tematica o tipo de consulta para tareas posteriores de analisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se requiere GPU para inferencia; el modelo base `multilingual-e5-small` (~118 M de parametros) en fp32 ocupa menos de 0,5 GB de memoria, y en ONNX cuantizado a int8 puede reducirse a aproximadamente 120-150 MB.
- GPU recomendadas: no son necesarias; el despliegue esta optimizado para CPU mediante `onnxruntime`. Si se usa GPU, cualquier tarjeta con soporte CUDA (RTX 2060 o superior) es mas que suficiente.
- Cabe en GPU de consumo: si, en cualquier GPU moderna, e incluso en CPU de portatil; el cuello de botella sera el rendimiento de CPU, no la memoria.
- Opciones de despliegue: `onnxruntime` (formato nativo del repo), y de forma indirecta `Transformers` con el adaptador LoRA sobre el modelo base, o `vLLM`/`TGI` no aplican al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada; en un encoder de este tamano en CPU se espera una latencia por peticion de decenas de milisegundos, pero no hay mediciones publicadas que lo confirmen.

## Comparativa con modelos similares

La informacion sobre benchmarks y metricas del modelo es inexistente, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Tipo | Parametros | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ihebaker10/multilingual-router` | Encoder + LoRA, clasificacion | Base ~118 M + LoRA | en, fr | No disponible | Hugging Face (gated) |
| `intfloat/multilingual-e5-small` | Encoder de embeddings | ~118 M | Multilingue | MIT (segun el modelo base publicado por intfloat) | Hugging Face |
| `intfloat/multilingual-e5-base` | Encoder de embeddings | ~278 M | Multilingue | MIT (segun intfloat) | Hugging Face |
| `distilbert-base-multilingual-cased` | Encoder de clasificacion | ~135 M | Multilingue (104 idiomas) | Apache 2.0 | Hugging Face / Transformers |

El modelo de `ihebaker10` anade al backbone `multilingual-e5-small` un adaptador LoRA para enrutado y la exportacion ONNX, pero no publica metricas que permitan afirmar que mejora a los modelos base o a clasificadores multilingues similares.

## Limitaciones y advertencias

- Acceso restringido (gated): la descarga exige aceptar condiciones en Hugging Face, lo que impide su uso directo en pipelines automatizados sin gestion de acceso.
- Licencia no especificada: no se conoce si permite uso comercial, por lo que no debe destinarse a produccion sin aclarar la licencia con el autor.
- Covertura linguistica reducida: solo se declaran ingles y frances, pese a que el modelo base es multilingue; no hay garantia de comportamiento en otros idiomas.
- Repositorio con cero descargas y cero likes: no hay evidencia externa de validacion ni de uso en produccion.
- Modelo encoder de clasificacion: no genera texto, no admite tool calling ni comportamiento de agente.
- Riesgo de sesgo y de sobreajuste al dataset de entrenamiento no documentado: la composicion del dataset no se publica.
- Sin benchmarks publicados: no es posible verificar el rendimiento frente a alternativas ni estimar la precision en tareas concretas.
- No se documentan la longitud maxima de secuencia ni el tokenizador, datos criticos para integrar el modelo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ihebaker10/multilingual-router
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
