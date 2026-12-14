# alphaedge-ai/multilingual-e5-small-swe-32768

## Resumen

`alphaedge-ai/multilingual-e5-small-swe-32768` es un modelo de embeddings de frases (sentence-similarity) derivado de `intfloat/multilingual-e5-small` mediante la tecnica de *trimming* de vocabulario, especializado en sueco. El autor, alphaedge-ai, ha reducido el vocabulario original de 250.037 tokens a 32.768 (una reduccion del 86,89%) y el numero de parametros de 117.653.760 a 34.222.464 (un 70,91% menos), conservando la arquitectura BERT subyacente del modelo base.

El objetivo es ofrecer un encoder de recuperacion semantica mucho mas ligero para pipelines de busqueda y RAG en sueco, manteniendo un rendimiento cercano al modelo original en ese idioma a costa de perder cobertura en el resto. Es relevante para despliegues con restricciones de memoria o latencia, donde un modelo multilingue completo resulta sobredimensionado.

El modelo se distribuye en formato safetensors bajo licencia MIT, con un repositorio de 0,1 GB, y es compatible con `sentence-transformers` y Text Embeddings Inference (TEI), lo que facilita su integracion en endpoints de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) |
| Parametros totales | 34.222.464 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sueco (sv) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del encoder BERT de `intfloat/multilingual-e5-small`, un transformer bidireccional disenado para generar embeddings de frases. La intervencion principal es el *trimming* de vocabulario: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens realmente utilizados en sueco y se elimino el resto del vocabulario, reduciendo el embedding de tokens de 250.037 a 32.768 entradas. Esta poda afecta principalmente a la matriz de embeddings y a la capa de proyeccion final, que son las que concentran la mayor parte de los parametros en modelos pequenos.

No se documenta un reentrenamiento adicional ni fases de RLHF/DPO; el modelo es una version podada del original y conserva sus pesos en las capas no afectadas por el recorte. La model card indica que el rendimiento deberia ser similar al original en sueco, pero advierte de que puede degradarse en otros idiomas al haberse eliminado tokens poco frecuentes en la seleccion. Se mantiene la convencion de prefijos `query:` y `document:` propia de la familia E5, expuesta a traves de `encode_query` y `encode_document`.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion (retrieval).
- Busqueda semantica densa en sueco con prefijos diferenciados para consulta y documento.
- Calculo de similitud coseno entre consultas y fragmentos de texto.
- Soporte de integracion con `sentence-transformers` y Text Embeddings Inference.
- Capacidades multilingues limitadas: el vocabulario recortado esta optimizado para sueco, por lo que el rendimiento en otros idiomas no esta garantizado.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es exclusivamente un encoder de embeddings.

## Casos de uso

- Busqueda semantica en sueco: indexar un corpus de documentos suecos y recuperar los fragmentos mas relevantes para una consulta mediante similitud coseno, aprovechando el vocabulario reducido para acelerar la codificacion.
- RAG sobre documentacion interna: generar embeddings de chunks en sueco para alimentar un sistema de recuperacion aumentada, con un footprint de memoria de aproximadamente 0,1 GB que permite ejecutarlo junto al generador en la misma GPU.
- Deduplicacion y clustering de textos: agrupar articulos o tickets de soporte en sueco por similitud de embeddings para detectar duplicados o temas recurrentes.
- Clasificacion zero-shot por similitud: comparar embeddings de textos con embeddings de etiquetas descriptivas para categorizar contenido sin entrenamiento adicional.
- Filtrado de contenido en pipelines de datos: puntuar la relevancia de documentos suecos respecto a un conjunto de consultas antes de pasarlos a un modelo generativo.
- Despliegue en entornos con recursos limitados: servir el modelo en CPU o en GPUs de gama baja gracias a sus 34 millones de parametros y su compatibilidad con TEI, manteniendo latencias bajas en inferencia por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,14 GB de pesos; en fp16, unos 0,07 GB. El repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien cabe en GPUs de gama baja y en CPU.
- Cabe en cualquier GPU consumer y en la mayoria de entornos CPU; el cuello de botella sera el throughput de codificacion, no la memoria.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI), y cualquier runtime compatible con safetensors y arquitectura BERT.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/multilingual-e5-small-swe-32768 | 34.222.464 | 32.768 | sueco | MIT | no disponible |
| intfloat/multilingual-e5-small (base) | 117.653.760 | 250.037 | multilingue | MIT | no disponible |
| intfloat/multilingual-e5-base | no disponible | no disponible | multilingue | MIT | no disponible |

Frente al modelo base, la version podada reduce parametros un 70,91% y vocabulario un 86,89%, a cambio de restringir su uso practico al sueco. No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- El vocabulario recortado elimina tokens poco frecuentes en sueco; el rendimiento en otros idiomas puede degradarse de forma significativa respecto al modelo base.
- Al ser un derivado podado sin reentrenamiento documentado, puede presentar perdidas de calidad en dominios con vocabulario especializado no representado en los 200.000 textos de minado.
- No es un modelo generativo: no produce texto, razonamiento ni codigo; solo embeddings.
- Riesgo de sesgos heredados del corpus FineWeb-2 y del modelo base, no evaluado en la model card.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias de rendimiento ni de soporte.
- No se documentan la longitud maxima de contexto ni los tipos de cuantizacion soportados; conviene verificar la configuracion del tokenizer antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/multilingual-e5-small-swe-32768
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Multilingual E5: https://arxiv.org/abs/2402.05672
