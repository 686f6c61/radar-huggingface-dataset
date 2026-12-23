# alphaedge-ai/mbart-large-50-tel-32768

## Resumen
`alphaedge-ai/mbart-large-50-tel-32768` es una versión podada (trimmed) de `facebook/mbart-large-50`, un modelo seq2seq multilingüe basado en la arquitectura mBART-50. El autor, alphaedge-ai, ha reducido el vocabulario original de 250.054 tokens a 32.768, conservando los 52 códigos de idioma y el token `<mask>` de mBART-50, con el objetivo de optimizar el modelo para el idioma telugu (`te`) y reducir su huella de memoria.

La poda del vocabulario reduce el número de parámetros de 611.129.542 a 388.411.392 (un 36,44 % menos) y el tamaño del repositorio a 1,6 GB. El proceso de minería de tokens se realizó sobre 200.000 textos del conjunto de datos `lbourdois/fineweb-2-trimming`. El modelo es relevante para despliegues en entornos con memoria limitada que trabajen exclusivamente con telugu, aunque pierde cobertura multilingüe al eliminar tokens poco frecuentes en otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el proceso de trimming no es cuantizacion) |
| Idiomas soportados | telugu (`te`) como idioma objetivo; se conservan los 52 códigos de idioma de mBART-50 |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura mBART-50 de `facebook/mbart-large-50`: un transformer encoder-decoder preentrenado de forma multilingüe con denoising autoencoding y ajustado para traducción multilingüe (Tang et al., 2020, arXiv:2008.00401). No se ha realizado un reentrenamiento completo; la modificación consiste en una poda del vocabulario (trimming) que elimina los tokens menos relevantes para el telugu y conserva los 52 códigos de idioma originales (`ar_AR` … `sl_SI`) y el token `<mask>`, manteniendo el formato de tokenizador `[lang_code] X [eos]`.

La selección de tokens se basó en la minería sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. El resultado es un vocabulario de 32.768 tokens (una reducción del 86,90 % respecto al original) y una matriz de embeddings y proyección de salida mucho más pequeña, lo que explica la reducción del 36,44 % en parámetros totales. No se dispone de información sobre datos de ajuste fino adicional, RLHF o DPO.

## Capacidades
- Generación de texto seq2seq (text2text-generation) en telugu.
- Traducción entre el telugu y los idiomas cubiertos por los códigos de idioma conservados de mBART-50, aunque el rendimiento en idiomas distintos del telugu puede degradarse por la poda del vocabulario.
- Tokenizador compatible con el formato original de mBART-50 (`[lang_code] X [eos]`).
- Compatible con la librería `transformers` y con endpoints de Hugging Face (`endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso
- Traducción automática telugu-inglés y telugu-hindi en entornos con memoria limitada: el modelo conserva los códigos de idioma de mBART-50 y reduce el tamaño de pesos a 388 M de parámetros, lo que permite desplegarlo en GPUs de gama media.
- Generación de resúmenes y paráfrasis en telugu: al ser un modelo seq2seq, puede ajustarse con datos etiquetados de telugu para tareas de resumen o reescritura.
- Procesamiento de contenido web en telugu a gran escala: el tamaño reducido del vocabulario acelera la tokenización y reduce el coste de almacenamiento de embeddings en pipelines de ingesta.
- Ajuste fino específico para telugu: sirve como punto de partida más ligero que el mBART-50 original para fine-tuning en tareas downstream (clasificación, extracción, traducción) con presupuesto de cómputo reducido.
- Despliegue en CPU o GPUs de consumo: con 1,6 GB en safetensors, es viable en entornos sin GPU dedicada para inferencia por lotes de baja latencia.
- Investigación sobre poda de vocabulario: el modelo sirve como caso de estudio reproducible del método de trimming aplicado a modelos multilingües, con métricas de reducción documentadas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB de pesos más overhead de activaciones; en fp16/bf16, alrededor de 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16 (por ejemplo, GTX 1650, RTX 3050); para lotes grandes, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en GPUs con 2 GB o más de VRAM en fp16.
- Opciones de despliegue: `transformers` (biblioteca nativa), endpoints de Hugging Face; no se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-tel-32768 | 388.411.392 | no disponible | te (objetivo), 52 códigos conservados | MIT | Hugging Face |
| facebook/mbart-large-50 | 611.129.542 | no disponible | 50 idiomas | MIT | Hugging Face |
| facebook/mbart-large-50-many-to-many-mmt | no disponible | no disponible | 50 idiomas | MIT | Hugging Face |

El modelo podado reduce un 36,44 % los parámetros respecto a `facebook/mbart-large-50`, a costa de perder cobertura de vocabulario para idiomas distintos del telugu. Frente a `mbart-large-50-many-to-many-mmt`, que está ajustado específicamente para traducción multilingüe, esta versión podada no documenta ajuste fino de traducción y su rendimiento en tareas multilingües no está medido.

## Limitaciones y advertencias
- La poda del vocabulario elimina tokens poco frecuentes en otros idiomas, por lo que el rendimiento en idiomas distintos del telugu puede degradarse significativamente.
- No se han publicado benchmarks que verifiquen que el rendimiento en telugu sea equivalente al del modelo original, pese a la afirmación de la model card.
- Riesgo de alucinación inherente a los modelos seq2seq generativos; no se documentan medidas de mitigación.
- La licencia MIT permite uso comercial, pero el modelo base `facebook/mbart-large-50` también es MIT, por lo que no hay restricciones adicionales conocidas.
- No se documenta longitud de contexto máxima; debe verificarse en la configuración del modelo antes de usarlo en producción con secuencias largas.
- El modelo tiene 29 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No se documenta soporte de cuantización (GGUF, GPTQ, AWQ); el despliegue en formatos optimizados requeriría conversión manual.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-tel-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART-50: https://arxiv.org/abs/2008.00401
