# alphaedge-ai/mbart-large-50-kaz-32768

## Resumen

`alphaedge-ai/mbart-large-50-kaz-32768` es una variante podada (*trimmed*) de `facebook/mbart-large-50`, el modelo de traduccion automatica multilingue de Facebook AI presentado en el paper "Multilingual Translation with Extensible Multilingual Pretraining and Finetuning" (arXiv:2008.00401). El autor, `alphaedge-ai`, ha aplicado la tecnica de trimming descrita por Loick Bourdois en el blog de Hugging Face para reducir el vocabulario original de 250.054 tokens a 32.768 tokens, manteniendo los 52 codigos de idioma de mBART-50 y el token `<mask>`.

El resultado es un modelo un 86,90% mas pequeno en vocabulario y un 36,44% mas pequeno en parametros totales: pasa de 611.129.542 a 388.411.392 parametros. La poda se ha orientado al kazajo (`kk`), por lo que el modelo esta optimizado para ese idioma y puede degradarse en el resto de lenguas cuyo vocabulario especifico se ha eliminado.

Es relevante porque demuestra una via practica de reducir la huella de memoria de un modelo seq2seq multilingue grande sin reentrenar desde cero, util en entornos con VRAM limitada o para despliegue de traduccion especializada en kazajo. El modelo se distribuye en formato safetensors con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART, seq2seq) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | kazajo (`kk`) como idioma objetivo; se conservan los 52 codigos de idioma de mBART-50 pero el rendimiento en otras lenguas puede degradarse |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mBART-large-50: un transformer encoder-decoder con atencion completa, preentrenado de forma multilingue con denoising y afinado para traduccion entre 50 idiomas. El modelo base `facebook/mbart-large-50` tiene 611.129.542 parametros y un vocabulario de 250.054 tokens.

La modificacion aplicada es un *trimming* de vocabulario: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes para el kazajo y se recorto la matriz de embeddings y la capa de salida a 32.768 tokens. Se conservan los 52 codigos de idioma (`ar_AR` ... `sl_SI`) y el token `<mask>`, manteniendo el formato original del tokenizer `[lang_code] X [eos]`. No se documenta reentrenamiento adicional, RLHF ni DPO; el ajuste es puramente estructural sobre los pesos del modelo base. La reduccion de parametros es de 222.718.150 (36,44%).

## Capacidades

- Traduccion automatica seq2seq, orientada al kazajo como idioma destino o origen.
- Generacion de texto condicionada a la tarea text2text (pipeline `text2text-generation`).
- Soporte del formato de tokenizer original de mBART-50 con codigos de idioma y token `<mask>`.
- Multilingue residual: los 52 codigos de idioma se conservan, aunque el vocabulario recortado puede perjudicar a lenguas distintas del kazajo.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion kazajo-espanol o kazajo-ingles en produccion: el modelo puede desplegarse como servicio de traduccion con un footprint de 388M de parametros, aproximadamente un 36% menor que mBART-large-50, lo que reduce coste de memoria en servidores de inferencia.
- Traduccion por lotes de contenido web o editorial en kazajo: al conservar el formato `[lang_code] X [eos]`, se puede integrar en pipelines existentes de mBART-50 sin cambiar el preprocesado.
- Despliegue en entornos con VRAM limitada: al necesitar menos memoria que el modelo original, es viable en GPUs de gama media o en CPU con cuantizacion, aunque esta no este documentada.
- Traduccion de documentos tecnicos o administrativos kazajo-ruso-ingles: util en contextos institucionales de Kazajistan donde se manejan varios idiomas oficiales.
- Fine-tuning especifico sobre corpus kazajo: al ser un modelo mas pequeno, el coste de ajuste fino y el almacenamiento de checkpoints se reducen, lo que facilita adaptaciones por dominio (legal, medico, financiero).
- Investigacion sobre trimming de vocabularios: sirve como caso reproducible para estudiar el impacto de la reduccion de vocabulario en tareas seq2seq multilingues.
- Generacion aumentada o preprocesado multilingue: como componente de traduccion en pipelines de recuperacion documental o normalizacion de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas estructurales (tamano de vocabulario, numero de parametros y porcentaje de reduccion), sin evaluaciones BLEU, chrF, MMLU ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,55 GB solo para pesos (388M x 4 bytes), mas overhead de activaciones y KV cache; en fp16/bf16 alrededor de 0,78 GB.
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM libre es suficiente en fp16, incluidas RTX 3050, RTX 3060, RTX 4060 y superiores; tambien cabe en A100, H100 o T4 sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con al menos 2 GB de VRAM en fp16.
- Opciones de despliegue: `transformers` (libreria indicada en los tags), servidores compatibles con `endpoints_compatible`; no se documenta soporte explicito de vLLM, llama.cpp, Ollama ni TGI, aunque al ser un modelo transformers estandar podria servirse con TGI o vLLM si se convierte a los formatos soportados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/mbart-large-50-kaz-32768` | 388M | 32.768 | kazajo (objetivo), 52 codigos conservados | MIT | Trimmed para kazajo |
| `facebook/mbart-large-50` | 611M | 250.054 | 50 idiomas | MIT | Modelo base original |
| `facebook/mbart-large-50-many-to-many-mmt` | ~611M | 250.054 | 50 idiomas | MIT | Variante afinada para traduccion many-to-many |
| `Helsinki-NLP/opus-mt-kk-en` | no disponible | no disponible | kazajo-ingles | no disponible | Modelo Marian especifico de par de idiomas |

El modelo trimmed reduce un 36,44% los parametros respecto a mBART-large-50 manteniendo la arquitectura y los codigos de idioma, a cambio de perder cobertura de vocabulario en lenguas distintas del kazajo.

## Limitaciones y advertencias

- El vocabulario recortado elimina tokens poco frecuentes en kazajo, por lo que el rendimiento en otros idiomas puede degradarse significativamente respecto al modelo base.
- Riesgo de alucinacion en traduccion: como todo modelo generativo seq2seq, puede producir traducciones fluidas pero incorrectas, especialmente en dominios especializados.
- No hay benchmarks publicados que validen la calidad de traduccion tras el trimming; se asume un rendimiento similar al original solo para kazajo, sin evidencia empirica en la ficha.
- La longitud de contexto no esta documentada en la informacion disponible; mBART-large-50 suele operar con secuencias de hasta 1024 tokens, pero este dato no se confirma para la variante trimmed.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base y los datos de minado (`lbourdois/fineweb-2-trimming`) pueden tener sus propias condiciones que conviene revisar.
- El modelo tiene muy poca traccion en el Hub (23 descargas, 0 likes) y fue creado en 2026, por lo que no hay validacion comunitaria ni reportes de produccion.
- No se documenta cuantizacion ni formatos GGUF, lo que limita el despliegue en herramientas como llama.cpp u Ollama sin conversion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-kaz-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401
