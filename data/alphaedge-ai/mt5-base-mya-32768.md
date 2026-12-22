# alphaedge-ai/mt5-base-mya-32768

## Resumen

mt5-base-mya-32768 es una version reducida por vocabulario ("trimmed") de google/mt5-base, publicada por alphaedge-ai y optimizada para el idioma birmano (codigo ISO 639-1 "my", tambien "mya"). El modelo conserva la arquitectura original mT5 (transformer encoder-decoder de tipo text-to-text) pero recorta el vocabulario de 250.112 a 32.768 tokens, lo que reduce el numero de parametros de 582.401.280 a 248.560.896 (un 57,32% menos) y disminuye de forma proporcional el peso del embedding, que en mT5 concentra una parte muy importante del total de parametros.

El recorte se realizo mediante la tecnica de trimming descrita por el equipo de Hugging Face, minando los tokens mas frecuentes del birmano a partir de 200.000 textos del dataset lbourdois/fineweb-2-trimming. Se conservan los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original, de modo que las tareas de tipo span-corruption (denoising, fill-mask) siguen siendo posibles.

Su relevancia practica es de eficiencia: al mantener solo los tokens utiles para birmano, el modelo ocupa menos memoria y se puede desplegar en hardware mas modesto que el mT5-base completo, a costa de perder cobertura para el resto de idiomas que el mT5 original soportaba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5, text-to-text) |
| Parametros totales | 248.560.896 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el nombre del modelo incluye "32768", pero la model card no documenta una longitud de contexto; mT5-base original usa posiciones relativas T5) |
| Tipos de cuantizacion | no disponible (pesos en safetensors en precision de entrenamiento; no se listan variantes GGUF/INT8) |
| Idiomas soportados | birmano (my); el resto de idiomas del mT5 original quedan degradados por el recorte de vocabulario |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de mT5-base: un transformer encoder-decoder con atencion relativa, preentrenado originalmente por Google con el objetivo de span-corruption (denoising) sobre un corpus masivamente multilingue (mC4). El modelo aqui publicado no se ha reentrenado; es una version "quantized" en el sentido de reduccion de vocabulario (relacion `base_model_relation: quantized`), es decir, se han eliminado filas de la matriz de embedding y de la capa de salida correspondientes a tokens no relevantes para el birmano, manteniendo intacto el resto del cuerpo del transformer.

El proceso de seleccion de tokens se hizo con 200.000 textos del dataset lbourdois/fineweb-2-trimming, filtrando el vocabulario a 32.768 tokens (una reduccion del 86,90% respecto a los 250.112 originales). Se preservan los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`, necesarios para el preentrenamiento tipo T5 y para tareas de relleno de huecos. No se documenta en la informacion disponible ningun ajuste fino posterior, RLHF, DPO ni datos adicionales de entrenamiento tras el recorte.

## Capacidades

- Generacion de texto condicionada a una entrada (text2text), en particular en birmano.
- Relleno de huecos y denoising con tokens centinela `<extra_id_N>` (pipeline fill-mask declarado en el Hub).
- Clasificacion y etiquetado de secuencias mediante fine-tuning sobre la cabeza encoder-decoder.
- Traduccion y parafraseo dentro del par birmano-ingles o birmano-birmano, siempre que el vocabulario recortado cubra los caracteres necesarios (se conserva byte fallback).
- No se documenta soporte de tool calling, function calling, modo agente, razonamiento multi-paso explicito ni capacidades de vision o audio.
- Capacidades multilingues muy limitadas: el recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento fuera del birmano sera previsiblemente pobre.

## Casos de uso

- Normalizacion y correccion de texto birmano: el modelo puede usarse como denoiser para limpiar OCR o transcripciones con errores, aprovechando los tokens centinela y el byte fallback para reconstruir caracteres danados.
- Relleno de huecos en documentos birmanos: tareas de fill-mask sobre frases incompletas en articulos, formularios o registros administrativos, utiles para preprocesado de datos.
- Clasificacion de textos birmanos tras fine-tuning: con un conjunto etiquetado pequeno se puede adaptar la cabeza encoder-decoder para deteccion de spam, categorizacion de noticias o moderacion, con un coste de inferencia menor que el mT5-base completo.
- Generacion aumentada para busqueda en birmano: usar el modelo para reformular consultas o generar resumenes de pasajes antes de indexarlos, gracias a su tamano reducido y a su vocabulario especifico.
- Traduccion birmano-ingles en entornos con recursos limitados: fine-tuning ligero sobre pares paralelos, aprovechando que el modelo cabe en GPUs de gama media.
- Prototipado rapido de tareas NLP en birmano: al ocupar menos memoria que mT5-base, permite iterar en cuadernos o en una unica GPU consumer sin necesidad de infraestructura grande.
- Extraccion de informacion estructurada: formular la tarea como text2text (por ejemplo, "extraer entidades de este texto") y ajustar el modelo con ejemplos etiquetados para generar salidas JSON o listas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de tamano (vocabulario y parametros) y la reduccion porcentual, sin evaluaciones de calidad (MMLU, XNLI, BLEU, etc.) ni comparaciones empiricas con el mT5-base original.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos (248,5 M de parametros) mas overhead de activaciones; en fp16/bf16 alrededor de 0,5 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia en fp16; para fine-tuning se recomienda una GPU de 16 GB o mas (por ejemplo, RTX 4090, A10, L4) segun el tamano de batch y la longitud de secuencia.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), servidores de inferencia compatibles con Hugging Face Endpoints (el tag `endpoints_compatible` esta presente); no se documentan conversiones a GGUF, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 248 M de parametros, la latencia sera sustancialmente menor que la de mT5-base completo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-mya-32768 | 248,6 M | 32.768 | no disponible | Apache 2.0 | Recorte de mT5-base para birmano |
| google/mt5-base | 582,4 M | 250.112 | no disponible | Apache 2.0 | Modelo original multilingue |
| google/mt5-small | ~300 M | 250.112 | no disponible | Apache 2.0 | Version mas pequena del original, sin recorte de vocabulario |
| google/mt5-base (fine-tuned birmano) | 582,4 M | 250.112 | no disponible | Apache 2.0 | Requiere fine-tuning especifico; no disponible en la informacion proporcionada |

La ventaja del modelo recortado es el menor consumo de memoria y de parametros de embedding; la desventaja es la perdida de cobertura multilingue frente al mT5-base original.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de otros idiomas, por lo que el modelo no debe usarse para tareas multilingues fuera del birmano.
- Al derivar de mT5-base sin reentrenamiento tras el recorte, puede haber degradacion en tareas que dependian de tokens eliminados, especialmente en dominios con vocabulario tecnico o nombres propios.
- Riesgo de alucinacion en generacion libre: como cualquier modelo de lenguaje, puede producir texto plausible pero incorrecto; en birmano, la evaluacion es mas dificil por la menor disponibilidad de benchmarks.
- No se han publicado evaluaciones de sesgo ni de seguridad; se heredan los sesgos del corpus mC4 original.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar el cumplimiento de las condiciones de atribucion del modelo base google/mt5-base.
- La longitud de contexto no esta documentada en la model card; el sufijo "32768" del nombre no debe interpretarse como contexto sin verificacion.
- El pipeline declarado es fill-mask, pero el modelo es encoder-decoder; para generacion condicionada conviene usar la API text2text-generation de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-mya-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
- Imagen de comparativa de tamano: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/mt5-base-32768.png
