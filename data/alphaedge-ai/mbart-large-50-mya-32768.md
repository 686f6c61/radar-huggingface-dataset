# alphaedge-ai/mbart-large-50-mya-32768

## Resumen

`alphaedge-ai/mbart-large-50-mya-32768` es una version podada (trimmed) de `facebook/mbart-large-50`, el modelo de traduccion y generacion seq2seq multilingue de Meta AI presentado en 2020. El autor, alphaedge-ai, ha reducido el vocabulario del modelo original de 250.054 tokens a 32.768 tokens mediante la tecnica de trimming, especializandolo para el idioma birmano (codigo `my`). El resultado es un modelo un 36,44 % mas pequeno en parametros (388.411.392 frente a 611.129.542) y con un repo de 1,6 GB en safetensors.

La relevancia de esta ficha radica en que muestra una estrategia practica de reduccion de huella de memoria para despliegue en produccion: al eliminar los tokens del vocabulario poco frecuentes en birmano, se reduce drasticamente el tamano de la matriz de embeddings y de la capa de salida, que en modelos multilingues de vocabulario masivo suponen una fraccion muy elevada del total de parametros. El modelo conserva los 52 codigos de idioma de mBART-50 y el token `<mask>`, manteniendo el formato original de tokenizer `[lang_code] X [eos]`.

La arquitectura subyacente es un transformer encoder-decoder de tipo BART/mBART con 12 capas en encoder y 12 en decoder, entrenado originalmente con preentrenamiento multilingue y fine-tuning para traduccion. La licencia es MIT, lo que facilita su uso comercial, aunque el rendimiento fuera del birmano se degrada por la poda del vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART, seq2seq) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (mBART-50 original: 1024 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar de transformers) |
| Idiomas soportados | Birmano (`my`) como idioma objetivo; se conservan los 52 codigos de idioma de mBART-50, pero el rendimiento fuera del birmano puede degradarse |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/mbart-large-50`, un transformer encoder-decoder de 12 capas en cada bloque con atencion completa y embeddings posicionales aprendidos, preentrenado de forma multilingue sobre 50 idiomas y posteriormente fine-tuneado para traduccion supervisada. La innovacion de esta variante no esta en el entrenamiento sino en la poda del vocabulario: se usaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para minar la frecuencia de tokens en birmano y conservar solo los 32.768 tokens mas relevantes, reduciendo el vocabulario un 86,90 %.

Esta reduccion afecta principalmente a la matriz de embeddings compartida entre encoder y decoder y a la proyeccion final del decoder, que en el modelo original representan una parte muy sustancial de los 611 millones de parametros. No se ha realizado un reentrenamiento completo tras la poda segun la informacion disponible; el autor indica que el modelo podado deberia comportarse de forma similar al original para birmano, con una huella de memoria mucho menor. Se mantienen los 52 codigos de idioma y el token `<mask>`, y el formato de tokenizer original `[lang_code] X [eos]`.

## Capacidades

- Generacion de texto seq2seq y traduccion automatica, especialmente entre birmano y los demas idiomas cubiertos por mBART-50.
- Soporte de los 52 codigos de idioma originales de mBART-50 (`ar_AR` ... `sl_SI`) en el tokenizer.
- Generacion condicionada con token `<mask>` para tareas de denoising y relleno.
- Capacidad multilingue nominal, aunque degradada fuera del birmano por la poda del vocabulario.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido.
- No se documenta soporte de vision, audio ni multimodalidad.
- Compatible con la libreria `transformers` y con endpoints compatibles segun los tags del Hub.

## Casos de uso

- Traduccion birmano-ingles y ingles-birmano en produccion: el modelo conserva la arquitectura mBART-50 completa y el codigo de idioma `my`, por lo que puede usarse como traductor seq2seq con una huella de memoria un 36 % menor que el modelo original.
- Traduccion birmano a otros idiomas de la familia mBART-50: util en plataformas de contenido regional que necesitan cubrir birmano con un unico modelo y un presupuesto de VRAM ajustado.
- Despliegue en entornos con GPU de gama media: al reducir el vocabulario a 32.768 tokens, la matriz de embeddings y la proyeccion de salida se reducen drasticamente, lo que permite servir el modelo en GPUs consumer con cuantizacion.
- Sistemas de subtitulado o localizacion de contenido para mercados de Myanmar: el modelo puede integrarse en pipelines de traduccion por lotes con `transformers` y procesar documentos largos divididos en segmentos.
- Generacion condicionada con `<mask>` para tareas de relleno de texto en birmano, como correccion o completado de plantillas.
- Investigacion en tecnicas de trimming de vocabulario: el modelo sirve como caso reproducible para estudiar el impacto de la poda de vocabulario en modelos multilingues seq2seq, con dataset y blog de referencia publicados.
- Fine-tuning especifico para dominios birmanos (legal, medico, e-commerce): al tener menos parametros y un vocabulario compacto, el ajuste fino es mas rapido y consume menos memoria que el mBART-50 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,5 GB solo para pesos (388 millones de parametros), mas overhead de activaciones y KV cache; en la practica, entre 2 y 3 GB.
- VRAM estimada en fp16/bf16: alrededor de 0,8 GB de pesos, con un total practico de 1,5 a 2 GB.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 0,4 GB de pesos, con un total inferior a 1 GB.
- GPU recomendadas: cabe holgadamente en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en GPUs de 4 GB; para despliegue en servidor, A100, H100 o L4 son mas que suficientes.
- Opciones de despliegue: `transformers` (libreria indicada en el Hub), servidores compatibles con endpoints del Hub, y cuantizacion estandar de transformers; no se documenta soporte especifico de llama.cpp, Ollama, vLLM o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/mbart-large-50-mya-32768` | 388.411.392 | 32.768 | Birmano (objetivo); 52 codigos conservados | MIT | Hugging Face |
| `facebook/mbart-large-50` | 611.129.542 | 250.054 | 50 idiomas | MIT | Hugging Face |
| `facebook/mbart-large-50-many-to-many-mmt` | no disponible en la informacion | no disponible | 50 idiomas | MIT | Hugging Face |
| `facebook/nllb-200-distilled-600M` | no disponible en la informacion | no disponible | 200 idiomas | CC-BY-NC 4.0 (no comercial) | Hugging Face |

