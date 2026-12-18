# Navneeth017/mbart-dapt-matched-malayalam-summarisation

## Resumen

`mbart-dapt-matched-malayalam-summarisation` es un modelo seq2seq de resumen abstractivo en malayalam, desarrollado por Navneeth017 (S. Navaneeth y colaboradores) y publicado en el marco del paper *Malayalam Summarisation and Paraphrasing through Domain-Adaptive Pretraining* (SPELLL 2026). Se obtiene por ajuste fino de `facebook/mbart-large-50` sobre un corpus de 39.743 documentos en malayalam, con una variante de preentrenamiento adaptado al dominio (DAPT) de carácter cultural emparejada con el control.

El modelo resuelve la generación de resúmenes abstractivos en un idioma de bajos recursos como el malayalam, tarea con poca cobertura en modelos multilingües generalistas. Su interés radica tanto en el resultado (ROUGE-L de 34,67 sobre 837 documentos de test) como en el hallazgo negativo del paper: ninguna de las variantes de DAPT documentadas supera de forma estadísticamente distinguible al control sin DAPT dentro de la misma familia, según bootstrap emparejado con intervalo de confianza del 95 %.

Arquitectura transformer encoder-decoder (mBART-50) con 611.129.542 parámetros, ventana de entrada de 512 tokens en el ejemplo de uso y salida configurada a 192 tokens. Licencia MIT, pesos en safetensors, repo de 1,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50) |
| Parametros totales | 611.129.542 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de entrada (truncacion en el ejemplo de uso); salida `max_length=192` |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | malayalam (`ml`, codigo `ml_IN`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `facebook/mbart-large-50`, un transformer encoder-decoder multilingüe de 611 millones de parámetros, y se ajusta para resumen abstractivo en malayalam. El entrenamiento se realizó sobre el split de 39.743 documentos del paper; la porción pública del corpus está en el dataset `Navneeth017/malayalam-abstractive-summarisation`. La evaluación se hizo sobre 837 documentos reservados.

La innovación metodológica del trabajo no está en la arquitectura sino en el protocolo experimental: se compara un ajuste con DAPT (preentrenamiento adaptado al dominio, en este caso con contenido cultural) frente a un control emparejado sin DAPT. El resultado reportado es que ninguna de las variantes de DAPT produce una mejora estadísticamente distinguible respecto al control (bootstrap emparejado, IC del 95 %). No se documentan detalles de RLHF, DPO ni número total de tokens de entrenamiento en la información disponible.

## Capacidades

- Generación de resúmenes abstractivos en malayalam a partir de documentos de entrada.
- Codificación y decodificación con identificadores de idioma `ml_IN` (`src_lang` y `tgt_lang`).
- Decodificación con búsqueda por haces (`num_beams=4` en el ejemplo de uso).
- Longitud de entrada limitada a 512 tokens en la configuración de ejemplo.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe: el modelo base es multilingüe (mBART-50), pero el ajuste fino y la evaluación se limitan al malayalam.

## Casos de uso

- Resumen de noticias en malayalam: el modelo recibe el cuerpo de una noticia (hasta 512 tokens) y genera un resumen de hasta 192 tokens con `num_beams=4`, adecuado para portales de prensa regionales que necesitan titulares y entradillas automáticas.
- Resumen de actas y documentos administrativos: en administraciones locales de Kerala, donde la documentación se produce en malayalam, el modelo puede condensar actas y circulares para índices de búsqueda o boletines internos.
- Sistematización de contenidos educativos: resumir apuntes y capítulos de texto en malayalam para generar fichas de repaso o resúmenes de capítulo en plataformas de aprendizaje.
- Preprocesado para sistemas de recuperación: generar resúmenes indexables de documentos largos en malayalam para mejorar la búsqueda semántica o la clasificación posterior en pipelines de NLP.
- Investigación en lenguas de bajos recursos: servir como línea base reproducible (con control DAPT emparejado) para experimentos de resumen y parafraseo en malayalam, gracias a la licencia MIT y a los pesos abiertos.
- Resumen de transcripciones y contenido comunitario: condensar transcripciones de audio o publicaciones largas en malayalam para boletines y resúmenes de comunidad, siempre que el texto se trunque a 512 tokens.

## Benchmarks y rendimiento

Resultados reportados en el paper para este modelo (test set de 837 documentos):

| Metrica | Valor |
|---|---|
| ROUGE-1 | 36,62 |
| ROUGE-2 | 15,50 |
| ROUGE-L | 34,67 |
| chrF | 36,15 |
| BERTScore | 88,96 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible. El paper reporta además que las variantes de DAPT no superan estadísticamente al control sin DAPT (bootstrap emparejado, IC del 95 %).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,4 GB solo para pesos (611M parámetros × 4 bytes), más overhead de activaciones; en fp16/bf16, en torno a 1,2 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 en inferencia por lotes pequeños; A100, H100 o L4 para despliegues con mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 (8 GB) o superiores; también es viable en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` con `AutoModelForSeq2SeqLM` (documentado en la model card); no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI, y al no haber pesos GGUF publicados, llama.cpp/Ollama no son aplicables sin conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mbart-dapt-matched-malayalam-summarisation | 611M | 512 tokens de entrada | Resumen abstractivo en malayalam (mBART-50 + DAPT) | MIT | Hugging Face |
| facebook/mbart-large-50 | 611M | 1024 tokens (modelo base) | Traducción multilingüe; base del anterior | MIT | Hugging Face |
| mT5 / mT5-base | ~580M (base) | 512 tokens | Multilingüe seq2seq, sin ajuste específico a malayalam | Apache 2.0 | Hugging Face |

No se dispone de resultados de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, enfoque, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre un corpus periodístico o documental en malayalam, es previsible que herede los sesgos de dichas fuentes.
- Riesgo de alucinación: propio de un modelo generativo seq2seq; los resúmenes abstractivos pueden introducir contenido no presente en el original.
- Limitaciones de contexto: la entrada se trunca a 512 tokens en el ejemplo de uso, por lo que documentos más largos requieren segmentación previa.
- Limitaciones de idioma: ajustado y evaluado únicamente en malayalam; el rendimiento en otros idiomas del modelo base no está validado.
- Restricciones de licencia: MIT, sin restricciones documentadas para uso comercial; se recomienda citar el paper según indica la model card.
- Caveat para producción: el propio paper concluye que el DAPT no aporta una mejora estadísticamente distinguible frente al control, por lo que conviene evaluar el modelo frente a un ajuste sin DAPT antes de desplegarlo.
- Repo con 0 descargas y 0 likes en el momento de la consulta: ecosistema de uso muy limitado y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Navneeth017/mbart-dapt-matched-malayalam-summarisation
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset: https://huggingface.co/datasets/Navneeth017/malayalam-abstractive-summarisation
- Paper (SPELLL 2026, Springer): https://doi.org/10.1007/978-3-032-47180-2_15
