# Hailay/VEXMLM-AmQA

## Resumen

VEXMLM-AmQA es un modelo de respuesta extractiva a preguntas (extractive question answering) para amárico, obtenido mediante fine-tuning del modelo base VEXMLM, una variante de XLM-R con vocabulario extendido para lenguas de escritura ge'ez. Lo desarrolla Hailay Kidu Teklehaymanot (autor del repositorio Hailay) en el contexto de un estudio sobre expansion de vocabulario para lenguas africanas de bajos recursos, presentado en el workshop LM4UC de IJCAI 2026.

El modelo resuelve una tarea concreta: dada una pregunta y un contexto en amárico, devuelve el fragmento del contexto que responde a esa pregunta. La respuesta siempre es un span copiado del texto proporcionado, lo que reduce el riesgo de alucinacion frente a modelos generativos, a costa de no poder sintetizar informacion nueva.

Su relevancia radica en dos factores. Primero, aborda una lengua con escasa cobertura en modelos de QA: el amárico, con unos 32 millones de hablantes y escritura propia. Segundo, publica cinco checkpoints independientes (semillas 42 a 46) con resultados agregados como media ± desviacion tipica, una practica poco habitual que permite evaluar la estabilidad del fine-tuning. El repositorio ocupa 6,0 GB e incluye los cinco checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLMRobertaForQuestionAnswering) |
| Parametros totales | no disponible (el modelo base XLM-R tiene ~278M; el autor no lo declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud maxima de secuencia en fine-tuning; no se declara posicion maxima del encoder) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | am (amárico); el modelo base cubre tambien tigriña |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 280.002 subwords |
| Tarea | question-answering (extractiva) |
| Dataset de fine-tuning | AmQA |
| Checkpoints publicados | 5 (seed-42, seed-43, seed-44, seed-45, seed-46) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia XLM-RoBERTa con cabeza de QA extractiva (clasificacion de logits de inicio y fin sobre la secuencia de entrada). Parte de Hailay/VEXMLM, un XLM-R cuyo vocabulario se extendio a 280.002 subwords mediante la incorporacion de 30.000 tokens ge'ez al modelo SentencePiece, seguido de preentrenamiento MLM continuado. El fine-tuning se realizo sobre el dataset AmQA con todos los parametros entrenables.

La configuracion de fine-tuning es unica y fija: longitud maxima 256, batch 32, 4 epocas, learning rate 2e-5 con decaimiento lineal y 10 % de warmup, weight decay 0,01, clipping de gradiente 1,0, AdamW (β₁ 0,9, β₂ 0,999, ε 1e-8) y precision bf16 sobre una A100 de 40 GB. El autor declara reproducibilidad bit a bit mediante `enable_full_determinism`, `CUBLAS_WORKSPACE_CONFIG=:4096:8` y `dataloader_num_workers=0`. No se realizo busqueda de hiperparametros; el estudio es de configuracion unica y las comparativas de baseline en el paper son de una sola semilla.

## Capacidades

- Respuesta extractiva a preguntas en amárico: devuelve un span del contexto, no texto generado.
- Manejo de contextos de hasta 256 tokens con truncacion automatica.
- Fine-tuning especifico sobre AmQA, con cinco checkpoints independientes para estimar varianza.
- Soporte de la escritura ge'ez gracias al vocabulario extendido del modelo base.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene modo thinking, vision ni audio.
- Capacidad multilingue limitada: solo amárico evaluado; el base cubre amárico y tigriña.

## Casos de uso

- Busqueda de respuestas en corpus documentales amáricos: indexar articulos o manuales y usar el modelo para localizar el pasaje exacto que responde a una consulta del usuario, con la ventaja de que la respuesta es verificable por ser un span literal.
- Atencion al cliente en amárico sobre base de conocimiento: dado un contexto con politicas o FAQ, extraer la frase concreta que responde a la pregunta del cliente, reduciendo el riesgo de respuestas inventadas.
- Asistencia educativa: preguntas sobre textos de estudio en amárico donde el alumno necesita la cita textual del material, no una parafrasis.
- Extraccion de datos estructurados desde texto: localizar entidades o valores (fechas, nombres, cifras) en documentos amáricos planteando la consulta como pregunta con contexto.
- Anotacion asistida de corpus: preetiquetar spans de respuesta en datasets de QA en amárico para revision humana posterior, aprovechando la reproducibilidad de los checkpoints.
- Investigacion en NLP de bajos recursos: linea base reproducible para experimentos de expansion de vocabulario y QA extractiva en lenguas ge'ez, con cinco semillas publicadas para comparaciones estadisticas.
- Moderacion o verificacion documental: comprobar si un texto amárico contiene la informacion que afirma contener, extrayendo el span de soporte.

