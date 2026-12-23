# modularStarEncoder/ModularStarEncoder-finetuned-18

## Resumen

ModularStarEncoder-finetuned-18 es un modelo de codificador (encoder) de tipo transformer orientado a la extraccion de caracteristicas (*feature extraction*) y a la recuperacion de informacion (*retrieval*) texto-codigo y codigo-codigo. Lo desarrolla el usuario `modularStarEncoder` y se distribuye en Hugging Face bajo licencia `bigcode-openrail-m`. Se trata de un recorte especifico del checkpoint completo `ModularStarEncoder-finetuned` de 36 capas: conserva solo las 18 primeras capas y la cabeza de proyeccion 2, omitiendo la LayerNorm final del backbone para reproducir el estado intermedio correspondiente.

El modelo genera, para cada entrada, un unico vector de embedding de 1.024 dimensiones. Su relevancia practica radica en que permite desplegar una version sustancialmente mas ligera (552.965.121 parametros frente a 1.061.894.145 del checkpoint completo) manteniendo los embeddings de la salida intermedia de la capa 18, lo que reduce los requisitos de memoria y latencia en sistemas de busqueda semantica sobre codigo. La arquitectura es un transformer con anchura oculta de 1.024 y anchura intermedia de 12.288, con una longitud de contexto de 2.048 tokens.

El modelo se ha afinado sobre el dataset `modularStarEncoder/SynthCoNL-neardedup` y esta pensado para ser usado con `trust_remote_code=True` en `transformers`, ya que incluye codigo personalizado (`custom_code`) para la proyeccion, el pooling y la normalizacion de los embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (18 bloques) con cabeza de proyeccion y pooling |
| Parametros totales | 552.965.121 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el repo ocupa 2,2 GB) |
| Idiomas soportados | No disponible |
| Licencia | bigcode-openrail-m |
| Formato de pesos | safetensors (libreria transformers) |
| Dimension del embedding | 1.024 |
| Anchura oculta | 1.024 |
| Anchura intermedia | 12.288 |
| Capa de salida | Capa 18 (de un backbone de 36) |
| Tarea (pipeline) | feature-extraction |
| Modelo base | modularStarEncoder/ModularStarEncoder-finetuned |
| Dataset de ajuste | modularStarEncoder/SynthCoNL-neardedup |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 18 bloques con anchura oculta de 1.024 y anchura intermedia de 12.288, derivado del checkpoint `ModularStarEncoder-finetuned` de 36 capas. La exportacion conserva las 18 primeras capas y la cabeza de proyeccion 2, y omite la LayerNorm final del backbone para que el estado intermedio coincida con el de la capa 18 del modelo completo. El checkpoint completo expone cinco salidas (capas 4, 9, 18, 27 y 36); esta variante expone unicamente la de la capa 18.

El procesamiento de la entrada sigue un formato especifico con tokens separadores `<sep>` y un token `<cls>` final: para consultas de texto se usa `<sep>Represent this code description for retrieving supporting snippets of code:<sep>DESCRIPTION<cls>`, y para fragmentos de codigo `<sep>Represent this LANGUAGE code snippet for retrieval:<sep>CODE<cls>`, con el nombre del lenguaje en minusculas. Los estados de los tokens se proyectan antes del *mean pooling*, que se aplica desde el ultimo `<sep>` valido hasta `<cls>` inclusive; despues, cada vector agrupado se divide por el mayor entre 1 y su norma L2. El tokenizador de retrieval tiene IDs de PAD, SEP, CLS y MASK de 0, 49152, 49153 y 49154, respectivamente, y no inserta automaticamente el prompt ni el token final. El ajuste se realizo sobre el dataset `modularStarEncoder/SynthCoNL-neardedup`; no se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO.

## Capacidades

- Generacion de embeddings de 1.024 dimensiones para cada entrada, con normalizacion L2 integrada.
- Recuperacion texto-codigo: dada una descripcion en lenguaje natural, devuelve un vector comparable por similitud coseno con vectores de fragmentos de codigo.
- Recuperacion codigo-codigo: permite buscar implementaciones en un lenguaje a partir de codigo en otro lenguaje (el ejemplo de la model card recupera Python a partir de una funcion Java).
- Soporte de prompts de instruccion especificos para retrieval, con formato `<sep>...<sep>...<cls>`.
- Pooling configurable mediante `pooling_mask` bidimensional cuando el contenido incluye un `<sep>` literal o cuando se usan `inputs_embeds`.
- Acceso a los estados ocultos del backbone mediante `output_hidden_states=True` y `out.raw_hidden_states`.
- Uso con `attn_implementation="sdpa"` para atencion eficiente en PyTorch.
- No se documentan capacidades de generacion de texto, razonamiento, tool calling, agentes, vision ni audio; el pipeline declarado es exclusivamente `feature-extraction`.

## Casos de uso

