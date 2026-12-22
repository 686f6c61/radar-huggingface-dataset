# ltg/norbert4-xlarge-doc-score

## Resumen

`ltg/norbert4-xlarge-doc-score` es un modelo de clasificacion de calidad documental en noruego, desarrollado por el Language Technology Group (LTG) y afinado a partir de `ltg/norbert4-xlarge`. No es un modelo generativo: es un encoder bidireccional de 987 millones de parametros que, en una sola pasada, asigna a un documento una puntuacion global de utilidad para preentrenamiento (escala 0,0-5,0), cuatro subpuntuaciones diagnosticas y diez probabilidades de defectos independientes.

Su relevancia practica esta en la curación de corpus: se uso para construir el dataset `ltg/norwegian-hq-corpus`, filtrando documentos de baja calidad, spam, corrupcion de codificacion, traduccion automatica deficiente o contenido no apto. El modelo esta especializado en bokmal, nynorsk y riksmal, distingue danes y sueco modernos como `wrong_language` y soporta documentos de hasta 10.240 tokens mediante una estrategia de ventana `head_mid_tail`. Se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (familia GPT-BERT / NorBERT4) con cabeza de regresion ordinal y cabezas de defectos |
| Parametros totales | 987.459.843 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 10.240 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo se documenta en bfloat16/float32) |
| Idiomas soportados | noruego bokmal (`nb`), nynorsk (`nn`), noruego generico (`no`); detecta y penaliza danes y sueco modernos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 3,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de `ltg/norbert4-xlarge`, un encoder bidireccional de tipo GPT-BERT con 987 millones de parametros. Sobre ese backbone se anaden cabezas de prediccion para una tarea de regresion ordinal (la puntuacion global 0-5 con probabilidades calibradas por clase) mas cuatro subpuntuaciones continuas (`substance`, `reasoning_structure`, `language_quality`, `cleanliness`) y diez cabezas binarias independientes de defectos (`spam_injection`, `snippet_aggregator`, `wrong_language`, `mt_severe`, `encoding_corruption`, `listing_or_template`, `paywall_or_truncated`, `commercial_pitch`, `seo_filler`, `nsfw_or_toxic`).

El entrenamiento se realizo por destilacion desde 200.000 documentos diversos anotados por DeepSeek-V4-Flash bajo una rubrica especifica de utilidad para preentrenamiento en noruego. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO (en un clasificador supervisado no seria lo habitual). Como innovaciones tecnicas destacables: soporte de ventana `head_mid_tail` (50% inicio + 25% medio + 25% final con separadores) para documentos largos, uso automatico de FlashAttention-2 sin padding en GPUs CUDA SM >= 8.0 con fallback a SDPA o atencion eager, y un metodo `prepare_for_inference()` que pliega pesos de LayerNorm/escala para acelerar la inferencia en PyTorch puro. Requiere `trust_remote_code=True` por el codigo personalizado en `modeling_gptbert.py`.

## Capacidades

- Puntuacion global de utilidad documental en escala continua 0,0-5,0 con probabilidades ordinales calibradas para los niveles 0 a 5.
- Cuatro subpuntuaciones diagnosticas (0,0-5,0): sustancia, estructura de razonamiento, calidad linguistica y limpieza.
- Diez banderas de defectos como probabilidades independientes (0,0-1,0), incluida deteccion de idioma incorrecto (danes/sueco moderno frente a noruego).
- Procesamiento de documentos largos hasta 10.240 tokens con truncacion inteligente `head_mid_tail`.
- Paridad de puntuacion entre bokmal (incluidas formas radicales), nynorsk y riksmal conservador.
- Inferencia bidireccional en una sola pasada (no generativa), con mini-batching ordenado por longitud mediante `score_texts`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un clasificador.

## Casos de uso

