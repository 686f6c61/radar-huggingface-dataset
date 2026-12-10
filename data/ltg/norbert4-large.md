# ltg/norbert4-large

## Resumen

NorBERT 4 large es un modelo de lenguaje noruego desarrollado por el Language Technology Group (LTG) de la Universidad de Oslo. Se trata de la cuarta generacion de la familia NorBERT y su principal innovacion es que un unico checkpoint puede funcionar tanto como encoder bidireccional (estilo BERT) como decoder unidireccional (estilo GPT), lo que lo hace util tanto para tareas de comprension como de generacion de texto. Con 409 millones de parametros totales, se situa en la gama "large" de una familia que abarca desde 17M hasta 987M de parametros.

El modelo se entrena desde cero sobre 600.000 millones de tokens en noruego bokmal, nynorsk y sami septentrional, utilizando los corpus HPLT 2.0, FineWeb2 y Mimor Core. Incorpora atencion de ventana deslizante con FlashAttention2 y unpadding, lo que le permite procesar textos de hasta 16.384 tokens y generalizar a secuencias aun mas largas.

Es relevante ahora porque ofrece una licencia Apache 2.0 completamente permisiva para una lengua con pocos recursos como el noruego, y porque unifica en un solo modelo las capacidades de encoding y decoding, simplificando los pipelines de NLP para lenguas nordicas. Su publicacion en abril de 2025 y su actualizacion en diciembre de 2026 lo convierten en una opcion reciente y mantenida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-BERT (transformer hibrido encoder/decoder, con atencion de ventana deslizante) |
| Parametros totales | 409.170.436 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (generalizable a secuencias mayores) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Noruego bokmal (nb), noruego nynorsk (nn), sami septentrional (se), noruego generico (no) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

NorBERT 4 large emplea una arquitectura GPT-BERT, descrita en el trabajo de Charpentier y Samuel (2024), que permite al mismo conjunto de pesos operar como encoder bidireccional o como decoder causal unidireccional segun el cabezal y la mascara de atencion utilizados. La atencion es de ventana deslizante, lo que reduce el coste computacional en secuencias largas, y se combina con FlashAttention2 y unpadding para mejorar la eficiencia tanto en entrenamiento como en inferencia. El modelo se entrena desde cero (no es un fine-tuning de un modelo previo) sobre 600.000 millones de tokens procedentes de HPLT 2.0, FineWeb2 y Mimor Core, en bokmal, nynorsk y sami septentrional.

La model card no detalla si se aplicaron fases de RLHF o DPO, ni la composicion exacta del dataset mas alla de los corpus citados. La innovacion principal es la flexibilidad de uso: el mismo checkpoint sirve para masked language modeling, generacion autoregresiva, clasificacion de secuencias, etiquetado de tokens, question answering y multiple choice, con clases implementadas en `modeling_gptbert.py` que requieren `trust_remote_code=True`.

## Capacidades

