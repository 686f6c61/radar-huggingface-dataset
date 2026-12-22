# alphaedge-ai/mt5-base-mri-32768

## Resumen

`alphaedge-ai/mt5-base-mri-32768` es una version podada (trimmed) de `google/mt5-base`, publicada por alphaedge-ai, especializada en maori (codigo de idioma `mi`). El modelo reduce el vocabulario original de mT5 de 250.112 a 32.768 tokens mediante la tecnica de trimming descrita en el blog de Hugging Face, conservando los 256 tokens de byte fallback y los 100 tokens sentinela `<extra_id_N>`. Como consecuencia, el numero de parametros baja de 582.401.280 a 248.560.896, una reduccion del 57,32 %, con un repo de 2,0 GB en safetensors.

La motivacion es de eficiencia: al recortar el vocabulario a los tokens realmente utiles para maori, se reduce el tamano de la matriz de embeddings y de la capa de salida, lo que disminuye el uso de memoria y el coste de inferencia manteniendo, segun el autor, un comportamiento similar al modelo original en ese idioma. El modelo se distribuye bajo licencia Apache 2.0 y es compatible con la libreria `transformers` y con endpoints.

Es relevante para desarrolladores que necesitan un modelo text-to-text de tamano medio para maori en entornos con restricciones de memoria, o como ejemplo reproducible de trimming de vocabulario multilingue. Conviene tener presente que el recorte elimina tokens poco frecuentes en maori, por lo que el rendimiento en otros idiomas del mT5 original se degrada de forma significativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5, text-to-text) |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el sufijo 32768 del nombre corresponde al tamano de vocabulario, no al contexto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posterior a cargo del usuario) |
| Idiomas soportados | maori (`mi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/mt5-base`: un transformer encoder-decoder con atencion completa, preentrenado originalmente por Google con el objetivo span-corruption de T5 sobre el corpus mC4 multilingue (paper arXiv:2010.11934). `alphaedge-ai/mt5-base-mri-32768` no es un modelo reentrenado: es una version podada del checkpoint original en la que se ha reducido la matriz de embeddings y la proyeccion de salida a 32.768 entradas, conservando el resto de pesos.

El proceso de seleccion de tokens se documento con 158.804 textos del dataset `lbourdois/fineweb-2-trimming`, orientado a maori. La reduccion de vocabulario es del 86,90 % (de 250.112 a 32.768 tokens) y la de parametros del 57,32 %. No se dispone de informacion sobre ajuste fino adicional, RLHF, DPO ni sobre una evaluacion del impacto de la poda en tareas concretas.

## Capacidades

- Generacion de texto y tareas text-to-text (traduccion, resumen, respuesta a preguntas, parafraseo) en maori, en la medida en que el modelo base las soporte.
- Rellenado de huecos (`fill-mask`) con los tokens sentinela `<extra_id_N>` conservados.
- Tokenizacion con byte fallback (256 tokens de byte) para caracteres fuera del vocabulario recortado.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- No se documenta capacidad multimodal (vision o audio).
- Capacidad multilingue limitada: el autor advierte que el modelo puede no funcionar bien en otros idiomas distintos del maori.

## Casos de uso

- Traduccion maori-ingles o maori-castellano en pipelines de `transformers`: el modelo puede usarse como sistema text-to-text con prompts del tipo "translate maori to english: ...", aprovechando que mT5 fue preentrenado de forma multilingue.
- Rellenado de texto y correccion de huecos en corpus en maori: la tarea `fill-mask` declarada permite completar tokens ausentes en frases o documentos, util en tareas de normalizacion o limpieza de datos.
- Generacion de resumenes de documentos en maori: el formato encoder-decoder permite pasar articulos o actas y obtener resumenes, con un coste de memoria muy inferior al de `mt5-base` completo.
- Preprocesado y aumento de datos para entrenar modelos especificos de maori: generar variantes parafraseadas de frases para ampliar datasets pequenos.
- Despliegue en entornos con poca memoria: al tener 248,5 M de parametros y un vocabulario de 32.768, cabe en GPU de consumo y en CPU con cuantizacion, lo que facilita servir un endpoint ligero para una unica lengua.
- Investigacion sobre trimming de vocabulario: sirve como referencia reproducible para medir el impacto de reducir el vocabulario de un modelo multilingue en un idioma concreto, comparando con `google/mt5-base`.
- Sistemas de busqueda o clasificacion que necesiten embeddings de texto en maori: el encoder puede usarse para extraer representaciones de frases, aunque no se documenta un uso especifico de recuperacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta estadisticas de tamano (vocabulario y parametros) y no incluye evaluaciones de calidad como MMLU, XNLI, Flores o similares, ni comparaciones numericas con el modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,0 GB de pesos (248,5 M de parametros x 4 bytes), mas activaciones y cache de atencion; en la practica, entre 1,5 y 2,5 GB segun longitud de secuencia y batch.
- En FP16/BF16: alrededor de 0,5 GB de pesos; uso total tipico inferior a 1,5 GB.
- En cuantizacion de 8 bits: unos 0,25 GB de pesos; en 4 bits, unos 0,13 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) es suficiente; tambien funciona en GPU de datacenter (A100, H100) sin aprovechar su capacidad, por lo que no son necesarias.
- Cabe en GPU consumer de gama baja (GTX 1660, RTX 3050) y en CPU con cuantizacion, aunque la latencia en CPU sera mayor.
- Opciones de despliegue: `transformers` (libreria declarada), servidores compatibles con endpoints de Hugging Face, y exportacion a ONNX o cuantizacion con `optimum`; no se documenta soporte nativo en llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/mt5-base-mri-32768` | 248,6 M | 32.768 | maori | Apache 2.0 | Version podada de mT5-base |
| `google/mt5-base` | 582,4 M | 250.112 | multilingue (101 idiomas) | Apache 2.0 | Modelo original, mayor huella de memoria |
| `google/mt5-small` | 300 M aprox. | 250.112 | multilingue | Apache 2.0 | Alternativa de menor tamano sin poda de vocabulario |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada; la comparativa se limita a tamano, vocabulario, cobertura idiomatica y licencia.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en maori; el rendimiento en otros idiomas distintos del maori puede degradarse de forma notable respecto a `google/mt5-base`.
- El modelo no ha sido reentrenado tras la poda: la calidad en maori se asume similar a la del original, pero no se aportan evaluaciones que lo confirmen.
- Riesgo de alucinacion propio de un modelo generativo de 248 M de parametros, sin ajuste instructivo documentado.
- No se documenta longitud de contexto soportada; el sufijo 32768 del nombre hace referencia al vocabulario, no al contexto, y no debe interpretarse como ventana de 32.768 tokens.
- Licencia Apache 2.0: permite uso comercial y modificaciones, siempre que se conserve el aviso de licencia y la atribucion correspondiente.
- El modelo tiene muy poca traccion en el Hub (15 descargas, 0 likes en el momento de la consulta), por lo que no hay validacion comunitaria ni soporte garantizado.
- Uso en produccion: al ser un modelo pequeno y especializado, conviene validar con un conjunto de evaluacion propio en maori antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-mri-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de mT5: https://arxiv.org/abs/2010.11934
