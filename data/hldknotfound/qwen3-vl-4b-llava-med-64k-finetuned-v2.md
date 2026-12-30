# HLDKNotFound/qwen3-vl-4b-llava-med-64k-finetuned-v2

## Resumen

Qwen3-VL-4B LLaVA-Med 64k V2 es un ajuste fino multimodal de la familia Qwen3-VL en su variante de 4.000 millones de parametros, adaptada al dominio medico mediante el marco LLaVA-Med. Lo publica el usuario HLDKNotFound en Hugging Face y toma como punto de partida su propio modelo intermedio Qwen3-VL-4B LLaVA-Med 64k GloVe-initialized, sobre el que aplica un entrenamiento en dos fases con el conjunto de datos SMART-Med-Data (split `llava_med_60k`).

El objetivo es un modelo imagen-texto-a-texto capaz de responder preguntas clinicas sobre imagenes medicas (radiologia, histologia, patologia, biopsias) con un contexto de hasta 64.000 tokens, un tamano reducido que permite inferencia en GPU de consumo o incluso en entornos con pocos recursos. La primera fase entrena unicamente embeddings y cabeza de salida; la segunda descongela todo excepto el codificador visual.

Es relevante para desarrolladores e investigadores que necesitan un VLM medico pequeno, con licencia Apache 2.0 y compatible con la libreria transformers y endpoints compatibles. No obstante, el modelo tiene 0 descargas y 0 likes, fue creado el 30 de diciembre de 2026 y la metricas publicas de validacion son muy limitadas, por lo que debe tratarse como un experimento de investigacion y no como un modelo listo para produccion clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL de 4B con torre visual, estilo LLaVA-Med; atencion con RoPE no aprendible) |
| Parametros totales | 4.000 millones (segun el identificador del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64.000 tokens (segun nombre del repo) |
| Tipos de cuantizacion | no disponible (repo en safetensors, sin versiones GGUF/AWQ/GPTQ publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 9,1 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-VL en version 4B, un transformer multimodal con torre visual y un decodificador de texto con RoPE no aprendible. Sobre esa base se aplica el esquema LLaVA-Med heredado del checkpoint intermedio GloVe-initialized, que preproyecta los embeddings de imagen al espacio de texto mediante inicializacion GloVe. El entrenamiento se divide en dos fases:

- **Fase 1**: se entrenan solo la capa de embeddings de entrada de texto (mas cualquier embedding posicional aprendible, aunque Qwen3-VL usa RoPE no aprendible) y la cabeza de salida. Configuracion: 2 epocas, learning rate 0,0005, batch efectivo 48 (6 x 8).
- **Fase 2**: ajuste completo excepto la torre visual (`model.visual.*` congelada). Configuracion: 1 epoca, learning rate 2e-05, batch efectivo 48 (4 x 12).

El conjunto de datos es `HLDKNotFound/SMART-Med-Data`, split `llava_med_60k` (revision `e5682dd6d36e2d43fe129dbe4fcdbc9d0784d476`), que incluye un split de entrenamiento y subconjuntos disjuntos por articulo para validacion y test final. No se ha informado del numero exacto de tokens de entrenamiento, de la composicion detallada del corpus ni de etapas de RLHF/DPO o alineacion preferencial.

La validacion publicada en la model card incluye una unica medicion: fase 1, epoca 1, 25 % de progreso, step 281, eval loss 8,1188, eval PPL 3356,97, token accuracy 14,17 %, sobre 1.413 muestras. Estos valores son muy elevados en perdida y perplexidad, por lo que el modelo parece estar en una etapa temprana de convergencia segun los propios datos reportados.

## Capacidades

- Generacion de texto e imagen-texto-a-texto (pipeline `image-text-to-text`): acepta una imagen y una pregunta en lenguaje natural y devuelve una respuesta textual.
- Dominio medico ajustado sobre LLaVA-Med 60k: orientado a preguntas y respuestas clinicas sobre imagenes medicas (radiologia, patologia, histologia).
- Ventana de contexto larga de 64.000 tokens, indicada en el nombre del checkpoint, adecuada para tareas con multiples imagenes o informes extensos (aunque no se publican pruebas especificas).
- No dispone de tool calling o function calling documentado en la model card.
- No dispone de soporte de agentes o razonamiento multi-paso documentado.
- Capacidades multilingues no documentadas; los idiomas soportados aparecen como "no disponibles".
- No se documenta modo thinking, soporte de audio ni capacidades de vision en video.
- Compatible con la libreria `transformers` y con "endpoints compatible" segun los tags del repo.

## Casos de uso

- **Revision preliminar de imagenes radiologicas en investigacion**: el modelo puede recibir una radiografia o una TAC y responder preguntas sobre hallazgos visibles, gracias a la torre visual congelada de Qwen3-VL y al ajuste sobre LLaVA-Med. Apto para prototipos academicos, no para diagnostico real.
- **Soporte a la docencia en medicina**: generacion de explicaciones sobre imagenes de atlas histologicos o patologicos, usando el modelo como asistente de estudio interactivo que responde a preguntas del estudiante sobre la imagen.
- **Anotacion asistida de datasets medicos**: uso en pipelines de pre-etiquetado para proponer descripciones de imagenes que luego revisa un anotador humano, aprovechando el tamanio de 4B que permite ejecutarlo en una GPU de gama media.
- **Generacion de informes estructurados a partir de imagenes**: a partir de una imagen y un prompt con formato (por ejemplo, JSON con campos "hallazgo", "localizacion", "impresion"), producir borradores de informe que el clinico valida manualmente.
- **Recuperacion aumentada en documentacion clinica con imagenes**: procesar figuras de articulos medicos junto con su pie y formular preguntas de evaluacion sobre el contenido visual, aprovechando el contexto de 64.000 tokens para concatenar varias figuras e informacion textual.
- **Despliegue experimental en entornos sanitarios aislados**: por su licencia Apache 2.0 y su tamano, puede desplegarse en un servidor sanitario local sin envio de datos a terceros, siempre que el caso de uso sea investigacion o prototipado.
- **Evaluacion academica de VLM medicos**: como baseline reproducible con pesos publicos y configuracion de entrenamiento documentada para comparar metodos de ajuste fino (por ejemplo, fases parcial vs. completo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es la tabla de validacion siguiente:

| Fase | Epoca | Progreso | Step | Eval loss | Eval PPL | Token accuracy | Muestras |
|---|---:|---:|---:|---:|---:|---:|---:|
| phase1 | 1 | 25 % | 281 | 8,1188 | 3356,97 | 14,17 % | 1413 |

No hay resultados de MMLU, MedQA, VQA-RAD, SLAKE, PathVQA ni otros benchmarks publicos en la model card.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 4B parametros en safetensors, aproximadamente 8-9 GB en bf16/fp16 mas la activacion de la torre visual; reducible a unos 3-4 GB con cuantizacion de 4 bits, aunque no hay versiones cuantizadas publicadas en el repo (solo safetensors).
- **GPU recomendadas**: NVIDIA A100 40 GB, H100 80 GB o L40S para batches grandes y contexto 64k; RTX 4090 o RTX 3090 con 24 GB para inferencia en bf16 con contexto reducido.
- **Cabida en GPU de consumo**: si cabe en RTX 4090/3090 (24 GB) y RTX 4080 (16 GB) en bf16 con secuencias moderadas; para contexto de 64.000 tokens en bf16 se recomienda al menos 24 GB de VRAM o cuantizacion.
- **Opciones de despliegue**: `transformers` (libreria declarada), TGI y vLLM como servidores compatibles con modelos transformers de vision; llama.cpp/Ollama requeririan convertir a GGUF, no disponible en el repositorio.
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B LLaVA-Med 64k V2 | 4B | 64k | Medico (LLaVA-Med) | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3-VL-4B base | 4B | no disponible | General multimodal | Apache 2.0 | Hugging Face (repo oficial Qwen) |
| LLaVA-Med 7B (original) | 7B | 2048 (tipico) | Medico | Investigacion/no comercial | GitHub y Hugging Face | 
| MedGemma 4B (referencia orientativa) | 4B | no disponible | Medico | no disponible | no disponible |

Los datos de comparativa para LLaVA-Med y MedGemma no estan presentes en la informacion disponible de esta busqueda; la tabla debe interpretarse unicamente como marco orientativo hasta verificar las cifras oficiales.

## Limitaciones y advertencias

- **Metricas pobres reportadas**: la unica medicion publicada (fase 1, epoca 1, 25 %, eval loss 8,1188, PPL 3356,97, token accuracy 14,17 %) indica que el modelo no ha convergido; las respuestas pueden ser incoherentes o repetitivas.
- **Riesgo alto de alucinacion**: al ser un VLM pequeno ajustado en dos fases y sin datos de alineacion preferencial (RLHF/DPO no documentados), las respuestas medicas pueden contener afirmaciones plausibles pero falsas.
- **Sin uso clinico**: no debe emplearse para diagnostico, tratamiento ni decisiones sanitarias reales; el propio caracter de LLaVA-Med y la ausencia de validacion externa (VQA-RAD, SLAKE, PathVQA) desaconsejan su uso fuera de investigacion.
- **Idiomas no documentados**: no se indica que idiomas soporta; probablemente el entrenamiento fue en ingles (LLaVA-Med 60k), pero no esta confirmado.
- **Tamanio de contexto no verificado**: los 64.000 tokens aparecen solo en el nombre del checkpoint; no hay pruebas de rendimiento a esa longitud.
- **Licencia Apache 2.0**: permite uso comercial segun los terminos de la licencia, pero el autor no aporta información sobre restricciones adicionales del dataset `SMART-Med-Data`.
- **Reputacion y trazabilidad**: 0 descargas y 0 likes, creado el 30 de diciembre de 2026, sin paper, sin demo y sin enlaces a articulos; el autor no presenta evaluacion cuantitativa detallada del modelo final.
- **Dependencia del checkpoint base**: la calidad final depende del checkpoint `HLDKNotFound/qwen3-vl-4b-llava-med-64k-glove-initialized`, tambien poco documentado.
- **Torre visual congelada**: en la fase 2 no se actualiza `model.visual.*`, por lo que la percepcion visual no se adapta al dominio medico; limitacion importante para imagenes especializadas.

## Enlaces

- Hugging Face: https://huggingface.co/HLDKNotFound/qwen3-vl-4b-llava-med-64k-finetuned-v2
- Modelo base: https://huggingface.co/HLDKNotFound/qwen3-vl-4b-llava-med-64k-glove-initialized
- Dataset: https://huggingface.co/datasets/HLDKNotFound/SMART-Med-Data (revision `e5682dd6d36e2d43fe129dbe4fcdbc9d0784d476`)
- No se han publicado papers, blogs, demos ni repositorios adicionales en la informacion disponible.
