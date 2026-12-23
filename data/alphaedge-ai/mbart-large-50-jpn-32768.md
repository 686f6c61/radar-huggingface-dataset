# alphaedge-ai/mbart-large-50-jpn-32768

## Resumen

`alphaedge-ai/mbart-large-50-jpn-32768` es una version recortada (trimmed) de `facebook/mbart-large-50` especializada en japones mediante reduccion del vocabulario. El modelo conserva la arquitectura mBART-50 original (transformer encoder-decoder para generacion texto-a-texto) pero reduce el vocabulario de 250.054 a 32.768 tokens, lo que se traduce en un 86,90 % menos de entradas en el embedding y un modelo un 36,44 % mas pequeno: 388.411.392 parametros frente a los 611.129.542 del original.

La relevancia practica esta en el ahorro de memoria y en la reduccion del tamano del repositorio (3,5 GB en safetensors), manteniendo el formato de tokenizer original de mBART-50 con los 52 codigos de idioma y el token de mascara. Es un ejemplo del metodo de trimming documentado por Hugging Face, aplicado a un corpus de 200.000 textos en japones del dataset `lbourdois/fineweb-2-trimming`. La licencia es MIT y el modelo se distribuye en formato transformers/safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | japones (ja); se conservan los 52 codigos de idioma de mBART-50 en el tokenizer, pero el rendimiento en otros idiomas puede degradarse |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/mbart-large-50`, un transformer encoder-decoder multilingue preentrenado por Facebook AI para traduccion y generacion texto-a-texto, con 52 idiomas y un vocabulario original de 250.054 tokens. Sobre esa base, el autor aplica el metodo de trimming descrito en el blog de Hugging Face: se seleccionan los tokens mas frecuentes en japones a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming` y se recorta el vocabulario a 32.768 tokens, eliminando las filas correspondientes del embedding y de la capa de salida.

No se documenta un reentrenamiento completo ni ajuste fino posterior: la reduccion afecta al vocabulario y, por tanto, a las dimensiones de los embeddings, manteniendo el resto de pesos del modelo base. Se conservan los 52 codigos de idioma (`ar_AR` ... `sl_SI`) y el token `<mask>`, con el formato de tokenizer original `[lang_code] X [eos]`. No se mencionan tecnicas de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto y tareas texto-a-texto (traduccion, resumen, parafraseo) en japones.
- Traduccion entre japones y los otros idiomas de mBART-50, siempre que el vocabulario recortado cubra los tokens necesarios (rendimiento potencialmente degradado fuera del japones).
- Uso del token de mascara para tareas de denoising o relleno de texto.
- Soporte de los codigos de idioma de mBART-50 para forzar el idioma de salida.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Traduccion japones-ingles en pipelines de localizacion: el modelo puede recibir texto en japones con el codigo de idioma `ja_XX` y generar la traduccion, con un footprint de memoria un 36 % menor que el mBART-50 completo, lo que facilita desplegarlo en servidores con GPU modestas.
- Resumen de documentos en japones: al ser un encoder-decoder texto-a-texto, es adecuado para tareas de summarization sobre articulos, informes o correos, siempre que la longitud de entrada encaje en la ventana del modelo.
- Normalizacion y limpieza de texto japones: reescritura de contenido, correccion de formato o generacion de variantes estilisticas en un pipeline de preprocesado.
- Clasificacion y etiquetado indirecto: mediante prompts de texto-a-texto (por ejemplo, generar una etiqueta a partir de una descripcion) en flujos de moderacion o catalogacion de contenido en japones.
- Prototipado e investigacion sobre trimming: sirve como referencia reproducible para estudiar el impacto del recorte de vocabulario en calidad de traduccion, comparando directamente con `facebook/mbart-large-50`.
- Despliegue en entornos con VRAM limitada: al reducir el modelo a 388 millones de parametros, cabe en GPUs consumer de gama media para inferencia en lotes pequenos, algo mas complicado con el modelo original de 611 millones.
- Generacion aumentada de datos en japones: produccion de pares de texto sinteticos para entrenar o evaluar otros modelos en un dominio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB solo de pesos (388 M de parametros x 4 bytes), mas overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 0,8 GB de pesos, mas activaciones; en la practica, entre 1,5 y 2,5 GB para lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 en lotes pequenos (RTX 3050, RTX 3060, T4). Para mayor throughput, A10G, L4, A100 o H100.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas en fp16; en cuantizacion de 8 bits o 4 bits (si se aplica con herramientas externas) cabria en GPUs de 2-3 GB.
- Opciones de despliegue: transformers (libreria nativa), y en principio cualquier runtime que soporte arquitectura mBART (vLLM, TGI, llama.cpp si se convierte a GGUF, aunque no se documenta conversion oficial).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-jpn-32768 | 388.411.392 | 32.768 | no disponible | MIT | Version recortada para japones |
| facebook/mbart-large-50 | 611.129.542 | 250.054 | no disponible | MIT | Modelo base original, 52 idiomas |
| facebook/mbart-large-50-many-to-many-mmt | no disponible | no disponible | no disponible | MIT | Variante afinada para traduccion multilingue |
| Helsinki-NLP/opus-mt-ja-en | no disponible | no disponible | no disponible | no disponible | Modelo de traduccion japones-ingles especifico |

La comparativa se limita a los datos disponibles; no se han publicado metricas de rendimiento del modelo recortado frente al original.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en japones; el rendimiento en otros idiomas puede degradarse notablemente aunque los codigos de idioma se conserven.
- Riesgo de alucinacion propio de los modelos generativos texto-a-texto; no se documenta ninguna mitigacion especifica.
- No se han publicado benchmarks que validen la calidad del modelo recortado frente al original; el autor afirma que "deberia comportarse de forma similar" pero no aporta datos.
- La longitud de contexto no esta documentada en la informacion proporcionada; conviene verificar la configuracion de mBART-50 base antes de usarlo en produccion.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base (`facebook/mbart-large-50`, tambien MIT) y del dataset de mineria.
- El modelo no incluye capacidades de tool calling, agentes ni vision; no es adecuado para tareas que requieran esas funciones.
- Numero de descargas muy bajo (34) y sin likes: ecosistema de validacion practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-jpn-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401
