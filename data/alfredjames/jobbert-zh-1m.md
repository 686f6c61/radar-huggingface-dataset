# AlfredJames/jobbert-zh-1m

## Resumen

JobBERT-zh 1M (DAPT contrast) es un checkpoint de investigación publicado por AlfredJames que reproduce la variante de preentrenamiento adaptado al dominio con un corpus de 1 millón de anuncios de empleo en chino, dentro del proyecto JobBERT-zh. El modelo parte del encoder `hfl/chinese-roberta-wwm-ext` (RoBERTa-wwm en chino, licencia Apache-2.0 en el Hub) y le añade una cabeza CRF para extracción de spans de habilidades (skill spans) en ofertas de trabajo. Su propósito no es el uso productivo, sino servir de contraste frente a la inicialización de 3M del mismo proyecto en el benchmark Chinese-SkillSpan.

La arquitectura es un transformer encoder tipo BERT con 118.516.616 parámetros totales, más una capa lineal de emisiones y un CRF sobre 9 etiquetas. El repositorio incluye tanto el encoder MLM (`model.safetensors`, `config.json`, tokenizer) como el checkpoint CRF histórico (`crf/best.pt`). El modelo se etiqueta como `token-classification`, pero la inferencia alojada en el Hub no está disponible: requiere la clase `BertCRF` del proyecto y código local.

Es relevante ahora porque documenta de forma explícita el efecto de la escala del preentrenamiento adaptado al dominio (1M frente a 3M) sobre la extracción de spans en chino, con métricas separadas por protocolo de evaluación. El resultado principal es que la inicialización de 1M obtiene un F1 exacto tipado de 0,427162 frente a 0,433118 del 3M, mientras que en F1 relajado tipado es ligeramente superior (0,595170 frente a 0,587322).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (RoBERTa-wwm chino) con cabeza lineal de emisiones y CRF de 9 etiquetas |
| Parametros totales | 118.516.616 (encoder, segun safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el backbone chinese-roberta-wwm-ext usa 512 tokens como maximo posicional) |
| Tipos de cuantizacion | No disponible; el paquete requiere `BertCRF` y no soporta el widget estandar de token-classification |
| Idiomas soportados | Chino (zh) |
| Licencia | `other` (derechos del texto de anuncios de empleo sin resolver); el backbone figura como Apache-2.0 en el Hub |
| Formato de pesos | `safetensors` para el encoder; `crf/best.pt` (PyTorch) para el checkpoint CRF |

## Arquitectura y entrenamiento

El modelo es un encoder transformer bidireccional derivado de `hfl/chinese-roberta-wwm-ext`, con atención completa y tokenización por caracteres/subpalabras en chino. Sobre la representación del encoder se aplica un dropout y una capa lineal que proyecta el hidden size a 9 etiquetas, cuyas puntuaciones alimentan un CRF (`torchcrf.CRF`, `batch_first=True`) que modela transiciones entre etiquetas. Esta combinación encoder + CRF es la que permite decodificar spans de habilidades de forma consistente, algo que una cabeza token-classification independiente no garantiza.

El entrenamiento consta de dos fases: un preentrenamiento adaptado al dominio (DAPT) sobre un corpus de 1 millón de anuncios de empleo en chino, seguido de un ajuste fino supervisado con el conjunto plateado V4 y el checkpoint CRF histórico. El contraste con el 3M del mismo proyecto aísla el efecto de la escala del corpus DAPT. No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO (no procede en un modelo de extracción de spans). La innovación metodológica destacable es la separación explícita de protocolos de evaluación: referencia híbrida histórica con alineamiento jieba frente a referencia humana con protocolo de spans por caracteres.

## Capacidades

- Extracción de spans de habilidades (skill spans) en anuncios de empleo en chino mediante etiquetado de secuencias con CRF.
- Etiquetado de 9 clases sobre texto chino, con decodificación Viterbi a través del CRF.
- Modelado de lenguaje enmascarado (MLM): el encoder conserva la cabeza MLM del backbone, por lo que puede usarse para `fill-mask` y como extractor de embeddings.
- Alineamiento posterior con segmentación jieba para reproducir el protocolo de evaluación híbrido.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al chino; no se reporta transferencia a otros idiomas.
- No soporta el widget estándar de token-classification ni los Inference Providers del Hub.

## Casos de uso

- Ablación académica de escala DAPT: comparar directamente la inicialización de 1M con la de 3M sobre el mismo benchmark Chinese-SkillSpan, manteniendo constante el resto del pipeline (encoder, CRF, datos de ajuste fino). Es el uso declarado por el autor.
- Reproducción de resultados históricos: ejecutar `scorer/score_lskt.py --align-mode official` con alineamiento jieba tras la decodificación de etiquetas para replicar los valores de F1 exacto y relajado de la tabla del repositorio.
- Investigación sobre extracción de spans en chino: usar el par encoder + CRF como línea base para estudiar el efecto de la segmentación (jieba frente a spans por caracteres) en tareas de etiquetado de secuencias.
- Construcción de taxonomías de competencias: extraer menciones de habilidades de corpus de ofertas de empleo en chino para análisis de demanda laboral, siempre que se respeten las restricciones de licencia y no se use para cribado de candidatos.
- Estudio de sensibilidad al corpus de dominio: medir cuánto aporta pasar de 1M a 3M anuncios en un encoder chino, útil para decidir el presupuesto de preentrenamiento en proyectos similares.
- Docencia y formación: ejemplo completo de pipeline encoder + CRF con `torchcrf`, carga de pesos desde el Hub y evaluación con protocolos documentados.