## Benchmarks y rendimiento

Evaluacion sobre el split de desarrollo de AmQA, media ± desviacion tipica de cinco semillas (42 a 46), configuracion con hash `ce27cc194946`, sobre A100-PCIE-40GB.

| Metrica | Resultado |
|---|---|
| Exact Match | 32,57 ± 0,77 |
| F1 | 48,85 ± 0,96 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos de QA en amárico, ni desglose por semilla individual.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio completo ocupa 6,0 GB (cinco checkpoints); un unico checkpoint en fp32 ronda 1,1 GB de pesos, por lo que la inferencia cabe holgadamente en GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para un checkpoint en fp32 o bf16; A100, H100 o RTX 4090 sobredimensionadas para esta tarea, utiles solo para evaluacion por lotes a gran escala.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3060 y superiores.
- Opciones de despliegue: transformers (con `AutoModelForQuestionAnswering` y el argumento `subfolder` para seleccionar semilla), pipeline de question-answering de transformers, ONNX Runtime tras exportacion, TorchServe o FastAPI como envoltorio. No se publican pesos GGUF ni soporte nativo para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un encoder de ~278M parametros con secuencias de 256 tokens, la inferencia por consulta es del orden de milisegundos en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VEXMLM-AmQA | no declarado (~278M base) | 256 tokens | QA extractiva en amárico | Apache 2.0 | Hugging Face, 5 semillas |
| XLM-RoBERTa base (fine-tuned a QA) | ~278M | 512 tokens | QA extractiva multilingue | MIT | Amplia, ecosistema maduro |
| AfroXLMR (fine-tuned a QA) | ~278M | 512 tokens | QA en lenguas africanas | Apache 2.0 / MIT segun variante | Hugging Face |

No se dispone de resultados de benchmarks comparativos directos entre VEXMLM-AmQA y estas alternativas en la informacion proporcionada. La ventaja declarada del modelo es el vocabulario extendido con 30.000 tokens ge'ez, que reduce la fragmentacion de palabras en amárico frente a XLM-R estandar; la desventaja es un contexto maximo menor (256 frente a 512) y una evaluacion limitada a un unico dataset.

## Limitaciones y advertencias

- Entrenado exclusivamente para amárico sobre AmQA; el rendimiento en otros idiomas, dominios o esquemas de etiquetado no esta caracterizado.
- El modelo base cubre amárico y tigriña; otras lenguas de escritura ge'ez no formaron parte del preentrenamiento.
- El texto de preentrenamiento es de origen no documentado y licencia desconocida; incluye traducciones religiosas junto a prosa web general, y el modelo puede reflejar esas distribuciones y sus sesgos.
- Estudio de configuracion unica sin busqueda de hiperparametros; las comparativas del paper son de una sola semilla, lo que limita la solidez de las conclusiones.
- La evaluacion se realiza sobre el split de desarrollo, no sobre un test independiente, por lo que las cifras pueden ser optimistas.
- Al ser extractivo, no puede responder preguntas cuya respuesta no este literalmente en el contexto ni generar sintesis o parafrasis.
- Ventana de 256 tokens: contextos mas largos se truncan, con riesgo de perder el span de respuesta.
- Licencia Apache 2.0 permite uso comercial, pero la procedencia del corpus de preentrenamiento introduce incertidumbre juridica que conviene revisar antes de un despliegue en produccion.
- Cero descargas y cero likes en el momento de la consulta: sin validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hailay/VEXMLM-AmQA
- Modelo base: https://huggingface.co/Hailay/VEXMLM
- Repositorio oficial (codigo de fine-tuning y evaluacion): https://github.com/hailaykidu/VEXMLM
- Paper: Teklehaymanot, H. K., Yadeta, D. D. y Nejdl, W. "Vocabulary Expansion for Low-Resource African Languages: A Case Study in Amharic and Tigrinya", LM4UC Workshop, IJCAI 2026.
