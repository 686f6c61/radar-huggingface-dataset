# alphaedge-ai/mbart-large-50-est-32768

## Resumen

`alphaedge-ai/mbart-large-50-est-32768` es una version recortada (trimmed) de `facebook/mbart-large-50`, el modelo seq2seq multilingue de traduccion y generacion de texto de Meta AI presentado en 2020. La modificacion consiste en reducir el vocabulario original de 250.054 tokens a 32.768, conservando los 52 codigos de idioma de mBART-50 y el token `<mask>`, lo que rebaja el numero de parametros de 611.129.542 a 388.411.392 (un 36,44% menos) y reduce el consumo de memoria.

El recorte se ha orientado al estonico (etiqueta de idioma `et`), mediante la metodologia de trimming descrita por Loick Bourdois, que mina los tokens mas frecuentes de un corpus especifico y elimina del vocabulario los que no se usan. El resultado es un modelo de traduccion y text2text-generation con arquitectura transformer encoder-decoder, licencia MIT y pesos en safetensors, compatible con la libreria `transformers`.

Su relevancia practica es acotada pero clara: sirve como alternativa ligera a mBART-50 para tareas de traduccion y generacion en estonico, con una huella de parametros un 36% menor, a costa de degradar el rendimiento en el resto de idiomas del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq, familia mBART-50) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el recorte de vocabulario no es una cuantizacion numerica) |
| Idiomas soportados | Estonico (`et`) como idioma objetivo; se conservan los 52 codigos de idioma de mBART-50, pero el autor advierte de que el rendimiento puede degradarse en otros idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Vocabulario | 32.768 tokens (frente a 250.054 del original; reduccion del 86,90%) |
| Modelo base | facebook/mbart-large-50 |
| Libreria | transformers |
| Tamano del repositorio | 3,5 GB |
| Dataset de minado | lbourdois/fineweb-2-trimming (200.000 textos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de mBART-50: un transformer encoder-decoder con atencion completa, preentrenado con objetivos de denoising multilingue sobre texto en 50 idiomas y posteriormente afinado para traduccion multilingue. El formato de entrada esperado mantiene la convencion original de mBART-50, `[lang_code] X [eos]`, con los 52 codigos de idioma disponibles y el token `<mask>` preservado.

La unica modificacion respecto al modelo base es el recorte de vocabulario. Se usaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para minar la frecuencia de tokens y quedarse con los 32.768 mas relevantes para el estonico, eliminando el resto de la matriz de embeddings y de la capa de salida. No se ha realizado un reentrenamiento completo del modelo tras el recorte segun la informacion disponible; el autor indica que el modelo recortado deberia comportarse de forma similar al original en el idioma objetivo. No se detallan datos sobre RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Traduccion automatica y generacion de texto seq2seq (pipeline text2text-generation).
- Traduccion hacia y desde estonico con el codigo de idioma `et`.
- Soporte nominal de los 52 codigos de idioma de mBART-50, aunque con calidad previsiblemente degradada fuera del estonico.
- Tareas de denoising y relleno de texto con el token `<mask>`.
- No se documenta soporte de tool calling, function calling ni comportamiento de agentes.
- No se documenta modo de razonamiento (thinking), vision ni audio.
- Capacidades multilingues limitadas en la practica al idioma objetivo del recorte.

## Casos de uso

- Traduccion estonico-espanol y espanol-estonico en sitios web o documentacion: el modelo acepta el codigo de idioma de origen y destino en el formato `[lang_code] X [eos]`, lo que permite integrarlo en un pipeline de traduccion por lotes con `transformers`.
- Localizacion de contenidos de producto para el mercado estonico: al tener un vocabulario reducido a 32.768 tokens, la memoria necesaria es menor y el despliegue en infraestructura modesta resulta mas viable que con mBART-50 completo.
- Procesamiento de textos administrativos o legales en estonico: tareas de resumen extractivo o generacion de respuestas a partir de documentos, aprovechando la naturaleza encoder-decoder del modelo.
- Normalizacion y limpieza de texto en estonico: relleno de huecos con `<mask>` y reconstruccion de fragmentos corruptos en corpus de entrenamiento.
- Generacion de subtitulos o traduccion de transcripciones: el modelo puede traducir segmentos cortos de audio transcrito en estonico a otro idioma en un flujo por lotes.
- Prototipado de investigacion sobre trimming de vocabulario: sirve como caso reproducible para evaluar el impacto del recorte de vocabulario en calidad de traduccion, dado que el dataset de minado y la metodologia estan publicados.
- Despliegue en entornos con GPU consumer: con 388 millones de parametros y pesos safetensors, cabe en GPUs de gama media para inferencia por lotes, aunque no se publican cifras de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas estructurales del recorte: reduccion del vocabulario del 86,90% y de parametros del 36,44%.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB solo de pesos (388 millones de parametros), mas overhead de activaciones y tokenizer.
- VRAM estimada en fp16/bf16: aproximadamente 0,8 GB de pesos, mas overhead.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia por lotes pequenos; A100, H100 o RTX 4090 sobran para este tamano.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060 o superiores; tambien en CPU con cuantizacion o en fp32 con suficiente RAM.
- Opciones de despliegue: `transformers` (libreria declarada), servidores de inferencia compatibles con modelos seq2seq; no se documenta soporte especifico de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-est-32768 | 388,4 M | 32.768 | Estonico (objetivo); 52 codigos conservados | MIT | no disponible |
| facebook/mbart-large-50 | 611,1 M | 250.054 | 50 idiomas | MIT | no disponible |
| facebook/mbart-large-50-many-to-many-mmt | no disponible en la informacion | no disponible | 50 idiomas | MIT | no disponible |
| Helsinki-NLP/opus-mt-et-es (familia Marian) | no disponible en la informacion | no disponible | par estonico-espanol | no disponible | no disponible |

La comparativa directa mas relevante es con el modelo base: el recorte reduce parametros un 36,44% y vocabulario un 86,90%, a cambio de perder cobertura lexica fuera del estonico. Frente a modelos de traduccion dedicados por par de idiomas (familia Marian/OPUS), el modelo conserva la flexibilidad de los codigos de idioma de mBART-50 pero con un vocabulario mucho mas pequeno.

## Limitaciones y advertencias

- El rendimiento fuera del estonico puede degradarse notablemente, ya que se eliminaron tokens poco frecuentes en el corpus de minado y no se garantiza la cobertura lexica de otros idiomas.
- Riesgo de alucinacion y de traducciones incorrectas en terminos tecnicos o nombres propios que hayan quedado fuera del vocabulario de 32.768 tokens.
- No se han publicado evaluaciones de calidad (BLEU, chrF, MMLU u otras) que respalden el comportamiento del modelo recortado.
- La longitud de contexto no esta documentada en la informacion proporcionada; no debe asumirse la del modelo base sin verificar.
- El modelo no ha sido reentrenado tras el recorte segun la informacion disponible, por lo que los embeddings de los tokens conservados pueden no estar perfectamente alineados con la nueva matriz.
- La licencia MIT permite uso comercial, pero el modelo base y el dataset de minado tienen sus propias condiciones que conviene revisar.
- El numero de descargas (25) y likes (0) indica un modelo practicamente sin validacion comunitaria.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para flujos que requieran esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-est-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mBART: https://arxiv.org/abs/2008.00401
