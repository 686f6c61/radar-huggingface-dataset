# Aditya02/Qwen3.5-4B-exp6-ep1

## Resumen

Qwen3.5-4B-exp6-ep1 es un ajuste fino (fine-tuning) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario Aditya02 en Hugging Face. Se trata de un checkpoint del experimento 6, epoca 1, en el que se ha fusionado un adaptador LoRA sobre la torre del lenguaje del modelo base, manteniendo congelados la torre de vision y la cabeza de lenguaje (lm_head). El resultado se distribuye en formato nativo de Qwen3.5 (`Qwen3_5ForConditionalGeneration`) en bfloat16, con dos fragmentos safetensors que incluyen los pesos completos de vision y del modulo de prediccion multi-token (mtp).

El objetivo declarado del ajuste es mejorar la extraccion de informacion estructurada (JSON) a partir de entradas multimodales: texto, imagenes y audio transcrito. Para ello se entreno sobre 15.000 secuencias, combinando 10.000 muestras sinteticas filtradas por verificador con 5.000 muestras de texto sin fuga de datos. El modelo conserva la arquitectura y el contexto del Qwen3.5-4B original, e incorpora un procesador Qwen3VL y una plantilla de chat nativa.

Es relevante porque ejemplifica un caso de especializacion de un modelo multimodal de 4.660 millones de parametros para tareas de salida estructurada, con licencia Apache 2.0 y compatibilidad con transformers y vLLM. No obstante, se trata de un checkpoint de investigacion con cero descargas y cero likes en el momento de la consulta, sin documentacion sobre idiomas soportados ni resultados de benchmarks generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5, `Qwen3_5ForConditionalGeneration`) con torre de vision y modulo mtp |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 65.536 tokens (segun el ejemplo de despliegue con vLLM `--max-model-len 65536`) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; sin GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 fragmentos, bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal con torre de vision y modulo de prediccion multi-token (mtp). El ajuste se realizo mediante LoRA sobre la torre del lenguaje con rango r=64 y alpha=32, manteniendo congelados la torre de vision y la cabeza lm_head. Posteriormente, el adaptador se fusiono en los pesos base y se exporto al formato nativo de Qwen3.5, incluyendo el procesador Qwen3VL y la plantilla de chat en jinja.

El entrenamiento utilizo 15.000 secuencias sin fuga en el conjunto de validacion. De ellas, 10.000 provenian de un dataset sintetico filtrado por verificador, con densidad de hojas calibrada (media 28,5, maximo 46), un 37,5 % de escapes de comillas internas, un 13,3 % de escapes LaTeX y un 39,6 % de spans verbatim multi-clausula, ademas de transcripciones ASR multi-hablante de entre 8K y 21K tokens. Las otras 5.000 muestras eran de texto estrictamente sin fuga del conjunto SOB de entrenamiento. La optimizacion empleo lr=2.0e-4, 64 secuencias por paso y NEFTune con alpha=5.0.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3.5-4B.
- Procesamiento de imagen y texto (`image-text-to-text`), con torre de vision incluida en los pesos.
- Procesamiento de audio mediante transcripciones ASR multi-hablante (segun los datos de entrenamiento y los benchmarks `sob_audio` y `audio_*`).
- Extraccion de informacion estructurada y salida JSON conforme a esquema, objetivo principal del ajuste.
- Manejo de contenido con comillas escapadas, LaTeX y spans verbatim multi-clausula.
- Soporte de plantilla de chat nativa (`chat_template.jinja`) y modo sin thinking (`enable_thinking=False` en el ejemplo).
- Compatibilidad con vLLM para servido con contexto extendido.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades agenticas y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Extraccion de campos de facturas y documentos: el modelo recibe texto o imagen de una factura y devuelve JSON conforme al esquema solicitado, aprovechando el entrenamiento especifico en salida estructurada y el manejo de comillas y caracteres escapados.
- Procesamiento de formularios escaneados: al conservar la torre de vision, puede leer imagenes de documentos y extraer campos estructurados, util en digitalizacion de archivos administrativos.
- Transcripcion y estructuracion de reuniones: los datos de entrenamiento incluyen transcripciones ASR multi-hablante de hasta 21K tokens, por lo que puede segmentar y estructurar contenido de audio transcrito en actas o resumenes con campos fijos.
- Enriquecimiento de datos en pipelines ETL: integrado via vLLM con contexto de 65.536 tokens, puede procesar lotes de documentos largos y emitir registros JSON listos para base de datos.
- Validacion de esquemas en produccion: el modelo esta entrenado para respetar esquemas JSON, lo que reduce la tasa de salidas invalidas frente al modelo base en tareas de extraccion (ver benchmarks de `sob_text`).
- Analisis de documentos tecnicos con LaTeX: el 13,3 % de las muestras de entrenamiento incluyen escapes LaTeX, lo que lo hace adecuado para extraer formulas y referencias de articulos cientificos.
- Prototipado de asistentes multimodales: al ser un checkpoint de 4,6B en bfloat16, cabe en GPUs de consumo alto y permite experimentar con entrada de imagen y texto sin infraestructura dedicada.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son sobre los conjuntos internos SOB y sys130, comparando el modelo base con los experimentos 1, 5 y 6. Formato: Overall / Val.Acc / Ungated Val.Acc.

