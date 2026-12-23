# alphaedge-ai/mbart-large-50-swh-32768

## Resumen

mbart-large-50-swh-32768 es una version podada (trimmed) de facebook/mbart-large-50, un modelo seq2seq multilingue basado en la arquitectura mBART-50. Lo publica el usuario alphaedge-ai y reduce el vocabulario original de 250.054 tokens a 32.768, lo que recorta el numero de parametros de 611.129.542 a 388.411.392 (un 36,44% menos) y el tamano en disco a 1,6 GB. El objetivo es optimizar el modelo para el idioma suajili (swh), manteniendo los 52 codigos de idioma originales y el token `<mask>`.

El podado se realizo mediante la tecnica de trimming descrita en el blog de Hugging Face, usando 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes del suajili. La reduccion del vocabulario disminuye la huella de memoria y acelera la inferencia, pero elimina tokens poco frecuentes de otros idiomas, por lo que el rendimiento fuera del suajili puede degradarse.

Es relevante para desarrolladores que necesitan desplegar traduccion o generacion de texto en suajili con un modelo seq2seq mas ligero que el original, bajo licencia MIT y compatible con el ecosistema transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50, seq2seq) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base figura como `quantized` en metadatos) |
| Idiomas soportados | swh (suajili); se conservan los 52 codigos de idioma de mBART-50 |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mBART-50 de facebook/mbart-large-50: un transformer encoder-decoder preentrenado de forma multilingue con denoising objectives y posteriormente afinado para traduccion entre 50 idiomas (paper arXiv:2008.00401). No se ha realizado un entrenamiento nuevo desde cero; el proceso es de podado del vocabulario (trimming).

El trimming se aplica sobre el vocabulario del tokenizer y las matrices de embeddings asociadas. Se usaron 200.000 textos del dataset lbourdois/fineweb-2-trimming para minar la frecuencia de tokens en suajili y conservar los 32.768 mas relevantes, junto con los 52 codigos de idioma y el token `<mask>`. Se mantiene el formato original del tokenizer `[lang_code] X [eos]`. El resultado reduce el vocabulario un 86,90% y los parametros un 36,44%.

## Capacidades

- Generacion de texto seq2seq (text2text-generation) en suajili.
- Traduccion entre el suajili y otros idiomas, siempre que los tokens necesarios sobrevivan al podado.
- Uso de los 52 codigos de idioma de mBART-50 para forzar el idioma de salida.
- Compatibilidad con la libreria transformers mediante `AutoModel` y `AutoTokenizer`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Traduccion suajili-ingles en aplicaciones web: el modelo acepta el codigo `swh` y puede integrarse en un pipeline de traduccion automatica con transformers, con un peso en disco de 1,6 GB.
- Localizacion de contenidos para mercados de Africa Oriental: util para traducir documentacion, interfaces o articulos al suajili con un modelo MIT de uso comercial sin restricciones.
- Generacion de resumenes o reescritura en suajili: al ser un modelo seq2seq, puede afinarse ligeramente para tareas de summarization en suajili con coste de computo reducido.
- Despliegue en entornos con memoria limitada: la reduccion del 36,44% en parametros permite ejecutar el modelo en GPUs de gama media o incluso en CPU para cargas por lotes.
- Investigacion sobre podado de vocabulario: sirve como referencia reproducible para estudiar el impacto del trimming en el rendimiento multilingue.
- Sistemas de atencion al cliente en suajili: puede emplearse como generador de respuestas o como modulo de traduccion previo a un LLM mayor, reduciendo el coste frente al mBART-50 completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: alrededor de 1,6 GB de pesos mas overhead de activaciones; en fp16/bf16 aproximadamente 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, RTX 3050, T4) es suficiente para inferencia en fp16.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo; tambien es viable en CPU para lotes pequenos.
- Opciones de despliegue: transformers (libreria nativa), y potencialmente ONNX o cuantizacion adicional mediante herramientas externas; no se documentan integraciones especificas con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-swh-32768 | 388.411.392 | 32.768 | no disponible | MIT | Podado para suajili |
| facebook/mbart-large-50 | 611.129.542 | 250.054 | no disponible | MIT | Modelo base original, multilingue completo |
| facebook/mbart-large-50-many-to-many-mmt | no disponible | no disponible | no disponible | MIT | Variante afinada para traduccion |

## Limitaciones y advertencias

- El podado elimina tokens poco frecuentes de otros idiomas; el rendimiento fuera del suajili puede degradarse significativamente.
- Riesgo de alucinacion y errores de traduccion inherente a modelos seq2seq de este tamano; no se han publicado evaluaciones especificas.
- La longitud de contexto no esta documentada en la ficha; conviene verificar la configuracion del modelo base (mBART-50 usa tipicamente 1024 tokens, aunque no se confirma aqui).
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Modelo con muy pocas descargas (18) y sin likes; no hay evidencia de validacion por la comunidad.
- El campo `pipeline` figura como no disponible; la integracion debe hacerse manualmente con `AutoModel` y `AutoTokenizer`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-swh-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401
