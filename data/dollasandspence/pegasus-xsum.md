# DollasAndSpence/pegasus-xsum

## Resumen

`DollasAndSpence/pegasus-xsum` es una réplica publicada en Hugging Face del checkpoint `google/pegasus-xsum`, un modelo encoder-decoder de tipo Transformer (PEGASUS) especializado en resumen abstractivo de documentos en inglés. El modelo original fue desarrollado por Google Research (Zhang, Zhao, Saleh y Liu, diciembre de 2019) y este repositorio lo redistribuye con pesos en PyTorch, TensorFlow y JAX bajo el pipeline `summarization`.

PEGASUS se preentrena con una tarea auto-supervisada específica para resumen: se enmascaran frases clave del documento (gap sentences) y el modelo debe generarlas de forma abstractiva. El checkpoint `xsum` está ajustado para producir resúmenes extremadamente concisos de una sola frase a partir de artículos de noticias, lo que lo hace adecuado para escenarios de resumen tipo "headline" y no para resúmenes extensos.

El repositorio ocupa 9,1 GB (incluye pesos en varios formatos) y no registra descargas ni "likes" en el momento de la consulta. La licencia no está declarada en el repositorio, lo que supone un riesgo relevante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (PEGASUS) |
| Parametros totales | 568 M (arquitectura PEGASUS-base; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de entrada / 128 tokens de salida (configuracion estandar de PEGASUS-xsum; no explicito en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | no disponible en el repositorio |
| Formato de pesos | PyTorch, TensorFlow y JAX (tags `pytorch`, `tf`, `jax`) |

## Arquitectura y entrenamiento

PEGASUS es un Transformer encoder-decoder con atención completa. Su innovación principal es la tarea de preentrenamiento "Extracted Gap-sentences for Abstractive Summarization" (GSG): se seleccionan frases importantes del documento (por puntuación de importancia tipo ROUGE con el resumen de referencia o por criterios heurísticos) y se sustituyen por tokens de máscara; el decoder debe reconstruirlas. Este objetivo alinea el preentrenamiento con la tarea downstream de resumen mucho mejor que el enmascarado de tokens estilo BERT.

El checkpoint `xsum` corresponde al ajuste fino sobre el dataset XSum (artículos de la BBC con resúmenes de una frase). Según la model card, la variante "Mixed & Stochastic" del modelo PEGASUS se entrenó sobre una mezcla de C4 y HugeNews ponderada por número de ejemplos, durante 1,5 M de pasos en lugar de 500 k, con muestreo uniforme de la ratio de gap sentences entre el 15 % y el 45 %, ruido uniforme del 20 % sobre las puntuaciones de importancia y un tokenizador SentencePiece actualizado para codificar saltos de línea. No se indica en la información disponible si este checkpoint concreto incorpora esas mejoras o si proviene del `pegasus-large` original del paper.

## Capacidades

- Resumen abstractivo en inglés, con especial énfasis en resúmenes de una sola frase (estilo XSum).
- Generación de titulares y "headlines" a partir de artículos de noticias.
- Compresión de documentos largos (hasta el límite de contexto del modelo) en salidas breves.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.
- No dispone de modo "thinking", visión, audio ni otras modalidades.

## Casos de uso

- Generación automática de titulares para medios digitales: el modelo produce resúmenes de una frase a partir de artículos de noticias, alineado con el dominio XSum (BBC) sobre el que fue ajustado.
- Resumen de boletines y alertas informativas: útil para condensar comunicados o notas de prensa en una línea, reduciendo el tiempo de revisión editorial.
- Indexación y tagging de contenidos: generar una descripción corta por artículo para motores de búsqueda internos o sistemas de recomendación.
- Preprocesado en pipelines de análisis documental: reducir documentos a una frase representativa antes de pasarlos a un clasificador o a un sistema de recuperación.
- Resumen de actas o informes breves: aunque el ajuste es sobre noticias, el modelo puede comprimir textos informativos cortos en una frase.
- Prototipado de sistemas de resumen en investigación: al estar disponible en PyTorch, TensorFlow y JAX, sirve como baseline reproducible para comparar técnicas de resumen abstractivo.
- Generación de "snippets" para resultados de búsqueda: producir una frase resumen por documento recuperado.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por un tercero):

| Dataset | ROUGE-1 | ROUGE-2 | ROUGE-L | ROUGE-LSUM | Loss | Gen len |
|---|---|---|---|---|---|---|
| xsum (test) | 46,8623 | 24,4533 | 39,0548 | 39,0994 | 1,5717 | 22,8821 |
| cnn_dailymail 3.0.0 (test) | 22,2062 | 7,6701 | 15,4046 | 19,2182 | 2,6812 | 25,0234 |
| samsum (train) | 21,8096 | 4,2525 | 17,4469 | 18,8907 | 3,0317 | 20,3122 |

Los resultados en XSum son coherentes con el ajuste específico del checkpoint; los resultados en CNN/DailyMail y SAMSum son notablemente inferiores, lo que confirma que el modelo está especializado en resúmenes de una frase y no en resúmenes extensos ni en diálogo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,3 GB para 568 M de parámetros más buffers de atención; en fp16/bf16, en torno a 1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 y H100 funcionan sin problemas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: `transformers` (PyTorch/TF/JAX), `vLLM` (soporte limitado para encoder-decoder), `TGI`, `ONNX Runtime`, `TorchScript`. `llama.cpp` no es la vía natural para PEGASUS, aunque existen conversiones a GGUF de la comunidad no oficiales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `DollasAndSpence/pegasus-xsum` | 568 M (aprox.) | 512 | Resumen abstractivo en inglés (XSum) | No disponible | Hugging Face |
| `google/pegasus-xsum` | 568 M | 512 | Resumen abstractivo en inglés (XSum) | Apache 2.0 (modelo original de Google) | Hugging Face |
| `facebook/bart-large-cnn` | 406 M | 1024 | Resumen abstractivo en inglés (CNN/DailyMail) | MIT | Hugging Face |
| `google/flan-t5-base` | 250 M | 512 | Instrucciones y resumen en inglés | Apache 2.0 | Hugging Face |

El checkpoint `DollasAndSpence/pegasus-xsum` es funcionalmente idéntico a `google/pegasus-xsum`; la diferencia relevante es que el repositorio de Google declara licencia Apache 2.0 y está mantenido por el equipo de Hugging Face, mientras que este repositorio no declara licencia.

## Limitaciones y advertencias

- Licencia no declarada en el repositorio: no se puede asumir uso comercial sin verificar la licencia del modelo original (`google/pegasus-xsum`, Apache 2.0).
- Modelo especializado en resúmenes de una frase: produce salidas muy cortas y puede ser inadecuado para resúmenes extensos o estructurados.
- Solo inglés; no se declara soporte para otros idiomas.
- Ventana de contexto limitada (512 tokens), lo que restringe la longitud de los documentos de entrada.
- Riesgo de alucinación: como todo modelo generativo abstractivo, puede inventar información no presente en el texto fuente, especialmente con entradas fuera de dominio.
- El repositorio no tiene descargas ni "likes", lo que sugiere que no ha sido validado por la comunidad; conviene preferir el checkpoint oficial de Google.
- Los benchmarks declarados no están verificados por un tercero (`verified: false` en el model-index).
- No soporta tool calling, agentes ni multimodalidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DollasAndSpence/pegasus-xsum
- Modelo original: https://huggingface.co/google/pegasus-xsum
- Documentación de PEGASUS en Transformers: https://huggingface.co/transformers/master/model_doc/pegasus.html
- Código original en TensorFlow 1: https://github.com/google-research/pegasus
- Paper: https://arxiv.org/abs/1912.08777