| Benchmark | Base | Exp 1 | Exp 5 | Exp 6 |
|---|---|---|---|---|
| SOB aggregate | 0,836 / 0,761 / 0,799 | 0,876 / 0,815 / 0,850 | 0,797 / 0,702 / 0,756 | 0,870 / 0,805 / 0,843 |
| sob_text | 0,848 / 0,787 / 0,827 | 0,892 / 0,843 / 0,880 | 0,819 / 0,732 / 0,789 | 0,887 / 0,833 / 0,873 |
| sob_image | 0,688 / 0,535 / 0,538 | 0,703 / 0,588 / 0,594 | 0,561 / 0,400 / 0,409 | 0,690 / 0,566 / 0,573 |
| sob_audio | 0,690 / 0,182 / 0,190 | 0,582 / 0,138 / 0,149 | 0,388 / 0,108 / 0,118 | 0,556 / 0,155 / 0,166 |
| sys130 | 0,691 / 0,500 / 0,520 | 0,607 / 0,393 / 0,427 | 0,644 / 0,431 / 0,475 | 0,641 / 0,446 / 0,481 |

Desglose de sys130:

| Slice | Base | Exp 1 | Exp 5 | Exp 6 |
|---|---|---|---|---|
| all130 | 0,691 / 0,500 / 0,520 | 0,607 / 0,393 / 0,427 | 0,644 / 0,431 / 0,475 | 0,641 / 0,446 / 0,481 |
| clean115 | 0,714 / 0,563 / 0,565 | 0,654 / 0,446 / 0,478 | 0,690 / 0,490 / 0,525 | 0,683 / 0,503 / 0,531 |
| text | 0,766 / 0,712 / 0,712 | 0,736 / 0,599 / 0,599 | 0,766 / 0,680 / 0,680 | 0,761 / 0,685 / 0,685 |
| image | 0,701 / 0,501 / 0,506 | 0,604 / 0,365 / 0,417 | 0,647 / 0,403 / 0,458 | 0,640 / 0,423 / 0,467 |
| audio_call | 0,686 / 0,578 / 0,578 | 0,739 / 0,540 / 0,540 | 0,751 / 0,552 / 0,552 | 0,741 / 0,549 / 0,549 |
| audio_ami | 0,526 / 0,048 / 0,194 | 0,263 / 0,011 / 0,058 | 0,314 / 0,000 / 0,114 | 0,333 / 0,032 / 0,123 |

Conteo de fallos (no parseables / invalidos de esquema / limite alcanzado):

- sys130: base 0/3/0; exp1 9/7/1; exp5 8/2/5; exp6 3/8/1.
- sob_text: base 3/164/0; exp1 1/10/0; exp5 74/91/33; exp6 6/17/2.
- sob_image: base 7/18/4; exp1 14/8/1; exp5 26/25/7; exp6 14/11/3.
- sob_audio: base 2/5/2; exp1 15/6/3; exp5 37/16/21; exp6 23/4/7.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 9,3 GB solo para pesos, mas memoria para activaciones, cache KV y overhead del runtime; en la practica se recomienda al menos 16 GB.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) para experimentacion en bfloat16.
- GPU de consumo: cabe en RTX 4090 y en GPUs con 16 GB o mas en bfloat16; en GPUs de 12 GB seria necesario cuantizar, pero no se publican pesos GGUF ni cuantizaciones oficiales.
- Opciones de despliegue: transformers con `trust_remote_code=True`, vLLM (`vllm serve ... --trust-remote-code --max-model-len 65536`), y cualquier runtime compatible con safetensors y la arquitectura Qwen3.5.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen3.5-4B-exp6-ep1 | 4,66B | 65.536 | Apache 2.0 | Fine-tuning para extraccion JSON multimodal |
| Qwen/Qwen3.5-4B (base) | 4B (aprox.) | no disponible | no disponible en la informacion | Modelo multimodal generalista |
| Exp 1 (`exp1-4b`) | 4,66B | no disponible | no disponible | Variante del mismo autor, mejor en SOB aggregate |
| Exp 5 (`exp5-4b-ep1`) | 4,66B | no disponible | no disponible | Variante del mismo autor, menor rendimiento global |

No se dispone de datos de benchmarks estandar ni de modelos externos comparables en la informacion proporcionada. La comparativa se limita a las variantes del mismo autor y al modelo base, segun los resultados internos publicados.

## Limitaciones y advertencias

- Checkpoint de investigacion: cero descargas y cero likes en el momento de la consulta; sin validacion independiente por parte de la comunidad.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue mas alla del modelo base.
- El ajuste se centro en extraccion JSON y datos sinteticos; puede degradar capacidades generales del modelo base fuera de ese dominio.
- En `sob_audio` y en los slices de audio (`audio_call`, `audio_ami`), el rendimiento es bajo o muy bajo (por ejemplo, `audio_ami` val. acc. 0,032), por lo que no es fiable para tareas de audio complejas.
- En `sys130`, el modelo queda por debajo del base en overall (0,641 frente a 0,691) y en `clean115` (0,683 frente a 0,714).
- Riesgo de alucinacion y de generar campos JSON plausibles pero incorrectos, especialmente en entradas fuera de la distribucion de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantias ni soporte por parte del autor.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto del repositorio; conviene auditar antes de usarlo en produccion.
- No se publican pesos cuantizados ni GGUF, lo que limita el despliegue en hardware modesto.

## Enlaces

- Hugging Face: https://huggingface.co/Aditya02/Qwen3.5-4B-exp6-ep1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
