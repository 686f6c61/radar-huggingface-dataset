# lukehu12/decoder_only_chinese_slm

## Resumen

decoder_only_chinese_slm es un modelo de lenguaje causal de tipo decoder-only especializado en chino, desarrollado por Luke Ztz Hu y publicado en Hugging Face bajo el identificador lukehu12/decoder_only_chinese_slm. Se implementa como `LlamaForCausalLM` y cuenta con 196.034.304 parametros almacenados en el checkpoint, distribuidos en 24 capas transformer con un tamano oculto de 768. Su ventana de contexto maxima es de 2.048 tokens y utiliza un tokenizador BPE con un vocabulario de 29.298 tokens.

El modelo se presenta explicitamente como un modelo base (no instruido ni alineado) pensado para continuacion de texto en chino o como punto de partida para fine-tuning en tareas downstream. Se entrena con un objetivo clasico de prediccion del siguiente token sobre un corpus compuesto principalmente por datos publicos chinos: Q&A de comunidades, Wikipedia en chino, dialogos medicos, datos enciclopedicos, Zhihu y varios conjuntos de instruccion-respuesta de BelleGroup.

Su relevancia es limitada pero concreta: ocupa el nicho de los modelos pequenos (aproximadamente 0,2B parametros) para chino, un espacio donde las alternativas de calidad son escasas y donde el coste de inferencia y de fine-tuning es muy bajo. No obstante, el autor no publica resultados de benchmarks sobre estos pesos exactos, la licencia no esta declarada y el modelo no ha recibido ninguna descarga ni interaccion en el momento de redactar esta ficha, lo que debe tenerse en cuenta antes de considerarlo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (implementado como `LlamaForCausalLM`) |
| Parametros totales | 196.034.304 (aproximadamente 0,2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | chino (zh) |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16) |

Datos adicionales del checkpoint: 24 capas transformer, tamano oculto 768, tokenizador BPE de 29.298 tokens, exportado con Transformers 5.8.1, checkpoint en el paso 100.000, tamano del repositorio 0,4 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estandar con atencion causal, siguiendo la referencia de LLaMA (Touvron et al., 2023) y expuesto a traves de la clase `LlamaForCausalLM` de la libreria Transformers. Con 24 capas y 768 dimensiones ocultas, el modelo se situa en la franja de los small language models, con un diseno deliberadamente sencillo y sin innovaciones arquitectonicas destacables (no hay MoE, atencion lineal ni mecanismos hibridos). El vocabulario de 29.298 tokens y el presupuesto de parametros toman como referencia de diseno el proyecto ChatLM-mini-Chinese de Charent Chen.

El entrenamiento emplea el objetivo clasico de modelado de lenguaje causal (prediccion del siguiente token), con habilitacion de tokens de fin de secuencia en el pipeline de datos. La configuracion registrada incluye BF16, DeepSpeed ZeRO Stage 1, Adam fusionado, learning rate maximo de 3e-4 y 1.000 pasos de warmup, con un total de 100.000 pasos. El corpus configurado combina webText2019zh y Wikipedia en chino (firefly-pretrain-dataset), Q&A enciclopedicos de baike2018qa, dialogos medicos chinos, Q&A de Zhihu y los conjuntos de instruccion-respuesta de BelleGroup (train_1M_CN, train_2M_CN y train_3.5M_CN). El propio autor advierte que las fuentes podian omitirse si fallaban, por lo que la lista configurada no garantiza la mezcla final ni el numero exacto de registros. No se documenta el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO; por la naturaleza de modelo base del checkpoint, no se indica alineacion posterior.

## Capacidades

