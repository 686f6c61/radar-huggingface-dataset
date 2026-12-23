# alphaedge-ai/mbart-large-50-slk-32768

## Resumen

mbart-large-50-slk-32768 es una version podada (trimmed) de facebook/mbart-large-50, desarrollada por alphaedge-ai y optimizada para el idioma eslovaco (sk) mediante la reduccion del vocabulario del tokenizador. El modelo conserva la arquitectura original mBART-50 (transformer encoder-decoder de tipo seq2seq para text2text-generation) pero reduce el vocabulario de 250.054 a 32.768 tokens, lo que elimina el 86,90% de las entradas del vocabulario y reduce el numero de parametros un 36,44%, pasando de 611.129.542 a 388.411.392 parametros.

El objetivo es obtener un modelo con una huella de memoria notablemente menor y un rendimiento similar al original para el idioma eslovaco, a costa de perder cobertura en otros idiomas cuyos tokens fueron eliminados. Se mantienen los 52 codigos de idioma de mBART-50 (de `ar_AR` a `sl_SI`) y el token `<mask>`, con el formato de tokenizador original `[lang_code] X [eos]`. El modelo se publica con licencia MIT y formato safetensors, listo para su uso con la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50, seq2seq) |
| Parametros totales | 388.411.392 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base esta marcado como quantized en los metadatos) |
| Idiomas soportados | eslovaco (sk); se conservan los 52 codigos de idioma de mBART-50 |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mBART-50 descrita en el paper de Tang et al. (2020): un transformer encoder-decoder multilingue preentrenado con denoising y disenado para traduccion y generacion de texto condicionada por codigo de idioma. La innovacion de esta version es el proceso de trimming aplicado al vocabulario: se minaron 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes para el eslovaco, reduciendo el vocabulario de 250.054 a 32.768 tokens.

No se dispone de informacion sobre datos de entrenamiento adicionales, numero de tokens de preentrenamiento, ni sobre tecnicas de ajuste como RLHF o DPO en la informacion proporcionada. El modelo base fue publicado por Facebook (Meta) y esta version podada por alphaedge-ai; la model card indica que deberia comportarse de forma similar al original para eslovaco, pero puede degradarse en otros idiomas.

## Capacidades

- Generacion de texto condicionada por codigo de idioma (formato `[lang_code] X [eos]`).
- Traduccion y tareas seq2seq (text2text-generation) con el token `<mask>` disponible.
- Soporte multilingue limitado: se conservan los 52 codigos de idioma de mBART-50, aunque la calidad fuera del eslovaco puede verse afectada por la eliminacion de tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento, vision ni audio.

## Casos de uso

- Traduccion eslovaco a otras lenguas: el modelo conserva los codigos de idioma de mBART-50 y puede usarse para traducir desde eslovaco hacia los idiomas soportados, aunque la calidad en destinos no eslovacos puede degradarse por el vocabulario reducido.
- Generacion de texto en eslovaco: resumenes, parafraseo y reescritura de documentos en eslovaco con una huella de memoria un 36,44% menor que el modelo original.
- Despliegue en entornos con memoria limitada: al reducir parametros y vocabulario, es adecuado para servir en infraestructura con GPU de menor capacidad o para ejecucion en CPU.
- Procesamiento por lotes de corpus eslovacos: generacion de resumenes o normalizacion de texto en pipelines offline donde el ahorro de memoria y el throughput importan.
- Prototipado e investigacion: base ligera para experimentos de fine-tuning en eslovaco sin cargar el modelo completo de 611M parametros.
- Educacion y demos: ejecucion local en portatiles o entornos sin GPU dedicada gracias a su tamano reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 388M parametros en fp32 se situaria en torno a 1,6 GB de pesos, y en fp16 alrededor de 0,8 GB (estimacion basada en el numero de parametros, no en datos publicados).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: si, por su tamano reducido (388M parametros), aunque no se especifican modelos concretos.
- Opciones de despliegue: transformers (libreria indicada en la model card); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-slk-32768 | 388.411.392 | 32.768 | no disponible | MIT | Hugging Face |
| facebook/mbart-large-50 | 611.129.542 | 250.054 | no disponible | MIT | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa es con el modelo base facebook/mbart-large-50: la version podada reduce un 36,44% los parametros y un 86,90% el vocabulario, a cambio de una posible perdida de rendimiento fuera del eslovaco.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se documenta; al ser un modelo seq2seq de traduccion/generacion, existe riesgo inherente de generacion incorrecta no evaluada.
- Limitaciones de contexto o idioma: el vocabulario reducido elimina tokens no frecuentes en eslovaco, por lo que el rendimiento en otros idiomas puede degradarse notablemente; la model card advierte explicitamente de este punto.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion; no se documentan restricciones adicionales.
- Caveats para produccion: no hay benchmarks publicados que validen la calidad frente al modelo original; el modelo tiene solo 26 descargas y 0 likes, por lo que su validacion comunitaria es practicamente inexistente. La model card usa `AutoModel` en el ejemplo de uso, pero el pipeline declarado es text2text-generation, lo que conviene verificar en integracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-slk-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401
