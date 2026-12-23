# alphaedge-ai/mbart-large-50-tha-32768

## Resumen

mbart-large-50-tha-32768 es una version podada (trimmed) del modelo multilingue facebook/mbart-large-50, publicada por alphaedge-ai y optimizada para tailandes (th). La poda se ha realizado mediante reduccion del vocabulario, pasando de 250.054 a 32.768 tokens, lo que reduce el numero de parametros un 36,44 % (de 611.129.542 a 388.411.392) y el tamano del repositorio a 1,6 GB.

El modelo conserva la arquitectura seq2seq transformer encoder-decoder original de mBART-50, los 52 codigos de idioma (`ar_AR` a `sl_SI`) y el token `<mask>`, manteniendo el formato de tokenizer `[lang_code] X [eos]`. Esta pensado para tareas de generacion texto-a-texto (traduccion, resumen, parafraseo) en tailandes con una huella de memoria notablemente menor que el modelo base.

Su relevancia practica reside en que permite desplegar un modelo mBART-50 en entornos con recursos limitados para un unico idioma, a costa de degradar el rendimiento en el resto de idiomas cubiertos originalmente. La licencia es MIT y los pesos estan en formato safetensors, compatibles con la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq, familia mBART-50) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | tailandes (th); se conservan los 52 codigos de idioma de mBART-50 en el tokenizer, aunque el rendimiento fuera del tailandes puede degradarse |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de facebook/mbart-large-50, un transformer encoder-decoder preentrenado de forma multilingue sobre 50 idiomas y disenado para traduccion y generacion texto-a-texto. Sobre ese modelo base se aplica la tecnica de trimming descrita por Hugging Face, que consiste en reducir el vocabulario a los 32.768 tokens mas relevantes para el idioma objetivo, eliminando el resto de entradas de la matriz de embeddings y de la capa de salida. Esto reduce la matriz de embeddings, que en mBART-50 representa una fraccion muy significativa del total de parametros.

El proceso de seleccion de tokens se realizo mediante mineria sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming. No se documenta un reentrenamiento completo ni ajuste fino posterior a la poda: el modelo resultante es esencialmente el modelo base con el vocabulario recortado, por lo que se espera un comportamiento similar al original en tailandes y una degradacion en otros idiomas cuyos tokens frecuentes hayan sido eliminados. No se indica informacion sobre RLHF, DPO ni datos adicionales de entrenamiento.

## Capacidades

- Generacion texto-a-texto (seq2seq): traduccion, resumen, parafraseo y reescritura.
- Traduccion en tailandes con el modelo podado; el tokenizer conserva los 52 codigos de idioma de mBART-50, aunque el rendimiento multilingue no esta garantizado.
- Soporte de la tarea de denoising/relleno con el token `<mask>` heredado de mBART.
- Compatible con la API de `transformers` (AutoModel, AutoTokenizer) y con endpoints compatibles segun los tags del Hub.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Traduccion tailandes-ingles en produccion: el modelo puede integrarse en un pipeline de traduccion automatica para pares con tailandes, aprovechando su reduccion de memoria para desplegarse en instancias mas pequenas que el mBART-50 completo.
- Resumen de documentos en tailandes: al ser un seq2seq, puede generar resumenes extractivos/abstractivos de articulos, noticias o informes en tailandes con un coste de inferencia inferior al del modelo base.
- Normalizacion y parafraseo de texto tailandes: util para limpiar y reescribir contenidos generados por usuarios antes de almacenarlos o indexarlos.
- Clasificacion y etiquetado mediante generacion: usando el formato seq2seq se pueden formular tareas de clasificacion como generacion de etiquetas, por ejemplo para moderacion de contenido en tailandes.
- Servicio de traduccion en entornos con GPU limitada: con 388 millones de parametros y pesos safetensors de 1,6 GB, cabe en GPUs consumer de gama media para cargas de baja concurrencia.
- Investigacion sobre poda de vocabulario: sirve como referencia reproducible para estudiar el impacto del trimming en modelos multilingues, comparando el rendimiento en tailandes frente al mBART-50 original.
- Procesamiento de datos a gran escala en tailandes: al reducir el tamano del vocabulario y de los embeddings, el throughput por lote puede ser mayor que con el modelo completo en tareas de generacion masiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en fp32 para los pesos (388 millones de parametros), mas memoria para activaciones y KV cache; en fp16/bf16 el peso ronda los 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en fp16; A100, H100 o L4 para despliegues de mayor concurrencia.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; tambien en CPU para cargas de baja latencia.
- Opciones de despliegue: `transformers` (libreria principal), servidores compatibles con la API de transformers y endpoints compatibles segun los tags del Hub. No se documentan conversiones a GGUF, vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-tha-32768 | 388.411.392 | no disponible | th (52 codigos en tokenizer) | MIT | Hugging Face |
| facebook/mbart-large-50 | 611.129.542 | no disponible | 50 idiomas | MIT | Hugging Face |
| facebook/mbart-large-50-many-to-many-mmt | no disponible en esta ficha | no disponible | 50 idiomas | MIT | Hugging Face |

La diferencia principal frente al modelo base es el tamano (36,44 % menos de parametros) y el vocabulario (86,90 % menos de tokens), a cambio de perder cobertura efectiva fuera del tailandes. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta optimizado para tailandes; su rendimiento en los otros 49 idiomas de mBART-50 puede degradarse porque se han eliminado tokens frecuentes de esos idiomas.
- Al ser una poda de vocabulario sin reentrenamiento documentado, puede presentar una ligera perdida de calidad frente al modelo original incluso en tailandes.
- Riesgo de alucinacion inherente a los modelos seq2seq generativos; no se documentan medidas de mitigacion.
- Sesgos: no se documenta analisis de sesgos; al derivar de mBART-50 hereda los sesgos de los datos de preentrenamiento del modelo base.
- Longitud de contexto no documentada; se recomienda consultar la configuracion del modelo base (mBART-50) para planificar entradas largas.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base facebook/mbart-large-50 (tambien MIT).
- No se documentan variantes cuantizadas ni formatos GGUF, por lo que el despliegue en CPU o con llama.cpp requeriria conversion propia.
- El numero de descargas (25) y likes (0) es muy bajo, lo que indica poca validacion comunitaria; conviene evaluar el modelo en el caso de uso concreto antes de llevarlo a produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-tha-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mBART: https://arxiv.org/abs/2008.00401
