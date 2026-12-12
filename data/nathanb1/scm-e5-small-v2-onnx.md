# nathanb1/scm-e5-small-v2-onnx

## Resumen

`nathanb1/scm-e5-small-v2-onnx` es una exportación a formato ONNX del modelo de embeddings de texto `intfloat/e5-small-v2`, publicada por el usuario nathanb1. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión del modelo original de Microsoft Research (familia E5) para que pueda consumirse a través de la herramienta SCM mediante el comando `scm encoders pull`. El modelo base E5-small-v2 se describe en el artículo "Text Embeddings by Weakly-Supervised Contrastive Pre-training" (Wang et al., 2022, arXiv:2212.03533).

El propósito del modelo es generar representaciones vectoriales densas de textos (embeddings) útiles para tareas de recuperación de información, búsqueda semántica, clustering y similitud entre frases. Al estar exportado a ONNX con opset 17, puede ejecutarse en runtimes compatibles con ONNX (ONNX Runtime, entre otros) sin necesidad de PyTorch, lo que facilita su despliegue en entornos de producción ligeros.

La relevancia de esta ficha es acotada: se trata de un artefacto de conversión con 16 descargas y sin métricas propias publicadas. Toda la información técnica sustantiva (arquitectura, entrenamiento, rendimiento) proviene del modelo base `intfloat/e5-small-v2`, no de esta exportación concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (heredada del modelo base E5-small-v2; detalles exactos no disponibles en la informacion proporcionada) |
| Parametros totales | no disponible (el modelo base se denomina "small"; no se confirma el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repositorio contiene `model.onnx` sin indicar cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17), con `tokenizer.json` y `manifest.json` |
| Tamano del repositorio | 0,1 GB |
| Modelo base | intfloat/e5-small-v2 (revision ffb93f3bd4047442299a41ebb6fa998a38507c52) |
| Libreria | scm |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base `intfloat/e5-small-v2`, un encoder transformer orientado a la generacion de embeddings de texto. El articulo de referencia (Wang et al., 2022) describe el entrenamiento de la familia E5 mediante preentrenamiento contrastivo con supervision debil (weakly-supervised contrastive pre-training) sobre pares texto-texto extraidos de la web, seguido de un ajuste fino supervisado en conjuntos de recuperacion. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO (habitualmente no aplicables a modelos de embeddings).

La innovacion de esta publicacion concreta es exclusivamente el proceso de exportacion: la conversion a ONNX (opset 17) y la adaptacion del tokenizador. Segun la model card, el vocabulario del tokenizador se mantiene sin cambios respecto al original, pero los ajustes de padding y truncation difieren. El repositorio incluye un `manifest.json` con detalles de exportacion y paridad, aunque su contenido no se detalla en la informacion disponible.

## Capacidades

- Generacion de embeddings de texto densos para similitud semantica y recuperacion.
- Busqueda semantica y recuperacion de pasajes (retrieval) mediante comparacion vectorial.
- Clustering y deduplicacion de textos por similitud coseno.
- Clasificacion de textos mediante embeddings como caracteristica de entrada.
- Ejecucion en runtime ONNX sin dependencia de PyTorch.
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingues: no confirmadas en la informacion disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Busqueda semantica en documentacion interna: indexar fragmentos de texto como embeddings y recuperar los mas cercanos a una consulta mediante similitud coseno, aprovechando el formato ONNX para desplegar en un servicio ligero.
- Deduplicacion de registros en pipelines de datos: calcular embeddings de cada registro y agrupar los que superen un umbral de similitud para eliminar duplicados.
- Clasificacion de tickets de soporte: usar los embeddings como entrada a un clasificador ligero (regresion logistica o similar) para asignar categoria o cola.
- Recomendacion de contenido: indexar articulos o productos y recuperar los mas similares al historial de un usuario.
- Filtrado previo en sistemas RAG: actuar como recuperador de primera etapa antes de un modelo generativo, reduciendo el numero de documentos que se pasan al LLM.
- Deteccion de near-duplicates en moderacion de contenido: comparar embeddings de publicaciones para identificar copias o variaciones de un mismo texto.
- Evaluacion de similitud entre pares de frases en tareas de control de calidad de traducciones o parafrasis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta exportacion no incluye metricas propias, y no se proporcionan los resultados del modelo base `intfloat/e5-small-v2` en la informacion recibida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 0,1 GB, lo que sugiere un modelo de pequeno tamano que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por el tamano del artefacto, cualquier GPU con al menos unos pocos GB de VRAM deberia ser suficiente, e incluso CPU.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repositorio, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: ONNX Runtime (formato nativo del artefacto); otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan confirmadas para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| nathanb1/scm-e5-small-v2-onnx | no disponible | no disponible | ONNX | MIT | Exportacion del modelo base; 16 descargas |
| intfloat/e5-small-v2 | no disponible | no disponible | safetensors/PyTorch (segun modelo base) | MIT | Modelo original de Microsoft Research |
| Otros modelos de embeddings de la familia E5 | no disponible | no disponible | no disponible | MIT | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es una exportacion, no un modelo entrenado: cualquier limitacion del modelo base `intfloat/e5-small-v2` se hereda integramente.
- No se han publicado benchmarks ni evaluaciones de paridad mas alla de la mencion generica en el `manifest.json`, cuyo contenido no se detalla.
- El tokenizador difiere del original en padding y truncation, lo que puede alterar el comportamiento en entradas de distinta longitud si no se replica la configuracion exacta.
- No se confirman los idiomas soportados; el uso en castellano no esta validado por la informacion disponible.
- Riesgo de alucinacion: no aplica en sentido estricto (no es un modelo generativo), pero los embeddings pueden producir similitudes espurias en dominios alejados de los datos de entrenamiento.
- Sesgos conocidos: no documentados en la informacion proporcionada; el modelo base puede reflejar sesgos de los corpus web usados en su entrenamiento.
- Licencia MIT: permite uso comercial, pero se recomienda conservar el aviso de copyright de Microsoft Corporation incluido en el repositorio.
- El modelo tiene un numero muy bajo de descargas (16) y ningun "like", por lo que no cuenta con validacion comunitaria significativa.
- Para produccion, conviene verificar la paridad numerica entre la salida ONNX y la del modelo original antes de sustituirlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nathanb1/scm-e5-small-v2-onnx
- Modelo base: https://huggingface.co/intfloat/e5-small-v2
- Articulo de referencia: https://arxiv.org/abs/2212.03533
- Repositorio de codigo E5: https://github.com/microsoft/unilm
