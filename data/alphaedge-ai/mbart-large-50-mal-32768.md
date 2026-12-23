# alphaedge-ai/mbart-large-50-mal-32768

## Resumen

mbart-large-50-mal-32768 es una version podada (trimmed) del modelo multilingue facebook/mbart-large-50, publicada por alphaedge-ai y optimizada para el idioma malayalam (codigo `ml`). El modelo reduce el vocabulario original de 250.054 tokens a 32.768, lo que recorta el numero de parametros de 611.129.542 a 388.411.392 (un 36,44% menos) y disminuye de forma proporcional la huella de memoria en inferencia.

La tecnica de trimming consiste en conservar unicamente los tokens del vocabulario relevantes para el idioma objetivo, manteniendo intactos los 52 codigos de idioma de mBART-50 y el token `<mask>` con el formato de tokenizer original (`[lang_code] X [eos]`). El resultado es un modelo de generacion texto-a-texto (seq2seq) con arquitectura transformer encoder-decoder, pensado para tareas de traduccion y generacion en malayalam con un coste computacional notablemente menor que el modelo base.

Su relevancia practica radica en que permite desplegar un modelo multilingue de calidad en entornos con recursos limitados, a cambio de sacrificar cobertura de otros idiomas. La licencia MIT facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (mBART-50 usa posiciones absolutas hasta 1024 tokens; el dato no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | malayalam (`ml`) como idioma objetivo; se conservan los 52 codigos de idioma de mBART-50 |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del vocabulario | 32.768 tokens (original: 250.054) |
| Tamano del repositorio | 3,5 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de facebook/mbart-large-50: un transformer encoder-decoder de tipo seq2seq entrenado originalmente con preentrenamiento multilingue y ajuste fino para traduccion entre 50 idiomas (paper arXiv:2008.00401). La modificacion introducida por alphaedge-ai es exclusivamente de vocabulario: mediante la tecnica de trimming se han eliminado los tokens poco frecuentes en malayalam, reduciendo el tamano del embedding y de la capa de salida.

El proceso de minado de tokens utilizo 200.000 textos del dataset lbourdois/fineweb-2-trimming. No se indica en la model card si hubo reentrenamiento adicional, ajuste fino o RLHF tras el podado; la relacion con el modelo base se declara como `quantized`/podada. No se dispone de datos sobre el numero total de tokens de entrenamiento ni de la composicion del dataset original de mBART-50 mas alla de la referencia al paper.

## Capacidades

- Generacion de texto condicionada a un codigo de idioma, en formato `[lang_code] X [eos]`.
- Traduccion automatica y tareas seq2seq (resumen, parafraseo) orientadas al malayalam.
- Conservacion de los 52 codigos de idioma de mBART-50, aunque el rendimiento en idiomas distintos del malayalam puede degradarse al haberse eliminado tokens de su vocabulario.
- Compatible con la libreria `transformers` (clase `AutoModel`/`AutoTokenizer`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion malayalam-ingles y ingles-malayalam: el modelo mantiene los codigos de idioma de mBART-50 y puede usarse como sistema de traduccion con un footprint un 36,44% menor que el modelo base, adecuado para despliegues con memoria limitada.
- Traduccion malayalam a otros idiomas del conjunto mBART-50: util en plataformas de contenido regional que necesitan versiones en varios idiomas, aceptando que la calidad en idiomas distintos del malayalam puede ser inferior a la del modelo original.
- Generacion de resumenes y parafraseo en malayalam: tareas seq2seq para las que mBART-50 esta disenado, con la ventaja de un vocabulario reducido que acelera la decodificacion.
- Procesamiento de contenido local en entornos con GPU modestas: al reducir parametros y vocabulario, el modelo cabe en GPUs de gama media y permite servir peticiones de traduccion en produccion con menor coste de VRAM.
- Normalizacion y reescritura de texto malayalam en pipelines de datos: como paso previo a otros modelos o para limpiar corpus antes de indexarlos.
- Prototipado e investigacion en PLN para malayalam: punto de partida ligero para experimentos de ajuste fino en tareas especificas del idioma sin cargar el modelo completo de 611 millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de tamano (reduccion de vocabulario del 86,90% y de parametros del 36,44%) y afirma que el modelo deberia comportarse de forma similar al original en malayalam, sin cifras de MMLU, BLEU u otras.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB solo para pesos (388 millones de parametros), mas overhead de activaciones y cache; en fp16/bf16 alrededor de 0,8 GB de pesos.
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia en fp16; para lotes grandes o entrenamiento se recomienda A100 o H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con al menos 4 GB de VRAM en fp16.
- Opciones de despliegue: `transformers` (via `AutoModel`/`AutoTokenizer`), servidores de inferencia compatibles con modelos seq2seq (TGI, vLLM con soporte encoder-decoder), y exportacion a ONNX; no se documenta soporte GGUF/llama.cpp en la informacion disponible.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia |
|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-mal-32768 | 388.411.392 | 32.768 | malayalam (objetivo), 52 codigos conservados | MIT |
| facebook/mbart-large-50 | 611.129.542 | 250.054 | 50 idiomas | MIT |
| facebook/mbart-large-50-many-to-many-mmt | no disponible en la informacion | no disponible | 50 idiomas | MIT |

El modelo trimmed ofrece un 36,44% menos de parametros que el mBART-large-50 original a cambio de perder cobertura lexica en idiomas distintos del malayalam. Frente a alternativas multilingues genericas, su ventaja es el menor consumo de memoria; su desventaja es la especializacion en un unico idioma.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del malayalam puede degradarse notablemente, ya que se eliminaron tokens de sus vocabularios; no debe usarse como modelo multilingue general.
- Riesgo de alucinacion y errores de traduccion propio de los modelos seq2seq de este tamano; no se han publicado evaluaciones que lo cuantifiquen.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad.
- La longitud de contexto no se especifica en la informacion disponible; mBART-50 usa posiciones absolutas hasta 1024 tokens, pero no se confirma para esta version podada.
- La licencia MIT permite uso comercial sin restricciones adicionales conocidas, aunque conviene verificar los terminos del modelo base facebook/mbart-large-50 (tambien MIT).
- No se documenta soporte de tool calling ni de agentes; el modelo es exclusivamente texto-a-texto.
- El numero de descargas (24) y likes (0) indica un modelo poco validado por la comunidad; conviene evaluarlo en el caso de uso concreto antes de llevarlo a produccion.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-mal-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401
