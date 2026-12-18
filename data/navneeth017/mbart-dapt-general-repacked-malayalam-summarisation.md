# Navneeth017/mbart-dapt-general-repacked-malayalam-summarisation

## Resumen

mbart-dapt-general-repacked-malayalam-summarisation es un modelo seq2seq de resumen abstractivo en malayalam, desarrollado por Navneeth017 a partir de facebook/mbart-large-50. Se trata de un fine-tuning del encoder-decoder multilingue mBART-50 (611 millones de parametros) sobre un corpus de resumen en malayalam, precedido de un ajuste de preentrenamiento adaptado al dominio (DAPT) de tipo general con 291 millones de tokens.

El modelo forma parte del trabajo *Malayalam Summarisation and Paraphrasing through Domain-Adaptive Pretraining* (SPELLL 2026), que investiga si el DAPT aporta mejoras medibles frente a un control sin DAPT. La conclusion principal del articulo es que ninguna de las variantes de DAPT evaluadas produce una ganancia estadisticamente distinguible respecto al control en la misma familia (bootstrap emparejado, IC al 95 %), lo que convierte a este modelo en una referencia util para reproducibilidad mas que en un salto de rendimiento.

Es relevante ahora porque el malayalam es un idioma de bajos recursos y los modelos de resumen abstractivo especificos para esta lengua son escasos; ademas, el modelo se publica con licencia MIT y con el dataset de entrenamiento parcialmente abierto, lo que facilita su reutilizacion y auditoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50) |
| Parametros totales | 611.129.542 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada (truncation en el ejemplo de uso); max_length de generacion 192 |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | malayalam (ml), con codigo de idioma ml_IN |
| Licencia | MIT, heredada del modelo base |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un mBART-50 (transformer encoder-decoder con atencion completa, sin mecanismos de atencion lineal ni decodificacion especulativa documentados). El preentrenamiento original corresponde a facebook/mbart-large-50, un modelo multilingue de 611 millones de parametros entrenado con denoising objectives sobre 50 idiomas. Sobre esa base se aplico un DAPT de tipo "general" con 291 millones de tokens, reempaquetado (repacked), y posteriormente un fine-tuning supervisado para resumen abstractivo en malayalam.

El entrenamiento supervisado utilizo el split de 39.743 documentos del articulo; la porcion publica de esos datos es el dataset Navneeth017/malayalam-abstractive-summarisation. La evaluacion se realizo sobre 837 documentos reservados. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion; tampoco se detalla la composicion exacta del corpus de DAPT ni el numero de epocas o hiperparametros de entrenamiento.

## Capacidades

- Generacion de resumen abstractivo en malayalam a partir de documentos de entrada.
- Generacion de texto seq2seq condicionada por codigo de idioma (src_lang y tgt_lang ml_IN).
- Decodificacion con busqueda por haces (el ejemplo usa num_beams=4) y control de longitud maxima de salida.
- Procesamiento de entradas de hasta 512 tokens con truncacion.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al malayalam en el fine-tuning; el modelo base mBART-50 es multilingue, pero la informacion disponible no documenta el rendimiento del fine-tune en otros idiomas.

## Casos de uso

- Resumen de noticias en malayalam: el modelo puede condensar articulos periodisticos en malayalam en resumenes de hasta 192 tokens, aprovechando su entrenamiento especifico sobre el dataset de resumen abstractivo.
- Resumen de documentos administrativos o legales en malayalam: util para reducir informes largos (hasta 512 tokens de entrada) a resumenes breves en el mismo idioma.
- Investigacion en procesamiento de lenguas de bajos recursos: sirve como linea base reproducible para comparar tecnicas de DAPT, dado que el articulo publica el control sin DAPT y los resultados con intervalos de confianza.
- Generacion de resumenes para accesibilidad o lectura rapida en aplicaciones moviles: el tamano de 611 millones de parametros permite desplegarlo en infraestructura moderada y generar resumenes en tiempo interactivo.
- Evaluacion de tecnicas de adaptacion de dominio: el modelo permite reproducir el experimento de DAPT general con 291 millones de tokens y comparar metricas ROUGE y chrF frente a variantes.
- Integracion en pipelines de procesamiento de contenido en malayalam: mediante transformers (AutoModelForSeq2SeqLM) se puede incorporar a un flujo de ingesta que resuma documentos antes de indexarlos o clasificarlos.
- Fine-tuning adicional sobre dominios especificos: al estar bajo licencia MIT y en safetensors, se puede reentrenar sobre corpus propios de malayalam (por ejemplo, resumenes medicos o financieros) partiendo de este checkpoint.

## Benchmarks y rendimiento

Resultados publicados en el articulo (conjunto de test de 837 documentos reservados):

| Metrica | Valor |
|---|---|
| ROUGE-1 | 36.60 |
| ROUGE-2 | 15.35 |
| ROUGE-L | 34.60 |
| chrF | 36.32 |
| BERTScore | 88.98 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, ni comparativas numericas con otros modelos de resumen en malayalam. El articulo indica que ninguna variante de DAPT supera de forma estadisticamente significativa al control sin DAPT (bootstrap emparejado, IC al 95 %).

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 2,4 GB solo para pesos (611 millones de parametros), mas memoria de activaciones y KV cache; en la practica, entre 3 y 4 GB.
- En FP16/BF16: alrededor de 1,2 GB de pesos, con un total estimado de 2 a 3 GB de VRAM.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; cabe en tarjetas de consumo como RTX 3060, RTX 4060, RTX 4090 y tambien en GPUs de datacenter como A100 o H100 (ampliamente sobredimensionadas para este tamano).
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 4 GB o mas.
- Opciones de despliegue: transformers (AutoModelForSeq2SeqLM) es la via documentada; al ser un modelo seq2seq de 611 millones de parametros, tambien es compatible con frameworks de inferencia estandar, aunque la informacion disponible no documenta recetas concretas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mbart-dapt-general-repacked-malayalam-summarisation | 611 M | 512 tokens de entrada | Resumen abstractivo en malayalam | MIT | Hugging Face |
| facebook/mbart-large-50 | 611 M | 512 tokens de entrada | Traduccion y generacion multilingue (50 idiomas) | MIT | Hugging Face |
| Control sin DAPT (misma familia, del articulo) | 611 M | 512 tokens de entrada | Resumen en malayalam | no disponible | No publicado como checkpoint independiente en la informacion disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de resumen en malayalam en la informacion proporcionada.

## Limitaciones y advertencias

- El propio articulo concluye que el DAPT no aporta una mejora estadisticamente distinguible frente al control sin DAPT; no debe esperarse una ventaja de rendimiento atribuible al DAPT.
- La longitud de entrada esta limitada a 512 tokens con truncacion, por lo que documentos largos pierden informacion si no se segmentan previamente.
- El modelo esta especializado en malayalam; no hay evidencia documentada de su rendimiento en otros idiomas pese a partir de mBART-50.
- Riesgo de alucinacion inherente a los modelos seq2seq de resumen abstractivo: pueden generar contenido no presente en el documento fuente.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible.
- La licencia MIT permite uso comercial, pero se recomienda citar el articulo de SPELLL 2026 segun indica el autor.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion independiente.
- El dataset de entrenamiento solo esta parcialmente liberado (la porcion publica es Navneeth017/malayalam-abstractive-summarisation), lo que limita la reproduccion exacta de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Navneeth017/mbart-dapt-general-repacked-malayalam-summarisation
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset: https://huggingface.co/datasets/Navneeth017/malayalam-abstractive-summarisation
- Articulo (DOI): https://doi.org/10.1007/978-3-032-47180-2_15
