# alphaedge-ai/multilingual-e5-small-tat-16384

## Resumen

multilingual-e5-small-tat-16384 es un modelo de embeddings de frases (sentence-transformers) derivado de intfloat/multilingual-e5-small mediante la tecnica de trimming de vocabulario, especializado en el idioma tatar (codigo ISO `tt`). Lo publica el usuario alphaedge-ai y reduce el vocabulario original de 250.037 tokens a solo 16.384, lo que se traduce en una reduccion del 93,44% en vocabulario y del 76,26% en parametros totales: de 117.653.760 a 27.931.008 parametros.

El modelo mantiene la arquitectura BERT del E5 original y se distribuye en formato safetensors bajo licencia MIT, con un tamano de repositorio de aproximadamente 0,1 GB. Su proposito es generar embeddings densos para busqueda semantica, similitud de frases y recuperacion de informacion (RAG) en tatar, con una huella de memoria mucho menor que el modelo base.

Es relevante para desarrolladores que necesitan desplegar recuperacion semantica en entornos con recursos limitados o para una unica lengua de bajos recursos: el recorte de vocabulario permite inferencia mas rapida y menor uso de memoria, a costa de perder cobertura en otros idiomas. No es un modelo generativo, sino un encoder de embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) |
| Parametros totales | 27.931.008 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con text-embeddings-inference) |
| Idiomas soportados | tatar (`tt`); el resto de idiomas del modelo base pierden cobertura por el recorte de vocabulario |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Vocabulario | 16.384 tokens (original: 250.037) |
| Dimension de embedding | no disponible |
| Modelo base | intfloat/multilingual-e5-small |

## Arquitectura y entrenamiento

El modelo es un encoder BERT heredado de multilingual-e5-small. La intervencion principal no es un reentrenamiento completo, sino un trimming del vocabulario: se seleccionan los 16.384 tokens mas relevantes para el tatar a partir de un corpus de minado de 27.911 textos del dataset lbourdois/fineweb-2-trimming, y se recortan las matrices de embedding correspondientes. El resto de pesos del transformer se conserva del modelo base, por lo que la calidad semantica depende de la del E5 original.

El modelo base multilingual-e5-small se entreno con objetivos de contraste (texto-emparejado) sobre datos multilingues y se documenta en el informe tecnico arXiv:2402.05672. La model card no detalla si hubo ajuste fino adicional, RLHF/DPO ni el numero exacto de tokens de entrenamiento tras el trimming; estos datos no estan disponibles. La innovacion destacable es puramente de eficiencia: reduccion drastica de parametros y memoria manteniendo el comportamiento del modelo base para la lengua objetivo.

## Capacidades

- Generacion de embeddings densos de frases y documentos para similitud semantica.
- Recuperacion de informacion (retrieval) y ranking de pasajes en tatar.
- Soporte de los metodos `encode_query` y `encode_document` de sentence-transformers, con calculo de similitud integrado.
- Compatible con text-embeddings-inference y endpoints del Hub.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- Capacidades multilingues muy limitadas: el recorte de vocabulario elimina tokens de otras lenguas, por lo que solo se recomienda su uso en tatar.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Busqueda semantica en tatar: indexar un corpus de documentos en tatar y recuperar los pasajes mas relevantes para una consulta, usando los embeddings de query y documento del modelo.
- RAG (generacion aumentada por recuperacion) para asistentes en tatar: el modelo actua como recuperador ligero que alimenta a un LLM generativo con contexto relevante, con bajo coste de memoria.
- Deduplicacion y agrupamiento de textos: calcular similitudes entre frases para detectar duplicados o agrupar noticias y comentarios en tatar.
- Clasificacion y filtrado por similitud: comparar embeddings de un texto con prototipos de categoria para etiquetado zero-shot o filtrado de contenido.
- Despliegue en entornos con recursos limitados: al ocupar unos 0,1 GB y 27,9 M de parametros, cabe en CPU y en GPUs de consumo, lo que facilita servir recuperacion en edge o contenedores pequenos.
- Moderacion y busqueda interna en plataformas en tatar: comparar mensajes de usuario con listas de referencia para detectar contenido similar sin depender de coincidencia exacta de palabras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de tamano (reduccion de vocabulario del 93,44% y de parametros del 76,26%) y afirma que el rendimiento deberia ser similar al modelo base en tatar, sin cifras de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (27,9 M de parametros); en la practica cabe holgadamente en cualquier GPU y en CPU.
- GPU recomendadas: cualquier GPU moderna; para lotes grandes, A100, H100 o L4; para uso ligero, RTX 4090, RTX 3060 o incluso iGPU.
- Cabe en GPU de consumo: si, en todas las gamas actuales, y funciona en CPU sin problemas.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (compatible con endpoints del Hub), ONNX Runtime y contenedores ligeros.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el recorte de vocabulario reduce el coste de la capa de embedding respecto al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| multilingual-e5-small-tat-16384 | 27,9 M | 16.384 | tatar | MIT | no disponible |
| intfloat/multilingual-e5-small (base) | 117,7 M | 250.037 | multilingue (incluye tatar) | MIT | no disponible |
| Otros modelos E5 recortados por idioma | variable | variable | un idioma | MIT | no disponible |

Frente al modelo base, la version recortada ofrece una reduccion del 76,26% en parametros y del 93,44% en vocabulario, a cambio de perder cobertura multilingue. No se dispone de datos de rendimiento comparado en benchmarks para esta variante.

## Limitaciones y advertencias

- Solo esta optimizado para tatar: los tokens de otras lenguas se han eliminado del vocabulario, por lo que el rendimiento en otros idiomas puede degradarse gravemente.
- Riesgo de sesgo heredado del corpus de minado (fineweb-2) y del modelo base; no se documenta una evaluacion de sesgos.
- No es un modelo generativo: no produce texto ni razona; solo genera embeddings.
- Riesgo de alucinacion no aplica directamente, pero la recuperacion puede devolver pasajes irrelevantes si el dominio difiere del corpus de entrenamiento.
- La model card no documenta la longitud de contexto maxima ni la dimension de embedding; conviene verificarlas antes de integrarlo en produccion.
- El recorte de vocabulario puede afectar a palabras en tatar con morfologia rica o variantes dialectales que no aparecian en el corpus de minado.
- Licencia MIT: permite uso comercial, pero se recomienda conservar la atribucion al modelo base y a la tecnica de trimming.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/multilingual-e5-small-tat-16384
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Multilingual E5: https://arxiv.org/abs/2402.05672