- Generacion de texto en chino mediante continuacion autoregresiva (modelo base, sin instrucciones).
- Razonamiento basico y respuesta a preguntas derivados del preentrenamiento, sin garantias de calidad.
- Punto de partida para fine-tuning supervisado en tareas en chino (clasificacion, extraccion, dialogo, etc.).
- Capacidades multilingues: solo chino declarado; no se documenta soporte de otros idiomas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Fine-tuning para clasificacion de texto en chino: con 0,2B parametros, el modelo se puede reentrenar con recursos modestos (una sola GPU consumer) para tareas como analisis de sentimiento o etiquetado de resenas, partiendo de un checkpoint ya expuesto a corpus chinos.
- Generacion de texto asistida en dominios acotados: tras un ajuste fino con datos propios (por ejemplo, descripciones de producto o respuestas FAQ), el modelo puede generar borradores de texto en chino con latencia muy baja.
- Prototipado rapido de pipelines de NLP en chino: su tamano de 0,4 GB permite iterar en local y validar ideas de continuacion de texto antes de escalar a modelos mayores.
- Experimentacion academica con small language models: util como linea base reproducible para comparar recetas de entrenamiento (DeepSpeed ZeRO, BF16, learning rates) en corpus chinos.
- Educacion e investigacion sobre tokenizacion BPE en chino: el vocabulario de 29.298 tokens y el pipeline de datos documentado permiten estudiar el efecto del tokenizador en la calidad de la generacion.
- Generacion de datos sinteticos en chino a pequena escala: el modelo puede producir continuaciones que sirvan como material de aumento de datos, siempre con revision humana dada su condicion de modelo base sin alinear.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que el repositorio de entrenamiento incluye herramientas para C-Eval, pero que esta release no incluye puntuaciones ligadas a estos pesos exactos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en BF16 (196M parametros x 2 bytes) mas overhead de activaciones y cache KV; en la practica, menos de 2 GB en FP32 y alrededor de 1 GB o menos en BF16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema, aunque las GPU de gama alta estan sobredimensionadas para este modelo.
- Cabe holgadamente en GPU consumer, incluidas integradas con suficiente memoria compartida y GPUs de portatil.
- Opciones de despliegue: Transformers (referencia del autor), text-generation-inference (tag `text-generation-inference` en el repo), endpoints compatibles; no se documenta soporte oficial de llama.cpp, Ollama o vLLM, aunque al ser un `LlamaForCausalLM` estandar es probable que funcione con conversiones a GGUF.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera una latencia muy baja en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| decoder_only_chinese_slm (este modelo) | 196M | 2.048 | chino | no disponible | Modelo base, sin benchmarks publicados |
| ChatLM-mini-Chinese (Charent Chen) | aproximadamente 0,2B | no disponible en la informacion | chino | no disponible en la informacion | Referencia de diseno del vocabulario y receta; basado en T5, orientado a chat |
| Qwen2.5-0.5B | 0,5B | 32.768 (segun documentacion publica de Qwen) | multilingue | Apache 2.0 (segun documentacion publica) | Alternativa mas grande, alineada y con contexto mucho mayor |
| SmolLM-135M | 135M | 2.048 (segun documentacion publica) | ingles principalmente | Apache 2.0 (segun documentacion publica) | No especializado en chino; util como referencia de tamano |

Nota: los datos de los modelos comparativos provienen de su documentacion publica general y no de la informacion proporcionada en esta ficha; verifiquense antes de usarlos en una decision.

## Limitaciones y advertencias

- Modelo base sin alineacion: no sigue instrucciones de forma fiable y puede producir continuaciones incoherentes, ofensivas o factualmente incorrectas.
- Riesgo de alucinacion alto, especialmente en preguntas factuales y en dominios especializados como el medico, presente en el corpus de entrenamiento.
- Sesgos potenciales heredados de los corpus chinos utilizados (webText, Zhihu, Wikipedia, dialogos medicos), sin documentacion de mitigacion.
- Contexto limitado a 2.048 tokens, insuficiente para tareas de contexto largo.
- Solo soporta chino; no se garantiza un comportamiento correcto en otros idiomas.
- Licencia no declarada: no hay autorizacion explicita para uso comercial; es imprescindible contactar con el autor antes de cualquier despliegue en produccion.
- Sin benchmarks publicados sobre estos pesos exactos: no se puede afirmar su calidad relativa frente a alternativas.
- Sin descargas ni validacion de la comunidad en el momento de redactar esta ficha; el modelo es practicamente desconocido y no ha sido auditado.
- El autor advierte que la mezcla final de datos no esta garantizada por la configuracion guardada, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lukehu12/decoder_only_chinese_slm
- Codigo de entrenamiento: https://github.com/huluk98/Decoder-Chinese-SLM
- Fichero de citacion: https://github.com/huluk98/Decoder-Chinese-SLM/blob/main/CITATION.cff
- Referencias del repositorio: https://github.com/huluk98/Decoder-Chinese-SLM/blob/main/README.md#references-and-citations
- Paper de LLaMA: https://arxiv.org/abs/2302.13971
- Paper de C-Eval: https://arxiv.org/abs/2305.08322
- Dataset C-Eval: https://huggingface.co/datasets/ceval/ceval-exam
- Proyecto de referencia ChatLM-mini-Chinese (codigo): https://github.com/charent/ChatLM-mini-Chinese
- Proyecto de referencia ChatLM-mini-Chinese (model card): https://huggingface.co/charent/ChatLM-mini-Chinese
- Dataset firefly-pretrain-dataset: https://huggingface.co/datasets/YeungNLP/firefly-pretrain-dataset
- Dataset Chinese-Train-Datasets: https://huggingface.co/datasets/ZhouLV/Chinese-Train-Datasets
- Dataset Chinese-medical-dialogue: https://huggingface.co/datasets/ticoAg/Chinese-medical-dialogue
- Dataset Zhihu-KOL: https://huggingface.co/datasets/wangrui6/Zhihu-KOL
- Dataset BelleGroup train_1M_CN: https://huggingface.co/datasets/BelleGroup/train_1M_CN
- Dataset BelleGroup train_2M_CN: https://huggingface.co/datasets/BelleGroup/train_2M_CN
- Dataset BelleGroup train_3.5M_CN: https://huggingface.co/datasets/BelleGroup/train_3.5M_CN
- Corpus chino de referencia (WebText y Baike QA): https://github.com/brightmart/nlp_chinese_corpus
- Corpus de dialogos medicos chinos: https://github.com/Toyhom/Chinese-medical-dialogue-data
- Volcados de Wikipedia en chino: https://dumps.wikimedia.org/zhwiki/
