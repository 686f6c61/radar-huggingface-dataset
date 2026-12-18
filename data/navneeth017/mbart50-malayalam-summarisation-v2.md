# Navneeth017/mbart50-malayalam-summarisation-v2

## Resumen

mbart50-malayalam-summarisation-v2 es un modelo de resumen abstractivo en malabar (malayalam) obtenido mediante ajuste fino de facebook/mbart-large-50, un transformer encoder-decoder seq2seq de 611 millones de parametros con vocabulario multilingue mBART-50. Lo publica el autor Navneeth017 como parte del trabajo "Malayalam Summarisation and Paraphrasing through Domain-Adaptive Pretraining" (SPELLL 2026), y su proposito es generar resumenes abstractivos de documentos en malabar, un idioma de bajos recursos.

El modelo se entrena sobre un split de 39.743 documentos y se evalua sobre 837 documentos reservados, obteniendo ROUGE-1 de 36,00, ROUGE-2 de 14,98, ROUGE-L de 34,06, chrF de 36,14 y BERTScore de 89,00. Es relevante ahora porque sirve como control no-DAPT dentro de un estudio que concluye que el preentrenamiento adaptado al dominio (DAPT) no aporta una ganancia estadisticamente distinguible frente a este control en la misma familia de modelos. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50, seq2seq) |
| Parametros totales | 611.129.542 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso trunca a 512 tokens de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | malabar (ml); el modelo base es multilingue (mBART-50) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de facebook/mbart-large-50, un transformer encoder-decoder con atencion completa y tokenizador SentencePiece multilingue. Sobre esa base se realiza un ajuste fino supervisado para la tarea de resumen abstractivo en malabar, usando el split de entrenamiento de 39.743 documentos del articulo; la porcion publica de los datos es Navneeth017/malayalam-abstractive-summarisation. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

La innovacion metodologica del trabajo no esta en la arquitectura, sino en el diseno experimental: este checkpoint es la variante de control sin DAPT, y el hallazgo central del articulo es que ninguna de las variantes con DAPT supera de forma estadisticamente significativa a este control (bootstrap emparejado, intervalo de confianza del 95 %). El ajuste fino se realiza con el token de idioma ml_IN como prefijo forzado en la generacion.

## Capacidades

- Generacion de resumenes abstractivos en malabar a partir de documentos de entrada.
- Generacion de texto seq2seq condicionada por el token de idioma ml_IN.
- Decodificacion con busqueda por haces (el ejemplo de uso emplea num_beams=4).
- Capacidad multilingue heredada del modelo base mBART-50 (no validada especificamente en esta ficha).
- No dispone de soporte documentado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Resumen de noticias en malabar: el modelo condensa articulos periodisticos en resumenes abstractivos de hasta 192 tokens, adecuado porque fue ajustado especificamente sobre documentos en ese idioma.
- Sintesis de informes administrativos: permite reducir documentos oficiales en malabar a resumenes breves para revision humana, aprovechando la ventana de entrada de 512 tokens del ejemplo de uso.
- Preprocesado para busqueda y recuperacion: generar resumenes de documentos malabar para indexarlos y mejorar la recuperacion semantica en corpus de bajos recursos.
- Generacion de resumenes para accesibilidad: producir versiones cortas de textos largos para lectores con limitaciones de tiempo, con la salida controlada mediante max_length.
- Linea base de investigacion: servir como referencia no-DAPT en experimentos de preentrenamiento adaptado al dominio, dado que el articulo lo usa como control.
- Evaluacion comparativa de modelos de resumen en malabar: emplear sus metricas ROUGE y chrF publicadas como punto de comparacion para nuevos modelos en el mismo idioma.
- Pipeline de resumen por lotes: integrar el modelo en un flujo de procesamiento offline de documentos malabar usando transformers y generacion con haces.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| ROUGE-1 | 36,00 |
| ROUGE-2 | 14,98 |
| ROUGE-L | 34,06 |
| chrF | 36,14 |
| BERTScore | 89,00 |

Datos del articulo sobre un conjunto de test de 837 documentos reservados. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,4 GB solo para pesos (611 millones de parametros), mas memoria de activaciones y KV cache; en fp16/bf16 alrededor de 1,2 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16 en inferencia; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores con cuantizacion o fp16.
- Opciones de despliegue: transformers (AutoModelForSeq2SeqLM), y potencialmente vLLM, TGI o llama.cpp si se convierten los pesos; no se documenta soporte especifico en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mbart50-malayalam-summarisation-v2 | 611 M | no disponible | ROUGE-1 36,00; ROUGE-L 34,06 | MIT | Hugging Face |
| facebook/mbart-large-50 (base) | 611 M | no disponible | no disponible para resumen en malabar | MIT | Hugging Face |
| Otros modelos de resumen en malabar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de mBART-50 puede heredar sesgos del corpus multilingue de entrenamiento.
- Riesgo de alucinacion: presente en modelos seq2seq de resumen abstractivo; los resumenes generados deben revisarse en contextos sensibles.
- Limitaciones de contexto o idioma: el ejemplo de uso trunca la entrada a 512 tokens, por lo que documentos mas largos requieren troceado; el ajuste fino esta orientado exclusivamente al malabar.
- Restricciones de licencia: MIT, permisiva para uso comercial, siguiendo la licencia del modelo base.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el Hub, lo que indica ausencia de validacion por la comunidad; las metricas provienen de un unico articulo y de un conjunto de test de 837 documentos; el hallazgo del articulo sugiere que el DAPT no aporta mejoras significativas, por lo que conviene validar el rendimiento en el dominio concreto de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Navneeth017/mbart50-malayalam-summarisation-v2
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset: https://huggingface.co/datasets/Navneeth017/malayalam-abstractive-summarisation
- Articulo (DOI): https://doi.org/10.1007/978-3-032-47180-2_15