## Benchmarks y rendimiento

Resultados reportados por el autor bajo el protocolo histórico híbrido V4 (2601) con alineamiento jieba:

| Checkpoint | Test | F1 exacto tipado | F1 relajado tipado |
|---|---|---:|---:|
| 3M + V4 CRF (comparación histórica) | V4 hybrid 2601 + jieba | 0,433118 | 0,587322 |
| 1M + V4 CRF (este repositorio) | V4 hybrid 2601 + jieba | 0,427162 | 0,595170 |

El autor indica además que la continuación con referencia humana obtiene 0,5536 ± 0,0054 y el resultado archivado Gold v2 ChatGPT alcanza 0,6365, pero ambos usan condiciones de evaluación distintas y no son comparables directamente con la tabla anterior. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 para el encoder de 118,5M de parámetros, más el estado del CRF (despreciable). La carga completa del repositorio ocupa 0,9 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe holgadamente en GPU de consumo, incluida una GTX 1650 o una iGPU con suficiente memoria compartida.
- Opciones de despliegue: no es compatible con vLLM, TGI ni Ollama en su forma actual; requiere PyTorch, `transformers`, `torchcrf` y la clase `BertCRF` del repositorio `chinese-skillspan-benchmark`. La conversión a GGUF para llama.cpp no está documentada.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un encoder de 118M con decodificación Viterbi, se espera un coste bajo por secuencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JobBERT-zh 1M (este repo) | 118,5M | No disponible | Extraccion de skill spans en chino con CRF | `other` | Pesos en el Hub, inferencia local |
| JobBERT-zh (3M) | No disponible | No disponible | Extraccion de skill spans en chino con CRF | `other` | Pesos en el Hub, inferencia local |
| jjzha/jobbert-base-cased | No disponible | No disponible | JobBERT en ingles | No disponible | Pesos en el Hub |
| TechWolf/JobBERT-v3 | No disponible | No disponible | JobBERT en ingles | No disponible | Pesos en el Hub |

La comparación directa solo es posible con el checkpoint de 3M del mismo proyecto, ya que los JobBERT en inglés usan arquitecturas y protocolos distintos. No se dispone de datos de rendimiento de los modelos en inglés en la información proporcionada.

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigación y ablación; el cribado de candidatos, la automatización de contratación y la predicción de conceptos ESCO quedan explícitamente fuera del uso previsto.
- Licencia `other` con derechos del texto de anuncios de empleo sin resolver: no hay garantía de uso comercial y la reutilización se rige por los avisos que acompañan al checkpoint.
- El modelo no funciona con el widget estándar de token-classification ni con los Inference Providers del Hub; requiere código local y la clase `BertCRF`.
- Riesgo de alucinación y de spans espurios en textos fuera del dominio de anuncios de empleo en chino; no se han publicado evaluaciones de robustez fuera de dominio.
- Sesgos potenciales derivados del corpus de anuncios de empleo en chino (sesgo sectorial, geográfico y de género en las ofertas), no cuantificados en la información disponible.
- Los resultados de F1 no son directamente comparables entre protocolos (referencia híbrida con jieba frente a referencia humana por caracteres); mezclarlos produce conclusiones erróneas.
- Contexto máximo no documentado en la model card; asumir el límite posicional del backbone (512 tokens) salvo verificación.
- Solo chino; sin soporte multilingüe declarado.
- El repositorio tiene un uso muy bajo (16 descargas, 1 like) y no ha pasado por una revisión comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlfredJames/jobbert-zh-1m
- Inicialización de 3M: https://huggingface.co/AlfredJames/jobbert-zh
- Modelo ajustado con datos plateados: https://huggingface.co/AlfredJames/jobbert-zh-v6a
- Código y datos: https://github.com/AlfredJamesLi/chinese-skillspan-benchmark
- Guía de entrada a la evaluación: https://github.com/AlfredJamesLi/chinese-skillspan-benchmark/blob/main/reproduction/EVALUATION_ENTRY.md
- Archivo del proyecto (v0.1.3): https://doi.org/10.5281/zenodo.22698504
- Backbone: https://huggingface.co/hfl/chinese-roberta-wwm-ext
- JobBERT en inglés (jjzha): https://huggingface.co/jjzha/jobbert-base-cased
- JobBERT-v3 (TechWolf): https://huggingface.co/TechWolf/JobBERT-v3
