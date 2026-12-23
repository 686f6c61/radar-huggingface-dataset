# alphaedge-ai/mbart-large-50-hrv-32768

## Resumen

`alphaedge-ai/mbart-large-50-hrv-32768` es una variante podada (trimmed) de `facebook/mbart-large-50`, el modelo seq2seq multilingue de Meta AI presentado en 2020. El autor, alphaedge-ai, ha reducido el vocabulario del tokenizador de 250.054 a 32.768 tokens mediante la tecnica de trimming descrita por Hugging Face, manteniendo los 52 codigos de idioma originales y el token `<mask>`. El resultado es un modelo un 36,44 % mas pequeno en parametros (388,4 M frente a 611,1 M) y con un vocabulario un 86,90 % menor, orientado especificamente al croata (`hr`).

La relevancia practica reside en la reduccion de huella de memoria: al recortar la matriz de embeddings, que domina el coste de un modelo de este tamano, la inferencia requiere menos VRAM y el repo pesa 3,5 GB. Es un modelo de traduccion y generacion texto-a-texto (encoder-decoder) con licencia MIT, lo que facilita su uso comercial. La contrapartida es que el rendimiento fuera del croata puede degradarse, ya que se han eliminado tokens poco frecuentes en el corpus de mineria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq, familia mBART-50) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (mBART-50 base admite hasta 1024 tokens; la model card no lo especifica) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32/bf16) |
| Idiomas soportados | Croata (`hr`) como idioma objetivo; se conservan los 52 codigos de idioma de mBART-50 |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Vocabulario | 32.768 tokens (frente a 250.054 del original) |
| Tamano del repositorio | 3,5 GB |
| Modelo base | facebook/mbart-large-50 (relacion: quantized) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de mBART-50: un transformer encoder-decoder preentrenado con denoising multilingue y afinado para traduccion entre 50 idiomas. No se ha reentrenado; la unica modificacion es la reduccion del vocabulario del tokenizador a 32.768 tokens. Para elegir que tokens conservar se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, seleccionando los mas frecuentes en croata junto con los 52 codigos de idioma y el token `<mask>`.

La innovacion tecnica es precisamente el trimming: al eliminar filas de la matriz de embeddings y de la capa de salida del decoder, se reduce el numero de parametros sin tocar el resto de pesos. La model card indica que el modelo deberia comportarse de forma similar al original en croata, pero advierte de que puede degradarse en otros idiomas. No se documenta ningun proceso de RLHF, DPO ni ajuste fino posterior.

## Capacidades

- Generacion texto-a-texto (seq2seq) orientada a traduccion y parafraseo.
- Traduccion hacia y desde croata usando los codigos de idioma de mBART-50 en el formato `[lang_code] X [eos]`.
- Generacion de texto condicionada con el token `<mask>`.
- Soporte multilingue teorico para los 52 codigos de idioma heredados, aunque el vocabulario esta optimizado para croata.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (etiquetas think), vision ni audio.
- Compatible con la libreria `transformers` y con endpoints de inferencia del Hub (`endpoints_compatible`).

## Casos de uso

- Traduccion de documentacion tecnica al croata: el modelo puede traducir articulos, manuales o fichas de producto desde ingles u otros idiomas hacia `hr` con una huella de memoria reducida, adecuada para desplegar en una unica GPU de gama media.
- Localizacion de interfaces y contenido web: integrado en un pipeline de CI/CD que traduzca cadenas de recursos (JSON, PO) al croata antes de cada release, aprovechando la licencia MIT para uso comercial.
- Traduccion inversa croata-ingles para soporte al cliente: convertir tickets y correos en croata a ingles para que un equipo no croata pueda atenderlos, con coste de inferencia bajo.
- Generacion aumentada por recuperacion (RAG) en croata: usar el modelo como generador de respuestas a partir de fragmentos recuperados, con la ventaja de un tokenizador mas eficiente en croata (menos tokens por palabra).
- Procesamiento por lotes de corpus croatas: normalizacion, parafraseo o reescritura de grandes volumenes de texto en entornos con VRAM limitada, donde el mBART-50 original de 611 M seria demasiado pesado.
- Despliegue en dispositivos perifericos o servidores sin GPU dedicada: al reducir el vocabulario, la matriz de embeddings ocupa mucho menos, lo que facilita ejecutar inferencia en CPU con latencias aceptables para tareas no interactivas.
- Investigacion sobre trimming de vocabularios: el modelo sirve como referencia reproducible para estudiar el impacto de la reduccion de vocabulario en tareas multilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB solo para pesos (388 M x 4 bytes), mas activaciones y cache; en la practica entre 2 y 3 GB.
- VRAM estimada en fp16/bf16: alrededor de 0,8 GB para pesos; entre 1,5 y 2 GB con activaciones para secuencias largas.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM, como RTX 3050, RTX 3060, RTX 4060, T4 o L4. En A100/H100 el modelo queda muy sobredimensionado para su tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas; tambien es viable en CPU.
- Opciones de despliegue: `transformers` (via `AutoModel` y `AutoTokenizer`, segun la model card), servidores compatibles con endpoints de Hugging Face, y en general cualquier runtime que cargue safetensors; no se documentan pesos GGUF ni integracion especifica con vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-hrv-32768 | 388,4 M | 32.768 | no disponible | MIT | Traduccion, optimizado para croata |
| facebook/mbart-large-50 | 611,1 M | 250.054 | 1024 | MIT | Traduccion multilingue (50 idiomas) |
| facebook/mbart-large-50-many-to-many-mmt | 611,1 M | 250.054 | 1024 | MIT | Traduccion multilingue afinada |
| Helsinki-NLP/opus-mt-hr-en (referencia) | ~75 M | ~65.000 | ~512 | CC-BY-4.0 | Traduccion croata-ingles |

El modelo trimmed ofrece un ahorro del 36,44 % en parametros frente al mBART-50 original con una licencia mas permisiva que algunos modelos OPUS-MT, a cambio de un vocabulario mucho mas pequeno que limita su uso fuera del croata.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del croata puede degradarse significativamente, ya que se eliminaron tokens poco frecuentes en el corpus de mineria.
- Riesgo de alucinacion y de traducciones incorrectas en dominios especializados (medico, legal, tecnico) no representados en los 200.000 textos usados para el trimming.
- No se han publicado benchmarks que validen que el rendimiento en croata sea equivalente al del modelo original; la model card solo afirma que "deberia" ser similar.
- La longitud de contexto no esta documentada en la model card; hay que asumir el limite de 1024 tokens de mBART-50.
- El tokenizador conserva 52 codigos de idioma, pero no todos tendran una cobertura de vocabulario adecuada tras el recorte.
- Licencia MIT: uso comercial permitido, pero conviene revisar las condiciones del modelo base y del dataset de mineria.
- El repo pesa 3,5 GB, lo que sugiere pesos en fp32; para produccion conviene convertir a fp16/bf16 o cuantizar.
- Modelo con muy poca traccion en el Hub (29 descargas, 0 likes), por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-hrv-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mBART-50: https://arxiv.org/abs/2008.00401
