# alphaedge-ai/mt5-base-spa-32768

## Resumen

`alphaedge-ai/mt5-base-spa-32768` es una version recortada (trimmed) de `google/mt5-base` optimizada para espanol mediante reduccion del vocabulario. El modelo conserva la arquitectura encoder-decoder de tipo text-to-text de mT5 y reduce el vocabulario original de 250.112 tokens a 32.768, lo que disminuye el numero de parametros un 57,32% (de 582.401.280 a 248.560.896) y el tamano del repositorio a 2,0 GB.

La reduccion se realizo con el metodo de trimming descrito en el blog de Hugging Face, usando como corpus de mineria 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. Se mantienen los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original.

Su relevancia practica reside en que permite desplegar un modelo multilingue de la familia mT5 con una huella de memoria mucho menor para tareas en espanol, a costa de perder cobertura en otros idiomas cuyos tokens fueron eliminados del vocabulario. La model card no documenta un proceso de fine-tuning adicional sobre espanol: el ajuste consiste en la poda del vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5, text-to-text) |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | es (espanol) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 descrita en el paper arXiv:2010.11934 (Xue et al., 2021): un transformer encoder-decoder preentrenado con objetivo de denoising span-corruption y vocabulario SentencePiece. Sobre esa base, el autor aplico unicamente una poda del vocabulario (trimming) para espanol, reduciendo el tamano del vocabulario un 86,90% y el numero de parametros un 57,32%.

No se documenta en la informacion disponible ningun entrenamiento adicional, fine-tuning, RLHF ni DPO tras la poda. El proceso de mineria de tokens utilizo 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. Se conservan los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`, necesarios para el objetivo de denoising y para representar caracteres fuera del vocabulario reducido.

## Capacidades

- Generacion de texto condicionada (text-to-text) y tareas de relleno de mascara (pipeline `fill-mask` declarado en el Hub).
- Razonamiento y comprension de texto en espanol, limitado por el tamano base del modelo (248 M de parametros).
- Capacidades encoder-decoder utiles para traduccion, resumen, parafraseo y respuesta a preguntas en espanol.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al espanol; la model card advierte explicitamente de que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens poco frecuentes en el idioma seleccionado.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Relleno de mascara y autocompletado en espanol: el pipeline declarado es `fill-mask`, por lo que el modelo puede usarse para sugerir tokens en huecos de texto en aplicaciones de edicion asistida o correccion.
- Resumen de documentos en espanol: al ser un encoder-decoder text-to-text, puede generar resumenes de articulos, informes o correos con un coste de memoria muy inferior al de mT5-base completo.
- Traduccion y parafraseo dentro del ambito hispanohablante: util para normalizar o reformular textos en espanol en pipelines de preprocesado.
- Clasificacion y etiquetado de texto mediante fine-tuning: el modelo reducido sirve como base ligera para tareas downstream (analisis de sentimiento, clasificacion de tickets) con requisitos de VRAM menores.
- Respuesta a preguntas extractiva o generativa en espanol: adecuado para prototipos y entornos con recursos limitados donde no se justifica un modelo de mayor tamano.
- Despliegue en entornos con memoria restringida: con 248 M de parametros y pesos en safetensors, cabe en GPUs de consumo y en CPU para inferencia por lotes de baja latencia.
- Generacion aumentada por recuperacion (RAG) ligera: puede emplearse como generador de respuestas en espanol en sistemas RAG con presupuesto de hardware reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de tamano (vocabulario y parametros) y afirma que el modelo recortado "deberia comportarse de forma similar al original" con 32.768 tokens, sin aportar metricas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp32 (248 M de parametros x 4 bytes) y alrededor de 0,5 GB en fp16/bf16, mas overhead de activaciones y del tokenizador.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100 y H100 sin problemas.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna; tambien es viable en CPU.
- Opciones de despliegue: transformers (libreria declarada), y por ser un modelo estandar de la familia mT5 es compatible con servidores de inferencia basados en transformers como TGI o vLLM; no se documentan conversiones a GGUF ni a Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-spa-32768 | 248.560.896 | 32.768 | no disponible | Apache 2.0 | mT5-base podado para espanol |
| google/mt5-base | 582.401.280 | 250.112 | no disponible | Apache 2.0 | Modelo original multilingue |
| google/mt5-small | no disponible en la informacion | no disponible | no disponible | Apache 2.0 | Version menor de la familia mT5 |

La comparativa se limita a la familia mT5 porque la informacion proporcionada no incluye datos de otros modelos comparables. Frente a `google/mt5-base`, este modelo reduce parametros un 57,32% y vocabulario un 86,90%, a cambio de perder cobertura multilingue.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de mT5-base y de un corpus de mineria (fineweb-2), pueden heredarse sesgos del preentrenamiento original.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; al no haberse aplicado fine-tuning ni alineacion documentada, la fidelidad factual no esta garantizada.
- Limitaciones de contexto o idioma: el modelo esta optimizado solo para espanol; la model card advierte de que puede rendir mal en otros idiomas porque se eliminaron tokens de su vocabulario. La longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios.
- Caveats para produccion: no se han publicado benchmarks que validen el rendimiento tras el trimming; conviene evaluar en el dominio concreto antes de desplegar. El pipeline declarado es `fill-mask`, aunque la arquitectura mT5 es text-to-text, por lo que la integracion debe verificar la tarea real soportada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-spa-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