- Curacion de corpus de preentrenamiento: filtrar documentos web noruegos por umbral de `score` y descartar los que superen ciertos valores en `spam_injection`, `seo_filler` o `encoding_corruption` antes de incorporarlos a un dataset de entrenamiento.
- Deteccion de idioma en pipelines multilingues: usar la bandera `wrong_language` para separar danes y sueco modernos de noruego en crawls escandinavos, donde los tres idiomas se confunden con frecuencia.
- Control de calidad en ingestion de PDFs y libros: aplicar `head_mid_tail` sobre documentos de mas de 10.240 tokens para evaluar la totalidad del texto y no solo el principio, detectando truncamientos (`paywall_or_truncated`) o plantillas (`listing_or_template`).
- Filtrado de seguridad en datasets: emplear la bandera `nsfw_or_toxic` como capa ortogonal de moderacion antes de publicar corpus abiertos.
- Evaluacion de traduccion automatica: usar `mt_severe` para identificar textos traducidos automaticamente con calidad deficiente y excluirlos de mezclas de entrenamiento.
- Auditoria de calidad editorial: clasificar articulos de un archivo periodistico noruego por `substance` y `language_quality` para priorizar digitalizacion o revision humana.
- Construccion de datasets de alta calidad especificos: replicar el flujo que genero `ltg/norwegian-hq-corpus` para dominios concretos (legal, cientifico, sanitario) aplicando umbrales por subpuntuacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2 GB solo para pesos (987 M de parametros), mas activaciones; con lotes de 8 y secuencias de 10.240 tokens la memoria puede crecer de forma significativa por la atencion cuadratica.
- GPU recomendadas: A100, H100 o L40S para procesar corpus grandes con FlashAttention-2 (SM >= 8.0); RTX 4090 o RTX A6000 validas para inferencia interactiva o lotes pequenos.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16 para documentos cortos; para documentos de 10.240 tokens conviene 16 GB o mas.
- Opciones de despliegue: PyTorch con `transformers` y `trust_remote_code=True` (unica via documentada); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, y al ser un encoder con cabezas personalizadas no es trivial exportarlo a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; el modelo incluye `prepare_for_inference()` y mini-batching por longitud para reducir el coste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ltg/norbert4-xlarge-doc-score` | 987 M | 10.240 tokens | Calidad documental + defectos en noruego | Apache 2.0 | Hugging Face |
| `ltg/norbert4-xlarge` | 987 M | no disponible | Encoder base noruego | no disponible en la informacion | Hugging Face |
| Clasificadores de calidad tipo FineWeb (p. ej. `HuggingFaceFW/fineweb-edu-classifier`) | ~0,4-1,5 B | 512 tokens aprox. | Calidad educativa en ingles | no disponible en la informacion | Hugging Face |
| Modelos de deteccion de idioma (p. ej. fastText lid.176) | ~1 M | n/a | Identificacion de idioma | MIT (fastText) | Amplia |

La diferencia clave frente a clasificadores genericos de calidad es la especializacion en noruego (bokmal, nynorsk, riksmal), el contexto de 10.240 tokens y la salida multi-cabeza con subpuntuaciones y defectos especificos, en lugar de una unica etiqueta binaria o escalar.

## Limitaciones y advertencias

- Es un modelo exclusivamente de clasificacion: no genera texto, no razona de forma multi-paso y no soporta tool calling ni uso como agente.
- Las etiquetas de entrenamiento provienen de anotaciones de DeepSeek-V4-Flash: los sesgos y errores del anotador se transfieren al clasificador.
- La puntuacion esta calibrada para utilidad de preentrenamiento en noruego; no debe interpretarse como una medida general de calidad editorial o factual.
- El contexto maximo es de 10.240 tokens; documentos mas largos se truncan con `head_mid_tail`, por lo que contenido intermedio puede perderse.
- Requiere `trust_remote_code=True` para cargar el codigo personalizado (`modeling_gptbert.py`), lo que implica ejecutar codigo del repositorio y revisarlo antes de usarlo en produccion.
- No se han publicado benchmarks ni evaluaciones comparativas en la informacion disponible, por lo que el rendimiento real frente a alternativas no esta verificado de forma independiente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de anotacion pueden tener condiciones adicionales no detalladas.
- El modelo esta orientado a noruego; su uso en otros idiomas (incluido espanol) no esta soportado y probablemente produzca salidas poco fiables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ltg/norbert4-xlarge-doc-score
- Modelo base: https://huggingface.co/ltg/norbert4-xlarge
- Dataset curado con el modelo: https://huggingface.co/datasets/ltg/norwegian-hq-corpus
- Repositorio de NorBERT 3 (imagen y referencia de la familia): https://huggingface.co/ltg/norbert3-base
