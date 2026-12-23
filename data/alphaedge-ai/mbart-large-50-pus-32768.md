# alphaedge-ai/mbart-large-50-pus-32768

## Resumen

`alphaedge-ai/mbart-large-50-pus-32768` es una version recortada ("trimmed") de `facebook/mbart-large-50`, un modelo seq2seq multilingue basado en la arquitectura mBART-50 de Facebook AI. El autor, alphaedge-ai, ha reducido el vocabulario original de 250.054 tokens a 32.768 tokens mediante la tecnica de trimming documentada por Hugging Face, con el objetivo de optimizar el modelo para el idioma pastun (codigo `ps`).

El resultado es un modelo un 36,44% mas pequeno en numero de parametros (388.411.392 frente a 611.129.542 del original) y con una huella de memoria notablemente menor, manteniendo los 52 codigos de idioma de mBART-50 y el token `<mask>` con el formato de tokenizer original (`[lang_code] X [eos]`). La reduccion del vocabulario es del 86,90%.

Es relevante para desarrolladores que necesiten desplegar traduccion o generacion de texto en pastun con recursos limitados, ya que el modelo original de 611M parametros puede resultar excesivo en entornos con poca memoria. La contrapartida es que el rendimiento en otros idiomas distintos del pastun puede degradarse, ya que se eliminaron tokens poco frecuentes en el idioma seleccionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base es cuantizado por trimming de vocabulario) |
| Idiomas soportados | pastun (`ps`); se conservan los 52 codigos de idioma de mBART-50 |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mBART-50 de `facebook/mbart-large-50`: un transformer encoder-decoder preentrenado de forma multilingue con denoising autoencoding y fine-tuning para traduccion extensible entre 50 idiomas. El paper de referencia es "Multilingual Translation with Extensible Multilingual Pretraining and Finetuning" (Tang et al., 2020, arXiv:2008.00401).

La innovacion principal de esta variante es el trimming de vocabulario: se minaron 20.690 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens mas relevantes para el pastun y se redujo el vocabulario de 250.054 a 32.768 tokens. No se realizo un reentrenamiento completo del modelo; se trata de una poda del vocabulario y de las matrices de embeddings asociadas. No se dispone de informacion sobre datos adicionales de entrenamiento, RLHF o DPO en la model card.

## Capacidades

- Generacion de texto seq2seq (text2text-generation) en pastun.
- Traduccion entre el pastun y otros idiomas, siempre que los tokens necesarios esten presentes en el vocabulario recortado.
- Conserva los 52 codigos de idioma de mBART-50 y el token `<mask>`, lo que permite usar el formato de prompt original `[lang_code] X [eos]`.
- Capacidad multilingue residual: el modelo puede procesar otros idiomas, aunque con posible degradacion por la eliminacion de tokens.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion pastun-espanol o pastun-ingles en aplicaciones de atencion al ciudadano: el modelo puede generar traducciones seq2seq usando los codigos de idioma de mBART-50, con una huella de memoria reducida respecto al original.
- Sistemas de traduccion embebidos en entornos con GPU de gama media: al tener 388M parametros, cabe en GPUs consumer con cuantizacion adecuada, lo que facilita despliegues en dispositivos con recursos limitados.
- Procesamiento de contenido en pastun para medios digitales: resumen o reescritura de articulos en pastun usando el pipeline text2text-generation.
- Investigacion linguistica sobre pastun: el modelo recortado permite experimentar con vocabularios reducidos y analizar el impacto del trimming en tareas downstream.
- Clasificacion o etiquetado de textos en pastun mediante fine-tuning ligero: el menor tamano del modelo reduce el coste de ajuste fino en tareas especificas.
- Prototipado rapido de pipelines de traduccion multilingue con soporte para pastun: al conservar los 52 codigos de idioma, se puede integrar en flujos existentes de mBART-50 sin cambiar el formato de prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas como BLEU, MMLU, HumanEval ni GSM8K para este modelo recortado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en precision completa (fp32) segun el tamano del repo; alrededor de 0,8 GB en fp16/bf16 y menos de 0,5 GB con cuantizacion de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; RTX 3060, RTX 4090, A100 o H100 son mas que suficientes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1650, RTX 2060, RTX 3060, etc.) con cuantizacion o fp16.
- Opciones de despliegue: transformers (libreria nativa), vLLM, TGI, llama.cpp (si se convierte a GGUF), Ollama (mediante conversion). No se documentan opciones especificas en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-pus-32768 | 388M | no disponible | ps (52 codigos conservados) | MIT | Hugging Face |
| facebook/mbart-large-50 | 611M | no disponible | 50 idiomas | MIT | Hugging Face |
| facebook/mbart-large-50-many-to-many-mmt | 611M | no disponible | 50 idiomas | MIT | Hugging Face |
| Helsinki-NLP/opus-mt-ps-en | no disponible | no disponible | ps-en | no disponible | Hugging Face |

El modelo recortado ofrece un 36,44% menos de parametros que el mBART-50 original, a cambio de un vocabulario mucho mas reducido que puede penalizar el rendimiento en idiomas distintos del pastun. Frente a modelos de traduccion especificos como opus-mt-ps-en, la ventaja es la conservacion de los 52 codigos de idioma y el formato estandar de mBART-50.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del pastun puede degradarse significativamente, ya que se eliminaron tokens poco frecuentes en el idioma seleccionado.
- Riesgo de alucinacion inherente a los modelos seq2seq de traduccion y generacion de texto; no se han publicado evaluaciones de fidelidad.
- La longitud de contexto no esta documentada en la model card; se desconoce si se mantiene la del mBART-50 original.
- La licencia MIT permite uso comercial, pero el modelo base `facebook/mbart-large-50` tambien es MIT, por lo que no hay restricciones adicionales conocidas.
- El modelo tiene solo 27 descargas y 0 likes en el momento de la consulta, lo que indica una validacion limitada por parte de la comunidad.
- No se han publicado benchmarks que confirmen que el rendimiento en pastun sea equivalente al del modelo original, pese a que la model card afirma que "deberia rendir de forma similar".
- El pipeline no esta disponible en los metadatos del Hub, lo que puede requerir configuracion manual al cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-pus-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART-50: https://arxiv.org/abs/2008.00401
