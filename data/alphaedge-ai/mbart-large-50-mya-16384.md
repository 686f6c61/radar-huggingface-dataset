# alphaedge-ai/mbart-large-50-mya-16384

## Resumen

`alphaedge-ai/mbart-large-50-mya-16384` es una version reducida mediante trimming del modelo multilingue `facebook/mbart-large-50` de Meta AI, optimizada para el idioma birmano (codigo `my`). El autor, alphaedge-ai, ha recortado el vocabulario original de 250.054 tokens a 16.384, eliminando los tokens poco frecuentes en birmano, lo que reduce el numero de parametros de 611.129.542 a 371.617.792 (un 39,19% menos) y el tamano del repositorio a 3,2 GB.

El modelo conserva la arquitectura seq2seq de mBART-50, los 52 codigos de idioma originales y el token `<mask>`, ademas del formato de tokenizer `[lang_code] X [eos]`. La motivacion practica es reducir la huella de memoria y el coste de despliegue para tareas de traduccion y generacion de texto en birmano, manteniendo un rendimiento esperado similar al modelo original en ese idioma. La licencia es MIT y el modelo esta publicado en formato safetensors compatible con la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq, mBART) |
| Parametros totales | 371.617.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | birmano (`my`); se conservan los 52 codigos de idioma de mBART-50 pero el rendimiento en otros idiomas puede degradarse |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura seq2seq de mBART-50 (Vaswani et al., 2017; Tang et al., 2020), un transformer encoder-decoder preentrenado de forma multilingue con denoising y fine-tuning supervisado sobre datos de traduccion. En esta variante no se ha reentrenado el modelo: se ha aplicado la tecnica de trimming descrita por Loick Bourdois et al. (2026), que consiste en construir un vocabulario reducido de 16.384 tokens a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming` y eliminar del modelo los embeddings y la matriz de salida correspondientes a los tokens descartados.

El recorte afecta unicamente a las capas de embedding y a la proyeccion de salida del vocabulario, por lo que el resto de pesos del transformer permanece intacto. El resultado es un modelo un 39,19% mas pequeno con un vocabulario un 93,45% mas pequeno que el original. No se documenta en la model card el uso de RLHF, DPO ni otras tecnicas de alineacion adicionales.

## Capacidades

- Generacion de texto y traduccion automatica en birmano, con el formato de tokenizer original de mBART-50 (`[lang_code] X [eos]`).
- Traduccion multilingue potencial gracias a la conservacion de los 52 codigos de idioma de mBART-50, aunque el rendimiento fuera del birmano puede ser inferior al del modelo original.
- Rellenado de texto enmascarado mediante el token `<mask>`.
- Generacion condicionada por idioma (language-conditioned generation) usando los codigos `ar_AR`, `en_XX`, `my_MM`, etc.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Traduccion automatica birmano-ingles y ingles-birmano: el modelo puede emplearse como sistema de traduccion en pipelines de localizacion de contenido, aprovechando el formato `[lang_code] X [eos]` y la reduccion de memoria para servir en GPUs mas pequenas que las necesarias para el mBART-50 completo.
- Traduccion birmano-espanol o birmano-frances: aunque el rendimiento en otros idiomas puede degradarse, el modelo conserva los codigos de idioma y puede usarse como base para fine-tuning en pares con birmano.
- Generacion aumentada por recuperacion (RAG) en birmano: el modelo puede generar respuestas a partir de contexto recuperado en birmano, con un footprint de 3,2 GB que facilita el despliegue en entornos con memoria limitada.
- Clasificacion y etiquetado de textos en birmano: mediante fine-tuning de la cabeza de clasificacion sobre el encoder, aprovechando que el vocabulario reducido acelera el preprocesamiento y reduce el coste de embedding.
- Resumen de documentos en birmano: el modelo seq2seq puede fine-tunearse para resumen extractivo/abstractivo de noticias y documentos legales en birmano.
- Sistemas de atencion al cliente en birmano: generacion de respuestas multi-turno en birmano con un modelo ligero que cabe en GPUs de consumo.
- Prototipado e investigacion en PLN birmano: base de bajo coste para experimentos de traduccion, parafraseo y reescritura en un idioma con pocos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta metricas de tamano (parametros y vocabulario) y no incluye evaluaciones de BLEU, MMLU, HumanEval ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,5 GB de pesos (371,6 M parametros x 4 bytes), mas overhead de activaciones y tokenizer.
- VRAM estimada en fp16/bf16: aproximadamente 0,75 GB de pesos, mas overhead.
- VRAM estimada en int8: aproximadamente 0,4 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en fp16; RTX 3060, RTX 4070, RTX 4090, A100, H100 son suficientes y sobradas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1660, RTX 3060, RTX 4060, etc.) e incluso en CPU con llama.cpp o similar.
- Opciones de despliegue: `transformers` (libreria nativa), vLLM (soporte seq2seq limitado), TGI, ONNX Runtime, y conversiones a GGUF mediante llama.cpp para despliegue en CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-mya-16384 | 371,6 M | no disponible | birmano (52 codigos conservados) | MIT | Hugging Face |
| facebook/mbart-large-50 | 611,1 M | no disponible | 50 idiomas | MIT | Hugging Face |
| facebook/mbart-large-50-many-to-many-mmt | 611,1 M | no disponible | 50 idiomas | MIT | Hugging Face |
| Helsinki-NLP/opus-mt-my-en | no disponible | no disponible | birmano-ingles | CC-BY-4.0 | Hugging Face |

El modelo trimmed reduce un 39,19% los parametros respecto a `facebook/mbart-large-50` a costa de un vocabulario mucho mas pequeno (16.384 vs 250.054 tokens), lo que lo hace mas adecuado para despliegue en birmano pero potencialmente peor en otros idiomas. Frente a `opus-mt-my-en`, el modelo de alphaedge-ai es multilingue y seq2seq generico, mientras que opus-mt esta especializado en un unico par de idiomas.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del birmano puede degradarse significativamente, ya que se eliminaron tokens poco frecuentes en birmano que podrian ser utiles en otros idiomas.
- La model card no documenta evaluaciones cuantitativas (BLEU, chrF, etc.) que respalden el rendimiento esperado.
- No se documenta la longitud de contexto soportada; mBART-50 original usa 1024 tokens, pero no se confirma en esta ficha.
- Riesgo de alucinacion inherente a los modelos generativos seq2seq, especialmente en traduccion de textos largos o con terminologia especializada.
- La licencia MIT permite uso comercial, pero el modelo base `facebook/mbart-large-50` tambien es MIT, por lo que no hay restricciones adicionales conocidas.
- El modelo no ha sido fine-tuneado para tareas especificas (tool calling, agentes, etc.); su uso en produccion requiere evaluacion previa en el dominio objetivo.
- El dataset de mineria (`lbourdois/fineweb-2-trimming`) y el proceso de trimming pueden introducir sesgos derivados de la distribucion de textos utilizada para seleccionar el vocabulario.
- No se documenta soporte de cuantizacion oficial; las conversiones a GGUF o int8 son responsabilidad del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-mya-16384
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401
