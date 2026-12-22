# alphaedge-ai/mt5-base-rus-16384

## Resumen

`alphaedge-ai/mt5-base-rus-16384` es una version podada (trimmed) de `google/mt5-base`, el transformer text-to-text multilingue de Google presentado en el paper mT5 (arXiv:2010.11934). El autor, alphaedge-ai, ha reducido el vocabulario original de 250.112 tokens a 16.384 tokens seleccionados especificamente para ruso mediante la tecnica de trimming descrita por Hugging Face, lo que reduce el numero de parametros de 582.401.280 a 223.395.072 (un 61,64% menos) y la huella en disco a unos 0,9 GB.

El modelo conserva la arquitectura encoder-decoder original de mT5 (transformer con atencion completa) y mantiene los 256 tokens de fallback de bytes y los 100 tokens centinela `<extra_id_N>`, por lo que sigue siendo compatible con las tareas de pretraining de mT5 (span corruption, denoising) y con la API de `transformers`. Su pipeline declarado en el Hub es `fill-mask`, aunque al ser un modelo mT5 tambien admite generacion text-to-text.

Es relevante porque demuestra una via practica de compresion de modelos multilingues para un solo idioma: al eliminar los tokens de idiomas no necesarios se obtiene un modelo mucho mas ligero y con menor coste de inferencia, a cambio de perder cobertura multilingue. Es una opcion interesante para despliegue en entornos con recursos limitados y para experimentacion con modelos mT5 especializados en ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5, atencion completa) |
| Parametros totales | 223.395.072 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo no publica variantes cuantizadas) |
| Idiomas soportados | ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales del Hub: tamano del repo 0,9 GB, libreria `transformers`, pipeline `fill-mask`, modelo base `google/mt5-base` (relacion: quantized), dataset de minado `lbourdois/fineweb-2-trimming`, 17 descargas y 0 likes.

## Arquitectura y entrenamiento

La arquitectura es la de mT5 base: un transformer encoder-decoder con 12 capas de encoder y 12 de decoder, atencion completa (no sparse) y normalizacion pre-LN, tal como se describe en el paper original de mT5. El modelo no se ha reentrenado desde cero: es una derivacion de `google/mt5-base` en la que se ha aplicado la tecnica de trimming, que consiste en seleccionar un subconjunto del vocabulario (aqui 16.384 tokens) y recortar las filas correspondientes de la matriz de embeddings y de la capa de salida (lm_head), reduciendo asi el numero de parametros.

El vocabulario recortado se construyo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens mas relevantes del ruso. Se preservan los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original. No se indica en la informacion disponible si hubo un paso de fine-tuning posterior al recorte, ni datos sobre tokens de entrenamiento adicionales, RLHF/DPO u otras innovaciones tecnicas.

## Capacidades

