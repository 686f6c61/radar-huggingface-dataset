# artificiallouis/SYNTHSCAN-NO-v4.2-Mini

## Resumen

SYNTHSCAN-NO-v4.2-Mini es un modelo de clasificacion de texto entrenado por el usuario artificiallouis para la deteccion de texto generado por IA en noruego (nb y nn). Se presenta como un modelo de investigacion, con acceso restringido en Hugging Face y una licencia propia denominada `synthscan-research`.

El modelo parte del checkpoint `FacebookAI/xlm-roberta-large` de XLM-RoBERTa, un transformer encoder multilingue de gran tamano, sobre el que se ha realizado un ajuste fino para la tarea de clasificacion binaria o multi-clase orientada a distinguir texto humano de texto sintetico. El repositorio ocupa 1,4 GB y se distribuye en formato safetensors, con libreria declarada `mlx`, lo que sugiere compatibilidad con la aceleracion en Apple Silicon ademas de PyTorch.

Su relevancia actual reside en la escasez de detectores especificos para lenguas nordicas minoritarias: la mayoria de los clasificadores de texto IA se centran en ingles y degradan su rendimiento en noruego. No obstante, el modelo es de investigacion, no cuenta con descargas ni valoraciones publicas y exige aceptar condiciones de acceso antes de su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large, fine-tuned para clasificacion de texto) |
| Parametros totales | No disponible explicitamente (el modelo base XLM-RoBERTa large tiene 560 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (XLM-RoBERTa large soporta hasta 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Noruego bokmal (nb) y noruego nynorsk (nn) |
| Licencia | synthscan-research (acceso restringido) |
| Formato de pesos | Safetensors (repo PyTorch y MLX) |

## Arquitectura y entrenamiento

Se trata de un ajuste fino (finetune) del modelo `FacebookAI/xlm-roberta-large`, un transformer encoder de 24 capas con 560 millones de parametros aproximadamente y embeddings compartidos para 100 idiomas. La cabecera de tarea es de clasificacion de texto, segun el campo `pipeline: text-classification` y los tags `ai-text-detection` y `text-classification`.

No se ha publicado informacion detallada sobre la composicion del dataset, el numero de tokens de entrenamiento, la presencia de RLHF o DPO (poco habitual en un encoder de clasificacion) ni de innovaciones tecnicas especificas. Los tags indican uso de libreria MLX, lo que apunta a flujos de inferencia optimizados para Apple Silicon.

## Capacidades

- Clasificacion de texto para detectar contenido generado por IA en noruego (nb y nn).
- Discriminacion binaria o multi-clase a nivel de documento o fragmento, segun la cabecera entrenada.
- Hereda la comprension multilingue subyacente de XLM-RoBERTa, aunque el entrenamiento especifico se centra en noruego.
- Inferencia en entornos MLX (Apple Silicon) y PyTorch.
- No es un modelo generativo: no produce texto, razonamiento, codigo ni llamadas a herramientas.
- No soporta tool calling, agentes ni modos de pensamiento extendido.

## Casos de uso

- Moderacion de foros y plataformas de contenido en noruego: el clasificador puede puntuar comentarios o articulos para marcar posibles textos generados automaticamente, reduciendo la carga manual de revisores.
- Verificacion editorial en medios digitales noruegos: filtrado previo de colaboraciones externas o articulos enviados por usuarios para detectar contenido sintetico antes de publicacion.
- Investigacion academica en deteccion de IA: linea base especifica para noruego con la que comparar detectores multilingues genericos como los basados en modelos de OpenAI o de terceros.
- Analisis de corpus y estudios de comportamiento: etiquetado masivo de colecciones de texto en nb y nn para medir la proporcion de contenido generado por modelos en fuentes publicas.
- Control de calidad en pipelines de generacion aumentada (RAG) en noruego: detectar si las respuestas generadas presentan patrones de texto IA cuando se requiere estilo humano o para auditar sesgos de estilo.
- Filtrado de datos para entrenamiento: limpieza de datasets destinados a entrenar modelos en noruego eliminando muestras sospechosas de ser sinteticas.
- Automatizacion en sistemas de gestion documental: etiquetado de tickets o correos en noruego para identificar mensajes generados por asistentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Al tratarse de un modelo de 560 M de parametros aproximadamente, la inferencia en fp16 requiere en torno a 1,1-1,2 GB de memoria; en fp32, unos 2,2 GB.
- Cabe con holgura en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090 e incluso GPUs integradas de Apple Silicon via MLX.
- En tarjetas de datacenter (A100, H100, L4) el modelo estaria infrautilizado; solo tiene sentido para procesamiento por lotes masivo.
- Opciones de despliegue: inferencia via transformers (PyTorch), MLX para Apple Silicon y servidores de inferencia estandar para encoder como Hugging Face Inference Endpoints o FastAPI wrappers. No es adecuado para vLLM/llama.cpp en su forma nativa de encoder clasificador, aunque puede exportarse a ONNX si se requiere.
- Latencia y throughput no disponibles en la informacion proporcionada, si bien por tamano y arquitectura encoder se esperan decenas de latencias de milisegundos por muestra en GPU de consumo y throughput elevado con batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|---|
| SYNTHSCAN-NO-v4.2-Mini | ~560 M (base) | No disponible | Deteccion de texto IA | nb, nn | synthscan-research | Restringido |
| XLM-RoBERTa large (base) | 560 M | 512 tokens | Encoder multilingue | 100 idiomas | MIT | Abierto |
| Detectores de IA basados en GPT/LLM (p. ej. OpenAI detector) | No disponibles | Variable | Clasificacion IA | Mayoritariamente ingles | Propietaria | Restringido |
| Otros detectores multilingues open source (p. ej. fine-tunes de XLM-R para deteccion de IA) | Diversos | 512 tokens | Deteccion de texto IA | Multilingue | MIT/Apache según variante | Abiertos |

Nota: no se dispone de resultados comparativos numericos publicados para SYNTHSCAN-NO-v4.2-Mini frente a estas alternativas.

## Limitaciones y advertencias

- Modelo de investigacion con acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargarlo; su uso comercial dependeria de los terminos de la licencia `synthscan-research`, que no se detalla en la informacion proporcionada.
- Sin descargas ni validaciones publicas registradas, lo que impide conocer su rendimiento real en produccion.
- Es un clasificador de deteccion de IA; este tipo de sistemas tienen tasas de falsos positivos y falsos negativos significativas, especialmente ante textos generados con modelos recientes o parafraseo.
- Cobertura linguistica limitada a noruego bokmal y nynorsk; comportamiento en otros idiomas no garantizado, pese a la base multilingue.
- Al no ser un modelo generativo, no debe usarse para tareas de generacion, razonamiento, agentes ni tool calling.
- No se han publicado datos sobre sesgos, alucinacion (aplicable como clasificaciones erroneas mas que como texto inventado) ni longitud de contexto efectiva.
- Dado el acceso restringido y la licencia propia, se recomienda revisar con detalle las condiciones antes de cualquier uso en entornos productivos o de investigacion publica.

## Enlaces

- Hugging Face: https://huggingface.co/artificiallouis/SYNTHSCAN-NO-v4.2-Mini
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- No se han encontrado papers, blogs, repositorios adicionales ni demos relacionados en la informacion proporcionada.
