# alphaedge-ai/mbart-large-50-tur-16384

## Resumen

mbart-large-50-tur-16384 es una version "trimmed" (podada a nivel de vocabulario) del modelo multilingue facebook/mbart-large-50, publicada por alphaedge-ai y optimizada para turco. El proceso de trimming reduce el vocabulario original de 250.054 tokens a 16.384, lo que elimina el 93,45% de las entradas del vocabulario y reduce el numero total de parametros un 39,19%, pasando de 611,1 millones a 371,6 millones. El resultado es un checkpoint de arquitectura transformer encoder-decoder para generacion texto-a-texto con una huella de memoria notablemente menor.

La relevancia de este modelo radica en que permite desplegar un sistema de traduccion y generacion multilingue en entornos con recursos limitados, manteniendo los 52 codigos de idioma originales de mBART-50 y el token de mascara. La contrapartida es que los tokens eliminados del vocabulario corresponden a idiomas distintos del turco, por lo que el rendimiento fuera del turco puede degradarse de forma significativa.

El modelo se distribuye en formato safetensors bajo licencia MIT, con un tamano de repositorio de 1,5 GB, y es compatible con la libreria transformers y con endpoints de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50) |
| Parametros totales | 371.617.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | turco (tr); se conservan los 52 codigos de idioma de mBART-50, aunque el rendimiento fuera del turco puede degradarse |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de facebook/mbart-large-50: un transformer encoder-decoder preentrenado de forma multilingue con denoising y ajustado para traduccion extensible entre 50 idiomas. La innovacion de esta version concreta no esta en el entrenamiento sino en la reduccion del vocabulario: mediante la tecnica de trimming se seleccionan los 16.384 tokens mas relevantes para el turco y se recortan las matrices de embeddings y de proyeccion de salida en consecuencia. El vocabulario original de 250.054 tokens se reduce a 16.384, lo que explica la reduccion del 39,19% en parametros totales.

El proceso de seleccion de tokens se realizo sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming. No se documenta en la informacion disponible ningun reentrenamiento adicional, ajuste fino posterior, RLHF ni DPO tras el recorte; el checkpoint resultante es esencialmente el modelo base con el vocabulario podado. Se conservan los 52 codigos de idioma (del tipo `ar_AR` a `sl_SI`) y el token de mascara, manteniendo el formato original del tokenizador con el patron de codigo de idioma, texto y token de fin de secuencia.

## Capacidades

- Generacion de texto condicionada (text2text-generation) mediante la tarea de secuencia a secuencia.
- Traduccion entre el turco y otros idiomas, siempre que los tokens necesarios no hayan sido eliminados del vocabulario.
- Resumen y parafraseo de texto, tareas propias de la familia mBART.
- Generacion con mascara (denoising) gracias a la conservacion del token de mascara.
- Soporte de los 52 codigos de idioma originales de mBART-50 a nivel de tokenizador.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Traduccion turco-ingles en produccion: el modelo puede integrarse como servicio de traduccion texto-a-texto con el codigo de idioma `tr_TR` en la entrada y el codigo del idioma destino, aprovechando la reduccion de memoria para desplegar en GPU de gama media.
- Traduccion automatica en dispositivos con recursos limitados: al tener 371,6 millones de parametros en lugar de 611,1 millones, cabe en GPUs consumer con cuantizacion o en CPU con latencias aceptables para volumenes moderados.
- Resumen de documentos en turco: el formato encoder-decoder permite alimentar articulos o informes y obtener resumenes concisos, util en pipelines de procesamiento de noticias o documentacion interna.
- Normalizacion y parafraseo de texto turco: reescritura de contenidos para SEO, catalogos o descripciones de producto manteniendo el significado.
- Generacion de texto con relleno de huecos: uso del token de mascara para completar fragmentos en tareas de edicion asistida o correccion de texto.
- Prototipado rapido de sistemas multilingues: al conservar los 52 codigos de idioma, sirve para experimentar con traduccion entre pares de idiomas distintos del turco, asumiendo posibles perdidas de calidad por los tokens eliminados.
- Fine-tuning especifico para turco: la reduccion de parametros abarata el ajuste fino en dominios concretos como atencion al cliente o traduccion juridica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de tamano (vocabulario, parametros y porcentaje de reduccion) y no incluye metricas como BLEU, MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,5 GB para los pesos, mas activaciones y cache; en la practica se recomienda al menos 3-4 GB de VRAM.
- VRAM estimada en fp16/bf16: aproximadamente 0,75 GB para los pesos, con margen para activaciones; cabe comodamente en 2-3 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) es suficiente; tambien funciona en GPUs de datacenter como A100 o H100, aunque estan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (AutoModel y AutoTokenizer), endpoints de inferencia compatibles con el Hub; no se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-tur-16384 | 371,6 M | no disponible | turco (52 codigos conservados) | MIT | Version podada de mBART-50 |
| facebook/mbart-large-50 | 611,1 M | no disponible | 50 idiomas | MIT | Modelo base original, vocabulario de 250.054 tokens |
| facebook/mbart-large-50-many-to-many-mmt | 611,1 M | no disponible | 50 idiomas | MIT | Version ajustada para traduccion many-to-many |
| Helsinki-NLP/opus-mt-tc-big-tr-en | no disponible | no disponible | turco-ingles | CC-BY-4.0 | Modelo especializado en traduccion turco-ingles |

La ventaja principal del modelo podado frente al mBART-50 original es el menor consumo de memoria (39,19% menos parametros) y un vocabulario mas compacto, a costa de perder cobertura lexica en idiomas distintos del turco. Frente a modelos especializados como opus-mt, ofrece una arquitectura mas generalista con soporte de 52 codigos de idioma, aunque con posible degradacion fuera del turco.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en turco, lo que puede degradar el rendimiento en otros idiomas aunque se conserven sus codigos.
- Riesgo de alucinacion propio de los modelos generativos de texto; no se han publicado evaluaciones de fidelidad.
- No se documenta la longitud de contexto soportada, lo que dificulta planificar tareas con entradas largas.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base facebook/mbart-large-50 tambien es MIT, por lo que no hay conflicto conocido.
- El modelo no ha sido ajustado especificamente para instrucciones ni para conversacion; su uso natural es la generacion texto-a-texto condicionada.
- No se documentan cuantizaciones oficiales ni soporte en motores de inferencia de alto rendimiento, lo que puede limitar el throughput en produccion.
- El numero de descargas (30) y likes (0) es bajo, por lo que no hay validacion comunitaria extensa del checkpoint.
- No se dispone de benchmarks que confirmen que el rendimiento en turco se mantiene respecto al modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-tur-16384
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mBART: https://arxiv.org/abs/2008.00401