La ventaja principal frente a `facebook/mbart-large-50` es el menor tamano (36,44 % menos parametros) y la licencia MIT, que permite uso comercial. Frente a NLLB-200, la licencia MIT es una ventaja relevante para produccion comercial, aunque NLLB cubre mas idiomas.

## Limitaciones y advertencias

- El rendimiento fuera del birmano puede degradarse significativamente, ya que se eliminaron tokens del vocabulario poco frecuentes en el idioma objetivo.
- Riesgo de alucinacion y errores de traduccion inherente a los modelos seq2seq, especialmente en textos largos o dominios especializados.
- La poda del vocabulario puede afectar a la tokenizacion de nombres propios, prestamos y terminos tecnicos en birmano que no estaban representados en los 200.000 textos usados para el minado.
- No se han publicado benchmarks que validen la calidad de traduccion tras la poda; el autor solo afirma que "deberia comportarse de forma similar" al original.
- La longitud de contexto no se especifica en la informacion proporcionada; el mBART-50 original tiene 1024 tokens, lo que limita documentos largos.
- El modelo tiene muy pocas descargas (24) y 0 likes en el Hub, por lo que no hay evidencia comunitaria de uso en produccion.
- Licencia MIT: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones del modelo base `facebook/mbart-large-50`.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, por lo que no es adecuado para tareas agenticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-mya-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401
- Imagen de estadisticas del trimming: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/mbart-large-50-32768.png