- Busqueda semantica de codigo en repositorios: indexar todos los fragmentos de codigo de un repositorio con el modelo y, ante una consulta en lenguaje natural, recuperar los fragmentos mas similares por similitud coseno. El modelo es adecuado porque su salida es un vector normalizado de 1.024 dimensiones y su contexto de 2.048 tokens cubre funciones y clases tipicas.
- Asistentes de autocompletado y sugerencia de codigo: dado un fragmento parcial o una descripcion, recuperar implementaciones existentes en la base de codigo interna para ofrecerlas como sugerencias, reutilizando los vectores de los candidatos ya indexados.
- Traduccion asistida entre lenguajes de programacion: usar la recuperacion codigo-codigo para encontrar implementaciones equivalentes en otro lenguaje (por ejemplo, Java a Python) y presentarlas como referencia al desarrollador.
- Documentacion tecnica y soporte: enlazar descripciones de issues o preguntas de usuarios con los fragmentos de codigo relevantes del proyecto, gracias al formato de prompt texto-codigo incluido en la model card.
- Deduplicacion y analisis de similitud de codigo: calcular embeddings de fragmentos y detectar duplicados o implementaciones casi identicas mediante umbrales de similitud coseno.
- Sistemas RAG sobre bases de codigo: integrar el modelo como codificador en un pipeline de recuperacion aumentada, encodificando candidatos por lotes y reutilizando sus vectores para consultas posteriores, tal como recomienda la model card.
- Clasificacion o agrupamiento de fragmentos de codigo: usar los embeddings como caracteristicas de entrada para clustering de funciones por comportamiento o para clasificadores posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 552.965.121 parametros en precision completa (fp32) se necesitan aproximadamente 2,2 GB solo para pesos, mas memoria para activaciones y el lote; en fp16/bf16 el peso ronda 1,1 GB. No se proporcionan cifras oficiales de VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo cabe en GPUs de consumo con al menos 4-6 GB de VRAM en fp16, aunque no hay validacion oficial.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 6 GB o mas en fp16/bf16; no hay datos oficiales que lo confirmen.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (probado con Python 3.12, PyTorch 2.6.0 y Transformers 4.57.6), con `attn_implementation="sdpa"` y ejecucion en CUDA o CPU. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Capas | Parametros | Contexto | Salida | Licencia |
|---|---:|---:|---:|---|---|
| ModularStarEncoder-finetuned-18 | 18 | 552.965.121 | 2.048 | 1 vector (capa 18) | bigcode-openrail-m |
| ModularStarEncoder-finetuned-4 | 4 | 163.663.873 | 2.048 | 1 vector (capa 4) | bigcode-openrail-m |
| ModularStarEncoder-finetuned-9 | 9 | 302.700.033 | 2.048 | 1 vector (capa 9) | bigcode-openrail-m |
| ModularStarEncoder-finetuned-27 | 27 | 803.230.209 | 2.048 | 1 vector (capa 27) | bigcode-openrail-m |
| ModularStarEncoder-finetuned | 36 | 1.061.894.145 | 2.048 | 5 vectores (capas 4, 9, 18, 27, 36) | bigcode-openrail-m |
| ModularStarEncoder | 36 | 1.104.091.214 | 2.048 | Estados de token y logits de preentrenamiento | bigcode-openrail-m |

La comparativa se limita a la familia ModularStarEncoder, unica para la que se dispone de datos. No hay informacion sobre modelos comparables de otros autores (por ejemplo, codificadores de codigo de tamano similar) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo produce embeddings; no genera texto ni responde preguntas, por lo que no debe usarse como modelo conversacional.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python del repositorio; la model card recomienda revisar `modularStarEncoder.py` y `config.py` antes de habilitarlo.
- Los vectores de consulta y candidatos deben provenir siempre de la misma salida y revision del modelo; mezclar la capa 18 con otras salidas o revisiones invalida la comparacion.
- El tokenizador no inserta el prompt ni el `<cls>` final automaticamente; si no se construye la entrada con el formato exacto, los embeddings no seran comparables.
- Si el contenido incluye un `<sep>` literal, es obligatorio pasar un `pooling_mask` bidimensional para seleccionar el tramo correcto; tambien es obligatorio con `inputs_embeds`.
- La longitud de contexto es de 2.048 tokens, incluyendo instrucciones y separadores; fragmentos de codigo mas largos se truncan.
- No se especifican los idiomas soportados; el prompt de codigo usa el nombre del lenguaje en minusculas y esta orientado a texto en ingles ("Represent this code description...").
- No hay datos publicados de benchmarks, sesgos, tasas de alucinacion ni evaluacion multilingue.
- La licencia `bigcode-openrail-m` impone condiciones de uso (incluida la aceptacion de un acuerdo de uso y restricciones de uso aceptable) que deben revisarse antes de un despliegue comercial.
- El modelo es un recorte de un checkpoint afinado; no se documenta si la omision de la LayerNorm final introduce diferencias numericas frente a la salida intermedia del modelo completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-18
- Modelo base (36 capas, cinco salidas): https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned
- Modelo preentrenado: https://huggingface.co/modularStarEncoder/ModularStarEncoder
- Variante de 4 capas: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-4
- Variante de 9 capas: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-9
- Variante de 27 capas: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-27
- Codigo del modelo: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-18/blob/main/modularStarEncoder.py
- Configuracion: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-18/blob/main/config.py
- Dataset de ajuste: https://huggingface.co/datasets/modularStarEncoder/SynthCoNL-neardedup
- Articulo arXiv 2307.16885: https://arxiv.org/abs/2307.16885
- Articulo arXiv 2503.03008: https://arxiv.org/abs/2503.03008
- Revision de referencia para reproducibilidad: acaafac80abb2a96b9936d05962d37575a25d005
