# alphaedge-ai/mt5-base-kat-32768

## Resumen

`mt5-base-kat-32768` es una version "trimmed" (podada) de `google/mt5-base`, publicada por el usuario `alphaedge-ai` y optimizada para el idioma georgiano (codigo `ka`). El modelo reduce el vocabulario original de mT5 de 250.112 a 32.768 tokens, lo que se traduce en una reduccion del 86,90% en el tamano del vocabulario y del 57,32% en el numero total de parametros: pasa de 582.401.280 a 248.560.896 parametros. El objetivo es disminuir la huella de memoria y el coste de inferencia manteniendo un rendimiento similar al modelo original en georgiano.

La arquitectura subyacente es la de mT5, un transformer encoder-decoder de tipo text-to-text preentrenado de forma masivamente multilingue. La poda se realizo mediante la tecnica de trimming documentada por Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del georgiano. Se conservan los 256 tokens de byte fallback y los 100 tokens sentinela `<extra_id_N>` del vocabulario original.

Es relevante porque demuestra una via practica de especializacion linguistica de modelos multilingues: en lugar de entrenar desde cero un modelo para un idioma de bajos recursos como el georgiano, se recorta el vocabulario de un modelo multilingue existente para reducir drasticamente el coste computacional. La contrapartida es que el modelo pierde capacidad para otros idiomas distintos del georgiano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base es cuantizable) |
| Idiomas soportados | Georgiano (`ka`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 de `google/mt5-base`: un transformer encoder-decoder con mecanismo de atencion estandar, preentrenado originalmente con el objetivo de denoising span-corruption sobre un corpus masivamente multilingue (mC4). El modelo base fue presentado en el paper "mT5: A massively multilingual pre-trained text-to-text transformer" (Xue et al., 2021, arXiv:2010.11934).

La innovacion de esta variante es la reduccion de vocabulario mediante trimming. El proceso selecciona los 32.768 tokens mas relevantes para el georgiano a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, eliminando el resto del vocabulario original. Se preservan los 256 tokens de byte fallback y los 100 tokens sentinela `<extra_id_N>`. No se indica en la informacion disponible si hubo un reentrenamiento posterior a la poda ni si se aplico RLHF o DPO; el modelo card describe el resultado como una version podada que "deberia comportarse de forma similar al original" en georgiano.

## Capacidades

- Generacion de texto en georgiano en tareas text-to-text (traduccion, resumen, parafraseo, respuesta a preguntas).
- Relleno de mascaras (`fill-mask`), tarea declarada en el pipeline del modelo.
- Modelo encoder-decoder, adecuado para tareas de transformacion secuencia a secuencia.
- Soporte de los tokens sentinela `<extra_id_N>` para tareas de denoising y span-corruption.
- Capacidad multilingue limitada al georgiano; el propio model card advierte de que puede no funcionar bien en otros idiomas porque se eliminaron tokens no usados en el idioma seleccionado.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion georgiano a otros idiomas y viceversa: el modelo puede usarse como componente encoder-decoder para traduccion automatica en un par con georgiano, aprovechando su vocabulario especializado y su menor huella de memoria frente al mT5 completo.
- Relleno de texto y correccion en georgiano: la tarea `fill-mask` declarada permite completar palabras o frases en aplicaciones de edicion y asistencia de escritura en georgiano.
- Resumen de documentos en georgiano: al ser un encoder-decoder text-to-text, puede ajustarse con fine-tuning para resumir noticias o documentos administrativos en georgiano con un coste de inferencia reducido.
- Clasificacion y etiquetado de texto georgiano: el encoder puede usarse como extractor de representaciones para tareas de clasificacion, analisis de sentimiento o deteccion de spam en georgiano.
- Respuesta a preguntas extractiva o generativa en georgiano: el modelo puede ajustarse para QA sobre corpus en georgiano, aprovechando que su vocabulario cubre los tokens frecuentes del idioma.
- Despliegue en entornos con recursos limitados: con 248 millones de parametros y un vocabulario de 32.768 tokens, es viable ejecutarlo en GPU de consumo o incluso en CPU para tareas por lotes de procesamiento de texto en georgiano.
- Generacion aumentada por recuperacion (RAG) en georgiano: puede usarse como generador en pipelines RAG para dominios en georgiano donde el mT5 completo resultaria demasiado costoso en memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos (248,5 M de parametros x 4 bytes), mas overhead de activaciones y tokenizer.
- VRAM estimada en fp16/bf16: aproximadamente 0,5 GB para los pesos.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,25 GB; en 4 bits, alrededor de 0,13 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores, y tambien en GPUs de datacenter (A100, H100) con un uso de memoria minimo.
- Cabe en GPU de consumo y en CPU para inferencia por lotes.
- Opciones de despliegue: `transformers` (libreria declarada), y por compatibilidad con safetensors y arquitectura mT5, deberia poder convertirse a GGUF para llama.cpp u Ollama, aunque no se documenta en la informacion disponible. Tambien es compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/mt5-base-kat-32768` | 248.560.896 | 32.768 | Georgiano (`ka`) | Apache 2.0 | Hugging Face |
| `google/mt5-base` | 582.401.280 | 250.112 | Multilingue (101 idiomas) | Apache 2.0 | Hugging Face |
| `google/mt5-small` | no disponible en la informacion | no disponible | Multilingue | Apache 2.0 | Hugging Face |

Frente a `google/mt5-base`, esta variante reduce parametros un 57,32% y vocabulario un 86,90%, a cambio de perder cobertura multilingue y quedar especializada en georgiano. Frente a `google/mt5-small`, no se dispone de datos comparativos de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en georgiano; el model card advierte explicitamente de que puede no funcionar bien en otros idiomas porque se eliminaron tokens no usados en el idioma seleccionado.
- Al ser una version podada sin reentrenamiento documentado, el rendimiento en georgiano puede degradarse respecto al mT5-base original en tareas que requieran tokens eliminados.
- Riesgo de alucinacion inherente a los modelos generativos de este tipo; no se documentan evaluaciones de fidelidad.
- No se dispone de datos sobre sesgos conocidos ni sobre evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base `google/mt5-base` y del dataset `lbourdois/fineweb-2-trimming`.
- El modelo tiene solo 7 descargas y 0 likes en el momento de la consulta, por lo que su validacion en produccion es limitada.
- No se documenta la longitud de contexto soportada; mT5-base tiene una longitud de secuencia tipica de 512 tokens en preentrenamiento, pero no se confirma en la informacion disponible.
- El pipeline declarado es `fill-mask`, aunque la arquitectura es encoder-decoder text-to-text; conviene verificar la tarea concreta antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-kat-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
