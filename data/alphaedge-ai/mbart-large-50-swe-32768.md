# alphaedge-ai/mbart-large-50-swe-32768

## Resumen

`mbart-large-50-swe-32768` es una version recortada (trimmed) de `facebook/mbart-large-50`, publicada por el usuario alphaedge-ai, optimizada para sueco mediante reduccion del vocabulario del tokenizer. El proceso elimina los tokens poco frecuentes en sueco y conserva los 52 codigos de idioma originales de mBART-50 junto con el token de mascara, reduciendo el vocabulario de 250.054 a 32.768 tokens (un 86,90% menos) y el numero de parametros de 611.129.542 a 388.411.392 (un 36,44% menos).

El modelo mantiene la arquitectura seq2seq de mBART-50 (transformer encoder-decoder con atencion completa) y el formato de tokenizer original (`[lang_code] X [eos]`), por lo que es intercambiable con el modelo base en pipelines de generacion texto-a-texto. Su interes practico es que reduce el peso en disco (1,6 GB en el repositorio) y la huella de memoria del embedding, lo que facilita el despliegue en entornos con recursos limitados para tareas en sueco como traduccion, resumen o parafraseo.

La ficha se basa exclusivamente en los metadatos del Hub y la model card; no hay informacion sobre datos de entrenamiento adicionales, benchmarks ni evaluaciones de calidad tras el recorte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq, familia mBART-50) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el recorte de vocabulario no es cuantizacion numerica) |
| Idiomas soportados | sueco (sv) como idioma objetivo; se conservan los 52 codigos de idioma de mBART-50 en el tokenizer |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `facebook/mbart-large-50`: un transformer encoder-decoder de tipo seq2seq preentrenado de forma multilingue con denoising (mBART) y posteriormente ajustado para traduccion multilingue en 50 idiomas. No se ha realizado un reentrenamiento completo tras el recorte; la model card indica que el modelo recortado "deberia comportarse de forma similar al original" con 32.768 tokens de vocabulario.

El proceso de trimming se aplico sobre un corpus de mineria de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. Se eliminaron los tokens del vocabulario original poco frecuentes en sueco y se reindexaron los embeddings de entrada y la capa de salida del decoder, conservando los 52 codigos de idioma (`ar_AR` ... `sl_SI`) y el token `<mask>`. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto condicionada a un idioma mediante el prefijo `[lang_code]` y cierre con `[eos]`.
- Traduccion entre el sueco y los demas idiomas cubiertos por los codigos de mBART-50, aunque el rendimiento fuera del sueco puede degradarse por la eliminacion de tokens.
- Tareas seq2seq genericas: resumen, parafraseo, reescritura y respuesta a instrucciones simples en formato texto-a-texto.
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No se documenta soporte multimodal (vision o audio).
- Capacidad multilingue nominal por la conservacion de los codigos de idioma, pero optimizada para sueco.

## Casos de uso

- Traduccion sueco-espanol y espanol-sueco en pipelines de localizacion: el modelo conserva los codigos de idioma de mBART-50 y puede invocarse con el prefijo correspondiente; su tamano reducido (388 M de parametros) permite ejecutarlo en CPU o en GPUs de gama media.
- Resumen de articulos y noticias en sueco: al estar recortado el vocabulario a los tokens frecuentes en sueco, la generacion de resumenes sobre texto sueco es el escenario donde el recorte tiene menor impacto esperado.
- Normalizacion y reescritura de texto para sistemas de atencion al cliente en sueco: el modelo puede reformular respuestas o generar variantes de plantillas con un coste de memoria inferior al del mBART-50 completo.
- Generacion de titulares y meta-descripciones en sueco para CMS: la ventana seq2seq permite pasar un cuerpo de texto y obtener una salida condensada; la licencia MIT facilita su integracion en productos comerciales.
- Filtrado y clasificacion indirecta mediante generacion de etiquetas: en ausencia de una cabeza de clasificacion, se puede usar el modelo para generar etiquetas textuales a partir de descripciones en sueco.
- Prototipado academico de investigacion en PLN sueco: el modelo sirve como baseline ligero para experimentos de traduccion o generacion en entornos con una sola GPU consumer.
- Despliegue en dispositivos con memoria limitada: el repositorio de 1,6 GB y los 388 M de parametros permiten servir el modelo con `transformers` en entornos donde el mBART-50 original (611 M de parametros) no cabe con holgura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta estadisticas de tamano (vocabulario y parametros) y no incluye evaluaciones de BLEU, MMLU, HumanEval ni metricas equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,6 GB solo para pesos, mas activaciones y cache de atencion; en fp16/bf16 se reduce a unos 0,8 GB de pesos.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente en fp16; modelos como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sin problemas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con al menos 4 GB de VRAM; tambien es viable en CPU con `transformers`.
- Opciones de despliegue: `transformers` (libreria declarada en el Hub), servidores de inferencia compatibles con `endpoints_compatible`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-swe-32768 | 388.411.392 | 32.768 | no disponible | MIT | Hugging Face (24 descargas) |
| facebook/mbart-large-50 | 611.129.542 | 250.054 | no disponible | MIT | Hugging Face |
| mbart-large-50-many-to-many-mmt | no disponible en esta ficha | no disponible | no disponible | MIT | Hugging Face |

La comparativa directa es con el modelo base `facebook/mbart-large-50`: el recortado reduce parametros un 36,44% y vocabulario un 86,90%, a cambio de una probable perdida de calidad fuera del sueco. No se dispone de datos de rendimiento para comparar objetivos.

## Limitaciones y advertencias

- Al eliminar tokens poco frecuentes en sueco, el rendimiento en otros idiomas puede degradarse de forma significativa; la propia model card advierte de que "puede no funcionar bien para otros idiomas".
- Riesgo de alucinacion inherente a los modelos seq2seq generativos; no hay evaluacion publicada que lo cuantifique.
- No se documenta la longitud de contexto efectiva tras el recorte; el modelo base mBART-50 usa posiciones absolutas de 1024 tokens, pero este dato no aparece en la informacion proporcionada para esta variante.
- La licencia MIT permite uso comercial, pero el modelo base y el proceso de trimming deben verificarse por separado si se redistribuye.
- El modelo tiene 24 descargas y 0 likes en el Hub, lo que sugiere ausencia de validacion comunitaria; conviene evaluar su calidad en el caso de uso concreto antes de llevarlo a produccion.
- No se documentan sesgos especificos; al derivar de mBART-50, hereda los sesgos del corpus multilingue original.
- El proceso de trimming se basa en 200.000 textos de fineweb-2, por lo que el vocabulario puede estar sesgado hacia el dominio de ese corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-swe-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mBART: https://arxiv.org/abs/2008.00401