- Enmascaramiento y prediccion de tokens (masked language modeling) en modo encoder bidireccional.
- Generacion de texto autoregresiva en modo decoder causal (por ejemplo, traduccion zero-shot con plantillas de prompt).
- Clasificacion de secuencias (sentimiento, topicos, etc.).
- Etiquetado de tokens (NER, POS, etc.).
- Question answering extractivo.
- Multiple choice.
- Procesamiento de textos largos gracias a la ventana de 16.384 tokens y a la atencion de ventana deslizante.
- Capacidades multilingues limitadas a noruego (bokmal y nynorsk) y sami septentrional.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Analisis de sentimiento en resenas y redes sociales en noruego: el modelo puede usarse con `AutoModelForSequenceClassification` para clasificar opiniones en bokmal y nynorsk, aprovechando su entrenamiento especifico en ambas variantes.
- Reconocimiento de entidades nombradas (NER) en textos administrativos noruegos: con `AutoModelForTokenClassification` se pueden extraer personas, organizaciones y lugares de documentos largos gracias al contexto de 16.384 tokens.
- Question answering sobre documentacion publica: con `AutoModelForQuestionAnswering` se puede construir un sistema de preguntas y respuestas extractivas sobre corpus legislativos o sanitarios en noruego.
- Traduccion zero-shot ingles-noruego: la model card demuestra generacion con plantillas de prompt tipo "Engelsk: ... / Bokmal:", util para prototipos de traduccion sin un modelo dedicado.
- Completado de texto y asistencia de escritura en bokmal y nynorsk: el modo decoder permite autocompletar frases en herramientas de edicion o correccion.
- Clasificacion de documentos largos (contratos, informes) en categorias: la ventana de 16.384 tokens permite procesar documentos completos sin truncamiento agresivo.
- Filtrado y deduplicacion de corpus noruegos: el modo encoder sirve para generar embeddings o puntuar similitud en pipelines de curacion de datos.
- Investigacion en linguistica computacional nordica: como modelo from scratch con licencia Apache 2.0, es adecuado para experimentos academicos y reproduccion de resultados en noruego y sami.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card incluye una grafica de rendimiento (`model_performance.png`) que compara con NorBERT 3, pero no se proporcionan valores concretos de MMLU, HumanEval, GSM8K ni NorBench en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB solo para pesos (409M parametros x 4 bytes), mas overhead de activaciones y atencion.
- VRAM estimada en fp16/bf16: aproximadamente 0,8 GB para pesos, mas activaciones; el contexto largo de 16.384 tokens incrementa el uso de memoria de atencion.
- Cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para inferencia por lotes pequenos.
- GPU recomendadas para entrenamiento o fine-tuning: A100, H100 o RTX 4090; para inferencia basta una GPU consumer moderna.
- Opciones de despliegue: al requerir `trust_remote_code=True` y un wrapper custom (`modeling_gptbert.py`), la integracion con vLLM, llama.cpp u Ollama no esta garantizada; el soporte nativo es via `transformers` con PyTorch.
- Se recomienda instalar FlashAttention 2 y aplicar `torch.compile` para maximizar eficiencia, segun la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| NorBERT 4 large | 409M | 16.384 | no, nb, nn, se | Apache 2.0 | Encoder/decoder hibrido, from scratch |
| NorBERT 4 base | 149M | 16.384 | no, nb, nn, se | Apache 2.0 | Misma familia, menor tamano |
| NorBERT 4 xlarge | 987M | 16.384 | no, nb, nn, se | Apache 2.0 | Misma familia, mayor tamano |
| NorBERT 3 (generacion previa) | no disponible | no disponible | noruego | no disponible | Referencia de comparacion en la model card |

No se dispone de datos de benchmarks que permitan comparar rendimiento numerico con alternativas como NB-BERT o modelos multilingues tipo XLM-R en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura linguistica restringida a noruego (bokmal y nynorsk) y sami septentrional; no es adecuado para castellano ni otras lenguas sin fine-tuning.
- Riesgo de alucinacion en modo generativo, especialmente en tareas de traduccion zero-shot o generacion abierta, al ser un modelo relativamente pequeno (409M).
- Requiere `trust_remote_code=True` y codigo custom (`modeling_gptbert.py`), lo que implica revisar el codigo remoto antes de usarlo en produccion y puede limitar la compatibilidad con frameworks de inferencia optimizados.
- No se documentan sesgos especificos, pero al entrenarse sobre corpus web (FineWeb2, HPLT 2.0) puede heredar sesgos presentes en esos datos.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias sobre el rendimiento en dominios especializados.
- El contexto de 16.384 tokens es amplio pero finito; aunque la atencion de ventana deslizante generaliza a secuencias mayores, el rendimiento mas alla de esa longitud no esta cuantificado.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no debe emplearse en esos escenarios sin desarrollo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ltg/norbert4-large
- NorBERT 4 xsmall: https://huggingface.co/ltg/norbert4-xsmall
- NorBERT 4 small: https://huggingface.co/ltg/norbert4-small
- NorBERT 4 base: https://huggingface.co/ltg/norbert4-base
- NorBERT 4 xlarge: https://huggingface.co/ltg/norbert4-xlarge
- NorBERT 3 base (referencia): https://huggingface.co/ltg/norbert3-base
- Paper GPT or BERT: why not both? (Charpentier y Samuel, 2024): https://aclanthology.org/2024.conll-babylm.24/
- Paper NorBench (Samuel et al., 2023): https://aclanthology.org/2023.nodalida-1.61/
- Contacto: davisamu@uio.no