- Generacion de texto condicionada (text-to-text) y tareas de denoising/span corruption, heredadas del pretraining de mT5.
- Relleno de mascaras (fill-mask) segun el pipeline declarado en el Hub.
- Procesamiento de texto en ruso, idioma para el que se selecciono el vocabulario.
- Compatibilidad con la API de `transformers` (`AutoModel`, `AutoTokenizer`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ruso; el autor advierte explicitamente que el modelo puede no funcionar bien en otros idiomas porque se eliminaron tokens poco frecuentes en ellos.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Clasificacion y etiquetado de texto en ruso: usando el encoder de mT5 con una cabeza de clasificacion (o como modelo fill-mask para tareas de tipo cloze), el modelo puede etiquetar resenas, tickets o noticias en ruso con una huella de memoria muy inferior a la de mT5-base completo.
- Correccion y normalizacion de texto ruso: el modelo puede usarse en tareas de denoising (reconstruir texto con ruido o con tokens enmascarados) para limpiar OCR o corregir errores tipograficos en corpus rusos.
- Generacion aumentada por recuperacion (RAG) en ruso: como generador ligero en pipelines donde el contexto lo aporta el retriever, aprovechando que el modelo cabe en GPUs de consumo y reduce el coste de inferencia frente a mT5-base.
- Prototipado rapido y experimentacion academica: al ocupar 0,9 GB en disco y 223 M de parametros, es adecuado para pruebas en portatiles o entornos sin GPU dedicada, validando pipelines antes de escalar a modelos mayores.
- Sistemas de resumen o parafraseo en ruso: el decoder de mT5 permite generar resumenes o reformulaciones condicionadas a un texto de entrada, con la ventaja de un vocabulario especifico para ruso que reduce la longitud de las secuencias.
- Servicios de bajo coste en produccion: despliegue en contenedores con poca memoria (por ejemplo, 2-4 GB de RAM/VRAM) para tareas de procesamiento de lenguaje en ruso donde no se requiere estado del arte, como moderacion basica o extraccion de entidades mediante prompting.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de compresion (reduccion del 93,45% del vocabulario y del 61,64% de parametros) y afirma que el modelo "deberia comportarse de forma similar al original" en ruso, sin cifras que lo respalden.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,9 GB solo de pesos (223 M x 4 bytes), mas activaciones y cache; en la practica, entre 1,5 y 2,5 GB dependiendo de la longitud de secuencia.
- En fp16/bf16: alrededor de 0,45 GB de pesos, con un total estimado de 1-1,5 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; cabe en RTX 3060, RTX 4060, RTX 4090, T4, A10, A100 y H100. Tambien es viable en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (incluso integradas con suficiente memoria compartida).
- Opciones de despliegue: `transformers` (libreria declarada), servidores compatibles con la API de Hugging Face (el tag `endpoints_compatible` esta presente), y en general cualquier runtime que cargue safetensors; no se mencionan conversiones a GGUF ni integracion con Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-rus-16384 | 223.395.072 | 16.384 | no disponible | ru | Apache 2.0 | Hugging Face (17 descargas) |
| google/mt5-base | 582.401.280 | 250.112 | 512 tokens (config original de mT5) | multilingue (101 idiomas) | Apache 2.0 | Hugging Face |
| google/mt5-small | 300.176.640 | 250.112 | 512 tokens (config original de mT5) | multilingue | Apache 2.0 | Hugging Face |

La ventaja principal de `mt5-base-rus-16384` frente a `mt5-base` es el menor tamano (61,64% menos de parametros) y el vocabulario especifico para ruso; la contrapartida es la perdida de cobertura multilingue. Frente a `mt5-small`, el modelo podado tiene menos parametros (223 M frente a 300 M) pero conserva la profundidad de la variante base, a costa de un vocabulario mucho mas reducido.

## Limitaciones y advertencias

- El modelo esta especializado en ruso: el autor advierte que puede no funcionar bien en otros idiomas porque se eliminaron tokens no frecuentes en ruso.
- Al ser un modelo podado sin fine-tuning documentado, el rendimiento en tareas concretas puede degradarse respecto al original; no hay benchmarks que lo verifiquen.
- Riesgo de alucinacion inherente a los modelos generativos de este tamano; no se han publicado evaluaciones de fidelidad.
- No se dispone de informacion sobre sesgos; al derivar de mT5, hereda los sesgos de los datos de entrenamiento originales (C4 y mC4).
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no hay restricciones adicionales documentadas.
- El pipeline declarado es `fill-mask`, pero el uso como generador text-to-text requiere configurar el modelo y el tokenizer adecuadamente; la model card solo muestra un ejemplo de carga con `AutoModel`.
- La longitud de contexto no esta documentada en la informacion disponible; se desconoce si se mantiene la configuracion original de mT5.
- El modelo tiene muy pocas descargas (17) y ningun like, por lo que no existe validacion comunitaria significativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-rus-16384
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de introduccion a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mT5: https://arxiv.org/abs/2010.11934
- Imagen de estadisticas del trimming: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/mt5-base-16384.png
